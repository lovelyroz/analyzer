**BLOCKER — Adapter integration is absent.**  
[adapter.py](/D:/winprojects/analyzer/src/ingestion/excel/adapter.py:101) accepts only complete `CanonicalInputSpec` values in `selections_by_coordinate`; it never calls `apply_period_assignment_groups()`. The DTO can prepare inputs for the Adapter, as §9.142 says, but it is not yet connected to an end-to-end report workflow.

**ISSUE — Group evidence is required syntactically, but not validated or propagated.**  
[period_assignment.py](/D:/winprojects/analyzer/src/ingestion/excel/period_assignment.py:103) checks that `evidence_refs` contains nonempty strings, and `resolve_period_assignment_groups()` returns them. But `apply_period_assignment_groups()` discards the group origin and evidence when it replaces the period on each spec. `CanonicalInputSpec` and the resulting candidate/admission plan have no fields for those references. Separately, `period_mapping` approval remains whatever the caller put in the base spec; the DTO does not ensure it corresponds to the assigned period. Thus the group’s evidence claim is not independently verified or retained downstream.

**ACCEPTABLE — Existing semantic selections are preserved.**  
At [period_assignment.py](/D:/winprojects/analyzer/src/ingestion/excel/period_assignment.py:133), `dataclasses.replace(spec, period=...)` changes only `period`. Metric, unit, scale, dimensions, identity selections, and approvals remain per-coordinate. Existing periods are rejected rather than overwritten. The current test checks distinct periods and period preservation, but does not assert preservation of the other populated selections.

**ACCEPTABLE with an integration condition — Coordinate checks are sound for the supplied scope.**  
The resolver enforces canonical A1 coordinates, unique group IDs and coordinates, complete coverage, no overlap, and membership in the caller-supplied required set ([period_assignment.py](/D:/winprojects/analyzer/src/ingestion/excel/period_assignment.py:67)). Those checks are sufficient only if the future caller derives `required_coordinates` from the matched Template’s owned extraction cells, as the module docstring requires. The DTO itself cannot establish that the supplied set truly matches Template ownership.

**ACCEPTABLE — Invalid Jalali periods are rejected downstream.**  
The DTO checks that the period is present and is a `JalaliPeriod`, but does not validate endpoint shape, actual Jalali dates, ordering, or temporal/basis consistency. Those cases are caught when applied specs reach `build_candidate()`’s `_period()` ([canonical_input.py](/D:/winprojects/analyzer/src/ingestion/excel/canonical_input.py:134)); Admission validates dates and temporal shape again ([canonical_admission.py](/D:/winprojects/analyzer/src/ingestion/canonical_admission.py:473)); the Writer also validates dates before persistence ([canonical_writer.py](/D:/winprojects/analyzer/src/ingestion/canonical_writer.py:477)). A caller using the DTO alone can still receive malformed assignments, so validation belongs at the integration boundary too.

**ACCEPTABLE — BANK periodic YTD-only behavior is preserved.**  
The rule is enforced in Candidate, Admission, and Writer for `PERIODIC_FINANCIAL` duration facts. It is scoped by report type; `MONTHLY_ACTIVITY` does not match that condition. §9.141 also expressly distinguishes these report families and their row-level temporal cases. No evidence of a conflict with the crosswalk surfaced in this review.

Recommended regression tests:

- Apply groups to specs with distinct metrics, unit/scale, dimensions, labels, headers, and approvals; assert every field survives unchanged.
- Reject malformed Jalali endpoints, reversed intervals, mismatched INSTANT endpoints, missing DURATION basis, and BANK periodic STANDALONE at the future Adapter integration point.
- Confirm `MONTHLY_ACTIVITY` behavior remains unchanged.
- Confirm an invalid required-coordinate set cannot be substituted for the matched Template’s owned cells.
- Verify assigned evidence and period mapping are either deliberately validated and retained, or explicitly treated as caller-side inputs.

The safest next step is a small explicit Adapter integration point: accept period-free semantic selections plus period groups, derive the required coordinates from the matched Template’s owned extraction cells, apply the groups, then pass the completed specs through the existing Candidate → Admission path. Preserve the BANK report-type rule and define how group evidence and period-mapping approval are validated before connecting a user workflow.

This was a read-only review; I did not run tests or change files. The pre-existing `prompt.md` modification remains untouched.