(analyzer) PS D:\Winprojects\analyzer> pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Winprojects\analyzer
collected 370 items

src\tests\test_canonical_stage5_adapter.py ........F...                                                          [  3%]
src\tests\test_canonical_stage6_adapter.py ........                                                              [  5%]
src\tests\test_canonical_queries.py ...                                                                          [  6%]
src\tests\test_canonical_writer.py .......................                                                       [ 12%]
src\tests\test_stage5_forecast.py .............................................................................. [ 33%]
................................................................................................................ [ 63%]
................................................................................................................ [ 94%]
....                                                                                                             [ 95%]
src\tests\test_stage2_kpis.py ..................                                                                 [100%]

====================================================== FAILURES =======================================================
_________________________ test_stage5_rejects_cross_fact_period_mismatch_for_valid_ytd_spans __________________________

    def test_stage5_rejects_cross_fact_period_mismatch_for_valid_ytd_spans():
        """Two valid YTD spans ending together cannot have different starts."""
        bindings = _bindings()
        revenue_ytd = _fact(1, "REVENUE", 6, 250, 11, start_month=1)
        operating_ytd = _fact(
            2, "OPERATING_PROFIT", 6, 40, 21, start_month=4,
        )
        # Both spans have a valid Jalali start, month-end, and supported 3/6-month
        # YTD length. Their same-end fact identities disagree on period start.
>       assert len(derive_standalone_quarters([revenue_ytd, operating_ytd])) == 2
E       AssertionError: assert 1 == 2
E        +  where 1 = len([CanonicalStandaloneQuarter(company_id=1, report_type_id='PERIODIC_FINANCIAL', metric_id=2, scenario='ACTUAL', quarter... period_start_jalali=(1404, 4, 1), period_end_jalali=(1404, 6, 31), value_integer=40, source_report_version_ids=(21,))])
E        +    where [CanonicalStandaloneQuarter(company_id=1, report_type_id='PERIODIC_FINANCIAL', metric_id=2, scenario='ACTUAL', quarter... period_start_jalali=(1404, 4, 1), period_end_jalali=(1404, 6, 31), value_integer=40, source_report_version_ids=(21,))] = derive_standalone_quarters([CanonicalFactAtCutoff(company_id=1, report_type_id='PERIODIC_FINANCIAL', metric_id=1, period_id=106, temporal_type='D...ited=True, is_restated=False, dimensions=(), source_identity='source', revision_identity='21', source_coordinate='B2')])

src\tests\test_canonical_stage5_adapter.py:174: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_stage5_adapter.py::test_stage5_rejects_cross_fact_period_mismatch_for_valid_ytd_spans - AssertionError: assert 1 == 2
=========================================== 1 failed, 369 passed in 10.75s