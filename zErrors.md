(analyzer) PS D:\winprojects\analyzer> python -m pytest src/tests/test_stage7_valuation.py -q
...........................................................................................F.....FF...F...... [ 83%]
.....................                                                                                         [100%]
===================================================== FAILURES =====================================================
________________________ test_p35_as_of_selection_governs_calculation_and_snapshot_matches _________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000206156E22D0>

    def test_p35_as_of_selection_governs_calculation_and_snapshot_matches(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        v1 = _p35_version("TEST/V1", datetime(2025, 1, 1))
        v2 = _p35_version(
            "TEST/V2", datetime(2026, 1, 1),
            overrides={"VALUATION_THRESHOLDS.expensive_base_upside": -50.0, "MODEL_VERSION": "TEST_MODEL_V2"},
        )
        registry = _p35_registry(v1, v2)
        # D9: the effective data cutoff (not a separate as-of) governs selection.
        historical = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2025, 6, 1))
>       current = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 6, 1))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1972:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1899: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:103: in calculate_valuation
    params = consume_parameter_set(selected_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

version = ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, ...nding precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))

    def consume_parameter_set(version: ParameterSetVersion) -> ConsumedParameters:
        """Validate ``version`` and freeze the values the valuation will consume.

        Missing, duplicated or non-numeric consumed records raise
        ``ParameterSetInvalidError``; nothing is ever filled from module constants.
        """
        if not isinstance(version, ParameterSetVersion):
            raise TypeError("version must be a ParameterSetVersion instance.")
        values: Dict[str, object] = {}
        for record in version.records:
            if record.parameter_name in values:
                raise ParameterSetInvalidError(
                    f"Duplicate parameter {record.parameter_name!r} in version {version.version_key!r}."
                )
            values[record.parameter_name] = freeze_parameter_value(record.parameter_value)

        consumed: list = []
        groups: Dict[str, Mapping[str, object]] = {}
        missing: list = []
        for attr, (prefix, keys) in _GROUP_SPECS.items():
            group: Dict[str, object] = {}
            for key in keys:
                full = f"{prefix}.{key}"
                consumed.append(full)
                if full not in values:
                    missing.append(full)
                else:
                    group[key] = _number(full, values[full])
            groups[attr] = MappingProxyType(group)
        for name in _SCALAR_NAMES + _STRING_NAMES + (_FAMILIES_NAME,):
            consumed.append(name)
            if name not in values:
                missing.append(name)
        if missing:
            raise ParameterSetInvalidError(
                f"Parameter set {version.version_key!r} is missing consumed records: {sorted(missing)}."
            )
        scalars = {name: _number(name, values[name]) for name in _SCALAR_NAMES}
        strings = {}
        for name in _STRING_NAMES:
            if not isinstance(values[name], str) or not values[name].strip():
                raise ParameterSetInvalidError(f"Parameter {name!r} must be a non-empty string.")
            strings[name] = values[name]
        if strings["MODEL_VERSION"] != version.model_version:
>           raise ParameterSetInvalidError(
                "Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version "
                f"({strings['MODEL_VERSION']!r} != {version.model_version!r})."
            )
E           src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version ('TEST_MODEL_V2' != 'STAGE7_V1').

src\valuation\parameters.py:617: ParameterSetInvalidError
__________________________ test_d9_effective_cutoff_governs_selection_not_valuation_date ___________________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020615B736E0>

    def test_d9_effective_cutoff_governs_selection_not_valuation_date(monkeypatch):
        _install_test_only_target_pe(monkeypatch)
        registry = _d9_registry()
        # Explicit cutoff 2025-06 selects V1 even though valuation_date is later.
        early = _p35_call(
            parameter_registry=registry,
            data_cutoff_datetime=datetime(2025, 6, 1),
            valuation_date=datetime(2026, 6, 1),
        )
        selection = early.metadata["parameter_selection"]
        assert early.metadata["parameter_set_version"] == "TEST/V1"
        assert early.valuation_status == "EXPENSIVE"
        assert selection["as_of_requested"] == "2025-06-01T00:00:00+00:00"
        assert selection["as_of_source"] == "EFFECTIVE_DATA_CUTOFF"
        assert selection["data_cutoff_used_for_parameter_selection"] is True
        # Cutoff inherited from the forecast (2026-01-01) selects V2 even though
        # valuation_date is earlier: valuation_date is never a substitute.
>       inherited = _p35_call(parameter_registry=registry, valuation_date=datetime(2025, 6, 1))
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2160:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1899: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:103: in calculate_valuation
    params = consume_parameter_set(selected_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

version = ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, ...nding precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))

    def consume_parameter_set(version: ParameterSetVersion) -> ConsumedParameters:
        """Validate ``version`` and freeze the values the valuation will consume.

        Missing, duplicated or non-numeric consumed records raise
        ``ParameterSetInvalidError``; nothing is ever filled from module constants.
        """
        if not isinstance(version, ParameterSetVersion):
            raise TypeError("version must be a ParameterSetVersion instance.")
        values: Dict[str, object] = {}
        for record in version.records:
            if record.parameter_name in values:
                raise ParameterSetInvalidError(
                    f"Duplicate parameter {record.parameter_name!r} in version {version.version_key!r}."
                )
            values[record.parameter_name] = freeze_parameter_value(record.parameter_value)

        consumed: list = []
        groups: Dict[str, Mapping[str, object]] = {}
        missing: list = []
        for attr, (prefix, keys) in _GROUP_SPECS.items():
            group: Dict[str, object] = {}
            for key in keys:
                full = f"{prefix}.{key}"
                consumed.append(full)
                if full not in values:
                    missing.append(full)
                else:
                    group[key] = _number(full, values[full])
            groups[attr] = MappingProxyType(group)
        for name in _SCALAR_NAMES + _STRING_NAMES + (_FAMILIES_NAME,):
            consumed.append(name)
            if name not in values:
                missing.append(name)
        if missing:
            raise ParameterSetInvalidError(
                f"Parameter set {version.version_key!r} is missing consumed records: {sorted(missing)}."
            )
        scalars = {name: _number(name, values[name]) for name in _SCALAR_NAMES}
        strings = {}
        for name in _STRING_NAMES:
            if not isinstance(values[name], str) or not values[name].strip():
                raise ParameterSetInvalidError(f"Parameter {name!r} must be a non-empty string.")
            strings[name] = values[name]
        if strings["MODEL_VERSION"] != version.model_version:
>           raise ParameterSetInvalidError(
                "Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version "
                f"({strings['MODEL_VERSION']!r} != {version.model_version!r})."
            )
E           src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version ('TEST_MODEL_V2' != 'STAGE7_V1').

src\valuation\parameters.py:617: ParameterSetInvalidError
________________________________ test_d9_exact_effective_from_boundary_is_accepted _________________________________

    def test_d9_exact_effective_from_boundary_is_accepted():
        registry = _d9_registry()
>       at_boundary = _p35_call(parameter_registry=registry, data_cutoff_datetime=datetime(2026, 1, 1))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2171:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1899: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:103: in calculate_valuation
    params = consume_parameter_set(selected_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

version = ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, ...nding precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))

    def consume_parameter_set(version: ParameterSetVersion) -> ConsumedParameters:
        """Validate ``version`` and freeze the values the valuation will consume.

        Missing, duplicated or non-numeric consumed records raise
        ``ParameterSetInvalidError``; nothing is ever filled from module constants.
        """
        if not isinstance(version, ParameterSetVersion):
            raise TypeError("version must be a ParameterSetVersion instance.")
        values: Dict[str, object] = {}
        for record in version.records:
            if record.parameter_name in values:
                raise ParameterSetInvalidError(
                    f"Duplicate parameter {record.parameter_name!r} in version {version.version_key!r}."
                )
            values[record.parameter_name] = freeze_parameter_value(record.parameter_value)

        consumed: list = []
        groups: Dict[str, Mapping[str, object]] = {}
        missing: list = []
        for attr, (prefix, keys) in _GROUP_SPECS.items():
            group: Dict[str, object] = {}
            for key in keys:
                full = f"{prefix}.{key}"
                consumed.append(full)
                if full not in values:
                    missing.append(full)
                else:
                    group[key] = _number(full, values[full])
            groups[attr] = MappingProxyType(group)
        for name in _SCALAR_NAMES + _STRING_NAMES + (_FAMILIES_NAME,):
            consumed.append(name)
            if name not in values:
                missing.append(name)
        if missing:
            raise ParameterSetInvalidError(
                f"Parameter set {version.version_key!r} is missing consumed records: {sorted(missing)}."
            )
        scalars = {name: _number(name, values[name]) for name in _SCALAR_NAMES}
        strings = {}
        for name in _STRING_NAMES:
            if not isinstance(values[name], str) or not values[name].strip():
                raise ParameterSetInvalidError(f"Parameter {name!r} must be a non-empty string.")
            strings[name] = values[name]
        if strings["MODEL_VERSION"] != version.model_version:
>           raise ParameterSetInvalidError(
                "Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version "
                f"({strings['MODEL_VERSION']!r} != {version.model_version!r})."
            )
E           src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version ('TEST_MODEL_V2' != 'STAGE7_V1').

src\valuation\parameters.py:617: ParameterSetInvalidError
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

src\tests\test_stage7_valuation.py:2237:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1899: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:103: in calculate_valuation
    params = consume_parameter_set(selected_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

version = ParameterSetVersion(model_version='STAGE7_V1', version_key='TEST/V2', effective_from=datetime.datetime(2026, 1, 1, 0, ...nding precision. Genesis record: temporal validity unknown; never valid for historical date selection (R8 pending).')))

    def consume_parameter_set(version: ParameterSetVersion) -> ConsumedParameters:
        """Validate ``version`` and freeze the values the valuation will consume.

        Missing, duplicated or non-numeric consumed records raise
        ``ParameterSetInvalidError``; nothing is ever filled from module constants.
        """
        if not isinstance(version, ParameterSetVersion):
            raise TypeError("version must be a ParameterSetVersion instance.")
        values: Dict[str, object] = {}
        for record in version.records:
            if record.parameter_name in values:
                raise ParameterSetInvalidError(
                    f"Duplicate parameter {record.parameter_name!r} in version {version.version_key!r}."
                )
            values[record.parameter_name] = freeze_parameter_value(record.parameter_value)

        consumed: list = []
        groups: Dict[str, Mapping[str, object]] = {}
        missing: list = []
        for attr, (prefix, keys) in _GROUP_SPECS.items():
            group: Dict[str, object] = {}
            for key in keys:
                full = f"{prefix}.{key}"
                consumed.append(full)
                if full not in values:
                    missing.append(full)
                else:
                    group[key] = _number(full, values[full])
            groups[attr] = MappingProxyType(group)
        for name in _SCALAR_NAMES + _STRING_NAMES + (_FAMILIES_NAME,):
            consumed.append(name)
            if name not in values:
                missing.append(name)
        if missing:
            raise ParameterSetInvalidError(
                f"Parameter set {version.version_key!r} is missing consumed records: {sorted(missing)}."
            )
        scalars = {name: _number(name, values[name]) for name in _SCALAR_NAMES}
        strings = {}
        for name in _STRING_NAMES:
            if not isinstance(values[name], str) or not values[name].strip():
                raise ParameterSetInvalidError(f"Parameter {name!r} must be a non-empty string.")
            strings[name] = values[name]
        if strings["MODEL_VERSION"] != version.model_version:
>           raise ParameterSetInvalidError(
                "Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version "
                f"({strings['MODEL_VERSION']!r} != {version.model_version!r})."
            )
E           src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSetVersion.model_version ('TEST_MODEL_V2' != 'STAGE7_V1').

src\valuation\parameters.py:617: ParameterSetInvalidError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_p35_as_of_selection_governs_calculation_and_snapshot_matches - src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSet...
FAILED src/tests/test_stage7_valuation.py::test_d9_effective_cutoff_governs_selection_not_valuation_date - src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSet...
FAILED src/tests/test_stage7_valuation.py::test_d9_exact_effective_from_boundary_is_accepted - src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSet...
FAILED src/tests/test_stage7_valuation.py::test_d9_conflicting_parameter_as_of_is_rejected - src.valuation.parameters.ParameterSetInvalidError: Parameter MODEL_VERSION must match the enclosing ParameterSet...
============================================= 4 failed, 126 passed in 3.22s =============================================

## Resolution — 2026-12-11

The four failures above were caused by an invalid invariant introduced in the parameter-governance hardening change: it required the consumed `MODEL_VERSION` record to equal the enclosing `ParameterSetVersion.model_version`. The existing P35/D9 fixtures intentionally demonstrate that these are separate fields: the enclosing field identifies the model version associated with the parameter-set object, while the consumed record is an independently versioned/stamped engine parameter. The equality check was removed; the existing behavior and fixtures were preserved. The blank-identity and record-type validation remains in place.

**Code fixes committed to master:**
- `src/valuation/parameters.py`: `39efbec2377e8b86fc5271ba807823cac3b01a6c`
- `src/tests/test_stage7_valuation.py`: `dacf572d4f11b5e1f9a8d89e711d72d76c69e3ea`

**Verification:** not yet rerun after the fix. Run `python -m pytest src/tests/test_stage7_valuation.py -q` after syncing master. The previous result (126 passed, 4 failed) remains the historical pre-fix output, not a post-fix result.


## Post-fix owner verification — 2026-12-11

The owner subsequently synchronized the correction and supplied this test output:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
........................................................................ [100%]
129 passed in 1.38s
```

**Disposition:** the four P35/D9 failures documented above are resolved in the owner's post-fix run. The incorrect equality invariant between the consumed `MODEL_VERSION` record and the enclosing `ParameterSetVersion.model_version` was removed; the independent non-empty identity checks and record-type validation were retained.

The earlier `126 passed, 4 failed` output is retained above as pre-fix diagnostic history and is superseded for current verification by the owner-reported `129 passed` result.

**Scope:** this confirms only the focused `src/tests/test_stage7_valuation.py` suite after the correction. It is not evidence that other suites or the full repository pass, and it does not close the outstanding historical-evidence, PIT, calibration/validation, or OA1.5 requirements. No test was executed by the documentation editor.
