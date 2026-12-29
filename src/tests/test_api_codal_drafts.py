import hashlib

import pytest

from src.api.codal_service import CodalDraftStore, payload_digest


def make_draft(store, content=b"synthetic-xlsx-bytes"):
    return store.create(
        content=content,
        filename="sample.xlsx",
        company_id=1,
        company_external_id="BANK",
        company_name="Test Bank",
        report_type_id="PERIODIC_FINANCIAL",
        template_id="template-1",
        template_version="v1",
        template_sha256="a" * 64,
        owned_cells=(),
    )


def test_draft_store_uses_unpredictable_id_and_server_byte_hash(tmp_path):
    store=CodalDraftStore(cleanup_interval=3600)
    try:
        draft=make_draft(store)
        assert len(draft.draft_id)>=40
        assert draft.path.parent==store.root
        assert draft.path.read_bytes()==b"synthetic-xlsx-bytes"
        assert draft.source_sha256==hashlib.sha256(b"synthetic-xlsx-bytes").hexdigest()
        assert draft.byte_length==len(b"synthetic-xlsx-bytes")
    finally:
        store.close()
    assert not store.root.exists()


def test_validated_draft_is_bound_to_payload_and_commit_removes_file():
    store=CodalDraftStore(cleanup_interval=3600)
    try:
        draft=make_draft(store)
        digest=payload_digest({"metadata":{"report_id":"r1"},"selections":{"B2":{"metric":"m1"}}})
        store.mark_validated(draft,digest)
        assert store.get(draft.draft_id).validated_payload_sha256==digest
        store.mark_committed(draft)
        assert not draft.path.exists()
        with pytest.raises(KeyError):
            store.get(draft.draft_id)
    finally:
        store.close()


def test_draft_store_expires_old_files_and_rejects_empty_content():
    store=CodalDraftStore(ttl_seconds=10,cleanup_interval=3600)
    try:
        with pytest.raises(ValueError,match="CODAL_UPLOAD_EMPTY"):
            make_draft(store,b"")
        draft=make_draft(store)
        draft.created_at-=11
        with pytest.raises(KeyError):
            store.get(draft.draft_id)
        assert not draft.path.exists()
    finally:
        store.close()


def test_payload_digest_is_mapping_order_independent():
    left={"a":1,"b":{"x":2,"y":3}}
    right={"b":{"y":3,"x":2},"a":1}
    assert payload_digest(left)==payload_digest(right)


def valid_metadata():
    return {
        "title": "Synthetic periodic report",
        "report_id": "report-1404-q1",
        "report_version_id": "report-1404-q1-v1",
        "version_number": "1",
        "publication_datetime": "2026-07-01T10:30:00+03:30",
        "source_identity": "synthetic-test-source",
        "revision_identity": "synthetic-revision-1",
        "is_audited": "خیر",
        "is_restated": "خیر",
        "scenario": "ACTUAL",
        "scenario_approval_ref": "approved-actual",
        "extraction_standard_id": "excel-literal-v1",
        "extraction_standard_approval_ref": "approved-extraction",
        "temporal_type": "DURATION",
        "period_start": "1404/01/01",
        "period_end": "1404/03/31",
        "duration_basis": "YTD",
    }


def test_codal_api_builds_explicit_revision_and_jalali_period():
    from src.api.codal_service import CodalDraft
    from src.api.routes.codal import _build_draft
    draft=CodalDraft(
        draft_id="draft",path=__import__("pathlib").Path("sample.xlsx"),filename="sample.xlsx",
        source_sha256="a"*64,byte_length=10,company_id=1,company_external_id="BANK",
        company_name="Test Bank",report_type_id="PERIODIC_FINANCIAL",template_id="tpl",
        template_version="v1",template_sha256="b"*64,owned_cells=(),
    )
    revision,metadata,period=_build_draft(draft,valid_metadata())
    assert revision.report_version_id=="report-1404-q1-v1"
    assert revision.source_artifact_sha256=="a"*64
    assert metadata.scenario=="ACTUAL" and metadata.version_number==1
    assert period.start==(1404,1,1) and period.end==(1404,3,31)
    assert period.duration_basis.value=="YTD"


@pytest.mark.parametrize(
    ("change","expected"),
    [
        ({"duration_basis":"STANDALONE"},"BANK_PERIODIC_DURATION_MUST_BE_YTD"),
        ({"publication_datetime":"2026-07-01T10:30:00"},"PUBLICATION_TIMEZONE_REQUIRED"),
        ({"period_start":"1404/12/31"},"JALALI_DATE_INVALID"),
        ({"scenario":"UNAPPROVED"},"SCENARIO_INVALID"),
    ],
)
def test_codal_api_rejects_invalid_explicit_metadata(change,expected):
    from pathlib import Path
    from src.api.codal_service import CodalDraft
    from src.api.routes.codal import _build_draft
    draft=CodalDraft(
        draft_id="draft",path=Path("sample.xlsx"),filename="sample.xlsx",
        source_sha256="a"*64,byte_length=10,company_id=1,company_external_id="BANK",
        company_name="Test Bank",report_type_id="PERIODIC_FINANCIAL",template_id="tpl",
        template_version="v1",template_sha256="b"*64,owned_cells=(),
    )
    payload=valid_metadata(); payload.update(change)
    with pytest.raises(ValueError,match=expected):
        _build_draft(draft,payload)


def test_cleanup_worker_survives_and_logs_transient_failure_safely(monkeypatch, caplog):
    import logging
    import time

    store = CodalDraftStore(cleanup_interval=0.02)
    original_purge = store._purge_locked
    calls = {"count": 0}

    def fail_once():
        calls["count"] += 1
        if calls["count"] == 1:
            raise OSError("sensitive temporary directory detail")
        return original_purge()

    monkeypatch.setattr(store, "_purge_locked", fail_once)
    try:
        with caplog.at_level(logging.ERROR, logger="analyzer.api.codal_draft"):
            deadline = time.monotonic() + 1.0
            while calls["count"] < 2 and time.monotonic() < deadline:
                time.sleep(0.01)

        assert calls["count"] >= 2
        assert store._worker.is_alive()
        assert "codal_draft_cleanup_failed" in caplog.text
        assert "exception_type=OSError" in caplog.text
        assert "sensitive temporary directory detail" not in caplog.text
    finally:
        store.close()
