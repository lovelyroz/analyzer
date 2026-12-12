(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 131 items

src\tests\test_stage7_valuation.py .......................................................................... [ 56%]
...................FF.FFF......F.............F...........                                                     [100%]

===================================================== FAILURES =====================================================
________________________ test_p35_as_of_selection_governs_calculation_and_snapshot_matches _________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DDA674E690>

    def test_p35_as_of_selection_governs_calculation_and_snapshot_matches(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
        v2 = _p35_version(
            "TEST/V2", datetime(2026, 1, 1),
            overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0, "MODEL_VERSION": "TEST_MODEL_V2"},
        )
        registry = _p35_registry(v1, v2)
        # D9: the effective data cutoff (not a separate as-of) governs selection.
>       historical = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1997:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V1', effective_from=datet...ing precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
____________________________ test_p35_selected_set_governs_alerts_and_scenario_weights _____________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DDA671A600>

    def test_p35_selected_set_governs_alerts_and_scenario_weights(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        from datetime import datetime as dt

        kwargs = dict(
            forecast_result=make_forecast(),
            forecast_reliability_score=50.0,
        )
        default = _p35_call(**kwargs)
        assert default.target_pe_source == "TEST_ONLY_TARGET_PE"
        assert "LOW_FORECAST_RELIABILITY" not in default.valuation_risk_flags
        v2 = _p35_version(
            "TEST/V2", dt(2026, 1, 1),
            overrides={
                "ALERT_THRESHOLDS.low_forecast_reliability": 60.0,
                "SCENARIO_WEIGHTS.bear": 0.5, "SCENARIO_WEIGHTS.base": 0.3, "SCENARIO_WEIGHTS.bull": 0.2,
            },
        )
>       selected = _p35_call(parameter_registry=_p35_registry(v2), data_cutoff_datetime=dt(2026, 6, 1), **kwargs)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2038:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datet...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
_______________________ test_p35_invalid_parameter_set_raises_without_fallback_to_constants ________________________

    def test_p35_invalid_parameter_set_raises_without_fallback_to_constants():
        from datetime import datetime as dt
        from src.valuation.parameters import ParameterSetInvalidError

        when = dt(2026, 6, 1)
        cases = (
            _p35_version("TEST/MISSING", dt(2026, 1, 1), drop=("MIN_INDUSTRY_PEERS",)),
            _p35_version("TEST/NAN", dt(2026, 1, 1), overrides={"RISK_THRESHOLDS.high_bear_downside": float("nan")}),
            _p35_version("TEST/BOOL", dt(2026, 1, 1), overrides={"SENSITIVITY_PERTURBATION": True}),
            _p35_version("TEST/DUP", dt(2026, 1, 1), duplicate="MIN_INDUSTRY_PEERS"),
        )
        for version in cases:
            with pytest.raises(ParameterSetInvalidError):
>               _p35_call(parameter_registry=_p35_registry(version), data_cutoff_datetime=when)

src\tests\test_stage7_valuation.py:2087:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/MISSING', effective_from=...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
__________________________ test_p35_isolation_from_global_mutation_and_snapshot_aliasing ___________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001DDA68A32F0>

    def test_p35_isolation_from_global_mutation_and_snapshot_aliasing(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        import dataclasses

        from src.valuation import parameters as params
        from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

        v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
        kwargs = dict(parameter_registry=_p35_registry(v2), data_cutoff_datetime=datetime(2026, 6, 1))
>       before = _p35_call(**kwargs)
                 ^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2101:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datet...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
______________________________ test_p35_repeated_as_of_calculations_are_deterministic ______________________________

    def test_p35_repeated_as_of_calculations_are_deterministic():
        import dataclasses

        registry = _p35_registry(_p35_version("TEST/V1", datetime(2025, 1, 1)))
        runs = []
        for _ in range(3):
>           result = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2135:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V1', effective_from=datet...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
_____________________ test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully ______________________

    def test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully():
        from src.valuation.parameters import ParameterEffectiveDateEvidenceError

        registry = _d9_registry()
        caller_as_of = datetime(2025, 6, 1)
        governing, source = ValuationEngine._resolve_parameter_governing_timestamp(registry, caller_as_of, None)
>       assert governing == datetime(2025, 6, 1)
E       assert datetime.datetime(2025, 6, 1, 0, 0, tzinfo=datetime.timezone.utc) == datetime.datetime(2025, 6, 1, 0, 0)
E        +  where datetime.datetime(2025, 6, 1, 0, 0) = datetime(2025, 6, 1)

src\tests\test_stage7_valuation.py:2286: AssertionError
____________ test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged ____________

    def test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged():
        cutoff = datetime(2026, 6, 1)
>       baseline = _p35_call(
            parameter_registry=_p35_registry(_p35_version("TEST/BASE", datetime(2026, 1, 1))),
            data_cutoff_datetime=cutoff,
        )

src\tests\test_stage7_valuation.py:2612:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1925: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/BASE', effective_from=dat...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

    def resolve_parameter_set_as_of(
        as_of: Optional[datetime],
        registry: ParameterRegistry = DEFAULT_REGISTRY,
    ) -> ParameterSetVersion:
        """Select the parameter version effective at ``as_of`` — deterministically.

        No approved evidence schema currently exists for validating effective
        dates. Therefore any dated candidate fails closed; ``effective_from`` by
        itself is not proof of historical validity. Undated records (including
        Genesis) never stand in for history. ``as_of=None`` also raises because
        selection without an explicit instant is undefined.
        """
        if as_of is None:
            raise LookupError(
                "Stage 7 parameter as-of selection requires an as-of instant; "
                "refusing to guess one."
            )
        moment = normalize_datetime(as_of)
        dated = [version for version in registry.versions if version.effective_from is not None]
        if dated:
>           raise ParameterEffectiveDateEvidenceError(
                "Historical parameter selection is disabled: no approved, traceable "
                "effective-date evidence contract is available; effective_from alone "
                "cannot establish historical validity."
            )
E           src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.

src\valuation\parameters.py:447: ParameterEffectiveDateEvidenceError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_p35_as_of_selection_governs_calculation_and_snapshot_matches - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_selected_set_governs_alerts_and_scenario_weights - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_invalid_parameter_set_raises_without_fallback_to_constants - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_isolation_from_global_mutation_and_snapshot_aliasing - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_repeated_as_of_calculations_are_deterministic - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully - assert datetime.datetime(2025, 6, 1, 0, 0, tzinfo=datetime.timezone.utc) == datetime.datetime(2025, 6, 1, 0, 0)
FAILED src/tests/test_stage7_valuation.py::test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
========================================== 7 failed, 124 passed in 3.02s ===

## نتیجهٔ بررسی — 2026-12-12

این خروجی تازهٔ مالک جایگزین اجرای پیشین 22/109 است. دو آزمون P33 اصلاح شده‌اند؛ 20 شکست باقی‌مانده در P35، D9 و T4 هنوز از فرض انتخاب موفق، تقدم/ابهام یا مرز تاریخی بر اساس effective dateهای ساختگی ناشی می‌شوند. guard عمداً پیش از چنین انتخابی `ParameterEffectiveDateEvidenceError` می‌دهد، چون قرارداد مصوب و قابل‌ردیابی برای اثبات تاریخ وجود ندارد.

قرارداد فعلی اجازه نمی‌دهد resolver برای سبزکردن این آزمون‌ها permissive شود یا به ورودی caller اعتماد کند. مسیر صحیح، اصلاح expectationهای فاقد پشتوانه به fail-closed و نگه‌داشتن آزمون‌های مستقل مصرف پارامتر، محاسبه، snapshot و immutability است. نتیجهٔ فعلی هنوز شکست‌دار است؛ پس از اصلاح و اجرای مجدد مالک، این بخش باید با خروجی واقعی جایگزین شود. فرمان هدفمند: `python -m pytest src/tests/test_stage7_valuation.py -q`.
