"""Single source of truth for the controlled canonical report types.

Every runtime layer that must reject an unsupported report type imports this
module instead of re-declaring its own literal set. The persisted SQL guard in
``src/migrations/runner.py`` (``canonical_report_types`` rows plus the
``trg_canonical_report_type_insert``/``trg_canonical_report_type_update``
triggers) is the durable copy of the same contract; the two must be changed
together and never diverge silently.
"""
from __future__ import annotations

MONTHLY_ACTIVITY = "MONTHLY_ACTIVITY"
PERIODIC_FINANCIAL = "PERIODIC_FINANCIAL"

CONTROLLED_REPORT_TYPES: frozenset[str] = frozenset({MONTHLY_ACTIVITY, PERIODIC_FINANCIAL})


def is_controlled_report_type(report_type_id: object) -> bool:
    """Return True only for an exact, case-sensitive controlled report type."""
    return isinstance(report_type_id, str) and report_type_id in CONTROLLED_REPORT_TYPES
