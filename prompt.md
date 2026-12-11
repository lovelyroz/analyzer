S7-IMPLEMENT-065
# S7-IMPLEMENT-065 — Retire Unsupported Legacy Historical P/E as Active Target Basis

Repository: lovelyroz/analyzer
Branch: master
Primary scope: Task 030 — S7-T008
Related dependency: Tasks 023/024 (EPS source contract and Historical P/E selector)
1. Objective
Investigate and resolve the known defect where plain numeric values supplied through historical_pe_values can still be consumed as the active Target P/E basis despite lacking verifiable company, period, source-version, observation-date, publication-time, availability-time, and PIT cutoff provenance.

The existing disclosure (point_in_time_claim=false) is necessary but insufficient. The unsupported numeric path must no longer silently influence an authoritative Target P/E result.

Do not claim OA1.5 is implemented. Tasks 023/024 do not yet provide the approved EPS mapping, period basis, or complete historical EPS + market-price candidate contract.
2. Mandatory inspection before implementation
Read and trace:
- 07_Stage7_Valuation.md — OA1.1, OA1.2, OA1.3, OA1.5 and Task 030 acceptance requirements.
- src/valuation/engine.py
- src/valuation/schema.py
- src/valuation/parameters.py
- All callers of historical_pe_values, industry_forward_pe_values, and industry_ttm_pe_values.
- src/tests/test_stage7_valuation.py
- Relevant service/interface tests, including src/tests/test_stage789_service_interface.py.
- Current Task 023/024 status and the documented EPS source-contract blocker in STAGE7_MASTER_WORKING_PACKET.md.
Identify every path by which unsupported numeric P/E values can affect:
1. Target P/E;
2. valuation output;
3. valuation status or confidence;
4. downstream Stage 9 payloads.
Do not infer caller semantics from variable names alone.
3. Implementation requirements
After tracing all callers, implement the safest compatible fail-closed behavior under the existing approved contracts.

At minimum:
- Plain numeric Historical P/E values without verifiable source and temporal provenance must not be accepted as an authoritative Target P/E basis.
- Do not silently fall back to the median of unsupported numeric values.
- Do not substitute valuation date for a missing data cutoff.
- Do not infer publication or availability time from observation date or financial period end.
- Do not manufacture EPS mappings, historical vintages, benchmark observations, source identities, or sector-specific formulas.
- Do not introduce an unapproved schema or mandatory evidence contract merely to make the implementation appear complete.
- Preserve valid unrelated valuation paths and existing public interfaces where safely possible.
- If a backward-compatible transition is necessary, make its non-authoritative status explicit and ensure it cannot affect the authoritative valuation result.
- If no approved source-backed Target P/E remains, return the appropriate existing fail-closed status (for example, INSUFFICIENT_DATA) and leave the Target P/E unavailable rather than inventing a fallback.
Apply equivalent scrutiny to industry-forward and industry-TTM numeric arrays. Do not assume that the existing disclosure alone prevents their use.

If a safe implementation requires a new owner decision or a contract from Tasks 023/024, stop at that boundary. Document the exact unresolved decision and do not bypass it.
4. Regression tests
Add focused tests proving:
- Unsupported numeric Historical P/E cannot influence the authoritative Target P/E.
- Changing unsupported numeric values cannot change the authoritative valuation result.
- Missing or invalid provenance fails closed.
- No silent median or legacy fallback remains.
- Industry-forward and industry-TTM numeric inputs cannot bypass the provenance boundary.
- Existing approved valuation paths remain unchanged.
- Stage 7→9 interface does not reintroduce or misrepresent unsupported P/E provenance.
Tests must assert actual outputs and behavior, not merely disclosure metadata.

Do not weaken, delete, or rewrite unrelated tests to obtain a pass.
5. Explicit exclusions
- Do not implement OA1.5's historical EPS + price selector.
- Do not invent or approve Task 023 EPS mapping or period semantics.
- Do not implement sector-specific drivers without approved formulas.
- Do not create historical vintages or calibration evidence.
- Do not change Task 029 effective-date evidence requirements.
- Do not modify Task 031 architecture-audit disposition.
- Do not change task statuses, criterion percentages, or dashboard counts.
- Do not modify the Database workstream or operational database.
- Do not run pytest, migrations, application commands, or Git commands. The owner runs tests and synchronizes through GitHub Desktop.
6. Deliverables
1. Focused implementation in the relevant Stage 7 valuation code.
2. Regression tests covering the requirements above.
3. Update reply.md with:
   - inspected call graph and affected callers;
   - exact legacy behavior found;
   - implementation and compatibility decisions;
   - files changed;
   - tests added and exact owner commands;
   - remaining blockers and decisions requiring owner approval.
4. Do not edit STAGE7_MASTER_WORKING_PACKET.md; its official task status and dashboard are maintained separately by ChatGPT.
7. Completion criteria
The implementation is complete only when unsupported numeric P/E inputs cannot influence authoritative valuation outputs, regression tests cover the bypass paths, and no unrelated approved valuation behavior is broken.

Do not claim Task 030 DONE. Report only the criteria genuinely evidenced by the implementation. If any requirement cannot be safely completed under current contracts, explain why and leave it unresolved.