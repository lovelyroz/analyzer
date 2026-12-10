    def test_p3_nonfinite_scores_fall_back_to_defaults():
        engine = ValuationEngine()
        nan = float("nan")
>       guarded = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=nan, historical_pe_values=[7.0],
            probability_confidence=nan, data_quality_score=nan,
        )

src\tests\test_stage7_valuation.py:752:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________ test_p3_flip_dependence_alerts_remain_explicitly_unresolved ____________________________

    def test_p3_flip_dependence_alerts_remain_explicitly_unresolved():
        engine = ValuationEngine()
>       flip_base = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(150.0, 150.0, 250.0), historical_pe_values=[7.0],
        )

src\tests\test_stage7_valuation.py:768:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p4_peer_count_below_minimum_falls_back ____________________________________

    def test_p4_peer_count_below_minimum_falls_back():
        engine = ValuationEngine()
>       result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
            industry_forward_pe_values=[6.0] * 7,
        )

src\tests\test_stage7_valuation.py:786:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_______________________________ test_p4_peer_count_at_minimum_is_informational_only ________________________________

    def test_p4_peer_count_at_minimum_is_informational_only():
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=[6.0] * 8,
        )

src\tests\test_stage7_valuation.py:798:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
______________________________ test_p4_peer_count_above_minimum_and_median_provenance ______________________________

    def test_p4_peer_count_above_minimum_and_median_provenance():
        values = [5.0, 6.0, 6.0, 7.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=values,
        )

src\tests\test_stage7_valuation.py:810:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________________ test_p4_peer_count_filters_invalid_values _____________________________________

    def test_p4_peer_count_filters_invalid_values():
        import math

        engine = ValuationEngine()
        polluted = [6.0] * 8 + [float("nan"), float("inf"), -float("inf"), None, 0.0, -3.0]
>       result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=polluted,
        )

src\tests\test_stage7_valuation.py:827:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p4_peer_count_empty_data_reports_zero_and_falls_back _____________________________

    def test_p4_peer_count_empty_data_reports_zero_and_falls_back():
        engine = ValuationEngine()
        for peers in (None, [], [None, float("nan"), 0.0, -1.0]):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                historical_pe_values=[7.0],
                industry_forward_pe_values=peers,
            )

src\tests\test_stage7_valuation.py:842:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________________ test_p4_industry_ttm_is_informational_only ____________________________________

    def test_p4_industry_ttm_is_informational_only():
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            industry_forward_pe_values=[6.0] * 7,
            industry_ttm_pe_values=[5.0, 6.0, 7.0],
        )

src\tests\test_stage7_valuation.py:853:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p5_nonfinite_price_yields_null_outputs ____________________________________

    def test_p5_nonfinite_price_yields_null_outputs():
        engine = ValuationEngine()
        for price in (float("nan"), float("inf"), -float("inf"), None):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", price, make_forecast(),
                historical_pe_values=[7.0],
            )

src\tests\test_stage7_valuation.py:898:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
__________________________________ test_p5_missing_eps_is_not_applicable_not_zero __________________________________

    def test_p5_missing_eps_is_not_applicable_not_zero():
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(None, None, None), historical_pe_values=[7.0],
        )

src\tests\test_stage7_valuation.py:913:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p5_nonfinite_reliability_echo_sanitized ___________________________________

    def test_p5_nonfinite_reliability_echo_sanitized():
        engine = ValuationEngine()
        for bad in (float("nan"), float("inf"), -float("inf")):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                forecast_reliability_score=bad, historical_pe_values=[7.0],
            )

src\tests\test_stage7_valuation.py:930:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_______________________________ test_p5_nonfinite_probability_confidence_echo_finite _______________________________

    def test_p5_nonfinite_probability_confidence_echo_finite():
        engine = ValuationEngine()
        for bad in (float("nan"), float("inf"), -float("inf"), None):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                historical_pe_values=[7.0], probability_confidence=bad,
            )

src\tests\test_stage7_valuation.py:953:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p5_missing_data_quality_does_not_crash ____________________________________

    def test_p5_missing_data_quality_does_not_crash():
        engine = ValuationEngine()
        for quality, expected in ((None, 100.0), (float("nan"), 100.0), (150.0, 100.0), (-20.0, 0.0)):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                historical_pe_values=[7.0], data_quality_score=quality,
            )

src\tests\test_stage7_valuation.py:974:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
______________________________ test_p5_numeric_values_outside_float_range_are_guarded ______________________________

    def test_p5_numeric_values_outside_float_range_are_guarded():
        engine = ValuationEngine()
        outside_float_range = 10 ** 10000

>       bad_price = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", outside_float_range, make_forecast(),
            historical_pe_values=[7.0],
        )

src\tests\test_stage7_valuation.py:995:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
__________________________________ test_p5_nonfinite_multiple_adjustment_rejected __________________________________

    def test_p5_nonfinite_multiple_adjustment_rejected():
        import pytest as _pytest

        engine = ValuationEngine()
        for bad in (float("nan"), float("inf"), -float("inf")):
            with _pytest.raises(ValueError, match="finite|bound"):
>               engine.calculate_valuation(
                    1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                    historical_pe_values=[7.0],
                    scenario_pe_adjustments={"bull": bad},
                    scenario_pe_rationales={"bull": "Probe of non-finite input handling."},
                )

src\tests\test_stage7_valuation.py:1027:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________________ test_p5_nan_probability_evidence_rejected _____________________________________

    def test_p5_nan_probability_evidence_rejected():
        import pytest as _pytest

        with _pytest.raises(ValueError, match="must be in"):
>           ValuationEngine().calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
                historical_pe_values=[7.0],
                probability_evidence={"FUNDAMENTAL_DIRECTION": {"bear": float("nan"), "base": 0.5, "bull": 0.5}},
            )

src\tests\test_stage7_valuation.py:1039:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________________ test_p5_datetime_echoes_normalized_to_utc _____________________________________

    def test_p5_datetime_echoes_normalized_to_utc():
        from datetime import datetime, timedelta, timezone

        engine = ValuationEngine()
        naive = datetime(2026, 3, 15, 12, 0, 0)
        aware = datetime(2026, 3, 15, 12, 0, 0, tzinfo=timezone(timedelta(hours=3, minutes=30)))
        kwargs = dict(
            company_id=1, period_id=101, industry_code="PETROCHEMICAL",
            current_price=1000.0, forecast_result=make_forecast(),
            historical_pe_values=[7.0], valuation_date=naive,
            market_price_date=aware, data_cutoff_datetime=naive,
        )
>       result = engine.calculate_valuation(**kwargs)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1058:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p5_default_cutoff_inherits_forecast_cutoff_normalized ____________________________

    def test_p5_default_cutoff_inherits_forecast_cutoff_normalized():
        from datetime import datetime, timezone

>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
        )

src\tests\test_stage7_valuation.py:1073:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_______________________________ test_p5_undated_benchmark_series_carry_no_provenance _______________________________

    def test_p5_undated_benchmark_series_carry_no_provenance():
        from datetime import datetime

        # Stage 7 V1 benchmark inputs are plain floats: no observation dates,
        # publication timestamps, report versions, or per-value cutoff metadata
        # cross the boundary. The engine records medians and the forward-only
        # peer count plus a passthrough cutoff; it cannot verify PIT validity
        # of the series itself. valuation_date/market_price_date are echoed,
        # never cross-checked against the cutoff (reported contract limitation).
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[6.5, 7.0, 8.0],
            industry_forward_pe_values=[6.0] * 8,
            valuation_date=datetime(2026, 6, 1),
            market_price_date=datetime(2026, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )

src\tests\test_stage7_valuation.py:1089:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p6_production_path_real_stage5_forecast ___________________________________

    def test_p6_production_path_real_stage5_forecast():
        import math

        from src.forecast.schema import CompanyForecastResult

        forecast = _p6_production_forecast()
        assert isinstance(forecast, CompanyForecastResult)
        eps_values = (
            forecast.scenario_forecasts.bear.eps,
            forecast.scenario_forecasts.base.eps,
            forecast.scenario_forecasts.bull.eps,
        )
        assert all(v is not None and math.isfinite(v) and v > 0 for v in eps_values)
>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, forecast,
            historical_pe_values=[6.5, 7.0, 8.0],
            forecast_reliability_score=80.0,
        )

src\tests\test_stage7_valuation.py:1153:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_______________________________________ test_p6_cutoff_pit_limitation_pinned _______________________________________

    def test_p6_cutoff_pit_limitation_pinned():
        # V1 limitation re-asserted (P5 blocker stands): a valuation_date later
        # than data_cutoff_datetime is accepted without rejection or flag.
        # This pins the strongest valid boundary; genuine cross-validation
        # needs the contract decision recorded in the P5 report.
        from datetime import datetime

        engine = ValuationEngine()
>       late = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            historical_pe_values=[7.0],
            valuation_date=datetime(2026, 6, 1),
            market_price_date=datetime(2026, 6, 1),
            data_cutoff_datetime=datetime(2026, 1, 1),
        )

src\tests\test_stage7_valuation.py:1176:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
__________________________________ test_p6_missing_benchmarks_yield_guarded_nulls __________________________________

    def test_p6_missing_benchmarks_yield_guarded_nulls():
        import math

>       result = ValuationEngine().calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
        )

src\tests\test_stage7_valuation.py:1190:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________ test_p6_scenario_ordering_flag_and_probability_normalization ___________________________

    def test_p6_scenario_ordering_flag_and_probability_normalization():
        import math

        engine = ValuationEngine()
>       inverted = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0,
            make_forecast(300.0, 180.0, 100.0), historical_pe_values=[7.0],
        )

src\tests\test_stage7_valuation.py:1211:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_______________________________ test_p6_invalid_eps_variants_never_fabricate_values ________________________________

    def test_p6_invalid_eps_variants_never_fabricate_values():
        import math

        engine = ValuationEngine()
        for bear, base, bull in (
            (0.0, -5.0, 0.0),
            (float("nan"), float("nan"), float("nan")),
            (None, None, None),
        ):
>           result = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0,
                make_forecast(bear, base, bull), historical_pe_values=[7.0],
            )

src\tests\test_stage7_valuation.py:1246:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
__________________________________ test_p6_repeat_runs_identical_on_full_contract __________________________________

    def test_p6_repeat_runs_identical_on_full_contract():
        import dataclasses

        engine = ValuationEngine()
        kwargs = dict(
            company_id=1, period_id=101, industry_code="PETROCHEMICAL",
            current_price=1000.0, forecast_result=make_forecast(),
            forecast_reliability_score=70.0, historical_pe_values=[6.5, 7.0, 8.0],
            industry_forward_pe_values=[6.0] * 8, probability_confidence=60.0,
            data_quality_score=80.0,
            scenario_pe_adjustments={"bear": -0.10, "base": 0.0, "bull": 0.10},
            scenario_pe_rationales={
                "bear": "Higher earnings and discount-rate risk reduces justified multiple.",
                "base": "Historical median is the neutral benchmark.",
                "bull": "Improved sustainable earnings quality supports a modest multiple premium.",
            },
        )
>       first = dataclasses.asdict(engine.calculate_valuation(**kwargs))
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1283:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________________________ test_p6_regression_prior_behavior_preserved ____________________________________

    def test_p6_regression_prior_behavior_preserved():
        engine = ValuationEngine()
>       base_case = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )

src\tests\test_stage7_valuation.py:1293:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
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
>       golden = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )

src\tests\test_stage7_valuation.py:1335:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
______________________________ test_p10_expensive_threshold_consumed_from_parameters _______________________________

    def test_p10_expensive_threshold_consumed_from_parameters():
        from src.valuation import parameters as valuation_parameters

        engine = ValuationEngine()
        original = valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"]
        try:
            valuation_parameters.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
>           relaxed = engine.calculate_valuation(
                1, 101, "PETROCHEMICAL", 1000.0, make_forecast(70.0, 140.0, 150.0),
                forecast_reliability_score=85.0, historical_pe_values=[7.0],
            )

src\tests\test_stage7_valuation.py:1379:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p12_calculation_timestamp_utc_aware_and_deterministic ____________________________

    def test_p12_calculation_timestamp_utc_aware_and_deterministic():
        import dataclasses

        engine = ValuationEngine()
>       result = engine.calculate_valuation(
            1, 101, "PETROCHEMICAL", 1000.0, make_forecast(),
            forecast_reliability_score=85.0, historical_pe_values=[6.5, 7.0, 8.0],
            probability_confidence=90.0,
        )

src\tests\test_stage7_valuation.py:1400:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p32_input_refs_before_cutoff_leave_results_unchanged _____________________________

    def test_p32_input_refs_before_cutoff_leave_results_unchanged():
        import dataclasses

        engine = ValuationEngine()
>       plain = engine.calculate_valuation(**_p32_kwargs())
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1474:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p32_input_ref_after_cutoff_rejected_on_valuation_path ____________________________

    def test_p32_input_ref_after_cutoff_rejected_on_valuation_path():
        engine = ValuationEngine()
        with pytest.raises(ValueError, match="after the"):
>           engine.calculate_valuation(
                **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2026, 3, 1))])
            )

src\tests\test_stage7_valuation.py:1490:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
__________________________________ test_p32_input_ref_at_cutoff_boundary_accepted __________________________________

    def test_p32_input_ref_at_cutoff_boundary_accepted():
        engine = ValuationEngine()
>       result = engine.calculate_valuation(
            **_p32_kwargs(forecast_input_refs=[_p32_ref(datetime(2026, 1, 1))])
        )

src\tests\test_stage7_valuation.py:1497:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_____________________________________ test_p32_input_ref_missing_date_rejected _____________________________________

    def test_p32_input_ref_missing_date_rejected():
        engine = ValuationEngine()
        with pytest.raises(ValueError, match="without"):
>           engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=[_p32_ref(None)]))

src\tests\test_stage7_valuation.py:1507:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_________________________________ test_p32_input_refs_absent_preserves_legacy_path _________________________________

    def test_p32_input_refs_absent_preserves_legacy_path():
        engine = ValuationEngine()
>       result = engine.calculate_valuation(**_p32_kwargs(forecast_input_refs=None))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1512:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_____________________ test_p53_embedded_forecast_input_ref_at_cutoff_is_enforced_and_accepted ______________________

    def test_p53_embedded_forecast_input_ref_at_cutoff_is_enforced_and_accepted():
        forecast = _p53_stage5_forecast([ForecastInputRef(
            fact_key="seasonal_baseline_revenue",
            report_version_id=7,
            available_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
            source="CODAL",
        )])
        assert forecast.assumptions["input_refs"][0]["fact_key"] == "seasonal_baseline_revenue"

>       result = ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_result=forecast)
        )

src\tests\test_stage7_valuation.py:1526:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________________ test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7 ________________________

    def test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7():
        forecast = _p53_stage5_forecast([ForecastInputRef(
            fact_key="seasonal_baseline_revenue",
            report_version_id=7,
            available_at=datetime(2026, 1, 2, tzinfo=timezone.utc),
            source="CODAL",
        )])
        assert forecast.assumptions["pit_dropped_values"] == ["seasonal_baseline_revenue"]
        assert forecast.assumptions["input_refs"] == []
        assert forecast.assumptions["__input_refs"][0].available_at == datetime(
            2026, 1, 2, tzinfo=timezone.utc
        )

        # Stage 5 already removed the late value before producing EPS. Stage 7 must
        # value that guarded forecast, not reject its audit-only dropped ref.
>       result = ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_result=forecast)
        )

src\tests\test_stage7_valuation.py:1558:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
______________________ test_p53_embedded_forecast_input_ref_without_availability_is_rejected _______________________

    def test_p53_embedded_forecast_input_ref_without_availability_is_rejected():
        forecast = _p53_stage5_forecast([ForecastInputRef(
            fact_key="seasonal_baseline_revenue",
            report_version_id=7,
            available_at=None,
            source="CODAL",
        )])
        assert forecast.assumptions["input_refs"][0]["available_at"] is None

        with pytest.raises(ValueError, match="without"):
>           ValuationEngine().calculate_valuation(**_p32_kwargs(forecast_result=forecast))

src\tests\test_stage7_valuation.py:1574:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_____________________ test_p53_explicit_empty_refs_do_not_bypass_embedded_forecast_provenance ______________________

    def test_p53_explicit_empty_refs_do_not_bypass_embedded_forecast_provenance():
        forecast = _p53_stage5_forecast([ForecastInputRef(
            fact_key="seasonal_baseline_revenue",
            report_version_id=7,
            available_at=None,
            source="CODAL",
        )])

        with pytest.raises(ValueError, match="without"):
>           ValuationEngine().calculate_valuation(
                **_p32_kwargs(forecast_result=forecast, forecast_input_refs=[])
            )

src\tests\test_stage7_valuation.py:1586:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________________ test_p53_stage5_forecast_without_provenance_preserves_legacy_path _________________________

    def test_p53_stage5_forecast_without_provenance_preserves_legacy_path():
        forecast = _p53_stage5_forecast()
        assert forecast.assumptions["input_refs"] == []
        assert forecast.assumptions["undeclared_mandatory_inputs"]

>       result = ValuationEngine().calculate_valuation(
            **_p32_kwargs(forecast_result=forecast)
        )

src\tests\test_stage7_valuation.py:1596:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_____________________________________ test_p33_result_carries_parameter_audit ______________________________________

    def test_p33_result_carries_parameter_audit():
        import dataclasses

        engine = ValuationEngine()
        kwargs = dict(
            company_id=1,
            period_id=101,
            industry_code="PETROCHEMICAL",
            current_price=1000.0,
            forecast_result=make_forecast(),
            historical_pe_values=[7.0],
        )
>       first = engine.calculate_valuation(**kwargs)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1633:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_p35_legacy_path_provenance_is_truthful_and_unchanged _____________________________

    def test_p35_legacy_path_provenance_is_truthful_and_unchanged():
>       result = _p35_call()
                 ^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1730:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
______________________ test_p35_default_path_keeps_fixed_genesis_when_module_constants_change ______________________

    def test_p35_default_path_keeps_fixed_genesis_when_module_constants_change():
        from src.valuation import parameters as params

        original = params.VALUATION_THRESHOLDS["expensive_base_upside"]
        try:
            params.VALUATION_THRESHOLDS["expensive_base_upside"] = -50.0
>           mutated = _p35_call()
                      ^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1757:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________ test_p35_default_genesis_is_stable_after_scalar_and_nested_constant_mutation ___________________

    def test_p35_default_genesis_is_stable_after_scalar_and_nested_constant_mutation():
        from src.valuation import parameters as params

        original_perturbation = params.SENSITIVITY_PERTURBATION
        original_weight = params.SCENARIO_WEIGHTS["bear"]
        try:
            params.SENSITIVITY_PERTURBATION = 0.25
            params.SCENARIO_WEIGHTS["bear"] = 0.90
>           result = _p35_call()
                     ^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1777:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
_________________________ test_p35_selected_set_governs_peers_alerts_and_scenario_weights __________________________

    def test_p35_selected_set_governs_peers_alerts_and_scenario_weights():
        from datetime import datetime as dt

        kwargs = dict(
            forecast_result=make_forecast(),
            forecast_reliability_score=50.0,
            industry_forward_pe_values=[10.0, 10.0, 10.0],
            historical_pe_values=[7.0],
        )
>       default = _p35_call(**kwargs)
                  ^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:1828:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________________ test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis ________________________

    def test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis():
>       legacy = _p35_call()
                 ^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2092:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________________ test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit ________________________

    def test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit():
        # Even with an explicit, very old cutoff the legacy path keeps working on
        # the fixed Genesis snapshot and must not claim historical validity.
>       result = _p35_call(data_cutoff_datetime=datetime(2020, 1, 1), valuation_date=datetime(2020, 1, 1))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2112:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________ test_t4_3_legacy_genesis_path_is_unchanged_by_immutability_and_uniqueness_changes _________________

    def test_t4_3_legacy_genesis_path_is_unchanged_by_immutability_and_uniqueness_changes():
>       result = _p35_call()
                 ^^^^^^^^^^^

src\tests\test_stage7_valuation.py:2474:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage7_valuation.py:1726: in _p35_call
    return ValuationEngine().calculate_valuation(**base)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
________________________ test_real_service_path_preserves_stage5_eps_and_market_provenance _________________________

db = (<sqlalchemy.orm.session.Session object at 0x00000240026B0050>, 1)

    def test_real_service_path_preserves_stage5_eps_and_market_provenance(db):
        session, company_id = db
        session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
        session.flush()
        forecast = _forecast(company_id)

>       result = _run(session, company_id, forecast=forecast)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage789_service_interface.py:131:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage789_service_interface.py:115: in _run
    return decision_service.calculate_decision_as_of_jalali(
src\decision\service.py:56: in calculate_decision_as_of_jalali
    valuation = calculate_valuation_as_of_jalali(
src\valuation\service.py:52: in calculate_valuation_as_of_jalali
    result = ValuationEngine().calculate_valuation(
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
____________________________ test_real_service_path_does_not_leak_future_market_prices _____________________________

db = (<sqlalchemy.orm.session.Session object at 0x00000240008AE780>, 1)

    def test_real_service_path_does_not_leak_future_market_prices(db):
        session, company_id = db
        session.add_all([
            _price_row(company_id, (1405, 2, 10), "1000.00"),
            _price_row(company_id, (1405, 2, 12), "5000.00"),
            _price_row(company_id, (1406, 1, 1), "9000.00"),
        ])
        session.flush()

>       result = _run(session, company_id)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage789_service_interface.py:162:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage789_service_interface.py:115: in _run
    return decision_service.calculate_decision_as_of_jalali(
src\decision\service.py:56: in calculate_decision_as_of_jalali
    valuation = calculate_valuation_as_of_jalali(
src\valuation\service.py:52: in calculate_valuation_as_of_jalali
    result = ValuationEngine().calculate_valuation(
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
___________________ test_insufficient_market_evidence_is_not_presented_as_valid_market_analysis ____________________

db = (<sqlalchemy.orm.session.Session object at 0x00000240026B2D50>, 1)

    def test_insufficient_market_evidence_is_not_presented_as_valid_market_analysis(db):
        session, company_id = db
        session.add(_price_row(company_id, (1405, 2, 10), "1000.00"))
        session.flush()

>       valid = _run(session, company_id).decision
                ^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_stage789_service_interface.py:187:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\tests\test_stage789_service_interface.py:115: in _run
    return decision_service.calculate_decision_as_of_jalali(
src\decision\service.py:56: in calculate_decision_as_of_jalali
    valuation = calculate_valuation_as_of_jalali(
src\valuation\service.py:52: in calculate_valuation_as_of_jalali
    result = ValuationEngine().calculate_valuation(
src\valuation\engine.py:92: in calculate_valuation
    selected_version, selection_meta = select_parameter_set_for_valuation(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

parameter_registry = None, parameter_as_of = None

    def select_parameter_set_for_valuation(
        parameter_registry: Optional[ParameterRegistry] = None,
        parameter_as_of: Optional[datetime] = None,
    ) -> Tuple[ParameterSetVersion, Dict[str, object]]:
        """Choose the parameter set for one valuation, with truthful provenance.

        * Neither argument supplied (legacy): fixed Genesis snapshot, labelled
          ``FIXED_GENESIS_LEGACY`` and ``point_in_time_selection_applied=False``.
          This never claims historical validity.
        * Either argument supplied: explicit effective-dated selection through
          ``resolve_parameter_set_as_of``. A missing as-of instant, an empty or
          overlapping registry, or a registry holding only undated genesis raises
          ``LookupError`` — no silent fallback to genesis or to a newer version.

        Which date governs selection (cutoff, valuation date, other) is the
        unresolved R8/D9 decision, so the as-of instant is never inferred here; the
        caller supplies it and provenance records it as caller-supplied.
        """
        if parameter_registry is None and parameter_as_of is None:
            live_values = {r.parameter_name: r.parameter_value for r in _genesis_records()}
            import_values = {r.parameter_name: r.parameter_value for r in GENESIS_VERSION.records}
>           return live, {
                   ^^^^
                "mode": "FIXED_GENESIS_LEGACY",
                "point_in_time_selection_applied": False,
                "as_of_requested": None,
                "as_of_source": None,
                "module_constants_modified_since_import": live_values != import_values,
                "caveat": (
                    "Undated genesis constants; temporal validity for historical "
                    "valuation is NOT verified (R8/D9 pending)."
                ),
            }
E           NameError: name 'live' is not defined

src\valuation\parameters.py:671: NameError
============================================= short test summary info ==============================================
FAILED src/tests/test_stage7_valuation.py::test_jalali_service_uses_selected_price_and_preserves_provenance - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_jalali_service_selects_latest_eligible_price_and_reports_actual_date - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_jalali_service_does_not_alert_for_same_day_price - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_valuation_engine_forward_pe_and_expected_fair_value - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_industry_forward_pe_never_selects_target_pe - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_industry_ttm_never_selects_target_pe - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_industry_inputs_cannot_change_target_or_relative_assessment - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_negative_eps_does_not_create_fake_pe_or_fair_value - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_reliability_does_not_change_forward_pe_or_fair_value - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_direct_probability_adjustments_are_rejected_in_favor_of_family_evidence - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_probability_evidence_is_family_level_and_equal_weighted - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_probability_evidence_rejects_unknown_or_incomplete_family_data - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_scenario_multiple_adjustments_require_economic_rationale_and_are_bounded - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_alerts_include_severity_and_driver_focus - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_sensitivity_drivers_present_and_bounded - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_sensitivity_missing_data_empty_drivers - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_sensitivity_deterministic_repeated_runs - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_severity_levels_valid - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_low_reliability_threshold_boundaries - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_high_dispersion_threshold_boundaries - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p2_alert_divergence_ratios_boundaries - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_v1_sector_examples_use_only_eps_and_target_pe_drivers - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_v1_uses_stage5_eps_without_recalculating_from_net_profit - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_v1_defers_undefined_flip_dependence_and_assumption_alerts - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_sensitivity_recomputes_from_valuation_identity - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_nan_eps_is_guarded_as_invalid - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_zero_and_negative_price_guarded - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_nonfinite_benchmark_series_filtered - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_nonfinite_scores_fall_back_to_defaults - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p3_flip_dependence_alerts_remain_explicitly_unresolved - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_below_minimum_falls_back - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_at_minimum_is_informational_only - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_above_minimum_and_median_provenance - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_filters_invalid_values - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_peer_count_empty_data_reports_zero_and_falls_back - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p4_industry_ttm_is_informational_only - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_nonfinite_price_yields_null_outputs - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_missing_eps_is_not_applicable_not_zero - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_nonfinite_reliability_echo_sanitized - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_nonfinite_probability_confidence_echo_finite - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_missing_data_quality_does_not_crash - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_numeric_values_outside_float_range_are_guarded - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_nonfinite_multiple_adjustment_rejected - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_nan_probability_evidence_rejected - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_datetime_echoes_normalized_to_utc - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_default_cutoff_inherits_forecast_cutoff_normalized - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p5_undated_benchmark_series_carry_no_provenance - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_production_path_real_stage5_forecast - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_cutoff_pit_limitation_pinned - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_missing_benchmarks_yield_guarded_nulls - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_scenario_ordering_flag_and_probability_normalization - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_invalid_eps_variants_never_fabricate_values - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_repeat_runs_identical_on_full_contract - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p6_regression_prior_behavior_preserved - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_base_upside_parameterized_outputs_unchanged - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p10_expensive_threshold_consumed_from_parameters - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p12_calculation_timestamp_utc_aware_and_deterministic - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p32_input_refs_before_cutoff_leave_results_unchanged - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p32_input_ref_after_cutoff_rejected_on_valuation_path - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p32_input_ref_at_cutoff_boundary_accepted - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p32_input_ref_missing_date_rejected - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p32_input_refs_absent_preserves_legacy_path - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p53_embedded_forecast_input_ref_at_cutoff_is_enforced_and_accepted - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p53_stage5_dropped_future_input_is_not_reintroduced_to_stage7 - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p53_embedded_forecast_input_ref_without_availability_is_rejected - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p53_explicit_empty_refs_do_not_bypass_embedded_forecast_provenance - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p53_stage5_forecast_without_provenance_preserves_legacy_path - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p33_result_carries_parameter_audit - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p35_legacy_path_provenance_is_truthful_and_unchanged - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p35_default_path_keeps_fixed_genesis_when_module_constants_change - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p35_default_genesis_is_stable_after_scalar_and_nested_constant_mutation - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_p35_selected_set_governs_peers_alerts_and_scenario_weights - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_d9_metadata_distinguishes_dated_selection_from_legacy_genesis - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_d9_legacy_path_stays_backward_compatible_and_never_claims_pit - NameError: name 'live' is not defined
FAILED src/tests/test_stage7_valuation.py::test_t4_3_legacy_genesis_path_is_unchanged_by_immutability_and_uniqueness_changes - NameError: name 'live' is not defined
FAILED src/tests/test_stage789_service_interface.py::test_real_service_path_preserves_stage5_eps_and_market_provenance - NameError: name 'live' is not defined
FAILED src/tests/test_stage789_service_interface.py::test_real_service_path_does_not_leak_future_market_prices - NameError: name 'live' is not defined
FAILED src/tests/test_stage789_service_interface.py::test_insufficient_market_evidence_is_not_presented_as_valid_market_analysis - NameError: name 'live' is not defined
78 failed, 40 passed in 10.62s

---

## Resolution — 2026-12-10 — Stage 7 Genesis selection NameError

- **Root cause:** `src/valuation/parameters.py::select_parameter_set_for_valuation` returned an undefined local name `live` in the legacy/no-arguments branch. The branch already constructs `live_values` only for mutation detection; the intended immutable parameter object is the import-time `GENESIS_VERSION`.
- **Fix:** changed the return value from `live` to `GENESIS_VERSION`. This preserves the fixed Genesis snapshot contract and the existing mutation-detection metadata; it does not use mutable live module constants as the selected parameter set.
- **Blast radius in the recorded run:** 78 failures and 40 passes, all 78 failures sharing this same `NameError` at the parameter-selection boundary. The three affected service-interface tests failed through the same root cause; no second exception type or independent failure signature appears in this zErrors snapshot.
- **Regression coverage:** existing tests `test_p35_legacy_path_provenance_is_truthful_and_unchanged`, `test_p35_default_path_keeps_fixed_genesis_when_module_constants_change`, `test_p35_default_genesis_is_stable_after_scalar_and_nested_constant_mutation`, and `test_t4_3_legacy_genesis_path_is_unchanged_by_immutability_and_uniqueness_changes` exercise the corrected legacy path and its immutability contract.
- **Verification status:** code change committed as `37ce1f633673ce452dc166e1d0eed13d5a1fe00d`. Tests were not run by the assistant; owner execution is required to confirm the fix.
