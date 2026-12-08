(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_period_assignment.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_input.py src\tests\test_canonical_ingestion_admission.py src\tests\test_canonical_writer.py
......................F..............................................................................         [100%]
===================================================== FAILURES =====================================================
____________ test_adapter_expands_period_groups_from_matched_template_owned_cells_and_retains_evidence _____________

    def test_adapter_expands_period_groups_from_matched_template_owned_cells_and_retains_evidence():
        source, template = _source_and_template(("1240", "980"))
        source_hash = sha256(source).hexdigest()
        groups = (
            PeriodAssignmentGroup(
                group_id="current-six-months",
                coordinates=("B2",),
                period=JalaliPeriod(
                    TemporalType.DURATION, (1404, 1, 1), (1404, 6, 31), DurationBasis.YTD
                ),
                origin=PeriodAssignmentOrigin.OWNER_APPROVED_CONTRACT,
                evidence_refs=("DB-ING-012:CURRENT_1403_6M",),
            ),
            PeriodAssignmentGroup(
                group_id="comparative-six-months",
                coordinates=("C2",),
                period=JalaliPeriod(
                    TemporalType.DURATION, (1403, 1, 1), (1403, 6, 31), DurationBasis.YTD
                ),
                origin=PeriodAssignmentOrigin.USER_EXPLICIT_SELECTION,
                evidence_refs=("owner-selection:comparative-six-months",),
            ),
        )
        result = adapt_excel_source(
            source,
            template=template,
            selections_by_coordinate={
                "B2": replace(_spec(), period=None),
                "C2": replace(_spec(), period=None),
            },
            period_assignment_groups=groups,
            expected_source_sha256=source_hash,
            admit=True,
            revision=_revision(source_hash),
        )

        assert result.accepted
        assert result.admission_plan is not None
        assert tuple(item.coordinate for item in result.period_assignments) == ("B2", "C2")
        assert result.period_assignments[0].evidence_refs == ("DB-ING-012:CURRENT_1403_6M",)
        assert result.period_assignments[1].origin is PeriodAssignmentOrigin.USER_EXPLICIT_SELECTION
        facts = {fact.source_coordinate: fact for fact in result.admission_plan.facts}
        assert facts["B2"].period_identity == ("DURATION", (1404, 1, 1), (1404, 6, 31))
        assert facts["C2"].period_identity == ("DURATION", (1403, 1, 1), (1403, 6, 31))
>       assert facts["B2"].period_mapping_approval_ref == "approval-period-1404-ytd"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'PlannedFact' object has no attribute 'period_mapping_approval_ref'

src\tests\test_excel_adapter.py:557: AttributeError
============================================= short test summary info ==============================================
FAILED src/tests/test_excel_adapter.py::test_adapter_expands_period_groups_from_matched_template_owned_cells_and_retains_evidence - AttributeError: 'PlannedFact' object has no attribute 'period_mapping_approval_ref'
1 failed, 100 passed in 14.69s