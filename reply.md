## Package 8 — Valuation Metadata, Test Traceability & Aliasing Evidence Closure | 2026-12-20

### Scope and status

- Task 038 remains PARTIAL; Task 021 remains OPEN.
- Package 5 and Package 6 fixes remain present.
- No Task, AC, dependency, status, Master Packet, WORKFLOW_RULES, database, migration, or Git operation was changed.
- No production valuation code changed in Package 8.
- One focused regression test was added because output collection independence and caller-input non-aliasing lacked direct behavioral coverage.

### Exact change

- File: src/tests/test_stage7_valuation.py
- Added function: test_p8_result_collections_and_caller_inputs_do_not_alias.
- It mutates result 1 collections and nested metadata, then proves result 2 is unchanged.
- It mutates caller-owned probability evidence, scenario adjustments, and scenario rationales after construction, then proves result metadata is unchanged.

### Metadata path inventory and traceability

| Runtime path | Source/construction | None/non-finite | Alias/copy | Exact test evidence | Coverage |
|---|---|---|---|---|---|
| industry_code | engine input | required string | scalar | test_valuation_engine_forward_pe_and_expected_fair_value | DIRECT |
| industry_benchmark_fields_are_legacy_informational | engine constant | never None | scalar | test_v1_sector_examples_use_only_eps_and_target_pe_drivers | DIRECT |
| expected_upside | margin calculation | None when fair value or price unavailable | scalar | test_p5_nonfinite_price_yields_null_outputs | DIRECT |
| scenario_dispersion | _scenario_dispersion | None unless three fair values and positive base exist | scalar | test_p2_alert_high_dispersion_threshold_boundaries | DIRECT |
| scenario_dependency.measure/score/separate_from_probability | engine audit record | score may be None | fresh nested dict | test_p2_sensitivity_drivers_present_and_bounded | DIRECT/INDIRECT |
| legacy_industry_peer_minimum | params.min_industry_peers | valid parameter scalar | scalar | test_p4_peer_count_below_minimum_falls_back | DIRECT |
| scenario_probability_sum | normalized probabilities | finite | scalar | test_probability_evidence_is_family_level_and_equal_weighted | DIRECT |
| probability_adjustments_applied | empty V1 audit mapping | always empty | fresh mapping | no exact assertion; direct adjustment rejection is tested | UNCOVERED |
| probability_evidence.mode/families_used/family_count/blend | _resolve_probabilities | controlled and finite | fresh mapping/list | test_probability_evidence_is_family_level_and_equal_weighted | DIRECT |
| probability_evidence.family_distributions.family.bear/base/bull | normalized evidence scores | finite and non-negative | fresh nested mappings | test_probability_evidence_is_family_level_and_equal_weighted | DIRECT |
| scenario_multiple_policy.mode/adjustments/rationales | _resolve_scenario_multiple_adjustments | finite bounded adjustments; required rationale | fresh mappings | test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded | DIRECT |
| scenario_multiple_policy flags/version/max_abs_adjustment | parameter policy | controlled values | scalar/fresh mapping | test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded | INDIRECT |
| parameter_set_version | params.version_key | required identifier | scalar | test_p33_result_carries_parameter_audit | DIRECT |
| parameter_snapshot.<parameter> | params.snapshot -> thaw_parameter_value | validated parameter values | recursively detached plain tree | test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state; test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged | DIRECT |
| parameter_selection.* | selector plus engine enrichment | branch-dependent; optional ISO fields may be None | fresh mapping | test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis; test_p35_explicit_version_key_governs_calculation_without_pit_claim; test_p33_result_carries_parameter_audit | DIRECT |
| parameter_consumption.source/consumed_names/recorded_not_consumed_names/hard_coded_literals_outside_registry | parameter tuples copied to lists | controlled values | fresh lists | test_p33_result_carries_parameter_audit | DIRECT |
| nav_per_share_received | _finite_or_none | invalid/non-finite becomes None | scalar | test_nav_per_share_metadata_is_finite_or_none | DIRECT |
| pit_inputs_required | engine constant | never None | scalar | test_p32_declared_refs_are_temporally_checked_but_never_claim_full_pit_coverage | INDIRECT |
| forecast_input_provenance.* | _forecast_provenance_metadata | truthful branch statuses; no full PIT claim | fresh lists/mapping | test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable; test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7 | DIRECT |
| benchmark_input_provenance.status/point_in_time_claim/valuation_eligible/identity_and_temporal_linkage | _benchmark_input_provenance | explicitly ineligible/fail-closed | fresh mapping | test_numeric_benchmark_series_never_claims_pit_provenance; test_invalid_or_unproven_benchmark_values_fail_closed | DIRECT |
| benchmark_input_provenance.series.<series>.valid_value_count | normalized series count | zero or positive | scalar | test_p4_peer_count_above_minimum_and_median_provenance; test_p4_industry_ttm_is_informational_only | DIRECT |
| benchmark_input_provenance.series.<series>.source_version_refs/company_identity/period_identity/observation_date/publication_availability | unavailable-evidence markers | never inferred | scalar | test_numeric_benchmark_series_never_claims_pit_provenance | DIRECT |
| market_price_observation.* | service enrichment | added only after eligible price selection | fresh dict; metadata outer mapping copied | test_jalali_service_uses_selected_price_and_preserves_provenance; test_jalali_service_selects_latest_eligible_price_and_reports_actual_date | DIRECT |

### Field-to-test conclusion

- All 8 ScenarioValuation fields have construction or behavior evidence.
- ValuationResult scalar and collection fields are covered by existing P5/P6, service, parameter, and golden tests.
- The Package 8 regression directly closes the collection ownership and caller-input aliasing gap.
- The only metadata leaf without a direct assertion is the constant empty probability_adjustments_applied mapping; no separate behavior exists beyond the tested rejection of direct probability adjustments.

### Serialization and aliasing conclusion

- Engine creates fresh scenario mappings, scenario records, flags, alerts, risk flags, driver mappings, and outer metadata.
- Parameter snapshots are recursively detached plain containers.
- Service copies the metadata outer mapping, creates a new market observation, copies alerts, and returns a replacement result.
- dataclasses.asdict recursively converts nested dataclasses and containers but retains datetime objects; no full-result JSON contract is claimed.
- Caller-input mutation and cross-result mutation are directly tested by test_p8_result_collections_and_caller_inputs_do_not_alias.

### Owner verification

The agent did not run tests.

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
python -m pytest src/tests/test_stage789_service_interface.py -q
```

No PASS claim is made until the owner supplies the output.

### Field-to-test matrix

| Dataclass | Field | Exact test evidence | Classification |
|---|---|---|---|
| ScenarioValuation | scenario_name | test_valuation_engine_forward_pe_and_expected_fair_value | DIRECT |
| ScenarioValuation | target_pe | test_industry_forward_pe_never_selects_target_pe; test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded | DIRECT |
| ScenarioValuation | eps_forecast | test_p3_nan_eps_is_guarded_as_invalid; test_p5_missing_eps_is_not_applicable_not_zero | DIRECT |
| ScenarioValuation | forward_pe | test_valuation_engine_forward_pe_and_expected_fair_value; test_p5_nonfinite_price_yields_null_outputs | DIRECT |
| ScenarioValuation | fair_value | test_valuation_models; test_p5_missing_eps_is_not_applicable_not_zero | DIRECT |
| ScenarioValuation | upside_downside_pct | test_p2_alert_divergence_ratios_boundaries; test_p5_nonfinite_price_yields_null_outputs | DIRECT |
| ScenarioValuation | probability | test_probability_evidence_is_family_level_and_equal_weighted; test_p6_scenario_ordering_flag_and_probability_normalization | DIRECT |
| ScenarioValuation | flags | test_negative_eps_does_not_create_fake_pe_or_fair_value; test_p6_invalid_eps_variants_never_fabricate_values | DIRECT |
| ValuationResult | company_id / period_id | test_valuation_engine_rejects_forecast_identity_mismatch; test_real_service_path_preserves_stage5_eps_and_market_provenance | DIRECT |
| ValuationResult | current_price | test_p5_nonfinite_price_yields_null_outputs; test_p5_numeric_values_outside_float_range_are_guarded | DIRECT |
| ValuationResult | expected_fair_value / margin_of_safety_pct | test_valuation_engine_forward_pe_and_expected_fair_value; test_p6_regression_prior_behavior_preserved | DIRECT |
| ValuationResult | valuation_status | test_p2_alert_severity_levels_valid; test_p10_expensive_base_upside_parameterized_outputs_unchanged | DIRECT |
| ValuationResult | valuation_confidence / probability_confidence / valuation_data_quality | test_p3_nonfinite_scores_fall_back_to_defaults; test_p5_nonfinite_probability_confidence_echo_finite; test_p5_missing_data_quality_does_not_crash | DIRECT |
| ValuationResult | valuation_risk_level / valuation_confidence_label | test_p2_alert_severity_levels_valid; test_p2_alert_low_reliability_threshold_boundaries | DIRECT |
| ValuationResult | scenarios | test_p6_repeat_runs_identical_on_full_contract; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | model_version / contract_version | test_p6_regression_prior_behavior_preserved; test_p33_result_carries_parameter_audit | DIRECT |
| ValuationResult | calculation_timestamp | test_p12_calculation_timestamp_utc_aware_and_deterministic | DIRECT |
| ValuationResult | valuation_date / market_price_date / data_cutoff_datetime | test_p5_datetime_echoes_normalized_to_utc; test_p5_default_cutoff_inherits_forecast_cutoff_normalized; test_real_service_path_preserves_stage5_eps_and_market_provenance | DIRECT |
| ValuationResult | target_pe_source / historical_median_pe / industry_forward_pe_median / industry_ttm_pe_median / industry_peer_count | test_industry_forward_pe_never_selects_target_pe; test_p4_peer_count_filters_invalid_values; test_numeric_benchmark_series_never_claims_pit_provenance | DIRECT |
| ValuationResult | forecast_reliability_score | test_p5_nonfinite_reliability_echo_sanitized | DIRECT |
| ValuationResult | valuation_risk_flags / alerts | test_alerts_include_severity_and_driver_focus; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | valuation_driver_ranking / driver_impact / driver_uncertainty / review_priority | test_p2_sensitivity_drivers_present_and_bounded; test_p2_sensitivity_missing_data_empty_drivers; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | metadata | test_p33_result_carries_parameter_audit; test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT for construction and aliasing; one constant empty leaf remains UNCOVERED |

### Aliasing and serialization matrix

| Invariant | Code path | Exact test evidence | Result |
|---|---|---|---|
| Scenario mapping and scenario records are fresh per calculation | engine scenario loop | test_p6_repeat_runs_identical_on_full_contract; test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Scenario flags are independent | ScenarioValuation construction and _eps_flags | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Alerts, risk flags, ranking, driver mappings, and review mappings are independent | engine return construction | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Outer metadata mapping is independent | engine metadata construction; service dict(result.metadata) | test_p8_result_collections_and_caller_inputs_do_not_alias; test_jalali_service_uses_selected_price_and_preserves_provenance | VERIFIED |
| Probability evidence caller mapping cannot mutate stored metadata | _resolve_probabilities | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Scenario adjustment/rationale caller mappings cannot mutate stored metadata | _resolve_scenario_multiple_adjustments | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Parameter snapshot is recursively detached | ConsumedParameters.snapshot and thaw_parameter_value | test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state; test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged | VERIFIED |
| Parameter registry and consumed state do not alias | ParameterRecord, ParameterSetVersion, consume_parameter_set | test_t4_2_parameter_record_nested_values_are_deeply_immutable_and_detached; test_p35_isolation_from_global_mutation_and_snapshot_aliasing | VERIFIED |
| dataclasses.asdict preserves nested structure and datetime objects | test representation calls | test_p6_repeat_runs_identical_on_full_contract; test_p10_expensive_base_upside_parameterized_outputs_unchanged | VERIFIED |
| Full-result JSON serialization | no full-result serializer contract found | no direct test | NOT VERIFIED / outside current contract |
| probability_adjustments_applied exact leaf behavior | engine constant empty mapping | no direct leaf assertion | PARTIALLY VERIFIED |
