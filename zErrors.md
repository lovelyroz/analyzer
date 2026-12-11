(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py -q
............................................................F................................................ [ 87%]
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
        # This additive informational marker is not part of the stable valuation output.
        representation["metadata"].pop("industry_benchmark_fields_are_legacy_informational")
        digest = hashlib.sha256(
            json.dumps(representation, sort_keys=True, default=str).encode()
        ).hexdigest()
        # Re-baselined after the legacy selector was corrected to return the immutable Genesis snapshot.
        # The financial outputs are independently pinned by the assertions above.
>       assert digest == "16645cb55a341985c720a172fa1a55626c8cc398c39105965faa3172288cab7e"
E       AssertionError: assert 'bf5083a3a960...4e362d340dd3a' == '16645cb55a34...a3172288cab7e'
E
E         - 16645cb55a341985c720a172fa1a55626c8cc398c39105965faa3172288cab7e
E         + bf5083a3a9606f68492c53d21341c534f895206ac99ab32c4944e362d340dd3a

src\tests\test_stage7_valuation.py:1383: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_base_upside_parameterized_outputs_unchanged - AssertionError: assert 'bf5083a3a960...4e362d340dd3a' == '16645cb55a34...a3172288cab7e'
1 failed, 123 passed in 3.05s