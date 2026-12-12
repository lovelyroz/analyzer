(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 131 items

src\tests\test_stage7_valuation.py .......................................................................... [ 56%]
..............FF...FFFFFFFFF.FFFF.F.F........FFF.FF......                                                     [100%]

===================================================== FAILURES =====================================================
________________________________________ test_p33_as_of_selection_mechanics ________________________________________

    def test_p33_as_of_selection_mechanics():
        from src.valuation.parameters import resolve_parameter_set_as_of

        registry = _p33_synthetic_registry()
>       assert resolve_parameter_set_as_of(datetime(2026, 1, 1), registry).version_key == "TEST/V2"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1871:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 1, 1, 0, 0)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V1', effective_from=datet...ion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, 0), records=())))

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
_____________________________________ test_p33_as_of_overlap_raises_ambiguity ______________________________________

    def test_p33_as_of_overlap_raises_ambiguity():
        from src.valuation.parameters import ParameterRegistry, ParameterSetVersion, resolve_parameter_set_as_of

        dup = ParameterRegistry(
            versions=(
                ParameterSetVersion(model_version="M", version_key="TEST/A", effective_from=datetime(2025, 1, 1), records=()),
                ParameterSetVersion(model_version="M", version_key="TEST/B", effective_from=datetime(2025, 1, 1), records=()),
            )
        )
>       with pytest.raises(LookupError, match="Ambiguous"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'Ambiguous'
E         Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:1887: AssertionError
________________________ test_p35_as_of_selection_governs_calculation_and_snapshot_matches _________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000023732C9D400>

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

src\tests\test_stage7_valuation.py:1996:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000023732B996A0>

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

src\tests\test_stage7_valuation.py:2037:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
____________________________ test_p35_missing_or_ambiguous_as_of_selection_fails_closed ____________________________

    def test_p35_missing_or_ambiguous_as_of_selection_fails_closed():
        from datetime import datetime as dt

        v1 = _p35_version("TEST/V1", dt(2025, 1, 1))
        # cutoff before every dated version
        with pytest.raises(LookupError):
            _p35_call(parameter_registry=_p35_registry(v1), data_cutoff_datetime=dt(2024, 1, 1))
        # registry supplied with neither an effective cutoff nor an as-of instant:
        # none is inferred (valuation_date is never a substitute)
        with pytest.raises(LookupError, match="as-of instant"):
            _p35_call(
                parameter_registry=_p35_registry(v1),
                forecast_result=_d9_forecast_without_cutoff(),
                valuation_date=dt(2025, 6, 1),
            )
        # as-of requested against the default registry (undated genesis only)
        with pytest.raises(LookupError, match="R8"):
            _p35_call(parameter_as_of=dt(2026, 1, 1))
        # ambiguous effective dates
        dup = _p35_registry(_p35_version("TEST/A", dt(2025, 1, 1)), _p35_version("TEST/B", dt(2025, 1, 1)))
>       with pytest.raises(LookupError, match="Ambiguous"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'Ambiguous'
E         Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2067: AssertionError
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

src\tests\test_stage7_valuation.py:2084:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000023732E6AE40>

    def test_p35_isolation_from_global_mutation_and_snapshot_aliasing(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        import dataclasses

        from src.valuation import parameters as params
        from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

        v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
        kwargs = dict(parameter_registry=_p35_registry(v2), data_cutoff_datetime=datetime(2026, 6, 1))
>       before = _p35_call(**kwargs)
                 ^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2098:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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

src\tests\test_stage7_valuation.py:2132:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
__________________________ test_d9_effective_cutoff_governs_selection_not_valuation_date ___________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000023732E48950>

    def test_d9_effective_cutoff_governs_selection_not_valuation_date(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        registry = _d9_registry()
        # Explicit cutoff 2025-06 selects V1 even though valuation_date is later.
>       early = _p35_call(
            parameter_registry=registry,
            data_cutoff_datetime=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )

src\tests\test_stage7_valuation.py:2172:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
________________________________ test_d9_exact_effective_from_boundary_is_accepted _________________________________

    def test_d9_exact_effective_from_boundary_is_accepted():
        registry = _d9_registry()
>       at_boundary = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 1, 1))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2196:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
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
___________________________________ test_d9_future_effective_version_is_rejected ___________________________________

    def test_d9_future_effective_version_is_rejected():
        future_only = _p35_registry(_p35_version("TEST/FUTURE", datetime(2026, 1, 1)))
        with pytest.raises(LookupError):
            _p35_call(parameter_registry=future_only, data_cutoff_datetime=datetime(2025, 12, 31, 23, 59, 59))
        # A later-effective version never displaces an eligible earlier one.
        registry = _p35_registry(
            _p35_version("TEST/V1", datetime(2025, 1, 1)),
            _p35_version("TEST/FAR_FUTURE", datetime(2027, 1, 1)),
        )
>       result = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2213:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 6, 1, 0, 0, tzinfo=datetime.timezone.utc)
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
_____________________________ test_d9_overlapping_eligible_versions_are_deterministic ______________________________

    def test_d9_overlapping_eligible_versions_are_deterministic():
        dup = _p35_registry(
            _p35_version("TEST/A", datetime(2025, 1, 1)),
            _p35_version("TEST/B", datetime(2025, 1, 1)),
        )
>       with pytest.raises(LookupError, match="Ambiguous"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'Ambiguous'
E         Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2237: AssertionError
_________________________________ test_d9_conflicting_parameter_as_of_is_rejected __________________________________

    def test_d9_conflicting_parameter_as_of_is_rejected():
        registry = _d9_registry()
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(
                parameter_registry=registry,
                parameter_as_of=datetime(2025, 6, 1),
                data_cutoff_datetime=datetime(2026, 1, 1),
            )
        # Conflict with a cutoff inherited from the forecast is rejected as well.
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(parameter_registry=registry, parameter_as_of=datetime(2025, 6, 1))
        # Also when no registry is supplied (default registry path).
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(parameter_as_of=datetime(2025, 6, 1))
        # An identical instant (naive vs UTC-aware) is not a conflict.
>       result = _p35_call(
            parameter_registry=registry,
            parameter_as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )

src\tests\test_stage7_valuation.py:2262:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:100: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
src\valuation\parameters.py:688: in select_parameter_set_for_valuation
    version = resolve_parameter_set_as_of(parameter_as_of, registry)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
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
_____________________ test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully ______________________

    def test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully():
        registry = _d9_registry()
>       result = _p35_call(
            parameter_registry=registry,
            forecast_result=_d9_forecast_without_cutoff(),
            parameter_as_of=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )

src\tests\test_stage7_valuation.py:2276:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
________________________ test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis ________________________

    def test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis():
        legacy = _p35_call()
>       dated = _p35_call(parameter_registry=_d9_registry(), data_cutoff_datetime=datetime(2025, 6, 1))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2292:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
___________________________ test_d9_cutoff_governed_selection_is_deterministic_on_repeat ___________________________

    def test_d9_cutoff_governed_selection_is_deterministic_on_repeat():
        import dataclasses

        registry = _d9_registry()
        payloads = []
        for _ in range(3):
>           result = _p35_call(
                parameter_registry=registry,
                data_cutoff_datetime=datetime(2025, 6, 1),
                valuation_date=datetime(2026, 6, 1),
            )

src\tests\test_stage7_valuation.py:2334:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
_______________________________ test_t4_1_unique_version_keys_still_resolve_exactly ________________________________

    def test_t4_1_unique_version_keys_still_resolve_exactly():
        from src.valuation.parameters import (
            DEFAULT_REGISTRY,
            ParameterRegistry,
            resolve_parameter_set,
            resolve_parameter_set_as_of,
        )

        registry = _p33_synthetic_registry()
        assert resolve_parameter_set("TEST/V1", registry).effective_from == datetime(2025, 1, 1)
        assert resolve_parameter_set("TEST/V2", registry).effective_from == datetime(2026, 1, 1)
        with pytest.raises(KeyError):
            resolve_parameter_set("TEST/V3", registry)
        # Exact match only: keys differing in case are distinct, not duplicates.
        case_registry = ParameterRegistry(
            versions=(
                _p35_version("TEST/V1", datetime(2025, 1, 1)),
                _p35_version("test/v1", datetime(2026, 1, 1)),
            )
        )
        assert resolve_parameter_set("TEST/V1", case_registry).effective_from == datetime(2025, 1, 1)
        assert resolve_parameter_set("test/v1", case_registry).effective_from == datetime(2026, 1, 1)
        # Default and empty registries remain constructible.
        assert [v.version_key for v in DEFAULT_REGISTRY.versions] == ["STAGE7_V1/GENESIS"]
        assert ParameterRegistry(versions=()).versions == ()
>       assert resolve_parameter_set_as_of(datetime(2025, 6, 1), registry).version_key == "TEST/V1"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2424:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 6, 1, 0, 0)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V1', effective_from=datet...ion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, 0), records=())))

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
____________ test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged ____________

    def test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged():
        cutoff = datetime(2026, 6, 1)
>       baseline = _p35_call(
            parameter_registry=_p35_registry(_p35_version("TEST/BASE", datetime(2026, 1, 1))),
            data_cutoff_datetime=cutoff,
        )

src\tests\test_stage7_valuation.py:2610:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
__________________ test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation __________________

    def test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation():
        import itertools

        from src.valuation.parameters import ParameterRegistry, resolve_parameter_set_as_of

        old = _p35_version("TEST/OLD", datetime(2025, 1, 1))
        mid = _p35_version("TEST/MID", datetime(2025, 6, 1))
        new = _p35_version("TEST/NEW", datetime(2026, 1, 1))
        undated = _p35_version("TEST/UNDATED", None)
        expectations = {
            datetime(2025, 3, 1): "TEST/OLD",
            datetime(2025, 6, 1): "TEST/MID",
            datetime(2025, 12, 31): "TEST/MID",
            datetime(2026, 1, 1): "TEST/NEW",
            datetime(2030, 1, 1): "TEST/NEW",
        }
        for ordering in itertools.permutations((old, mid, new, undated)):
            registry = ParameterRegistry(versions=ordering)
            for as_of, key in expectations.items():
>               assert resolve_parameter_set_as_of(as_of, registry).version_key == key
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2651:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 3, 1, 0, 0)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/OLD', effective_from=date...ing precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))))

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
______________ test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order ______________

    def test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order():
        import itertools

        from src.valuation.parameters import ParameterRegistry, resolve_parameter_set_as_of

        older = _p35_version("TEST/OLDER", datetime(2024, 1, 1))
        tie_a = _p35_version("TEST/TIE_A", datetime(2025, 1, 1))
        tie_b = _p35_version("TEST/TIE_B", datetime(2025, 1, 1))
        # Construction succeeds (keys are unique); ambiguity is still raised at resolution.
        for ordering in itertools.permutations((older, tie_a, tie_b)):
            registry = ParameterRegistry(versions=ordering)
>           with pytest.raises(LookupError, match="Ambiguous"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AssertionError: Regex pattern did not match.
E             Expected regex: 'Ambiguous'
E             Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2667: AssertionError
_____________________ test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions ______________________

    def test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions():
        registry = _p35_registry(
            _t4_nested_version("TEST/V1", datetime(2025, 1, 1)),
            _t4_nested_version("TEST/V2", datetime(2026, 1, 1)),
        )
>       early = _p35_call(
            parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1), valuation_date=datetime(2026, 6, 1)
        )

src\tests\test_stage7_valuation.py:2692:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1924: in _p35_call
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
________________________ test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants _________________________

    def test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants():
        from datetime import timedelta

        from src.valuation.parameters import normalize_datetime, resolve_parameter_set_as_of

        # Synthetic TEST/* instant only; this does not assert a real parameter vintage.
        effective_from = datetime(2025, 1, 1, 3, tzinfo=timezone(timedelta(hours=3)))
        as_of = datetime(2025, 1, 1, tzinfo=timezone.utc)
        version = _p35_version("TEST/TZ_EQUIVALENT", effective_from)

        assert normalize_datetime(effective_from) == normalize_datetime(as_of)
>       assert resolve_parameter_set_as_of(as_of, _p35_registry(version)) is version
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2722:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/TZ_EQUIVALENT', effective...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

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
FAILED src/tests/test_stage7_valuation.py::test_p33_as_of_selection_mechanics - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p33_as_of_overlap_raises_ambiguity - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_p35_as_of_selection_governs_calculation_and_snapshot_matches - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_selected_set_governs_alerts_and_scenario_weights - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_missing_or_ambiguous_as_of_selection_fails_closed - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_p35_invalid_parameter_set_raises_without_fallback_to_constants - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_isolation_from_global_mutation_and_snapshot_aliasing - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_repeated_as_of_calculations_are_deterministic - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_effective_cutoff_governs_selection_not_valuation_date - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_exact_effective_from_boundary_is_accepted - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_future_effective_version_is_rejected - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_overlapping_eligible_versions_are_deterministic - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_d9_conflicting_parameter_as_of_is_rejected - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_cutoff_governed_selection_is_deterministic_on_repeat - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_1_unique_version_keys_still_resolve_exactly - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
========================================== 22 failed, 109 passed in 6.33s ==

## بررسی پیگیری — 2026-12-12

این اجرای ثبت‌شده پیش از اصلاح دو آزمون P33 در working tree است؛ بنابراین خروجی قدیمی را نتیجهٔ نسخهٔ جاری تلقی نکنید. دو آزمون P33 اکنون نبود قرارداد شواهد را انتظار دارند. آزمون‌های P35/D9/T4 هنوز برای نسخه‌های تاریخ‌دار `TEST/*` انتخاب موفق می‌خواهند و با guard fail-closed فعلی ناسازگارند.

Root cause: نبود قرارداد approved و traceable برای اثبات اعتبار تاریخی `effective_from`. انتخاب نسخه بر پایهٔ تاریخ fixture یا caller مجاز نیست؛ حذف guard یا افزودن API که نسخهٔ فاقد evidence را وارد محاسبه کند نیز راه‌حل قابل‌قبول نیست. بنابراین Task 029 / S7-T007 همچنان PARTIAL (3/8، 38%) است.

تغییر گستردهٔ پیشنهادی برای تبدیل آزمون‌ها به helper-only یا تزریق selector ساختگی توسط بازبینی خودکار رد شد، چون پوشش سرتاسری و ادعاهای provenance را تضعیف می‌کرد. هیچ‌یک اعمال نشد. آزمون‌های محاسبه، snapshot، immutability و provenance باید با طراحی‌ای مستقل از ادعای انتخاب تاریخی بازآرایی شوند، درحالی‌که مسیر عمومی همچنان fail-closed بماند. نتیجهٔ 22 failed / 109 passed صرفاً گزارش مالک برای اجرای پیش از اصلاح دو آزمون P33 است؛ پس از طراحی مجدد، مالک اجرا کند: `python -m pytest src/tests/test_stage7_valuation.py -q`.


(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py
=============================================== test session starts ================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\winprojects\analyzer
configfile: pytest.ini
collected 131 items

src\tests\test_stage7_valuation.py .......................................................................... [ 56%]
...................FFFFFFFFF.FFFF.F.F........FFF.FF......                                                     [100%]

===================================================== FAILURES =====================================================
________________________ test_p35_as_of_selection_governs_calculation_and_snapshot_matches _________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020B93D2FE60>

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

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020B93D29DF0>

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
____________________________ test_p35_missing_or_ambiguous_as_of_selection_fails_closed ____________________________

    def test_p35_missing_or_ambiguous_as_of_selection_fails_closed():
        from datetime import datetime as dt

        v1 = _p35_version("TEST/V1", dt(2025, 1, 1))
        # cutoff before every dated version
        with pytest.raises(LookupError):
            _p35_call(parameter_registry=_p35_registry(v1), data_cutoff_datetime=dt(2024, 1, 1))
        # registry supplied with neither an effective cutoff nor an as-of instant:
        # none is inferred (valuation_date is never a substitute)
        with pytest.raises(LookupError, match="as-of instant"):
            _p35_call(
                parameter_registry=_p35_registry(v1),
                forecast_result=_d9_forecast_without_cutoff(),
                valuation_date=dt(2025, 6, 1),
            )
        # as-of requested against the default registry (undated genesis only)
        with pytest.raises(LookupError, match="R8"):
            _p35_call(parameter_as_of=dt(2026, 1, 1))
        # ambiguous effective dates
        dup = _p35_registry(_p35_version("TEST/A", dt(2025, 1, 1)), _p35_version("TEST/B", dt(2025, 1, 1)))
>       with pytest.raises(LookupError, match="Ambiguous"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'Ambiguous'
E         Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2068: AssertionError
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

src\tests\test_stage7_valuation.py:2085:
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

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020B93C467E0>

    def test_p35_isolation_from_global_mutation_and_snapshot_aliasing(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        import dataclasses

        from src.valuation import parameters as params
        from src.valuation.parameters import consume_parameter_set, live_genesis_parameter_set

        v2 = _p35_version("TEST/V2", datetime(2026, 1, 1))
        kwargs = dict(parameter_registry=_p35_registry(v2), data_cutoff_datetime=datetime(2026, 6, 1))
>       before = _p35_call(**kwargs)
                 ^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2099:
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

src\tests\test_stage7_valuation.py:2133:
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
__________________________ test_d9_effective_cutoff_governs_selection_not_valuation_date ___________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020B93C930E0>

    def test_d9_effective_cutoff_governs_selection_not_valuation_date(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        registry = _d9_registry()
        # Explicit cutoff 2025-06 selects V1 even though valuation_date is later.
>       early = _p35_call(
            parameter_registry=registry,
            data_cutoff_datetime=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )

src\tests\test_stage7_valuation.py:2173:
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
________________________________ test_d9_exact_effective_from_boundary_is_accepted _________________________________

    def test_d9_exact_effective_from_boundary_is_accepted():
        registry = _d9_registry()
>       at_boundary = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 1, 1))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2197:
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

as_of = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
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
___________________________________ test_d9_future_effective_version_is_rejected ___________________________________

    def test_d9_future_effective_version_is_rejected():
        future_only = _p35_registry(_p35_version("TEST/FUTURE", datetime(2026, 1, 1)))
        with pytest.raises(LookupError):
            _p35_call(parameter_registry=future_only, data_cutoff_datetime=datetime(2025, 12, 31, 23, 59, 59))
        # A later-effective version never displaces an eligible earlier one.
        registry = _p35_registry(
            _p35_version("TEST/V1", datetime(2025, 1, 1)),
            _p35_version("TEST/FAR_FUTURE", datetime(2027, 1, 1)),
        )
>       result = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2214:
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
_____________________________ test_d9_overlapping_eligible_versions_are_deterministic ______________________________

    def test_d9_overlapping_eligible_versions_are_deterministic():
        dup = _p35_registry(
            _p35_version("TEST/A", datetime(2025, 1, 1)),
            _p35_version("TEST/B", datetime(2025, 1, 1)),
        )
>       with pytest.raises(LookupError, match="Ambiguous"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'Ambiguous'
E         Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2238: AssertionError
_________________________________ test_d9_conflicting_parameter_as_of_is_rejected __________________________________

    def test_d9_conflicting_parameter_as_of_is_rejected():
        registry = _d9_registry()
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(
                parameter_registry=registry,
                parameter_as_of=datetime(2025, 6, 1),
                data_cutoff_datetime=datetime(2026, 1, 1),
            )
        # Conflict with a cutoff inherited from the forecast is rejected as well.
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(parameter_registry=registry, parameter_as_of=datetime(2025, 6, 1))
        # Also when no registry is supplied (default registry path).
        with pytest.raises(ValueError, match="conflicts with the effective data cutoff"):
            _p35_call(parameter_as_of=datetime(2025, 6, 1))
        # An identical instant (naive vs UTC-aware) is not a conflict.
>       result = _p35_call(
            parameter_registry=registry,
            parameter_as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )

src\tests\test_stage7_valuation.py:2263:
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

as_of = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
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
_____________________ test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully ______________________

    def test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully():
        registry = _d9_registry()
>       result = _p35_call(
            parameter_registry=registry,
            forecast_result=_d9_forecast_without_cutoff(),
            parameter_as_of=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )

src\tests\test_stage7_valuation.py:2277:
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
________________________ test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis ________________________

    def test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis():
        legacy = _p35_call()
>       dated = _p35_call(parameter_registry=_d9_registry(), data_cutoff_datetime=datetime(2025, 6, 1))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2293:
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
___________________________ test_d9_cutoff_governed_selection_is_deterministic_on_repeat ___________________________

    def test_d9_cutoff_governed_selection_is_deterministic_on_repeat():
        import dataclasses

        registry = _d9_registry()
        payloads = []
        for _ in range(3):
>           result = _p35_call(
                parameter_registry=registry,
                data_cutoff_datetime=datetime(2025, 6, 1),
                valuation_date=datetime(2026, 6, 1),
            )

src\tests\test_stage7_valuation.py:2335:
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
_______________________________ test_t4_1_unique_version_keys_still_resolve_exactly ________________________________

    def test_t4_1_unique_version_keys_still_resolve_exactly():
        from src.valuation.parameters import (
            DEFAULT_REGISTRY,
            ParameterRegistry,
            resolve_parameter_set,
            resolve_parameter_set_as_of,
        )

        registry = _p33_synthetic_registry()
        assert resolve_parameter_set("TEST/V1", registry).effective_from == datetime(2025, 1, 1)
        assert resolve_parameter_set("TEST/V2", registry).effective_from == datetime(2026, 1, 1)
        with pytest.raises(KeyError):
            resolve_parameter_set("TEST/V3", registry)
        # Exact match only: keys differing in case are distinct, not duplicates.
        case_registry = ParameterRegistry(
            versions=(
                _p35_version("TEST/V1", datetime(2025, 1, 1)),
                _p35_version("test/v1", datetime(2026, 1, 1)),
            )
        )
        assert resolve_parameter_set("TEST/V1", case_registry).effective_from == datetime(2025, 1, 1)
        assert resolve_parameter_set("test/v1", case_registry).effective_from == datetime(2026, 1, 1)
        # Default and empty registries remain constructible.
        assert [v.version_key for v in DEFAULT_REGISTRY.versions] == ["STAGE7_V1/GENESIS"]
        assert ParameterRegistry(versions=()).versions == ()
>       assert resolve_parameter_set_as_of(datetime(2025, 6, 1), registry).version_key == "TEST/V1"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2425:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 6, 1, 0, 0)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V1', effective_from=datet...ion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, 0), records=())))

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
____________ test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged ____________

    def test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged():
        cutoff = datetime(2026, 6, 1)
>       baseline = _p35_call(
            parameter_registry=_p35_registry(_p35_version("TEST/BASE", datetime(2026, 1, 1))),
            data_cutoff_datetime=cutoff,
        )

src\tests\test_stage7_valuation.py:2611:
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
__________________ test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation __________________

    def test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation():
        import itertools

        from src.valuation.parameters import ParameterRegistry, resolve_parameter_set_as_of

        old = _p35_version("TEST/OLD", datetime(2025, 1, 1))
        mid = _p35_version("TEST/MID", datetime(2025, 6, 1))
        new = _p35_version("TEST/NEW", datetime(2026, 1, 1))
        undated = _p35_version("TEST/UNDATED", None)
        expectations = {
            datetime(2025, 3, 1): "TEST/OLD",
            datetime(2025, 6, 1): "TEST/MID",
            datetime(2025, 12, 31): "TEST/MID",
            datetime(2026, 1, 1): "TEST/NEW",
            datetime(2030, 1, 1): "TEST/NEW",
        }
        for ordering in itertools.permutations((old, mid, new, undated)):
            registry = ParameterRegistry(versions=ordering)
            for as_of, key in expectations.items():
>               assert resolve_parameter_set_as_of(as_of, registry).version_key == key
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2652:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 3, 1, 0, 0)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/OLD', effective_from=date...ing precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))))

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
______________ test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order ______________

    def test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order():
        import itertools

        from src.valuation.parameters import ParameterRegistry, resolve_parameter_set_as_of

        older = _p35_version("TEST/OLDER", datetime(2024, 1, 1))
        tie_a = _p35_version("TEST/TIE_A", datetime(2025, 1, 1))
        tie_b = _p35_version("TEST/TIE_B", datetime(2025, 1, 1))
        # Construction succeeds (keys are unique); ambiguity is still raised at resolution.
        for ordering in itertools.permutations((older, tie_a, tie_b)):
            registry = ParameterRegistry(versions=ordering)
>           with pytest.raises(LookupError, match="Ambiguous"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           AssertionError: Regex pattern did not match.
E             Expected regex: 'Ambiguous'
E             Actual message: 'Historical parameter selection is disabled: no approved, traceable effective-date evidence contract is available; effective_from alone cannot establish historical validity.'

src\tests\test_stage7_valuation.py:2668: AssertionError
_____________________ test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions ______________________

    def test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions():
        registry = _p35_registry(
            _t4_nested_version("TEST/V1", datetime(2025, 1, 1)),
            _t4_nested_version("TEST/V2", datetime(2026, 1, 1)),
        )
>       early = _p35_call(
            parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1), valuation_date=datetime(2026, 6, 1)
        )

src\tests\test_stage7_valuation.py:2693:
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
________________________ test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants _________________________

    def test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants():
        from datetime import timedelta

        from src.valuation.parameters import normalize_datetime, resolve_parameter_set_as_of

        # Synthetic TEST/* instant only; this does not assert a real parameter vintage.
        effective_from = datetime(2025, 1, 1, 3, tzinfo=timezone(timedelta(hours=3)))
        as_of = datetime(2025, 1, 1, tzinfo=timezone.utc)
        version = _p35_version("TEST/TZ_EQUIVALENT", effective_from)

        assert normalize_datetime(effective_from) == normalize_datetime(as_of)
>       assert resolve_parameter_set_as_of(as_of, _p35_registry(version)) is version
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2723:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

as_of = datetime.datetime(2025, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
registry = ParameterRegistry(versions=(ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/TZ_EQUIVALENT', effective...ng precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).'))),))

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
FAILED src/tests/test_stage7_valuation.py::test_p35_missing_or_ambiguous_as_of_selection_fails_closed - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_p35_invalid_parameter_set_raises_without_fallback_to_constants - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_isolation_from_global_mutation_and_snapshot_aliasing - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_p35_repeated_as_of_calculations_are_deterministic - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_effective_cutoff_governs_selection_not_valuation_date - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_exact_effective_from_boundary_is_accepted - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_future_effective_version_is_rejected - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_overlapping_eligible_versions_are_deterministic - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_d9_conflicting_parameter_as_of_is_rejected - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_without_any_cutoff_caller_supplied_as_of_is_labelled_truthfully - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_d9_cutoff_governed_selection_is_deterministic_on_repeat - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_1_unique_version_keys_still_resolve_exactly - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_as_of_resolution_is_independent_of_tuple_order_for_every_permutation - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_distinct_keys_with_identical_effective_dates_remain_ambiguous_in_every_order - AssertionError: Regex pattern did not match.
FAILED src/tests/test_stage7_valuation.py::test_t4_3_timestamp_governance_unchanged_with_deeply_immutable_versions - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
FAILED src/tests/test_stage7_valuation.py::test_t4_3_as_of_selection_normalizes_equivalent_timezone_instants - src.valuation.parameters.ParameterEffectiveDateEvidenceError: Historical parameter selection is disabled: no app...
========================================== 20 failed, 111 passed in 5.47s =

## نتیجهٔ بررسی — 2026-12-12

این خروجی تازهٔ مالک جایگزین اجرای پیشین 22/109 است. دو آزمون P33 اصلاح شده‌اند؛ 20 شکست باقی‌مانده در P35، D9 و T4 هنوز از فرض انتخاب موفق، تقدم/ابهام یا مرز تاریخی بر اساس effective dateهای ساختگی ناشی می‌شوند. guard عمداً پیش از چنین انتخابی `ParameterEffectiveDateEvidenceError` می‌دهد، چون قرارداد مصوب و قابل‌ردیابی برای اثبات تاریخ وجود ندارد.

قرارداد فعلی اجازه نمی‌دهد resolver برای سبزکردن این آزمون‌ها permissive شود یا به ورودی caller اعتماد کند. مسیر صحیح، اصلاح expectationهای فاقد پشتوانه به fail-closed و نگه‌داشتن آزمون‌های مستقل مصرف پارامتر، محاسبه، snapshot و immutability است. نتیجهٔ فعلی هنوز شکست‌دار است؛ پس از اصلاح و اجرای مجدد مالک، این بخش باید با خروجی واقعی جایگزین شود. فرمان هدفمند: `python -m pytest src/tests/test_stage7_valuation.py -q`.
