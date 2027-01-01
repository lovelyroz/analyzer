from __future__ import annotations

import csv
import io

import pytest

from src.ui.market_fx_import import _combine_market_csv_files, _save_csv_atomically


HEADER = "jdate,ticker,name,open,high,low,close,volume,no,value\n"


def test_combine_market_csv_files_creates_one_valid_csv_batch(tmp_path):
    first = tmp_path / "first_price_history.csv"
    second = tmp_path / "second_price_history.csv"
    first.write_text(HEADER + "1405-01-01,AAA,Alpha,1,2,1,2,10,1,20\n", encoding="utf-8")
    second.write_text(HEADER + "1405-01-02,BBB,Beta,2,3,2,3,20,2,60\n", encoding="utf-8")

    payload, row_count = _combine_market_csv_files([str(first), str(second)])

    rows = list(csv.reader(io.StringIO(payload.decode("utf-8-sig"))))
    assert row_count == 2
    assert rows[0] == ["jdate", "ticker", "name", "open", "high", "low", "close", "volume", "no", "value"]
    assert [row[1] for row in rows[1:]] == ["AAA", "BBB"]


def test_combine_market_csv_files_rejects_invalid_file_before_upload(tmp_path):
    valid = tmp_path / "valid_price_history.csv"
    invalid = tmp_path / "invalid_price_history.csv"
    valid.write_text(HEADER + "1405-01-01,AAA,Alpha,1,2,1,2,10,1,20\n", encoding="utf-8")
    invalid.write_text("date,symbol,close\n1405-01-02,BBB,3\n", encoding="utf-8")

    with pytest.raises(ValueError, match="INVALID_MARKET_CSV_HEADER"):
        _combine_market_csv_files([str(valid), str(invalid)])


def test_existing_csv_is_not_replaced_without_explicit_permission(tmp_path):
    target = tmp_path / "saman_price_history.csv"
    target.write_text("old contents", encoding="utf-8")

    result = _save_csv_atomically(tmp_path, target.name, "new contents", overwrite=False)

    assert result is None
    assert target.read_text(encoding="utf-8") == "old contents"


def test_failed_atomic_replace_preserves_existing_csv_and_cleans_temp_file(tmp_path, monkeypatch):
    target = tmp_path / "saman_price_history.csv"
    target.write_text("old contents", encoding="utf-8")

    def fail_replace(source, destination):
        raise OSError("simulated replace failure")

    monkeypatch.setattr("src.ui.market_fx_import.os.replace", fail_replace)

    with pytest.raises(OSError, match="simulated replace failure"):
        _save_csv_atomically(tmp_path, target.name, "new contents", overwrite=True)

    assert target.read_text(encoding="utf-8") == "old contents"
    assert list(tmp_path.glob(f".{target.name}.*.tmp")) == []


def test_atomic_save_replaces_existing_csv_after_explicit_permission(tmp_path):
    target = tmp_path / "saman_price_history.csv"
    target.write_text("old contents", encoding="utf-8")

    saved = _save_csv_atomically(tmp_path, target.name, "new contents", overwrite=True)

    assert saved == target
    assert target.read_text(encoding="utf-8-sig") == "new contents"
    assert list(tmp_path.glob(f".{target.name}.*.tmp")) == []


def test_concurrent_destination_creation_never_overwrites_without_permission(tmp_path, monkeypatch):
    target = tmp_path / "saman_price_history.csv"

    def create_destination_then_fail(source, destination):
        Path(destination).write_text("created concurrently", encoding="utf-8")
        raise FileExistsError(str(destination))

    from pathlib import Path
    monkeypatch.setattr("src.ui.market_fx_import.os.link", create_destination_then_fail)

    with pytest.raises(FileExistsError):
        _save_csv_atomically(tmp_path, target.name, "new contents", overwrite=False)

    assert target.read_text(encoding="utf-8") == "created concurrently"
    assert list(tmp_path.glob(f".{target.name}.*.tmp")) == []
