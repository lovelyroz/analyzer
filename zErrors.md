(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py
...........................................................F................................................. [ 87%]
...............                                                                                               [100%]
===================================================== FAILURES =====================================================
__________________________ test_p10_expensive_base_upside_parameterized_outputs_unchanged __________________________

    def test_p10_expensive_base_upside_parameterized_outputs_unchanged():
        import dataclasses
        import hashlib
        import json

        from src.valuation.parameters import VALUATION_THRESHOLDS

        # Spec section 35 requires the Expensive base-upside cutoff to be a stored
        # versioned parameter; the engine must consume that key (value 0.0 preserves
        # the pre-change '< 0.0' comparison exactly).
        assert VALUATION_THRESHOLDS["expensive_base_upside"] == 0.0
        engine = ValuationEngine()
        golden = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )
        assert golden.scenarios["bear"].fair_value == 1050.0
        assert golden.scenarios["base"].fair_value == 1260.0
        assert golden.scenarios["bull"].fair_value == 1470.0
        assert golden.expected_fair_value == 1260.0
        assert golden.margin_of_safety_pct == 26.0
        assert golden.valuation_status == "ATTRACTIVE"
        assert golden.contract_version == "VALUATION_CONTRACT_V1"
        assert golden.model_version == "STAGE7_V1"
        representation = dataclasses.asdict(golden)
        representation.pop("calculation_timestamp")
        # Exclude additive run-specific audit metadata when pinning the stable output.
        representation["metadata"].pop("parameter_selection")
        representation["metadata"].pop("parameter_consumption")
        representation["metadata"].pop("forecast_input_provenance")
        digest = hashlib.sha256(
            json.dumps(representation, sort_keys=True, default=str).encode()
        ).hexdigest()
        # P35 adds a legacy-industry informational marker to metadata.
>       assert digest == "3477c39db4a82b9b20ed6dbc45f971e4294fd8fbe8be26aca8d952b24ec07d2c"
E       AssertionError: assert '0a81f4234cf4...953d41c024acd' == '3477c39db4a8...952b24ec07d2c'
E
E         - 3477c39db4a82b9b20ed6dbc45f971e4294fd8fbe8be26aca8d952b24ec07d2c
E         + 0a81f4234cf4b31b7d3c35969155487e3cf8e89f47d1bfe20eb953d41c024acd

src\tests\test_stage7_valuation.py:1358: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_base_upside_parameterized_outputs_unchanged - AssertionError: assert '0a81f4234cf4...953d41c024acd' == '3477c39db4a8...952b24ec07d2c'
1 failed, 123 passed in 1.61s

## Resolution — P35 additive metadata in P10 golden digest (2026-12-10)

- Reproduced failure from the latest recorded owner run: `test_p10_expensive_base_upside_parameterized_outputs_unchanged`; 123 passed, 1 failed.
- Cause: P35 added `metadata.industry_benchmark_fields_are_legacy_informational`, an informational compatibility marker. The P10 digest is intended to pin stable valuation output, not additive metadata annotations. The test already excludes other additive/run-specific metadata fields but had not excluded this marker.
- Fix: exclude `industry_benchmark_fields_are_legacy_informational` from the normalized representation before calculating the stable digest. The expected golden digest remains unchanged.
- No production valuation logic, parameter values, thresholds, status classification, or calculated numeric outputs were changed.
- Owner verification required after pulling: `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage7_valuation.py src\tests\test_stage789_service_interface.py`.
