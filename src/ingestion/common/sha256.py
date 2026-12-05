"""Single shared SHA-256 hex contract for every ingestion layer.

The contract is case-insensitive on input and canonicalises to lowercase. A
value is valid only when it is a ``str`` of exactly 64 ASCII hexadecimal
characters. Nothing else (wrong length, non-hex characters, ``None``, bytes,
non-string objects) is accepted, and no layer may implement its own variant.

Every layer (Reader adapter, canonical input builder, canonical admission,
canonical writer, deterministic template matcher) must call
:func:`normalize_sha256` / :func:`is_sha256` so that a digest accepted by one
layer can never be rejected by another.
"""
from __future__ import annotations

import re

_SHA256_HEX = re.compile(r"[0-9a-fA-F]{64}")


def normalize_sha256(value: object) -> str | None:
    """Return the canonical lowercase digest, or ``None`` when invalid."""
    if not isinstance(value, str) or not _SHA256_HEX.fullmatch(value):
        return None
    return value.lower()


def is_sha256(value: object) -> bool:
    """Return ``True`` only for a syntactically valid SHA-256 hex digest."""
    return normalize_sha256(value) is not None
