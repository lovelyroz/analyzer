# Package 8 Evidence Completion & Reconciliation

Date: 2026-12-21
Parent Task 038: PARTIAL
Supporting Task 021: OPEN

## Scope and status
- Package 5 and Package 6 fixes are present and preserved.
- No Task, AC, dependency, status, Master Packet, WORKFLOW_RULES, database, migration, or Git operation was changed.
- No production valuation code changed in Package 8.
- Existing regression test test_p8_result_collections_and_caller_inputs_do_not_alias is retained.
- Owner verification (reported by the owner; not run by the agent): `python -m pytest src/tests/test_stage7_valuation.py -q` - 153 passed in 4.48s; `python -m pytest src/tests/test_stage789_service_interface.py -q` - 5 passed in 1.83s. These are two separate focused suites (158 passed combined).
- Agent did not run tests.

## Files reviewed
WORKFLOW_RULES.md; stage7/STAGE7_MASTER_WORKING_PACKET.md; stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md; stage7/STAGE7_WAVE_REPORT.md; 07_Stage7_Valuation.md; prompt.md; reply.md; src/valuation/schema.py; src/valuation/engine.py; src/valuation/models.py; src/valuation/service.py; src/valuation/parameters.py; src/tests/test_stage7_valuation.py; src/tests/test_stage789_service_interface.py.

## Task C — field-to-test matrix
Reviewed fields: 39 total (8 ScenarioValuation + 31 ValuationResult).
| Dataclass | Field | Declared/runtime type | Construction | None/non-finite | Mutability | Exact test | Class |
|---|---|---|---|---|---|---|---|
| ScenarioValuation | scenario_name | str | engine scenario loop | never None | immutable | no direct assertion identified | UNCOVERED |
| ScenarioValuation | target_pe | Optional[float] | target selector + scenario adjustment | None if no eligible target; invalid adjustment rejected | scalar | test_industry_forward_pe_never_selects_target_pe; test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded | DIRECT |
| ScenarioValuation | eps_forecast | Optional[float] | _finite_or_none(chain.eps) | invalid/non-finite -> None | scalar | test_p3_nan_eps_is_guarded_as_invalid; test_p5_missing_eps_is_not_applicable_not_zero | DIRECT |
| ScenarioValuation | forward_pe | Optional[float] | calculate_forward_pe + rounding | invalid/overflow -> None | scalar | test_valuation_engine_forward_pe_and_expected_fair_value; test_p5_nonfinite_price_yields_null_outputs | DIRECT |
| ScenarioValuation | fair_value | Optional[float] | calculate_forward_pe_fair_value | invalid/overflow -> None | scalar | test_valuation_models; test_valuation_models_return_none_when_finite_inputs_overflow | DIRECT |
| ScenarioValuation | upside_downside_pct | Optional[float] | calculate_margin_of_safety | missing/overflow -> None | scalar | test_p2_alert_divergence_ratios_boundaries; test_p5_nonfinite_price_yields_null_outputs | DIRECT |
| ScenarioValuation | probability | float | _resolve_probabilities | finite normalized value | scalar | test_probability_evidence_is_family_level_and_equal_weighted; test_p6_scenario_ordering_flag_and_probability_normalization | INDIRECT |
| ScenarioValuation | flags | List[str] | _eps_flags and sign-change flags | controlled strings | fresh list | test_negative_eps_does_not_create_fake_pe_or_fair_value; test_p6_invalid_eps_variants_never_fabricate_values | DIRECT |
| ValuationResult | company_id | int | request identity | mismatch raises | scalar | test_valuation_engine_rejects_forecast_identity_mismatch | DIRECT |
| ValuationResult | period_id | int | request identity | mismatch raises | scalar | test_valuation_engine_rejects_forecast_identity_mismatch | DIRECT |
| ValuationResult | current_price | Optional[float] | _finite_or_none(current_price) | invalid/non-finite -> None | scalar | test_p5_nonfinite_price_yields_null_outputs; test_p5_numeric_values_outside_float_range_are_guarded | DIRECT |
| ValuationResult | expected_fair_value | Optional[float] | _expected_fair_value | None unless 3 fair values exist | scalar | test_valuation_engine_forward_pe_and_expected_fair_value; test_p6_regression_prior_behavior_preserved | DIRECT |
| ValuationResult | margin_of_safety_pct | Optional[float] | calculate_margin_of_safety | missing/overflow -> None | scalar | test_p5_nonfinite_price_yields_null_outputs; test_p6_regression_prior_behavior_preserved | DIRECT |
| ValuationResult | valuation_status | str | threshold classifier | controlled status | scalar | test_p2_alert_severity_levels_valid; test_p10_expensive_base_upside_parameterized_outputs_unchanged | DIRECT |
| ValuationResult | valuation_confidence | float | _valuation_confidence | finite and clamped | scalar | test_p3_nonfinite_scores_fall_back_to_defaults; test_p5_missing_data_quality_does_not_crash | DIRECT |
| ValuationResult | valuation_risk_level | str | _valuation_risk | controlled label | scalar | test_unproven_historical_pe_does_not_affect_authoritative_valuation | INDIRECT |
| ValuationResult | scenarios | Dict[str, ScenarioValuation] | engine scenario loop | nested values guarded | fresh mapping | test_p6_repeat_runs_identical_on_full_contract; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | model_version | str | consumed parameter set | controlled string | scalar | test_p6_regression_prior_behavior_preserved; test_p33_result_carries_parameter_audit | DIRECT |
| ValuationResult | calculation_timestamp | datetime | datetime.now(timezone.utc) | aware UTC | immutable datetime | test_p12_calculation_timestamp_utc_aware_and_deterministic | DIRECT |
| ValuationResult | valuation_date | Optional[datetime] | normalize_datetime | None allowed | immutable datetime | test_p5_datetime_echoes_normalized_to_utc | DIRECT |
| ValuationResult | market_price_date | Optional[datetime] | service/engine boundary | None allowed | immutable datetime | test_real_service_path_preserves_stage5_eps_and_market_provenance | DIRECT |
| ValuationResult | data_cutoff_datetime | Optional[datetime] | caller or forecast cutoff | None allowed | immutable datetime | test_p5_default_cutoff_inherits_forecast_cutoff_normalized | DIRECT |
| ValuationResult | target_pe_source | str | target selector | INSUFFICIENT_DATA when unavailable | scalar | test_industry_forward_pe_never_selects_target_pe | DIRECT |
| ValuationResult | historical_median_pe | Optional[float] | benchmark boundary | None for unproven arrays | scalar | test_p3_nonfinite_benchmark_series_filtered; test_unproven_historical_pe_does_not_affect_authoritative_valuation | DIRECT |
| ValuationResult | industry_forward_pe_median | Optional[float] | informational benchmark boundary | None authoritative path | scalar | test_industry_inputs_cannot_change_target_or_relative_assessment | DIRECT |
| ValuationResult | industry_ttm_pe_median | Optional[float] | informational benchmark boundary | None authoritative path | scalar | test_p4_industry_ttm_is_informational_only | DIRECT |
| ValuationResult | industry_peer_count | int | normalized benchmark count | zero/non-negative | scalar | test_p4_peer_count_filters_invalid_values | DIRECT |
| ValuationResult | forecast_reliability_score | Optional[float] | _finite_or_none | invalid/non-finite -> None | scalar | test_p5_nonfinite_reliability_echo_sanitized | DIRECT |
| ValuationResult | probability_confidence | float | sanitized input/default | finite default | scalar | test_p5_nonfinite_probability_confidence_echo_finite | DIRECT |
| ValuationResult | valuation_confidence_label | str | confidence classifier | controlled label | scalar | no direct assertion identified | UNCOVERED |
| ValuationResult | valuation_risk_flags | List[str] | sorted unique flags | controlled strings | fresh list | test_alerts_include_severity_and_driver_focus; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | alerts | List[str] | engine + service date warning | controlled strings | fresh list | test_jalali_service_selects_latest_eligible_price_and_reports_actual_date; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | valuation_driver_ranking | List[str] | _driver_analysis | empty when unavailable | fresh list | test_p2_sensitivity_drivers_present_and_bounded; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | driver_impact | Dict[str,float] | _driver_analysis | empty or finite | fresh mapping | test_p2_sensitivity_drivers_present_and_bounded; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | driver_uncertainty | Dict[str,float] | _driver_analysis | empty or finite | fresh mapping | test_p2_sensitivity_drivers_present_and_bounded; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | review_priority | Dict[str,float] | _driver_analysis | empty or finite | fresh mapping | test_p2_sensitivity_drivers_present_and_caller_inputs_do_not_alias | DIRECT |
| ValuationResult | valuation_data_quality | float | _clamp_score | default or bounded finite | scalar | test_p5_missing_data_quality_does_not_crash | DIRECT |
| ValuationResult | contract_version | str | consumed parameter set | controlled string | scalar | test_p6_regression_prior_behavior_preserved; test_p33_result_carries_parameter_audit | DIRECT |
| ValuationResult | metadata | Dict[str, object] | engine construction + service enrichment | path-specific | fresh outer mapping | test_p33_result_carries_parameter_audit; test_p8_result_collections_and_caller_inputs_do_not_alias | DIRECT |

Field classification totals: `ScenarioValuation` — DIRECT 6, INDIRECT 1, UNCOVERED 1; `ValuationResult` — DIRECT 29, INDIRECT 1, UNCOVERED 1. Combined: DIRECT 35, INDIRECT 2, UNCOVERED 2. These counts classify the 39 dataclass fields only.


## Task B — complete runtime metadata inventory

The complete path-by-path inventory appears in the metadata tables later in this report. Each row records the exact path, runtime kind/type, optional or conditional behavior, construction/value source, mutability, exact test evidence, and DIRECT / INDIRECT / UNCOVERED classification. Dotted names inside `parameter_snapshot["..."]` are literal mapping keys.

Counting rules: top-level keys are counted once at the root; nested containers are mapping/list nodes below a top-level value; leaf paths are scalar values, including scalar top-level values; dynamic list members are counted as patterns rather than as finite leaves. The top-level count overlaps the leaf count for nine scalar root keys and must not be added directly to the leaf count.

- Top-level keys: **20** — 19 engine keys plus the conditional service key.
- Nested container paths: **19**.
- Scalar leaf paths: **155**, including nine scalar top-level values; nested scalar-leaf subtotal: **146**.
- Conditional paths: **30**.
- Dynamic list-member patterns: **8**.
- Distinct finite path nodes: **185** (20 top-level + 19 nested containers + 146 nested scalar leaves); dynamic patterns are counted separately.
- Classification of the 185 finite paths: **DIRECT 105; INDIRECT 36; UNCOVERED 44**.
- Classification of the eight dynamic patterns: **DIRECT 3; INDIRECT 2; UNCOVERED 3**.
- Combined classification including dynamic patterns: **DIRECT 108; INDIRECT 38; UNCOVERED 47**.

The 59 Genesis snapshot records are listed individually below. No test run or production defect claim is implied by this static evidence audit.

## Parameter snapshot inventory
`ConsumedParameters.snapshot()` copies every record in the selected parameter version using `thaw_parameter_value`; the 59 genesis record keys are listed below. Counting includes records recorded for audit even when not consumed by the engine. In particular, `SCENARIO_PE_MULTIPLIER.bear/base/bull` and `INDUSTRY_TARGET_PE` are recorded but not consumed; `ALERT_THRESHOLDS.high_dependence_share` is declared but unwired.

- `SCENARIO_WEIGHTS.bear`, `SCENARIO_WEIGHTS.base`, `SCENARIO_WEIGHTS.bull`
- `SCENARIO_PE_MULTIPLIER.bear`, `SCENARIO_PE_MULTIPLIER.base`, `SCENARIO_PE_MULTIPLIER.bull`
- `PROBABILITY_EVIDENCE_FAMILIES`, `PROBABILITY_EVIDENCE_BLEND`, `SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT`, `SCENARIO_MULTIPLE_POLICY_VERSION`
- `VALUATION_THRESHOLDS.very_attractive_expected_upside`, `VALUATION_THRESHOLDS.very_attractive_base_upside`, `VALUATION_THRESHOLDS.attractive_expected_upside`, `VALUATION_THRESHOLDS.attractive_base_upside`, `VALUATION_THRESHOLDS.expensive_expected_upside`, `VALUATION_THRESHOLDS.expensive_base_upside`, `VALUATION_THRESHOLDS.very_expensive_expected_upside`, `VALUATION_THRESHOLDS.very_expensive_base_upside`
- `CONFIDENCE_THRESHOLDS.very_high`, `CONFIDENCE_THRESHOLDS.high`, `CONFIDENCE_THRESHOLDS.moderate`, `CONFIDENCE_THRESHOLDS.low`
- `RISK_THRESHOLDS.extreme_confidence`, `RISK_THRESHOLDS.high_scenario_dispersion`, `RISK_THRESHOLDS.high_bear_downside`, `RISK_THRESHOLDS.medium_confidence`, `RISK_THRESHOLDS.medium_bear_downside`
- `ALERT_THRESHOLDS.high_scenario_dispersion`, `ALERT_THRESHOLDS.low_forecast_reliability`, `ALERT_THRESHOLDS.benchmark_divergence_ratio`, `ALERT_THRESHOLDS.historical_divergence_ratio`, `ALERT_THRESHOLDS.industry_divergence_ratio`, `ALERT_THRESHOLDS.high_dependence_share`
- `SENSITIVITY_PERTURBATION`, `MIN_INDUSTRY_PEERS`, `MODEL_VERSION`, `CONTRACT_VERSION`, `INDUSTRY_TARGET_PE`
- `SCORE_DEFAULTS.reliability`, `SCORE_DEFAULTS.probability_confidence`, `SCORE_DEFAULTS.data_quality`
- `SCORE_BOUNDS.minimum`, `SCORE_BOUNDS.maximum`
- `CONFIDENCE_COMPONENT_WEIGHTS.reliability`, `CONFIDENCE_COMPONENT_WEIGHTS.probability`, `CONFIDENCE_COMPONENT_WEIGHTS.quality`, `CONFIDENCE_COMPONENT_WEIGHTS.benchmark`
- `BENCHMARK_CONFIDENCE_SCORES.available`, `BENCHMARK_CONFIDENCE_SCORES.unavailable`
- `DISPERSION_PENALTY.multiplier`, `DISPERSION_PENALTY.maximum`
- `DRIVER_UNCERTAINTY_WEIGHTS.reliability`, `DRIVER_UNCERTAINTY_WEIGHTS.probability`, `DRIVER_UNCERTAINTY_WEIGHTS.quality`
- `DRIVER_NORMALIZATION_FLOOR`
- `OUTPUT_PRECISION.pe`, `OUTPUT_PRECISION.driver`, `OUTPUT_PRECISION.confidence`, `OUTPUT_PRECISION.fair_value`

The count is derived from `_genesis_records()` in `src/valuation/parameters.py`, expanding each generator over its source mapping. Snapshot detachment/serialization evidence: `test_p33_genesis_snapshot_matches_live_constants`, `test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state`, `test_t4_2_parameter_record_nested_values_are_deeply_immutable_and_detached`, and `test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged`.

## Task D — aliasing and serialization matrix
| Invariant | Code path | Exact test | Result |
|---|---|---|---|
| Result scenario mappings and nested ScenarioValuation objects are independent | engine scenario loop | test_p8_result_collections_and_caller_inputs_do_not_alias (only nested flags are mutated) | PARTIALLY VERIFIED |
| Scenario flags are independent across results | _eps_flags and per-scenario list | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Alerts and valuation risk flags are independent across results | engine return construction | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Driver ranking and impact mappings are independent | _driver_analysis | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Driver uncertainty and review-priority mappings are independent | _driver_analysis | test_p2_sensitivity_drivers_present_and_bounded checks values; no mutation assertion | PARTIALLY VERIFIED |
| Engine outer metadata mapping is independent across results | engine construction | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Service-enriched metadata mapping is independent | service dict copy and dataclasses.replace | test_jalali_service_uses_selected_price_and_preserves_provenance does not mutate either mapping | PARTIALLY VERIFIED |
| Caller probability input cannot mutate stored nested metadata | _resolve_probabilities | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Caller scenario adjustment/rationale inputs cannot mutate stored nested metadata | _resolve_scenario_multiple_adjustments | test_p8_result_collections_and_caller_inputs_do_not_alias | VERIFIED |
| Parameter snapshot is recursively detached | ConsumedParameters.snapshot and thaw_parameter_value | test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state; test_p35_isolation_from_global_mutation_and_snapshot_aliasing | VERIFIED |
| Registry and consumed values do not alias | ParameterRecord, ParameterSetVersion, consume_parameter_set | test_t4_2_parameter_record_nested_values_are_deeply_immutable_and_detached; test_p35_isolation_from_global_mutation_and_snapshot_aliasing | VERIFIED |
| dataclasses.asdict repeat representation is deterministic | test representations | test_p6_repeat_runs_identical_on_full_contract; test_p10_expensive_base_upside_parameterized_outputs_unchanged | VERIFIED |
| dataclasses.asdict preserves datetime object types | standard-library conversion | test_p12_calculation_timestamp_utc_aware_and_deterministic does not assert post-asdict datetime type | PARTIALLY VERIFIED |
| Full-result JSON serialization | no serializer contract found | no direct test | NOT VERIFIED |
| probability_adjustments_applied exact empty leaf | engine constant empty mapping | no direct assertion | NOT VERIFIED |
| Service date warning does not mutate the original alerts list | service copies alerts | service tests check output warning but do not retain/mutate an original alerts list | NOT VERIFIED |

## Task E — defect assessment
NO PROVEN DEFECT.
The only evidence gap is the exact empty probability_adjustments_applied leaf. Direct probability adjustments are rejected by test_direct_probability_adjustments_are_rejected_in_favor_of_family_evidence, so no production change is justified.

## Files changed
- reply.md
- stage7/STAGE7_WAVE_REPORT.md
- src/tests/test_stage7_valuation.py was previously changed for Package 8 and its regression is retained.

## Files intentionally not changed
- Production valuation files
- WORKFLOW_RULES.md
- stage7/STAGE7_MASTER_WORKING_PACKET.md
- stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md
- 07_Stage7_Valuation.md
- prompt.md
- stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md

## Owner verification
- `python -m pytest src/tests/test_stage7_valuation.py -q` - owner-reported: 153 passed in 4.48s.
- `python -m pytest src/tests/test_stage789_service_interface.py -q` - owner-reported: 5 passed in 1.83s.
- These suites are separate; their combined total is 158 passed. The agent did not run either command.


این جدول بر پایهٔ مسیرهای واقعی ساخته‌شده در `engine.py` و `service.py` است. نام‌های داخل `parameter_snapshot["..."]` کلیدهای لفظی‌اند؛ نقطه‌های داخل نام، زیرمسیر جداگانه نمی‌سازند.

در جدول‌ها، `مستقیم` یعنی تست همان مسیر یا ساختار کامل آن را بررسی می‌کند؛ `غیرمستقیم` یعنی فقط رفتار مرتبط را می‌سنجد؛ `بدون پوشش` یعنی assertion دقیق برای مسیر پیدا نشد. تستی از طرف من اجرا نشده است.

### مسیرهای سطح اول metadata

| مسیر کامل | نوع / سازنده و منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `industry_code` | `str`؛ ورودی engine | همیشه؛ scalar | `test_valuation_engine_forward_pe_and_expected_fair_value` — غیرمستقیم |
| `industry_benchmark_fields_are_legacy_informational` | `bool`؛ ثابت engine | همیشه؛ scalar | `test_v1_sector_examples_use_only_eps_and_target_pe_drivers` — مستقیم |
| `expected_upside` | `Optional[float]`؛ حاشیهٔ قیمت محاسبه‌شده | همیشه؛ ممکن است `None` باشد | `test_p5_nonfinite_price_yields_null_outputs` — مستقیم |
| `scenario_dispersion` | `Optional[float]`؛ `_scenario_dispersion` | همیشه؛ ممکن است `None` باشد | `test_p2_alert_high_dispersion_threshold_boundaries` — مستقیم |
| `scenario_dependency` | `dict`؛ ساختهٔ engine | همیشه؛ نگاشت mutable و مستقل | `test_p2_sensitivity_drivers_present_and_bounded` — غیرمستقیم |
| `legacy_industry_peer_minimum` | `int`؛ پارامتر انتخاب‌شده | همیشه؛ scalar | `test_p4_peer_count_below_minimum_falls_back` — مستقیم |
| `scenario_probability_sum` | `float`؛ مجموع احتمال‌های حل‌شده | همیشه؛ scalar | `test_probability_evidence_is_family_level_and_equal_weighted` — غیرمستقیم |
| `probability_evidence` | `dict`؛ `_resolve_probabilities` | همیشه؛ نگاشت mutable و مستقل | `test_probability_evidence_is_family_level_and_equal_weighted` — غیرمستقیم |
| `probability_evidence_families` | `list[str]`؛ از پارامتر به فهرست تبدیل می‌شود | همیشه؛ فهرست mutable | `test_p33_result_carries_parameter_audit` — غیرمستقیم |
| `probability_evidence_families.<index>` | `str` | Dynamic family key; current supported names are enumerated by the parameter contract | `test_p33_result_carries_parameter_audit` — INDIRECT |
| `scenario_multiple_policy` | `dict`؛ `_resolve_scenario_multiple_adjustments` | همیشه؛ نگاشت mutable و مستقل | `test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded` — غیرمستقیم |
| `parameter_set_version` | `str`؛ `params.version_key` | همیشه؛ scalar | `test_p33_result_carries_parameter_audit` — مستقیم |
| `parameter_snapshot` | `dict`؛ `ConsumedParameters.snapshot()` و `thaw_parameter_value()` | همیشه؛ کپی مستقل و mutable | `test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state` — مستقیم |
| `parameter_selection` | `dict`؛ selector به‌علاوهٔ غنی‌سازی engine | همیشه؛ نگاشت mutable و مستقل | `test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis` — غیرمستقیم |
| `parameter_consumption` | `dict`؛ ساختهٔ engine | همیشه؛ نگاشت mutable و مستقل | `test_p33_result_carries_parameter_audit` — غیرمستقیم |
| `nav_per_share_received` | `Optional[float]`؛ `_finite_or_none(nav_per_share)` | همیشه؛ ممکن است `None` باشد | `test_nav_per_share_metadata_is_finite_or_none` — مستقیم |
| `pit_inputs_required` | `bool`؛ ثابت engine | همیشه؛ scalar | `test_p32_declared_refs_are_temporally_checked_but_never_claim_full_pit_coverage` — غیرمستقیم |
| `forecast_input_provenance` | `dict`؛ `_forecast_provenance_metadata` | همیشه؛ نگاشت mutable و مستقل | `test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable` — غیرمستقیم |
| `benchmark_input_provenance` | `dict`؛ `_benchmark_input_provenance` | همیشه؛ نگاشت mutable و مستقل | `test_numeric_benchmark_series_never_claims_pit_provenance` — غیرمستقیم |
| `market_price_observation` | `dict`؛ `calculate_valuation_as_of_jalali` | فقط در مسیر service؛ نگاشت mutable و مستقل | `test_jalali_service_uses_selected_price_and_preserves_provenance` — غیرمستقیم |

### مسیرهای تو‌در‌تو در metadata

| مسیر کامل | نوع / سازنده و منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `scenario_dependency.measure` | `str`؛ ثابت `fair_value_dispersion` | همیشه؛ scalar | `test_p2_sensitivity_drivers_present_and_bounded` — مستقیم |
| `scenario_dependency.score` | `Optional[float]`؛ پراکندگی سناریو | همیشه؛ ممکن است `None` باشد | `test_p2_alert_high_dispersion_threshold_boundaries` — غیرمستقیم |
| `scenario_dependency.separate_from_probability` | `bool`؛ ثابت | همیشه؛ scalar | `test_p2_sensitivity_drivers_present_and_bounded` — مستقیم |
| `probability_adjustments_applied` | `dict` خالی | همیشه؛ container خالی | assertion دقیق ندارد — بدون پوشش |
| `probability_evidence.mode` | `str`؛ resolver | همیشه؛ scalar | `test_probability_evidence_is_family_level_and_equal_weighted` — مستقیم |
| `probability_evidence.families_used` | `list[str]`؛ کلیدهای خانواده‌های ورودی | ممکن است خالی باشد؛ فهرست mutable | `test_probability_evidence_is_family_level_and_equal_weighted` — مستقیم |
| `probability_evidence.families_used.<index>` | `str` | برای هر عضو فهرست؛ طول وابسته به ورودی | همان تست؛ مستقیم |
| `probability_evidence.family_count` | `int`؛ تعداد خانواده‌ها | همیشه؛ scalar | `test_probability_evidence_is_family_level_and_equal_weighted` — مستقیم |
| `probability_evidence.correlated_metric_protection` | `str`؛ ثابت | همیشه؛ scalar | `test_probability_evidence_is_family_level_and_equal_weighted` — مستقیم |
| `probability_evidence.blend` | `float`؛ پارامتر یا صفر | همیشه؛ scalar | `test_probability_evidence_is_family_level_and_equal_weighted` — غیرمستقیم |
| `probability_evidence.family_distributions` | `dict`؛ `_resolve_probabilities` | خانوادهٔ ورودی دارد؛ نگاشت مستقل | `test_probability_evidence_is_family_level_and_equal_weighted` — غیرمستقیم |
| `probability_evidence.family_distributions.FUNDAMENTAL_DIRECTION` | `dict`؛ نمرات خانواده | فقط اگر ارائه شود | همان تست — غیرمستقیم |
| `probability_evidence.family_distributions.FUNDAMENTAL_DIRECTION.bear` | `float`؛ نمرهٔ نرمال‌شده | مشروط | همان تست؛ مقدار دقیق assertion نشده — بدون پوشش |
| `probability_evidence.family_distributions.FUNDAMENTAL_DIRECTION.base` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.FUNDAMENTAL_DIRECTION.bull` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.FORECAST_DIRECTION` | `dict`؛ نمرات خانواده | فقط اگر ارائه شود | تست خانوادهٔ احتمال — غیرمستقیم |
| `probability_evidence.family_distributions.FORECAST_DIRECTION.bear` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.FORECAST_DIRECTION.base` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.FORECAST_DIRECTION.bull` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.PROFITABILITY_ASSUMPTION_RISK` | `dict`؛ نمرات خانواده | فقط اگر ارائه شود | تست خانوادهٔ احتمال — غیرمستقیم |
| `probability_evidence.family_distributions.PROFITABILITY_ASSUMPTION_RISK.bear` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.PROFITABILITY_ASSUMPTION_RISK.base` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.PROFITABILITY_ASSUMPTION_RISK.bull` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.DATA_STRUCTURAL_RISK` | `dict`؛ نمرات خانواده | فقط اگر ارائه شود | تست خانوادهٔ احتمال — غیرمستقیم |
| `probability_evidence.family_distributions.DATA_STRUCTURAL_RISK.bear` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.DATA_STRUCTURAL_RISK.base` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `probability_evidence.family_distributions.DATA_STRUCTURAL_RISK.bull` | `float`؛ نمرهٔ نرمال‌شده | مشروط | بدون پوشش |
| `scenario_multiple_policy.mode` | `str`؛ شاخهٔ resolver | همیشه؛ scalar | `test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded` — مستقیم |
| `scenario_multiple_policy.economic_justification_required` | `bool`؛ ثابت | همیشه؛ scalar | تست تعدیل سناریو — غیرمستقیم |
| `scenario_multiple_policy.versioned` | `bool`؛ ثابت | همیشه؛ scalar | assertion دقیق ندارد — بدون پوشش |
| `scenario_multiple_policy.backtestable` | `bool`؛ ثابت | همیشه؛ scalar | assertion دقیق ندارد — بدون پوشش |
| `scenario_multiple_policy.policy_version` | `str`؛ پارامتر | همیشه؛ scalar | تست تعدیل سناریو — مستقیم |
| `scenario_multiple_policy.max_abs_adjustment` | `float`؛ پارامتر | فقط شاخهٔ تعدیل صریح | assertion دقیق metadata ندارد — بدون پوشش |
| `scenario_multiple_policy.adjustments` | `dict`؛ resolver | همیشه؛ نگاشت مستقل | تست تعدیل سناریو — غیرمستقیم |
| `scenario_multiple_policy.adjustments.bear` | `float`؛ تعدیل حل‌شده | همیشه، پیش‌فرض صفر | تست تعدیل سناریو مقدار محاسبه را می‌سنجد، نه این برگ metadata — غیرمستقیم |
| `scenario_multiple_policy.adjustments.base` | `float`؛ تعدیل حل‌شده | همیشه، پیش‌فرض صفر | همان تست — غیرمستقیم |
| `scenario_multiple_policy.adjustments.bull` | `float`؛ تعدیل حل‌شده | همیشه، پیش‌فرض صفر | همان تست — غیرمستقیم |
| `scenario_multiple_policy.rationales` | `dict`؛ rationaleهای ورودی تبدیل‌شده به رشته | ممکن است خالی باشد | تست تعدیل سناریو — غیرمستقیم |
| `scenario_multiple_policy.rationales.bear` | `str` | فقط اگر کلید وارد شود | assertion دقیق metadata ندارد — بدون پوشش |
| `scenario_multiple_policy.rationales.base` | `str` | فقط اگر کلید وارد شود | بدون پوشش |
| `scenario_multiple_policy.rationales.bull` | `str` | فقط اگر کلید وارد شود | بدون پوشش |

### فهرست کامل مسیرهای snapshot ژنسیس

هر مسیر زیر یک کلید literal در mapping است. همه با `ConsumedParameters.snapshot()` و `thaw_parameter_value()` از نسخهٔ انتخاب‌شده کپی می‌شوند. تست‌های برابری کامل snapshot این مسیرها را مستقیم پوشش می‌دهند؛ تست‌ها ادعای JSON serialization کامل ندارند.

| Full path | نوع مقدار در ژنسیس | تست / پوشش |
|---|---|---|
| `parameter_snapshot["SCENARIO_WEIGHTS.bear"]` | `float` | `test_p33_genesis_snapshot_matches_live_constants` — مستقیم |
| `parameter_snapshot["SCENARIO_WEIGHTS.base"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_WEIGHTS.bull"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_PE_MULTIPLIER.bear"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_PE_MULTIPLIER.base"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_PE_MULTIPLIER.bull"]` | `float` | همان — مستقیم |
| `parameter_snapshot["PROBABILITY_EVIDENCE_FAMILIES"]` | `tuple` | همان — مستقیم |
| `parameter_snapshot["PROBABILITY_EVIDENCE_BLEND"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_MULTIPLE_MAX_ABS_ADJUSTMENT"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCENARIO_MULTIPLE_POLICY_VERSION"]` | `str` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.very_attractive_expected_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.very_attractive_base_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.attractive_expected_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.attractive_base_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.expensive_expected_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.expensive_base_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.very_expensive_expected_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["VALUATION_THRESHOLDS.very_expensive_base_upside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_THRESHOLDS.very_high"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_THRESHOLDS.high"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_THRESHOLDS.moderate"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_THRESHOLDS.low"]` | `float` | همان — مستقیم |
| `parameter_snapshot["RISK_THRESHOLDS.extreme_confidence"]` | `float` | همان — مستقیم |
| `parameter_snapshot["RISK_THRESHOLDS.high_scenario_dispersion"]` | `float` | همان — مستقیم |
| `parameter_snapshot["RISK_THRESHOLDS.high_bear_downside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["RISK_THRESHOLDS.medium_confidence"]` | `float` | همان — مستقیم |
| `parameter_snapshot["RISK_THRESHOLDS.medium_bear_downside"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.high_scenario_dispersion"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.low_forecast_reliability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.benchmark_divergence_ratio"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.historical_divergence_ratio"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.industry_divergence_ratio"]` | `float` | همان — مستقیم |
| `parameter_snapshot["ALERT_THRESHOLDS.high_dependence_share"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SENSITIVITY_PERTURBATION"]` | `float` | همان — مستقیم |
| `parameter_snapshot["MIN_INDUSTRY_PEERS"]` | `int` | همان — مستقیم |
| `parameter_snapshot["MODEL_VERSION"]` | `str` | همان — مستقیم |
| `parameter_snapshot["CONTRACT_VERSION"]` | `str` | همان — مستقیم |
| `parameter_snapshot["INDUSTRY_TARGET_PE"]` | `dict` خالی | همان — مستقیم |
| `parameter_snapshot["SCORE_DEFAULTS.reliability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCORE_DEFAULTS.probability_confidence"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCORE_DEFAULTS.data_quality"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCORE_BOUNDS.minimum"]` | `float` | همان — مستقیم |
| `parameter_snapshot["SCORE_BOUNDS.maximum"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_COMPONENT_WEIGHTS.reliability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_COMPONENT_WEIGHTS.probability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_COMPONENT_WEIGHTS.quality"]` | `float` | همان — مستقیم |
| `parameter_snapshot["CONFIDENCE_COMPONENT_WEIGHTS.benchmark"]` | `float` | همان — مستقیم |
| `parameter_snapshot["BENCHMARK_CONFIDENCE_SCORES.available"]` | `float` | همان — مستقیم |
| `parameter_snapshot["BENCHMARK_CONFIDENCE_SCORES.unavailable"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DISPERSION_PENALTY.multiplier"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DISPERSION_PENALTY.maximum"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DRIVER_UNCERTAINTY_WEIGHTS.reliability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DRIVER_UNCERTAINTY_WEIGHTS.probability"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DRIVER_UNCERTAINTY_WEIGHTS.quality"]` | `float` | همان — مستقیم |
| `parameter_snapshot["DRIVER_NORMALIZATION_FLOOR"]` | `float` | همان — مستقیم |
| `parameter_snapshot["OUTPUT_PRECISION.pe"]` | `int` | همان — مستقیم |
| `parameter_snapshot["OUTPUT_PRECISION.driver"]` | `int` | همان — مستقیم |
| `parameter_snapshot["OUTPUT_PRECISION.confidence"]` | `int` | همان — مستقیم |
| `parameter_snapshot["OUTPUT_PRECISION.fair_value"]` | `int` | همان — مستقیم |

### مسیرهای selection و consumption پارامتر

| Full path | نوع / منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `parameter_selection.mode` | `str`؛ selector | همیشه | `test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis` — مستقیم |
| `parameter_selection.point_in_time_selection_applied` | `bool`؛ selector | همیشه | همان — مستقیم |
| `parameter_selection.as_of_requested` | `Optional[str]`؛ selector | ممکن است `None` باشد | assertion دقیق پیدا نشد — بدون پوشش |
| `parameter_selection.as_of_source` | `Optional[str]`؛ engine | ممکن است `None` باشد | تست D9 — مستقیم |
| `parameter_selection.module_constants_modified_since_import` | `Optional[bool]`؛ selector | شاخه‌وابسته | assertion دقیق پیدا نشد — بدون پوشش |
| `parameter_selection.caveat` | `Optional[str]`؛ selector | شاخه‌وابسته | `test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit` — غیرمستقیم |
| `parameter_selection.parameter_as_of_supplied` | `Optional[str]`؛ ورودی engine | ممکن است `None` باشد | assertion دقیق پیدا نشد — بدون پوشش |
| `parameter_selection.historical_parameter_verification` | `str`؛ engine | همیشه، مقدار شاخه‌وابسته | تست D9 — مستقیم |
| `parameter_selection.version_key` | `str`؛ پارامتر انتخاب‌شده | همیشه | `test_p35_legacy_path_provenance_is_truthful_and_unchanged` — غیرمستقیم |
| `parameter_selection.set_model_version` | `str`؛ پارامتر انتخاب‌شده | همیشه | همان — غیرمستقیم |
| `parameter_selection.effective_from` | `Optional[str]`؛ پارامتر انتخاب‌شده | ممکن است `None` باشد | تست D9 — مستقیم |
| `parameter_selection.effective_until` | `Optional[str]`؛ پارامتر انتخاب‌شده | ممکن است `None` باشد | بدون پوشش |
| `parameter_selection.material_fingerprint` | `str`؛ پارامتر انتخاب‌شده | همیشه | بدون پوشش |
| `parameter_selection.data_cutoff_datetime` | `Optional[str]`؛ cutoff نرمال‌شده | ممکن است `None` باشد | `test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit` — مستقیم |
| `parameter_selection.data_cutoff_source` | `str`؛ منبع cutoff | همیشه | بدون پوشش |
| `parameter_selection.data_cutoff_used_for_parameter_selection` | `bool`؛ engine | همیشه | تست D9 — مستقیم |
| `parameter_consumption.source` | `str`؛ ثابت `SELECTED_PARAMETER_SET_ONLY` | همیشه | assertion دقیق ندارد — بدون پوشش |
| `parameter_consumption.consumed_names` | `list[str]`؛ پارامترهای مصرف‌شده | mutable؛ طول نسخه‌وابسته | `test_p35_legacy_path_provenance_is_truthful_and_unchanged` عدد ۵۴ را assert می‌کند — غیرمستقیم |
| `parameter_consumption.consumed_names.<index>` | `str` | Dynamic list item; no assertion targets each item value | `test_p35_legacy_path_provenance_is_truthful_and_unchanged` — INDIRECT for provenance shape only; item-level assertion absent |
| `parameter_consumption.recorded_not_consumed_names` | `list[str]` | mutable؛ فهرست ژنسیس ۵ عضو دارد | تست P35 مسیرها را بررسی می‌کند — مستقیم |
| `parameter_consumption.recorded_not_consumed_names.<index>` | `str` | عضوهای فهرست | همان تست — مستقیم |
| `parameter_consumption.hard_coded_literals_outside_registry` | `list[str]`؛ `LITERALS_OUTSIDE_REGISTRY` | mutable؛ فهرست خالی گزارش شده | تست P35 — غیرمستقیم |
| `parameter_consumption.hard_coded_literals_outside_registry.<index>` | `str` | عضوهای فهرست؛ طول وابسته به اجرا | بدون پوشش مستقیم |

### Forecast provenance

| Full path | نوع / منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `forecast_input_provenance.contract` | `str`؛ ثابت قرارداد | همیشه | بدون پوشش مستقیم |
| `forecast_input_provenance.status` | `str`؛ شاخهٔ provenance | همیشه؛ مقدار شاخه‌وابسته | `test_p32_input_refs_absent_preserves_legacy_path_but_marks_provenance_unverifiable` — مستقیم |
| `forecast_input_provenance.temporal_status` | `str`؛ شاخهٔ provenance | همیشه؛ مقدار شاخه‌وابسته | همان — مستقیم |
| `forecast_input_provenance.point_in_time_claim` | `bool`؛ ثابت `False` | همیشه | همان — مستقیم |
| `forecast_input_provenance.coverage_status` | `str`؛ ثابت `NOT_PROVEN` | همیشه | همان — غیرمستقیم |
| `forecast_input_provenance.coverage_basis` | `str`؛ ثابت `DECLARED_REFS_ONLY` | همیشه | بدون پوشش مستقیم |
| `forecast_input_provenance.data_cutoff_datetime` | `Optional[str]`؛ cutoff نرمال‌شده | ممکن است `None` باشد | `test_p32_valuation_date_is_not_used_as_a_data_cutoff` — مستقیم |
| `forecast_input_provenance.data_cutoff_source` | `str`؛ منبع cutoff | همیشه | `test_p53_stage5_runtime_cutoff_fallback_is_not_reported_as_verified` — مستقیم |
| `forecast_input_provenance.accepted_ref_count` | `int`؛ تعداد refs | همیشه | `test_p32_timezone_equivalent_reference_is_accepted_at_cutoff` — مستقیم |
| `forecast_input_provenance.accepted_fact_keys` | `list[str]`؛ refs پذیرفته‌شده | ممکن است خالی باشد | `test_p32_declared_refs_are_temporally_checked_but_never_claim_full_pit_coverage` — غیرمستقیم |
| `forecast_input_provenance.accepted_fact_keys.<index>` | `str` | عضوهای فهرست با طول متغیر | همان تست، برای کلیدهای نمونه — غیرمستقیم |
| `forecast_input_provenance.undeclared_mandatory_inputs` | `list[str]` | Conditional forecast provenance field; exact list contents and mutability are not asserted | no direct test identified — UNCOVERED |
| `forecast_input_provenance.undeclared_mandatory_inputs.<index>` | `str` | عضوهای فهرست با طول متغیر | بدون پوشش مستقیم |
| `forecast_input_provenance.stage5_dropped_input_facts` | `list[str]`؛ مقادیر حذف‌شده در Stage 5 | ممکن است خالی باشد | `test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7` — مستقیم |
| `forecast_input_provenance.stage5_dropped_input_facts.<index>` | `str` | عضوهای فهرست با طول متغیر | همان تست — مستقیم |
| `forecast_input_provenance.stage5_pit_valid` | `Optional[bool]` | Conditional Stage 5 provenance value; may be `None` | no direct test identified — UNCOVERED |

### Benchmark provenance

| Full path | نوع / منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `benchmark_input_provenance.status` | `str`؛ وجود اعداد معتبر | همیشه | `test_numeric_benchmark_series_never_claims_pit_provenance` — مستقیم |
| `benchmark_input_provenance.point_in_time_claim` | `bool`؛ ثابت `False` | همیشه | همان — مستقیم |
| `benchmark_input_provenance.valuation_eligible` | `bool`؛ ثابت `False` | همیشه | assertion دقیق این metadata پیدا نشد — بدون پوشش |
| `benchmark_input_provenance.identity_and_temporal_linkage` | `str`؛ marker ثابت | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series` | `dict`؛ `_benchmark_input_provenance` | همیشه؛ نگاشت mutable | تست benchmark provenance — غیرمستقیم |
| `benchmark_input_provenance.series.historical_pe` | `dict`؛ حلقهٔ سری‌ها | همیشه؛ نگاشت مستقل | همان تست — غیرمستقیم |
| `benchmark_input_provenance.series.historical_pe.valid_value_count` | `int` | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series.historical_pe.source_version_refs` | `str`؛ `NOT_PROVIDED` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.historical_pe.company_identity` | `str`؛ `NOT_VERIFIABLE` | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series.historical_pe.period_identity` | `str`؛ `NOT_VERIFIABLE` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.historical_pe.observation_date` | `str`؛ `NOT_PROVIDED` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.historical_pe.publication_availability` | `str`؛ `NOT_PROVIDED` | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe` | `dict`؛ حلقهٔ سری‌ها | همیشه؛ نگاشت مستقل | تست benchmark provenance — غیرمستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.valid_value_count` | `int` | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.source_version_refs` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.company_identity` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.period_identity` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.observation_date` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_forward_pe.publication_availability` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe` | `dict`؛ حلقهٔ سری‌ها | همیشه؛ نگاشت مستقل | تست benchmark provenance — غیرمستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.valid_value_count` | `int` | همیشه | تست benchmark provenance — مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.source_version_refs` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.company_identity` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.period_identity` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.observation_date` | `str` | همیشه | بدون پوشش مستقیم |
| `benchmark_input_provenance.series.industry_ttm_pe.publication_availability` | `str` | همیشه | بدون پوشش مستقیم |

### Service enrichment

| Full path | نوع / منبع | شرط و تغییرپذیری | تست دقیق / پوشش |
|---|---|---|---|
| `market_price_observation.calendar` | `str`؛ ثابت `JALALI` | فقط خروجی service | `test_jalali_service_uses_selected_price_and_preserves_provenance` — مستقیم |
| `market_price_observation.as_of_jalali_date` | `tuple[int,int,int]`؛ ورودی service | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.source_jalali_date` | `tuple[int,int,int]`؛ مشاهدهٔ انتخاب‌شده | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.price` | `str`؛ قیمت مشاهدهٔ انتخاب‌شده | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.price_basis` | `str`؛ مشاهدهٔ انتخاب‌شده | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.source` | `str`؛ مشاهدهٔ انتخاب‌شده | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.market_data_id` | `int`؛ شناسهٔ مشاهده | فقط خروجی service | همان تست — مستقیم |
| `market_price_observation.date_alert` | `str`؛ alert ساخته‌شده توسط service | فقط وقتی تاریخ انتخاب‌شده با تاریخ درخواستی فرق کند | `test_jalali_service_selects_latest_eligible_price_and_reports_actual_date` — مستقیم |

### Inventory summary and counting rules

- Top-level keys: **20** — 19 engine keys plus the conditional service key.
- Nested container paths: **19**.
- Scalar leaf paths: **155**, including nine scalar top-level values; nested scalar leaves: **146**.
- Conditional paths: **30**. Dynamic list-member patterns: **8**.
- Dynamic patterns include `probability_evidence.families_used.<index>`, `probability_evidence_families.<index>`, parameter-consumption list members, and forecast-provenance list members.
- Distinct finite path nodes: **185** (20 top-level + 19 nested containers + 146 nested scalar leaves); dynamic patterns are counted separately.
- The top-level count overlaps the leaf count for nine scalar root values and is not added to the leaf subtotal.
- Snapshot: **59** Genesis record keys, comprising 58 scalar values and the empty `INDUSTRY_TARGET_PE` mapping.

Finite paths: **DIRECT 105, INDIRECT 36, UNCOVERED 44**. Dynamic patterns: **DIRECT 3, INDIRECT 2, UNCOVERED 3**. Combined: **DIRECT 108, INDIRECT 38, UNCOVERED 47**.

Defect assessment: **NO PROVEN DEFECT**. Missing test coverage alone does not establish a runtime defect; no production change was justified.

==========================================================
**نتیجه: هیچ gate تازه‌ای رفع نشده و Task واجد شرایطی برای شروع کار بعدی پیدا نشد.** اسناد مجاز تصمیم یا artifact تازه‌ای پس از ثبت Package 8 در ۲۱ دسامبر ۲۰۲۶ نشان نمی‌دهند. اطلاعاتی که Master Packet دربارهٔ workbook پارسیان و ردیف A41 ثبت کرده مربوط به ۱۵ دسامبر است؛ آن اطلاعات فقط بخشی از آمادگی OD-01 را روشن می‌کند و قرارداد تأییدشدهٔ EPS یا مجوز اجرای Taskهای مسدودشده نیست.

وضعیت‌های زیر عیناً از Master Packet گزارش شده‌اند؛ وضعیت OD-03 و OD-05 از Wave Plan است:

| شناسه و نام | وضعیت رسمی | شاهد تازه پس از Package 8؟ | نتیجه |
|---|---|---|---|
| **029 · S7-T007 — D9/PIT and dated parameters** | PARTIAL (4/8) | خیر | بدون تغییر؛ شواهد واقعی تاریخ مؤثر، vintage، calibration و provenance زمانی لازم است. |
| **023 · S7-T014 — Historical P/E from raw data** | BLOCKED | خیر | بدون تغییر؛ تعریف و تأیید EPS و قرارداد دوره/TTM هنوز موجود نیست. |
| **024 · S7-T015 — Latest complete input set** | BLOCKED | خیر | بدون تغییر؛ قرارداد انتخاب مجموعهٔ کامل، جفت‌سازی زمانی EPS و قیمت، و قاعدهٔ fallback لازم است. |
| **027 · S7-T018 — Reject unproven precomputed P/E** | BLOCKED | خیر | بدون تغییر؛ guard فعلی به‌تنهایی قرارداد و شواهد محاسبهٔ P/E از دادهٔ خام را فراهم نمی‌کند. |
| **021 · S7-TEST-005 — OA1 regression tests** | OPEN | خیر | بدون تغییر؛ تست‌های متمرکز Package 8 جای تست‌های پذیرش این Task را نمی‌گیرند. |
| **038 · S7-PLAN-004 — Final engine review** | PARTIAL (4/5) | خیر | بدون تغییر؛ بازنگری نهایی همچنان وابسته به تعیین تکلیف وابستگی‌های باز است. |
| **020 · S7-TEST-004 — E2E واقعی تا Stage 9** | BLOCKED | خیر | بدون تغییر؛ مسیر تولیدی، چرخهٔ Session/transaction و مصرف‌کنندهٔ خروجی اثبات نشده‌اند. |
| **032 · S7-T010 — تست یکپارچهٔ واقعی بین مراحل** | BLOCKED | خیر | بدون تغییر؛ به مسیر اجرایی واقعی و وابستگی‌های حل‌نشده نیاز دارد. |
| **036 · S7-PLAN-002** | BLOCKED | خیر | بدون تغییر؛ gateهای مسیر و وابستگی‌هایش بازند. |
| **043 · S7-EXIT-004** | OPEN | خیر | بدون تغییر؛ تصمیم OD-05 و ثبت اثر/تکلیف شکاف معماری لازم است. |
| **OD-03 — قرارداد پذیرش evidence** | PENDING | خیر | تصمیم یا قرارداد تازه‌ای ثبت نشده؛ قرارداد به‌تنهایی نیز جای evidence اصیل را نمی‌گیرد. |
| **OD-05 — مسیر واقعی تا Stage 9** | PENDING | خیر | انتخاب مسیر کافی نیست؛ مالکیت Session/transaction و مقصد مصرف خروجی Stage 9 هم باید تعیین شود. |

این وضعیت‌ها با checkpointهای Wave Plan در ۱۹ دسامبر و سوابق S5-FU در Wave Report سازگارند. Package 8 در Wave Report به‌عنوان تکمیل **گزارش شواهد خودش** ثبت شده؛ خروجی‌های ۱۵۳ و ۵ تست، اجراهای متمرکز مالک‌اند و Taskهای باز، full suite یا E2E را نمی‌بندند.

برای رفع موانع بعدی، این موارد از مالک لازم‌اند:

- **OD-03 / Task 029:** قرارداد قابل‌ردیابی برای اعتبار تاریخ مؤثر و جلوگیری از backdating؛ نسخه‌های تاریخی اصیل و زمان‌های انتشار/دسترس‌پذیری؛ artifact بازتولیدپذیر calibration/validation با تأیید و آستانه‌های مصوب؛ و provenance قابل‌ردیابی برای Benchmark P/E.
- **Taskهای 023/024/027:** تعریف و تأیید EPS شامل هویت metric، attribution، basic/diluted، واحد و مبنای دوره؛ سیاست روشن TTM گزارش‌شده یا مشتق‌شده؛ و قرارداد کامل‌بودن، جفت‌سازی زمانی EPS با مشاهدهٔ قیمت، انتخاب/fallback و provenance.
- **OD-05 / Taskهای 020/032/036/043:** انتخاب صریح مسیر A یا B. برای A، مالک Session/transaction و مقصد مصرف نتیجهٔ Stage 9 باید مشخص شوند. برای B، پذیرش صریح شکاف و اثر آن لازم است؛ این انتخاب به‌تنهایی E2E را اثبات نمی‌کند.

فایل‌های بررسی‌شده: `prompt.md`، `reply.md`، `stage7/STAGE7_MASTER_WORKING_PACKET.md`، `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`، `stage7/STAGE7_WAVE_REPORT.md`، `07_Stage7_Valuation.md` و `WORKFLOW_RULES.md`.

هیچ فایلی را تغییر ندادم و هیچ تست، برنامه، فرمان Git، migration یا عملیات پایگاه‌داده‌ای اجرا نکردم.