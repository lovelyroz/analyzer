(analyzer) PS D:\winprojects\analyzer> .venv\Scripts\python.exe -m pytest -q src\tests\test_company_csv_import.py src\tests\test_canonical_share_history.py src\tests\test_company_registration_ui.py
..........F............F................                                                                         [100%]
====================================================== FAILURES =======================================================
________________________ test_company_csv_accepts_historical_share_date_before_analyzer_start _________________________

self = <sqlalchemy.engine.base.Connection object at 0x000002362668B8C0>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236266E7350>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626706450>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x00000236267068A0>
parameters = [(1, 1000000, 1404, 8, 20, '2026-12-19 19:24:44.790776', ...)]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236266E7350>
cursor = <sqlite3.Cursor object at 0x000002362673BAC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1000000, 1404, 8, 20, '2026-12-19 19:24:44.790776', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626706450>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x00000236251760C0>, company_id = 1, shares_outstanding = 1000000
effective_jalali_date = (1404, 8, 20), recorded_by = 'operator'
change_reason = 'Initial company pre-registration share baseline', supersedes_observation_id = None

    def record_share_observation(
        session: Session,
        *,
        company_id: int,
        shares_outstanding: int,
        effective_jalali_date: tuple[int, int, int],
        recorded_by: str,
        change_reason: str,
        supersedes_observation_id: int | None = None,
    ) -> ShareObservationReceipt:
        """Append a company-total observation; corrections must name their parent.

        ``recorded_at`` is deliberately not accepted from callers. The service
        generates it in UTC. ``recorded_by`` is an operator-supplied identifier,
        not an authenticated principal: this standalone UI has no auth provider.
        ``change_reason`` is mandatory for every observation/correction. The caller
        owns the Session transaction and must commit after the UI action succeeds.
        """
        if type(recorded_by) is not str or not recorded_by.strip() or len(recorded_by.strip()) > 120:
            raise ShareObservationError("SHARE_RECORDED_BY_REQUIRED")
        if type(change_reason) is not str or not change_reason.strip() or len(change_reason.strip()) > 500:
            raise ShareObservationError("SHARE_CHANGE_REASON_REQUIRED")
        recorded_by = recorded_by.strip()
        change_reason = change_reason.strip()
        if type(company_id) is not int or company_id <= 0:
            raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
        if type(shares_outstanding) is not int or not 0 <= shares_outstanding <= MAX_SHARES:
            raise ShareObservationError("SHARE_COUNT_INVALID")
        try:
            effective = validate_jalali_date(effective_jalali_date,
                                             label="effective_jalali_date")
        except ValueError as exc:
            raise ShareObservationError("SHARE_EFFECTIVE_DATE_INVALID") from exc

        company = session.get(Company, company_id)
        if company is None or not company.is_active:
            raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
        lifecycle = session.get(CompanySoftwareLifecycle, company_id)
        if lifecycle is None:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_REQUIRED")
        try:
            validate_jalali_date((
                lifecycle.software_use_start_jalali_year,
                lifecycle.software_use_start_jalali_month,
                lifecycle.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except ValueError as exc:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
        # Lifecycle start records when Analyzer began maintaining the issuer;
        # historical share-effective dates may legitimately precede that date.

        same_date = (
            CanonicalShareObservation.company_id == company_id,
            CanonicalShareObservation.effective_jalali_year == effective[0],
            CanonicalShareObservation.effective_jalali_month == effective[1],
            CanonicalShareObservation.effective_jalali_day == effective[2],
        )
        if supersedes_observation_id is None:
            existing = session.scalar(select(CanonicalShareObservation).where(
                *same_date,
                CanonicalShareObservation.supersedes_observation_id.is_(None),
            ))
            if existing is not None:
                raise ShareObservationError("SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED")
        else:
            if type(supersedes_observation_id) is not int or supersedes_observation_id <= 0:
                raise ShareObservationError("SHARE_SUPERSESSION_ID_INVALID")
            previous = session.get(CanonicalShareObservation, supersedes_observation_id)
            if (previous is None or previous.company_id != company_id
                    or (previous.effective_jalali_year, previous.effective_jalali_month,
                        previous.effective_jalali_day) != effective):
                raise ShareObservationError("SHARE_SUPERSESSION_IDENTITY_MISMATCH")
            successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
                CanonicalShareObservation.supersedes_observation_id == previous.share_observation_id,
            ))
            if successor is not None:
                raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
            if previous.shares_outstanding == shares_outstanding:
                raise ShareObservationError("SHARE_OBSERVATION_DUPLICATE_VALUE")

        row = CanonicalShareObservation(
            company_id=company_id,
            shares_outstanding=shares_outstanding,
            effective_jalali_year=effective[0],
            effective_jalali_month=effective[1],
            effective_jalali_day=effective[2],
            recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
            recorded_by=recorded_by,
            change_reason=change_reason,
            supersedes_observation_id=supersedes_observation_id,
        )
        session.add(row)
        try:
>           session.flush()

src\ingestion\share_history.py:129:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
.venv\Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236266E7350>
cursor = <sqlite3.Cursor object at 0x000002362673BAC0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1000000, 1404, 8, 20, '2026-12-19 19:24:44.790776', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626706450>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)]
E       [parameters: (1, 1000000, 1404, 8, 20, '2026-12-19 19:24:44.790776', 'operator', 'Initial company pre-registration share baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x00000236251760C0>, ticker = 'HIST', company_name = 'HIST Bank'
industry_id = 1, codal_symbol = 'codal-hist', fiscal_year_start_month = 1, national_id = None
initial_shares_outstanding = 1000000, initial_share_effective_jalali_date = (1404, 8, 20)
software_use_start_jalali_date = (1405, 9, 28), recorded_by = 'operator'

    def register_company(
        session: Session,
        *,
        ticker: str,
        company_name: str,
        industry_id: int,
        codal_symbol: str,
        fiscal_year_start_month: int,
        national_id: str | None = None,
        initial_shares_outstanding: int,
        initial_share_effective_jalali_date: tuple[int, int, int],
        software_use_start_jalali_date: tuple[int, int, int],
        recorded_by: str,
    ) -> Company:
        """Register a company and its mandatory initial share baseline atomically.

        The caller owns the transaction. A company is not report-eligible unless
        this complete operation commits successfully.

        The CODAL symbol is user-entered data, not a verified CODAL identity. An
        internal catalog row is created only to satisfy the existing canonical
        binding/admission contract; it is not an external CODAL attestation.
        The caller owns the transaction and must commit only after success.
        """
        from src.ingestion.approval_catalog import canonical_scope_json
        from sqlalchemy import select

        from src.models.canonical import CanonicalApproval, CanonicalIdentityBinding
        from src.models.entity import Industry

        if not isinstance(codal_symbol, str) or not codal_symbol.strip():
            raise CompanyConfigurationError("COMPANY_CODAL_IDENTITY_REQUIRED")
        month = _validate_start_month(fiscal_year_start_month)
        if type(industry_id) is not int or industry_id <= 0:
            raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
        industry = session.get(Industry, industry_id)
        if industry is None:
            raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
        external_identity = codal_symbol.strip()
        existing_binding = session.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.identity_kind == "company",
            CanonicalIdentityBinding.external_identity == external_identity,
        ))
        if existing_binding is not None:
            raise CompanyConfigurationError("COMPANY_IDENTITY_ALREADY_BOUND")
        company = create_company(
            session,
            ticker=ticker,
            company_name=company_name,
            industry_id=industry_id,
            national_id=national_id,
            codal_symbol=external_identity,
        )

        company_scope = {"industry_code": industry.industry_code}
        # This is an internal registration reference, not a CODAL verification.
        # User-entered company identity is accepted without external attestation.
        approval = CanonicalApproval(
            approval_ref=f"approval:user-input-company:{uuid4().hex}",
            approval_kind="company",
            external_identity=external_identity,
            scope_json=canonical_scope_json(company_scope),
            is_active=True,
        )
        session.add(approval)
        session.flush()
        binding = CanonicalIdentityBinding(
            identity_kind="company",
            external_identity=external_identity,
            internal_id=company.company_id,
            approval_ref=approval.approval_ref,
            is_active=True,
        )
        session.add(binding)
        session.flush()
        set_company_fiscal_year_start_month(
            session, company.company_id, month,
        )

        try:
            software_start = validate_jalali_date(
                software_use_start_jalali_date, label="software_use_start_jalali_date",
            )
            share_effective = validate_jalali_date(
                initial_share_effective_jalali_date, label="initial_share_effective_jalali_date",
            )
        except ValueError as exc:
            raise CompanyConfigurationError("COMPANY_INITIAL_JALALI_DATE_INVALID") from exc
        # Analyzer lifecycle start is an onboarding/audit boundary, not a lower
        # bound for historical legal effective dates in the share register.
        if type(initial_shares_outstanding) is not int or initial_shares_outstanding < 0:
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
        if not isinstance(recorded_by, str) or not recorded_by.strip():
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_RECORDED_BY_REQUIRED")

        session.add(CompanySoftwareLifecycle(
            company_id=company.company_id,
            software_use_start_jalali_year=software_start[0],
            software_use_start_jalali_month=software_start[1],
            software_use_start_jalali_day=software_start[2],
        ))
        session.flush()
        from src.ingestion.share_history import (
            MAX_SHARES, record_share_observation, ShareObservationError,
        )
        if initial_shares_outstanding > MAX_SHARES:
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
        try:
>           record_share_observation(
                session,
                company_id=company.company_id,
                shares_outstanding=initial_shares_outstanding,
                effective_jalali_date=share_effective,
                recorded_by=recorded_by.strip(),
                change_reason="Initial company pre-registration share baseline",
            )

src\companies\service.py:218:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000236251760C0>, company_id = 1, shares_outstanding = 1000000
effective_jalali_date = (1404, 8, 20), recorded_by = 'operator'
change_reason = 'Initial company pre-registration share baseline', supersedes_observation_id = None

    def record_share_observation(
        session: Session,
        *,
        company_id: int,
        shares_outstanding: int,
        effective_jalali_date: tuple[int, int, int],
        recorded_by: str,
        change_reason: str,
        supersedes_observation_id: int | None = None,
    ) -> ShareObservationReceipt:
        """Append a company-total observation; corrections must name their parent.

        ``recorded_at`` is deliberately not accepted from callers. The service
        generates it in UTC. ``recorded_by`` is an operator-supplied identifier,
        not an authenticated principal: this standalone UI has no auth provider.
        ``change_reason`` is mandatory for every observation/correction. The caller
        owns the Session transaction and must commit after the UI action succeeds.
        """
        if type(recorded_by) is not str or not recorded_by.strip() or len(recorded_by.strip()) > 120:
            raise ShareObservationError("SHARE_RECORDED_BY_REQUIRED")
        if type(change_reason) is not str or not change_reason.strip() or len(change_reason.strip()) > 500:
            raise ShareObservationError("SHARE_CHANGE_REASON_REQUIRED")
        recorded_by = recorded_by.strip()
        change_reason = change_reason.strip()
        if type(company_id) is not int or company_id <= 0:
            raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
        if type(shares_outstanding) is not int or not 0 <= shares_outstanding <= MAX_SHARES:
            raise ShareObservationError("SHARE_COUNT_INVALID")
        try:
            effective = validate_jalali_date(effective_jalali_date,
                                             label="effective_jalali_date")
        except ValueError as exc:
            raise ShareObservationError("SHARE_EFFECTIVE_DATE_INVALID") from exc

        company = session.get(Company, company_id)
        if company is None or not company.is_active:
            raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
        lifecycle = session.get(CompanySoftwareLifecycle, company_id)
        if lifecycle is None:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_REQUIRED")
        try:
            validate_jalali_date((
                lifecycle.software_use_start_jalali_year,
                lifecycle.software_use_start_jalali_month,
                lifecycle.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except ValueError as exc:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
        # Lifecycle start records when Analyzer began maintaining the issuer;
        # historical share-effective dates may legitimately precede that date.

        same_date = (
            CanonicalShareObservation.company_id == company_id,
            CanonicalShareObservation.effective_jalali_year == effective[0],
            CanonicalShareObservation.effective_jalali_month == effective[1],
            CanonicalShareObservation.effective_jalali_day == effective[2],
        )
        if supersedes_observation_id is None:
            existing = session.scalar(select(CanonicalShareObservation).where(
                *same_date,
                CanonicalShareObservation.supersedes_observation_id.is_(None),
            ))
            if existing is not None:
                raise ShareObservationError("SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED")
        else:
            if type(supersedes_observation_id) is not int or supersedes_observation_id <= 0:
                raise ShareObservationError("SHARE_SUPERSESSION_ID_INVALID")
            previous = session.get(CanonicalShareObservation, supersedes_observation_id)
            if (previous is None or previous.company_id != company_id
                    or (previous.effective_jalali_year, previous.effective_jalali_month,
                        previous.effective_jalali_day) != effective):
                raise ShareObservationError("SHARE_SUPERSESSION_IDENTITY_MISMATCH")
            successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
                CanonicalShareObservation.supersedes_observation_id == previous.share_observation_id,
            ))
            if successor is not None:
                raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
            if previous.shares_outstanding == shares_outstanding:
                raise ShareObservationError("SHARE_OBSERVATION_DUPLICATE_VALUE")

        row = CanonicalShareObservation(
            company_id=company_id,
            shares_outstanding=shares_outstanding,
            effective_jalali_year=effective[0],
            effective_jalali_month=effective[1],
            effective_jalali_day=effective[2],
            recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
            recorded_by=recorded_by,
            change_reason=change_reason,
            supersedes_observation_id=supersedes_observation_id,
        )
        session.add(row)
        try:
            session.flush()
            session.refresh(row, attribute_names=["recorded_at"])
        except IntegrityError as exc:
            session.rollback()
>           raise ShareObservationError("SHARE_OBSERVATION_CONFLICT") from exc
E           src.ingestion.share_history.ShareObservationError: SHARE_OBSERVATION_CONFLICT

src\ingestion\share_history.py:133: ShareObservationError

The above exception was the direct cause of the following exception:

    def test_company_csv_accepts_historical_share_date_before_analyzer_start():
        engine, factory = _setup()
        try:
            row = _row("HIST", "codal-hist")
            row[7] = "1404/08/20"
            row[8] = "1405/09/28"
            with factory() as session:
                preview = preview_company_csv(session, _csv([row]))
                assert preview.can_import
>               ids = register_company_csv_batch(session, preview)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_company_csv_import.py:220:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\companies\csv_import.py:242: in register_company_csv_batch
    company = register_company(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x00000236251760C0>, ticker = 'HIST', company_name = 'HIST Bank'
industry_id = 1, codal_symbol = 'codal-hist', fiscal_year_start_month = 1, national_id = None
initial_shares_outstanding = 1000000, initial_share_effective_jalali_date = (1404, 8, 20)
software_use_start_jalali_date = (1405, 9, 28), recorded_by = 'operator'

    def register_company(
        session: Session,
        *,
        ticker: str,
        company_name: str,
        industry_id: int,
        codal_symbol: str,
        fiscal_year_start_month: int,
        national_id: str | None = None,
        initial_shares_outstanding: int,
        initial_share_effective_jalali_date: tuple[int, int, int],
        software_use_start_jalali_date: tuple[int, int, int],
        recorded_by: str,
    ) -> Company:
        """Register a company and its mandatory initial share baseline atomically.

        The caller owns the transaction. A company is not report-eligible unless
        this complete operation commits successfully.

        The CODAL symbol is user-entered data, not a verified CODAL identity. An
        internal catalog row is created only to satisfy the existing canonical
        binding/admission contract; it is not an external CODAL attestation.
        The caller owns the transaction and must commit only after success.
        """
        from src.ingestion.approval_catalog import canonical_scope_json
        from sqlalchemy import select

        from src.models.canonical import CanonicalApproval, CanonicalIdentityBinding
        from src.models.entity import Industry

        if not isinstance(codal_symbol, str) or not codal_symbol.strip():
            raise CompanyConfigurationError("COMPANY_CODAL_IDENTITY_REQUIRED")
        month = _validate_start_month(fiscal_year_start_month)
        if type(industry_id) is not int or industry_id <= 0:
            raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
        industry = session.get(Industry, industry_id)
        if industry is None:
            raise CompanyConfigurationError("COMPANY_INDUSTRY_INVALID")
        external_identity = codal_symbol.strip()
        existing_binding = session.scalar(select(CanonicalIdentityBinding).where(
            CanonicalIdentityBinding.identity_kind == "company",
            CanonicalIdentityBinding.external_identity == external_identity,
        ))
        if existing_binding is not None:
            raise CompanyConfigurationError("COMPANY_IDENTITY_ALREADY_BOUND")
        company = create_company(
            session,
            ticker=ticker,
            company_name=company_name,
            industry_id=industry_id,
            national_id=national_id,
            codal_symbol=external_identity,
        )

        company_scope = {"industry_code": industry.industry_code}
        # This is an internal registration reference, not a CODAL verification.
        # User-entered company identity is accepted without external attestation.
        approval = CanonicalApproval(
            approval_ref=f"approval:user-input-company:{uuid4().hex}",
            approval_kind="company",
            external_identity=external_identity,
            scope_json=canonical_scope_json(company_scope),
            is_active=True,
        )
        session.add(approval)
        session.flush()
        binding = CanonicalIdentityBinding(
            identity_kind="company",
            external_identity=external_identity,
            internal_id=company.company_id,
            approval_ref=approval.approval_ref,
            is_active=True,
        )
        session.add(binding)
        session.flush()
        set_company_fiscal_year_start_month(
            session, company.company_id, month,
        )

        try:
            software_start = validate_jalali_date(
                software_use_start_jalali_date, label="software_use_start_jalali_date",
            )
            share_effective = validate_jalali_date(
                initial_share_effective_jalali_date, label="initial_share_effective_jalali_date",
            )
        except ValueError as exc:
            raise CompanyConfigurationError("COMPANY_INITIAL_JALALI_DATE_INVALID") from exc
        # Analyzer lifecycle start is an onboarding/audit boundary, not a lower
        # bound for historical legal effective dates in the share register.
        if type(initial_shares_outstanding) is not int or initial_shares_outstanding < 0:
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
        if not isinstance(recorded_by, str) or not recorded_by.strip():
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_RECORDED_BY_REQUIRED")

        session.add(CompanySoftwareLifecycle(
            company_id=company.company_id,
            software_use_start_jalali_year=software_start[0],
            software_use_start_jalali_month=software_start[1],
            software_use_start_jalali_day=software_start[2],
        ))
        session.flush()
        from src.ingestion.share_history import (
            MAX_SHARES, record_share_observation, ShareObservationError,
        )
        if initial_shares_outstanding > MAX_SHARES:
            raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
        try:
            record_share_observation(
                session,
                company_id=company.company_id,
                shares_outstanding=initial_shares_outstanding,
                effective_jalali_date=share_effective,
                recorded_by=recorded_by.strip(),
                change_reason="Initial company pre-registration share baseline",
            )
        except ShareObservationError as exc:
>           raise CompanyConfigurationError(exc.code) from exc
E           src.companies.service.CompanyConfigurationError: SHARE_OBSERVATION_CONFLICT

src\companies\service.py:227: CompanyConfigurationError
_____________________________ test_manual_share_date_may_precede_explicit_software_start ______________________________

self = <sqlalchemy.engine.base.Connection object at 0x000002362688A090>
dialect = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236267B93A0>
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626B2A930>
statement = <sqlalchemy.dialects.sqlite.base.SQLiteCompiler object at 0x0000023626B2A6C0>
parameters = [(1, 1, 1403, 12, 29, '2026-12-19 19:24:46.865750', ...)]

    def _exec_single_context(
        self,
        dialect: Dialect,
        context: ExecutionContext,
        statement: Union[str, Compiled],
        parameters: Optional[_AnyMultiExecuteParams],
    ) -> CursorResult[Any]:
        """continue the _execute_context() method for a single DBAPI
        cursor.execute() or cursor.executemany() call.

        """
        if dialect.bind_typing is BindTyping.SETINPUTSIZES:
            generic_setinputsizes = context._prepare_set_input_sizes()

            if generic_setinputsizes:
                try:
                    dialect.do_set_input_sizes(
                        context.cursor, generic_setinputsizes, context
                    )
                except BaseException as e:
                    self._handle_dbapi_exception(
                        e, str(statement), parameters, None, context
                    )

        cursor, str_statement, parameters = (
            context.cursor,
            context.statement,
            context.parameters,
        )

        effective_parameters: Optional[_AnyExecuteParams]

        if not context.executemany:
            effective_parameters = parameters[0]
        else:
            effective_parameters = parameters

        if self._has_events or self.engine._has_events:
            for fn in self.dispatch.before_cursor_execute:
                str_statement, effective_parameters = fn(
                    self,
                    cursor,
                    str_statement,
                    effective_parameters,
                    context,
                    context.executemany,
                )

        if self._echo:
            self._log_info(str_statement)

            stats = context._get_cache_stats()

            if not self.engine.hide_parameters:
                self._log_info(
                    "[%s] %r",
                    stats,
                    sql_util._repr_params(
                        effective_parameters,
                        batches=10,
                        ismulti=context.executemany,
                    ),
                )
            else:
                self._log_info(
                    "[%s] [SQL parameters hidden due to hide_parameters=True]",
                    stats,
                )

        evt_handled: bool = False
        try:
            if context.execute_style is ExecuteStyle.EXECUTEMANY:
                effective_parameters = cast(
                    "_CoreMultiExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_executemany:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_executemany(
                        cursor,
                        str_statement,
                        effective_parameters,
                        context,
                    )
            elif not effective_parameters and context.no_parameters:
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute_no_params:
                        if fn(cursor, str_statement, context):
                            evt_handled = True
                            break
                if not evt_handled:
                    self.dialect.do_execute_no_params(
                        cursor, str_statement, context
                    )
            else:
                effective_parameters = cast(
                    "_CoreSingleExecuteParams", effective_parameters
                )
                if self.dialect._has_events:
                    for fn in self.dialect.dispatch.do_execute:
                        if fn(
                            cursor,
                            str_statement,
                            effective_parameters,
                            context,
                        ):
                            evt_handled = True
                            break
                if not evt_handled:
>                   self.dialect.do_execute(
                        cursor, str_statement, effective_parameters, context
                    )

.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236267B93A0>
cursor = <sqlite3.Cursor object at 0x000002362684A9C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1, 1403, 12, 29, '2026-12-19 19:24:46.865750', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626B2A930>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlite3.IntegrityError: SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x000002362681A2D0>, company_id = 1, shares_outstanding = 1
effective_jalali_date = (1403, 12, 29), recorded_by = 'test-operator', change_reason = 'historical baseline'
supersedes_observation_id = None

    def record_share_observation(
        session: Session,
        *,
        company_id: int,
        shares_outstanding: int,
        effective_jalali_date: tuple[int, int, int],
        recorded_by: str,
        change_reason: str,
        supersedes_observation_id: int | None = None,
    ) -> ShareObservationReceipt:
        """Append a company-total observation; corrections must name their parent.

        ``recorded_at`` is deliberately not accepted from callers. The service
        generates it in UTC. ``recorded_by`` is an operator-supplied identifier,
        not an authenticated principal: this standalone UI has no auth provider.
        ``change_reason`` is mandatory for every observation/correction. The caller
        owns the Session transaction and must commit after the UI action succeeds.
        """
        if type(recorded_by) is not str or not recorded_by.strip() or len(recorded_by.strip()) > 120:
            raise ShareObservationError("SHARE_RECORDED_BY_REQUIRED")
        if type(change_reason) is not str or not change_reason.strip() or len(change_reason.strip()) > 500:
            raise ShareObservationError("SHARE_CHANGE_REASON_REQUIRED")
        recorded_by = recorded_by.strip()
        change_reason = change_reason.strip()
        if type(company_id) is not int or company_id <= 0:
            raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
        if type(shares_outstanding) is not int or not 0 <= shares_outstanding <= MAX_SHARES:
            raise ShareObservationError("SHARE_COUNT_INVALID")
        try:
            effective = validate_jalali_date(effective_jalali_date,
                                             label="effective_jalali_date")
        except ValueError as exc:
            raise ShareObservationError("SHARE_EFFECTIVE_DATE_INVALID") from exc

        company = session.get(Company, company_id)
        if company is None or not company.is_active:
            raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
        lifecycle = session.get(CompanySoftwareLifecycle, company_id)
        if lifecycle is None:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_REQUIRED")
        try:
            validate_jalali_date((
                lifecycle.software_use_start_jalali_year,
                lifecycle.software_use_start_jalali_month,
                lifecycle.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except ValueError as exc:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
        # Lifecycle start records when Analyzer began maintaining the issuer;
        # historical share-effective dates may legitimately precede that date.

        same_date = (
            CanonicalShareObservation.company_id == company_id,
            CanonicalShareObservation.effective_jalali_year == effective[0],
            CanonicalShareObservation.effective_jalali_month == effective[1],
            CanonicalShareObservation.effective_jalali_day == effective[2],
        )
        if supersedes_observation_id is None:
            existing = session.scalar(select(CanonicalShareObservation).where(
                *same_date,
                CanonicalShareObservation.supersedes_observation_id.is_(None),
            ))
            if existing is not None:
                raise ShareObservationError("SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED")
        else:
            if type(supersedes_observation_id) is not int or supersedes_observation_id <= 0:
                raise ShareObservationError("SHARE_SUPERSESSION_ID_INVALID")
            previous = session.get(CanonicalShareObservation, supersedes_observation_id)
            if (previous is None or previous.company_id != company_id
                    or (previous.effective_jalali_year, previous.effective_jalali_month,
                        previous.effective_jalali_day) != effective):
                raise ShareObservationError("SHARE_SUPERSESSION_IDENTITY_MISMATCH")
            successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
                CanonicalShareObservation.supersedes_observation_id == previous.share_observation_id,
            ))
            if successor is not None:
                raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
            if previous.shares_outstanding == shares_outstanding:
                raise ShareObservationError("SHARE_OBSERVATION_DUPLICATE_VALUE")

        row = CanonicalShareObservation(
            company_id=company_id,
            shares_outstanding=shares_outstanding,
            effective_jalali_year=effective[0],
            effective_jalali_month=effective[1],
            effective_jalali_day=effective[2],
            recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
            recorded_by=recorded_by,
            change_reason=change_reason,
            supersedes_observation_id=supersedes_observation_id,
        )
        session.add(row)
        try:
>           session.flush()

src\ingestion\share_history.py:129:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4353: in flush
    self._flush(objects)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4488: in _flush
    with util.safe_reraise():
         ^^^^^^^^^^^^^^^^^^^
.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py:122: in __exit__
    raise exc_value.with_traceback(exc_tb)
.venv\Lib\site-packages\sqlalchemy\orm\session.py:4449: in _flush
    flush_context.execute()
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:465: in execute
    rec.execute(self)
.venv\Lib\site-packages\sqlalchemy\orm\unitofwork.py:641: in execute
    util.preloaded.orm_persistence.save_obj(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:94: in save_obj
    _emit_insert_statements(
.venv\Lib\site-packages\sqlalchemy\orm\persistence.py:1234: in _emit_insert_statements
    result = connection.execute(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1421: in execute
    return meth(
.venv\Lib\site-packages\sqlalchemy\sql\elements.py:526: in _execute_on_connection
    return connection._execute_clauseelement(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1643: in _execute_clauseelement
    ret = self._execute_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1848: in _execute_context
    return self._exec_single_context(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1988: in _exec_single_context
    self._handle_dbapi_exception(
.venv\Lib\site-packages\sqlalchemy\engine\base.py:2365: in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
.venv\Lib\site-packages\sqlalchemy\engine\base.py:1969: in _exec_single_context
    self.dialect.do_execute(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sqlalchemy.dialects.sqlite.pysqlite.SQLiteDialect_pysqlite object at 0x00000236267B93A0>
cursor = <sqlite3.Cursor object at 0x000002362684A9C0>
statement = 'INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_mon...ive_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'
parameters = (1, 1, 1403, 12, 29, '2026-12-19 19:24:46.865750', ...)
context = <sqlalchemy.dialects.sqlite.base.SQLiteExecutionContext object at 0x0000023626B2A930>

    def do_execute(self, cursor, statement, parameters, context=None):
>       cursor.execute(statement, parameters)
E       sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) SHARE_EFFECTIVE_DATE_BEFORE_SOFTWARE_USE
E       [SQL: INSERT INTO canonical_share_observations (company_id, shares_outstanding, effective_jalali_year, effective_jalali_month, effective_jalali_day, recorded_at, recorded_by, change_reason, supersedes_observation_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)]
E       [parameters: (1, 1, 1403, 12, 29, '2026-12-19 19:24:46.865750', 'test-operator', 'historical baseline', None)]
E       (Background on this error at: https://sqlalche.me/e/20/gkpj)

.venv\Lib\site-packages\sqlalchemy\engine\default.py:952: IntegrityError

The above exception was the direct cause of the following exception:

share_session = (<sqlalchemy.orm.session.Session object at 0x000002362681A2D0>, 1)

    def test_manual_share_date_may_precede_explicit_software_start(share_session):
        session, company_id = share_session
>       receipt = record_share_observation(
            session, company_id=company_id, shares_outstanding=1,
            effective_jalali_date=(1403, 12, 29),
            recorded_by="test-operator", change_reason="historical baseline",
        )

src\tests\test_canonical_share_history.py:244:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000002362681A2D0>, company_id = 1, shares_outstanding = 1
effective_jalali_date = (1403, 12, 29), recorded_by = 'test-operator', change_reason = 'historical baseline'
supersedes_observation_id = None

    def record_share_observation(
        session: Session,
        *,
        company_id: int,
        shares_outstanding: int,
        effective_jalali_date: tuple[int, int, int],
        recorded_by: str,
        change_reason: str,
        supersedes_observation_id: int | None = None,
    ) -> ShareObservationReceipt:
        """Append a company-total observation; corrections must name their parent.

        ``recorded_at`` is deliberately not accepted from callers. The service
        generates it in UTC. ``recorded_by`` is an operator-supplied identifier,
        not an authenticated principal: this standalone UI has no auth provider.
        ``change_reason`` is mandatory for every observation/correction. The caller
        owns the Session transaction and must commit after the UI action succeeds.
        """
        if type(recorded_by) is not str or not recorded_by.strip() or len(recorded_by.strip()) > 120:
            raise ShareObservationError("SHARE_RECORDED_BY_REQUIRED")
        if type(change_reason) is not str or not change_reason.strip() or len(change_reason.strip()) > 500:
            raise ShareObservationError("SHARE_CHANGE_REASON_REQUIRED")
        recorded_by = recorded_by.strip()
        change_reason = change_reason.strip()
        if type(company_id) is not int or company_id <= 0:
            raise ShareObservationError("SHARE_COMPANY_ID_INVALID")
        if type(shares_outstanding) is not int or not 0 <= shares_outstanding <= MAX_SHARES:
            raise ShareObservationError("SHARE_COUNT_INVALID")
        try:
            effective = validate_jalali_date(effective_jalali_date,
                                             label="effective_jalali_date")
        except ValueError as exc:
            raise ShareObservationError("SHARE_EFFECTIVE_DATE_INVALID") from exc

        company = session.get(Company, company_id)
        if company is None or not company.is_active:
            raise ShareObservationError("SHARE_COMPANY_NOT_FOUND_OR_INACTIVE")
        lifecycle = session.get(CompanySoftwareLifecycle, company_id)
        if lifecycle is None:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_REQUIRED")
        try:
            validate_jalali_date((
                lifecycle.software_use_start_jalali_year,
                lifecycle.software_use_start_jalali_month,
                lifecycle.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except ValueError as exc:
            raise ShareObservationError("COMPANY_SOFTWARE_USE_START_INVALID") from exc
        # Lifecycle start records when Analyzer began maintaining the issuer;
        # historical share-effective dates may legitimately precede that date.

        same_date = (
            CanonicalShareObservation.company_id == company_id,
            CanonicalShareObservation.effective_jalali_year == effective[0],
            CanonicalShareObservation.effective_jalali_month == effective[1],
            CanonicalShareObservation.effective_jalali_day == effective[2],
        )
        if supersedes_observation_id is None:
            existing = session.scalar(select(CanonicalShareObservation).where(
                *same_date,
                CanonicalShareObservation.supersedes_observation_id.is_(None),
            ))
            if existing is not None:
                raise ShareObservationError("SHARE_OBSERVATION_EXISTS_CORRECTION_REQUIRED")
        else:
            if type(supersedes_observation_id) is not int or supersedes_observation_id <= 0:
                raise ShareObservationError("SHARE_SUPERSESSION_ID_INVALID")
            previous = session.get(CanonicalShareObservation, supersedes_observation_id)
            if (previous is None or previous.company_id != company_id
                    or (previous.effective_jalali_year, previous.effective_jalali_month,
                        previous.effective_jalali_day) != effective):
                raise ShareObservationError("SHARE_SUPERSESSION_IDENTITY_MISMATCH")
            successor = session.scalar(select(CanonicalShareObservation.share_observation_id).where(
                CanonicalShareObservation.supersedes_observation_id == previous.share_observation_id,
            ))
            if successor is not None:
                raise ShareObservationError("SHARE_OBSERVATION_ALREADY_SUPERSEDED")
            if previous.shares_outstanding == shares_outstanding:
                raise ShareObservationError("SHARE_OBSERVATION_DUPLICATE_VALUE")

        row = CanonicalShareObservation(
            company_id=company_id,
            shares_outstanding=shares_outstanding,
            effective_jalali_year=effective[0],
            effective_jalali_month=effective[1],
            effective_jalali_day=effective[2],
            recorded_at=datetime.now(timezone.utc).replace(tzinfo=None),
            recorded_by=recorded_by,
            change_reason=change_reason,
            supersedes_observation_id=supersedes_observation_id,
        )
        session.add(row)
        try:
            session.flush()
            session.refresh(row, attribute_names=["recorded_at"])
        except IntegrityError as exc:
            session.rollback()
>           raise ShareObservationError("SHARE_OBSERVATION_CONFLICT") from exc
E           src.ingestion.share_history.ShareObservationError: SHARE_OBSERVATION_CONFLICT

src\ingestion\share_history.py:133: ShareObservationError
=============================================== short test summary info ===============================================
FAILED src/tests/test_company_csv_import.py::test_company_csv_accepts_historical_share_date_before_analyzer_start - src.companies.service.CompanyConfigurationError: SHARE_OBSERVATION_CONFLICT
FAILED src/tests/test_canonical_share_history.py::test_manual_share_date_may_precede_explicit_software_start - src.ingestion.share_history.ShareObservationError: SHARE_OBSERVATION_CONFLICT
2 failed, 38 passed in 7.62s