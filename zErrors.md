(analyzer) PS D:\Winprojects\analyzer> pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Winprojects\analyzer
collected 45 items

src\tests\test_canonical_stage5_adapter.py ...........                                                           [ 24%]
src\tests\test_canonical_stage6_adapter.py F...F.F.                                                              [ 42%]
src\tests\test_canonical_queries.py ...                                                                          [ 48%]
src\tests\test_canonical_writer.py .......................                                                       [100%]

====================================================== FAILURES =======================================================
____________________ test_stage6_uses_exact_explicit_inputs_and_preserves_missing_zero_and_lineage ____________________

    def test_stage6_uses_exact_explicit_inputs_and_preserves_missing_zero_and_lineage():
        assert STAGE6_INPUT_KEYS == frozenset({"nii", "nim", "loan_growth", "deposit_growth", "npl"})
        bindings = _bindings()
>       adapted = _adapt([
            _fact(bindings["nii"], 0, 1, state="ZERO_FALLBACK"),
            _fact(bindings["nim"], None, 2, state="REPORTED_NULL"),
        ], bindings)

src\tests\test_canonical_stage6_adapter.py:56:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_canonical_stage6_adapter.py:47: in _adapt
    return build_stage6_input(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

facts = [CanonicalFactAtCutoff(company_id=7, report_type_id='PERIODIC_FINANCIAL', metric_id=1, period_id=101, temporal_type='D...dited=True, is_restated=False, dimensions=(), source_identity='source', revision_identity='2', source_coordinate='C5')]
bindings = {'nii': CanonicalMetricBinding(input_key='nii', metric_id=1, temporal_type='DURATION', source_unit='unit-rial', source...le='scale-unit', dimensions=(), duration_basis='YTD', duration_aggregation=None, period_end_jalali=(1404, 6, 31)), ...}
company_id = 7, period_id = 22, period_end_jalali = (1404, 6, 31), fiscal_year_start_month = 1

    def build_stage6_input(
        facts: list[CanonicalFactAtCutoff],
        bindings: Mapping[str, CanonicalMetricBinding],
        *,
        company_id: int,
        period_id: int,
        period_end_jalali: tuple[int, int, int],
        fiscal_year_start_month: int,
    ) -> CanonicalKPIInput:
        """Build explicit KPI inputs; missing and null values stay missing."""
        validate_stage6_bindings(bindings)
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalReadError("CANONICAL_COMPANY_ID_INVALID")
        if type(period_id) is not int or period_id <= 0:
            raise CanonicalReadError("CANONICAL_PERIOD_ID_INVALID")
        if type(fiscal_year_start_month) is not int or not 1 <= fiscal_year_start_month <= 12:
            raise CanonicalReadError("CANONICAL_FISCAL_CALENDAR_INVALID")
        if (not isinstance(period_end_jalali, tuple) or len(period_end_jalali) != 3
                or any(type(part) is not int for part in period_end_jalali)
                or not is_valid_jalali_components(*period_end_jalali)):
            raise CanonicalReadError("CANONICAL_PERIOD_SELECTION_INVALID")
        if any(binding.period_end_jalali != period_end_jalali
               for binding in bindings.values()):
            raise CanonicalReadError("CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH")
        if facts is None:
            raise CanonicalReadError("CANONICAL_FACTS_INVALID")
        selected: dict[str, CanonicalFactAtCutoff] = {}
        if any(fact.company_id != company_id for fact in facts):
            raise CanonicalReadError("CANONICAL_COMPANY_MISMATCH")
        periodic_facts = [fact for fact in facts
                          if fact.report_type_id == "PERIODIC_FINANCIAL"]
        for key, binding in bindings.items():
            matches = matching_canonical_facts(
                periodic_facts, binding, period_end=binding.period_end_jalali,
            )
            if len(matches) > 1:
                raise CanonicalReadError("CANONICAL_FACT_AMBIGUOUS")
            if matches:
                selected[key] = matches[0]

        for fact in selected.values():
            if fact.temporal_type == "DURATION":
                validate_periodic_ytd_identity(fact, fiscal_year_start_month)


        # This explicit mapping is the only source of engine keys. No aliases,
        # ratios, unit conversions, or inferred metric identities are introduced.
        data: dict[str, int] = {}
        quality: dict[str, str] = {key: "MISSING" for key in bindings}
        canonical_period_ids: dict[str, int] = {}
        refs: list[ForecastInputRef] = []
        for key, fact in selected.items():
            canonical_period_ids[key] = fact.period_id
            refs.append(ForecastInputRef(
                key, fact.report_version_id, fact.publication_datetime,
                "canonical_financial_facts",
            ))
            if fact.value_integer is None:
                quality[key] = "MISSING"
                continue
            data[key] = fact.value_integer
            quality[key] = (
                "RESTATED" if fact.is_restated else
                "ESTIMATED" if fact.value_state == "ZERO_FALLBACK" else "VALID"
            )

>       return CanonicalKPIInput(
            period_id=period_id,
            period_end_jalali=period_end_jalali,
            financial_data={**data, "quality_statuses": quality},
            quality_statuses=quality,
            canonical_period_ids=canonical_period_ids,
            input_refs=tuple(refs),
        )
E       TypeError: CanonicalKPIInput() takes no arguments

src\kpi\canonical_adapter.py:126: TypeError
___________________________ test_stage6_filters_monthly_facts_and_does_not_guess_dimensions ___________________________

    def test_stage6_filters_monthly_facts_and_does_not_guess_dimensions():
        bindings = _bindings()
        bindings["nii"] = CanonicalMetricBinding(
            "nii", 1, "DURATION", "unit-rial", "currency-irr", "scale-unit",
            dimensions=(("consolidation", "consolidated"),), duration_basis="YTD",
            period_end_jalali=_PERIOD,
        )
        monthly = _fact(bindings["nii"], 12, 5, report_type="MONTHLY_ACTIVITY")
        wrong_dimensions = _fact(bindings["nii"], 20, 6, dimensions=())
>       adapted = _adapt([monthly, wrong_dimensions], bindings)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_stage6_adapter.py:127:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_canonical_stage6_adapter.py:47: in _adapt
    return build_stage6_input(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

facts = [CanonicalFactAtCutoff(company_id=7, report_type_id='MONTHLY_ACTIVITY', metric_id=1, period_id=105, temporal_type='DUR...dited=True, is_restated=False, dimensions=(), source_identity='source', revision_identity='6', source_coordinate='C5')]
bindings = {'nii': CanonicalMetricBinding(input_key='nii', metric_id=1, temporal_type='DURATION', source_unit='unit-rial', source...le='scale-unit', dimensions=(), duration_basis='YTD', duration_aggregation=None, period_end_jalali=(1404, 6, 31)), ...}
company_id = 7, period_id = 22, period_end_jalali = (1404, 6, 31), fiscal_year_start_month = 1

    def build_stage6_input(
        facts: list[CanonicalFactAtCutoff],
        bindings: Mapping[str, CanonicalMetricBinding],
        *,
        company_id: int,
        period_id: int,
        period_end_jalali: tuple[int, int, int],
        fiscal_year_start_month: int,
    ) -> CanonicalKPIInput:
        """Build explicit KPI inputs; missing and null values stay missing."""
        validate_stage6_bindings(bindings)
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalReadError("CANONICAL_COMPANY_ID_INVALID")
        if type(period_id) is not int or period_id <= 0:
            raise CanonicalReadError("CANONICAL_PERIOD_ID_INVALID")
        if type(fiscal_year_start_month) is not int or not 1 <= fiscal_year_start_month <= 12:
            raise CanonicalReadError("CANONICAL_FISCAL_CALENDAR_INVALID")
        if (not isinstance(period_end_jalali, tuple) or len(period_end_jalali) != 3
                or any(type(part) is not int for part in period_end_jalali)
                or not is_valid_jalali_components(*period_end_jalali)):
            raise CanonicalReadError("CANONICAL_PERIOD_SELECTION_INVALID")
        if any(binding.period_end_jalali != period_end_jalali
               for binding in bindings.values()):
            raise CanonicalReadError("CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH")
        if facts is None:
            raise CanonicalReadError("CANONICAL_FACTS_INVALID")
        selected: dict[str, CanonicalFactAtCutoff] = {}
        if any(fact.company_id != company_id for fact in facts):
            raise CanonicalReadError("CANONICAL_COMPANY_MISMATCH")
        periodic_facts = [fact for fact in facts
                          if fact.report_type_id == "PERIODIC_FINANCIAL"]
        for key, binding in bindings.items():
            matches = matching_canonical_facts(
                periodic_facts, binding, period_end=binding.period_end_jalali,
            )
            if len(matches) > 1:
                raise CanonicalReadError("CANONICAL_FACT_AMBIGUOUS")
            if matches:
                selected[key] = matches[0]

        for fact in selected.values():
            if fact.temporal_type == "DURATION":
                validate_periodic_ytd_identity(fact, fiscal_year_start_month)


        # This explicit mapping is the only source of engine keys. No aliases,
        # ratios, unit conversions, or inferred metric identities are introduced.
        data: dict[str, int] = {}
        quality: dict[str, str] = {key: "MISSING" for key in bindings}
        canonical_period_ids: dict[str, int] = {}
        refs: list[ForecastInputRef] = []
        for key, fact in selected.items():
            canonical_period_ids[key] = fact.period_id
            refs.append(ForecastInputRef(
                key, fact.report_version_id, fact.publication_datetime,
                "canonical_financial_facts",
            ))
            if fact.value_integer is None:
                quality[key] = "MISSING"
                continue
            data[key] = fact.value_integer
            quality[key] = (
                "RESTATED" if fact.is_restated else
                "ESTIMATED" if fact.value_state == "ZERO_FALLBACK" else "VALID"
            )

>       return CanonicalKPIInput(
            period_id=period_id,
            period_end_jalali=period_end_jalali,
            financial_data={**data, "quality_statuses": quality},
            quality_statuses=quality,
            canonical_period_ids=canonical_period_ids,
            input_refs=tuple(refs),
        )
E       TypeError: CanonicalKPIInput() takes no arguments

src\kpi\canonical_adapter.py:126: TypeError
________________________ test_stage6_opt_in_loader_is_bank_only_and_queries_periodic_pit_facts ________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000002412C2AE0C0>

    def test_stage6_opt_in_loader_is_bank_only_and_queries_periodic_pit_facts(monkeypatch):
        from src.kpi import canonical_adapter

        bindings = _bindings()
        facts = [_fact(bindings["nii"], 250, 1)]
        seen = {}
        monkeypatch.setattr(canonical_adapter, "load_industry_code", lambda *_: "BANK")
        monkeypatch.setattr(canonical_adapter, "validate_active_bank_metric_bindings", lambda *_: None)
        monkeypatch.setattr(canonical_adapter, "load_approved_bank_fiscal_start_month", lambda *_: 1)

        def read(_session, company_id, **kwargs):
            seen["company_id"] = company_id
            seen.update(kwargs)
            return facts

        monkeypatch.setattr(canonical_adapter, "load_canonical_financial_facts", read)
>       results, adapted = calculate_stage6_kpis_from_canonical(
            object(), 7, period_id=22, period_end_jalali=_PERIOD,
            cutoff=datetime(2025, 8, 1), bindings=bindings,
        )

src\tests\test_canonical_stage6_adapter.py:155:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\kpi\canonical_adapter.py:158: in calculate_stage6_kpis_from_canonical
    adapted = build_stage6_input(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

facts = [CanonicalFactAtCutoff(company_id=7, report_type_id='PERIODIC_FINANCIAL', metric_id=1, period_id=101, temporal_type='D...dited=True, is_restated=False, dimensions=(), source_identity='source', revision_identity='1', source_coordinate='C5')]
bindings = {'nii': CanonicalMetricBinding(input_key='nii', metric_id=1, temporal_type='DURATION', source_unit='unit-rial', source...le='scale-unit', dimensions=(), duration_basis='YTD', duration_aggregation=None, period_end_jalali=(1404, 6, 31)), ...}
company_id = 7, period_id = 22, period_end_jalali = (1404, 6, 31), fiscal_year_start_month = 1

    def build_stage6_input(
        facts: list[CanonicalFactAtCutoff],
        bindings: Mapping[str, CanonicalMetricBinding],
        *,
        company_id: int,
        period_id: int,
        period_end_jalali: tuple[int, int, int],
        fiscal_year_start_month: int,
    ) -> CanonicalKPIInput:
        """Build explicit KPI inputs; missing and null values stay missing."""
        validate_stage6_bindings(bindings)
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalReadError("CANONICAL_COMPANY_ID_INVALID")
        if type(period_id) is not int or period_id <= 0:
            raise CanonicalReadError("CANONICAL_PERIOD_ID_INVALID")
        if type(fiscal_year_start_month) is not int or not 1 <= fiscal_year_start_month <= 12:
            raise CanonicalReadError("CANONICAL_FISCAL_CALENDAR_INVALID")
        if (not isinstance(period_end_jalali, tuple) or len(period_end_jalali) != 3
                or any(type(part) is not int for part in period_end_jalali)
                or not is_valid_jalali_components(*period_end_jalali)):
            raise CanonicalReadError("CANONICAL_PERIOD_SELECTION_INVALID")
        if any(binding.period_end_jalali != period_end_jalali
               for binding in bindings.values()):
            raise CanonicalReadError("CANONICAL_STAGE6_OUTPUT_PERIOD_MISMATCH")
        if facts is None:
            raise CanonicalReadError("CANONICAL_FACTS_INVALID")
        selected: dict[str, CanonicalFactAtCutoff] = {}
        if any(fact.company_id != company_id for fact in facts):
            raise CanonicalReadError("CANONICAL_COMPANY_MISMATCH")
        periodic_facts = [fact for fact in facts
                          if fact.report_type_id == "PERIODIC_FINANCIAL"]
        for key, binding in bindings.items():
            matches = matching_canonical_facts(
                periodic_facts, binding, period_end=binding.period_end_jalali,
            )
            if len(matches) > 1:
                raise CanonicalReadError("CANONICAL_FACT_AMBIGUOUS")
            if matches:
                selected[key] = matches[0]

        for fact in selected.values():
            if fact.temporal_type == "DURATION":
                validate_periodic_ytd_identity(fact, fiscal_year_start_month)


        # This explicit mapping is the only source of engine keys. No aliases,
        # ratios, unit conversions, or inferred metric identities are introduced.
        data: dict[str, int] = {}
        quality: dict[str, str] = {key: "MISSING" for key in bindings}
        canonical_period_ids: dict[str, int] = {}
        refs: list[ForecastInputRef] = []
        for key, fact in selected.items():
            canonical_period_ids[key] = fact.period_id
            refs.append(ForecastInputRef(
                key, fact.report_version_id, fact.publication_datetime,
                "canonical_financial_facts",
            ))
            if fact.value_integer is None:
                quality[key] = "MISSING"
                continue
            data[key] = fact.value_integer
            quality[key] = (
                "RESTATED" if fact.is_restated else
                "ESTIMATED" if fact.value_state == "ZERO_FALLBACK" else "VALID"
            )

>       return CanonicalKPIInput(
            period_id=period_id,
            period_end_jalali=period_end_jalali,
            financial_data={**data, "quality_statuses": quality},
            quality_statuses=quality,
            canonical_period_ids=canonical_period_ids,
            input_refs=tuple(refs),
        )
E       TypeError: CanonicalKPIInput() takes no arguments

src\kpi\canonical_adapter.py:126: TypeError
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_stage6_adapter.py::test_stage6_uses_exact_explicit_inputs_and_preserves_missing_zero_and_lineage - TypeError: CanonicalKPIInput() takes no arguments
FAILED src/tests/test_canonical_stage6_adapter.py::test_stage6_filters_monthly_facts_and_does_not_guess_dimensions - TypeError: CanonicalKPIInput() takes no arguments
FAILED src/tests/test_canonical_stage6_adapter.py::test_stage6_opt_in_loader_is_bank_only_and_queries_periodic_pit_facts - TypeError: CanonicalKPIInput() takes no arguments
============================================ 3 failed, 42 passed in 9.65s