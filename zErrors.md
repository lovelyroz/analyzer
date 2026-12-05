(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_task018_20261206 src\tests\test_excel_adapter.py src\tests\test_excel_canonical_input.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_codal_digit_normalization.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py
...............................F.FFFFFFFFFFFF..FF............................................................... [ 82%]
.......................                                                                                          [100%]
====================================================== FAILURES =======================================================
___________________________ test_valid_batch_returns_immutable_writer_owned_executable_plan ___________________________

    def test_valid_batch_returns_immutable_writer_owned_executable_plan():
        candidate = _candidate()
>       plan = prepare_canonical_batch((candidate,), revision=_revision())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:147:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...al_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
____________________ test_identical_in_batch_duplicate_collapses_and_payload_conflict_rejects_all _____________________

    def test_identical_in_batch_duplicate_collapses_and_payload_conflict_rejects_all():
        candidate = _candidate()
>       plan = prepare_canonical_batch((candidate, candidate), revision=_revision())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:172:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...val_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None))
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
_______ test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>0] ________

provenance_change = <function <lambda> at 0x0000026B44F70FE0>

    @pytest.mark.parametrize("provenance_change", [
        lambda candidate: replace(candidate, template_sha256="c" * 64),
        lambda candidate: replace(
            candidate, source_header_id="header-prior", source_header_approval_ref="approval-header-prior",
        ),
        lambda candidate: replace(
            candidate, source_label_id="label-prior", source_label_approval_ref="approval-label-prior",
        ),
        lambda candidate: replace(candidate, extraction_owner="table-body-alternate"),
    ])
    def test_economically_identical_duplicates_with_different_provenance_reject_order_independently(provenance_change):
        candidate = _candidate()
        alternate = provenance_change(candidate)
        diagnostics = []
        for batch in ((candidate, alternate), (alternate, candidate)):
            with pytest.raises(AdmissionRejected) as exc:
                prepare_canonical_batch(batch, revision=_revision())
            diagnostics.append(exc.value.diagnostics)
        assert diagnostics[0] == diagnostics[1]
>       assert diagnostics[0][0].code is AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT
E       AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'>
E        +  where <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> = AdmissionDiagnostic(code=<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>, identity=('version-1', 'metric-sales')).code
E        +  and   <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'> = AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT

src\tests\test_canonical_ingestion_admission.py:200: AssertionError
_______ test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>1] ________

provenance_change = <function <lambda> at 0x0000026B44F70AE0>

    @pytest.mark.parametrize("provenance_change", [
        lambda candidate: replace(candidate, template_sha256="c" * 64),
        lambda candidate: replace(
            candidate, source_header_id="header-prior", source_header_approval_ref="approval-header-prior",
        ),
        lambda candidate: replace(
            candidate, source_label_id="label-prior", source_label_approval_ref="approval-label-prior",
        ),
        lambda candidate: replace(candidate, extraction_owner="table-body-alternate"),
    ])
    def test_economically_identical_duplicates_with_different_provenance_reject_order_independently(provenance_change):
        candidate = _candidate()
        alternate = provenance_change(candidate)
        diagnostics = []
        for batch in ((candidate, alternate), (alternate, candidate)):
            with pytest.raises(AdmissionRejected) as exc:
                prepare_canonical_batch(batch, revision=_revision())
            diagnostics.append(exc.value.diagnostics)
        assert diagnostics[0] == diagnostics[1]
>       assert diagnostics[0][0].code is AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT
E       AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'>
E        +  where <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> = AdmissionDiagnostic(code=<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>, identity=('version-1', 'metric-sales')).code
E        +  and   <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'> = AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT

src\tests\test_canonical_ingestion_admission.py:200: AssertionError
_______ test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>2] ________

provenance_change = <function <lambda> at 0x0000026B44F70D60>

    @pytest.mark.parametrize("provenance_change", [
        lambda candidate: replace(candidate, template_sha256="c" * 64),
        lambda candidate: replace(
            candidate, source_header_id="header-prior", source_header_approval_ref="approval-header-prior",
        ),
        lambda candidate: replace(
            candidate, source_label_id="label-prior", source_label_approval_ref="approval-label-prior",
        ),
        lambda candidate: replace(candidate, extraction_owner="table-body-alternate"),
    ])
    def test_economically_identical_duplicates_with_different_provenance_reject_order_independently(provenance_change):
        candidate = _candidate()
        alternate = provenance_change(candidate)
        diagnostics = []
        for batch in ((candidate, alternate), (alternate, candidate)):
            with pytest.raises(AdmissionRejected) as exc:
                prepare_canonical_batch(batch, revision=_revision())
            diagnostics.append(exc.value.diagnostics)
        assert diagnostics[0] == diagnostics[1]
>       assert diagnostics[0][0].code is AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT
E       AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'>
E        +  where <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> = AdmissionDiagnostic(code=<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>, identity=('version-1', 'metric-sales')).code
E        +  and   <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'> = AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT

src\tests\test_canonical_ingestion_admission.py:200: AssertionError
_______ test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>3] ________

provenance_change = <function <lambda> at 0x0000026B44F70B80>

    @pytest.mark.parametrize("provenance_change", [
        lambda candidate: replace(candidate, template_sha256="c" * 64),
        lambda candidate: replace(
            candidate, source_header_id="header-prior", source_header_approval_ref="approval-header-prior",
        ),
        lambda candidate: replace(
            candidate, source_label_id="label-prior", source_label_approval_ref="approval-label-prior",
        ),
        lambda candidate: replace(candidate, extraction_owner="table-body-alternate"),
    ])
    def test_economically_identical_duplicates_with_different_provenance_reject_order_independently(provenance_change):
        candidate = _candidate()
        alternate = provenance_change(candidate)
        diagnostics = []
        for batch in ((candidate, alternate), (alternate, candidate)):
            with pytest.raises(AdmissionRejected) as exc:
                prepare_canonical_batch(batch, revision=_revision())
            diagnostics.append(exc.value.diagnostics)
        assert diagnostics[0] == diagnostics[1]
>       assert diagnostics[0][0].code is AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT
E       AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'>
E        +  where <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> = AdmissionDiagnostic(code=<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>, identity=('version-1', 'metric-sales')).code
E        +  and   <AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT: 'DUPLICATE_PROVENANCE_CONFLICT'> = AdmissionCode.DUPLICATE_PROVENANCE_CONFLICT

src\tests\test_canonical_ingestion_admission.py:200: AssertionError
__________________________ test_source_zero_and_approved_zero_fallback_have_distinct_states ___________________________

    def test_source_zero_and_approved_zero_fallback_have_distinct_states():
        reported_zero = _candidate(value=Decimal(0), source_text="0")
>       reported_plan = prepare_canonical_batch((reported_zero,), revision=_revision())
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:205:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...al_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
________________ test_blank_observation_builds_candidate_only_through_explicit_approved_fallback_path _________________

    def test_blank_observation_builds_candidate_only_through_explicit_approved_fallback_path():
        observation, match, spec = _blank_observation_and_match()
        with pytest.raises(CandidateValidationError) as exc:
            build_candidate_submission(observation, match, coordinate="B2", spec=spec)
        assert exc.value.code == "SOURCE_VALUE_MISSING"
        with pytest.raises(CandidateValidationError) as exc:
            build_candidate_submission(
                observation, match, coordinate="B2", spec=spec,
                zero_fallback_rule=ApprovedSelection("different-metric", True, 1, "wrong-rule"),
            )
        assert exc.value.code == "ZERO_FALLBACK_APPROVAL_INVALID"

        rule = ApprovedSelection("metric-sales", True, 1, "approved-zero-fallback-rule")
        submission = build_candidate_submission(
            observation, match, coordinate="B2", spec=spec, zero_fallback_rule=rule,
        )
        assert submission.candidate.source_value_kind is CellValueKind.BLANK
        assert submission.candidate.source_text is None
        assert submission.candidate.source_native_integer is None
        assert submission.candidate.value == Decimal(0)
        assert submission.value_origin is ValueOrigin.ZERO_FALLBACK
        assert next(cell for cell in observation.cells if cell.cell_ref.coordinate == "B2").value_kind is CellValueKind.BLANK
>       plan = prepare_canonical_batch(
            (submission,), revision=_revision(source_sha=observation.source.sha256),
        )

src\tests\test_canonical_ingestion_admission.py:245:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CandidateSubmission(candidate=CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', repor...ic-sales', approved=True, candidate_count=1, approval_ref='approved-zero-fallback-rule'), other_metric_approval=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
______________________________ test_unapproved_or_inconsistent_zero_fallback_is_rejected ______________________________

    def test_unapproved_or_inconsistent_zero_fallback_is_rejected():
        blank_candidate = _candidate(value=Decimal(0), value_kind=CellValueKind.BLANK, source_text=None)
        with pytest.raises(AdmissionRejected) as exc:
            prepare_canonical_batch((CandidateSubmission(blank_candidate, value_origin=ValueOrigin.ZERO_FALLBACK),), revision=_revision())
>       assert AdmissionCode.ZERO_FALLBACK_APPROVAL_MISSING in _codes(exc)
E       AssertionError: assert <AdmissionCode.ZERO_FALLBACK_APPROVAL_MISSING: 'ZERO_FALLBACK_APPROVAL_MISSING'> in {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>}
E        +  where <AdmissionCode.ZERO_FALLBACK_APPROVAL_MISSING: 'ZERO_FALLBACK_APPROVAL_MISSING'> = AdmissionCode.ZERO_FALLBACK_APPROVAL_MISSING
E        +  and   {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>} = _codes(<ExceptionInfo AdmissionRejected('REPORT_TYPE_UNSUPPORTED') tblen=2>)

src\tests\test_canonical_ingestion_admission.py:267: AssertionError
_________________________ test_existing_identical_fact_is_unchanged_and_conflict_is_rejected __________________________

    def test_existing_identical_fact_is_unchanged_and_conflict_is_rejected():
        candidate = _candidate()
>       initial = prepare_canonical_batch((candidate,), revision=_revision())
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:278:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...al_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
__________________________ test_correction_uses_new_version_and_preserves_the_prior_version ___________________________

    def test_correction_uses_new_version_and_preserves_the_prior_version():
        original_candidate = _candidate()
>       original = prepare_canonical_batch((original_candidate,), revision=_revision())
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:302:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...al_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
_______________________________ test_missing_and_ambiguous_identities_reject_the_batch ________________________________

    def test_missing_and_ambiguous_identities_reject_the_batch():
        with pytest.raises(AdmissionRejected) as exc:
            prepare_canonical_batch((replace(_candidate(), source_currency=""),), revision=_revision())
        assert AdmissionCode.IDENTITY_MISSING in _codes(exc)

        ambiguous_dims = _candidate(
            dimensions=(("dimension-region", "north"), ("dimension-region", "south")),
            dimension_refs=(("dimension-region", "approval-region", "north", "approval-north"),
                            ("dimension-region", "approval-region", "south", "approval-south")),
        )
        with pytest.raises(AdmissionRejected) as exc:
            prepare_canonical_batch((ambiguous_dims,), revision=_revision())
>       assert AdmissionCode.MAPPING_AMBIGUOUS in _codes(exc)
E       AssertionError: assert <AdmissionCode.MAPPING_AMBIGUOUS: 'MAPPING_AMBIGUOUS'> in {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>}
E        +  where <AdmissionCode.MAPPING_AMBIGUOUS: 'MAPPING_AMBIGUOUS'> = AdmissionCode.MAPPING_AMBIGUOUS
E        +  and   {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>} = _codes(<ExceptionInfo AdmissionRejected('REPORT_TYPE_UNSUPPORTED') tblen=2>)

src\tests\test_canonical_ingestion_admission.py:332: AssertionError
_______________________________ test_other_metric_requires_its_exact_approved_identity ________________________________

    def test_other_metric_requires_its_exact_approved_identity():
        candidate = _candidate(metric="OTHER_MISC_APPROVED")
        with pytest.raises(AdmissionRejected) as exc:
            prepare_canonical_batch((candidate,), revision=_revision())
>       assert AdmissionCode.OTHER_APPROVAL_MISSING in _codes(exc)
E       AssertionError: assert <AdmissionCode.OTHER_APPROVAL_MISSING: 'OTHER_APPROVAL_MISSING'> in {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>}
E        +  where <AdmissionCode.OTHER_APPROVAL_MISSING: 'OTHER_APPROVAL_MISSING'> = AdmissionCode.OTHER_APPROVAL_MISSING
E        +  and   {<AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'>} = _codes(<ExceptionInfo AdmissionRejected('REPORT_TYPE_UNSUPPORTED') tblen=2>)

src\tests\test_canonical_ingestion_admission.py:339: AssertionError
__________________ test_unwrapped_raw_observation_is_rejected_and_no_transaction_side_effects_exist ___________________

    def test_unwrapped_raw_observation_is_rejected_and_no_transaction_side_effects_exist():
        class SessionSpy:
            calls = 0

            def begin(self):
                self.calls += 1

            def commit(self):
                self.calls += 1

        session = SessionSpy()
        with pytest.raises(AdmissionRejected) as exc:
            prepare_canonical_batch((object(),), revision=_revision())
        assert AdmissionCode.CANDIDATE_TYPE_INVALID in _codes(exc)
>       plan = prepare_canonical_batch((_candidate(),), revision=_revision())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:374:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...al_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None),)
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
_______________________ test_plan_and_diagnostics_are_deterministic_independent_of_input_order ________________________

    def test_plan_and_diagnostics_are_deterministic_independent_of_input_order():
        first = _candidate(value=Decimal("3"), source_text="3")
        second = _candidate(value=Decimal("4"), source_text="4", metric="metric-cost")
>       forward = prepare_canonical_batch((first, second), revision=_revision())
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_canonical_ingestion_admission.py:383:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

submissions = (CanonicalInputCandidate(company_id='company-1', report_type_id='report-periodic', report_version_id='version-1', temp...val_ref='approval-label', source_header_approval_ref='approval-header', dimension_approval_refs=(), source_token=None))
revision = RevisionContext(report_id='report-1', report_version_id='version-1', company_id='company-1', source_identity='codal-re...raction_standard_id='standard-v1', extraction_standard_approval_ref='approval-standard-v1', supersedes_version_id=None)
existing_versions = (), existing_facts = ()

    def prepare_canonical_batch(
        submissions: tuple[CandidateSubmission, ...] | list[CandidateSubmission],
        *,
        revision: RevisionContext,
        existing_versions: tuple[ExistingReportVersion, ...] = (),
        existing_facts: tuple[PlannedFact, ...] = (),
    ) -> CanonicalPersistencePlan:
        """Validate a whole report-version batch and return a writer-compatible plan.

        This function never opens a database, starts a transaction, commits, or
        mutates its inputs. Existing state is supplied as immutable snapshots.
        """
        diagnostics: list[AdmissionDiagnostic] = []
        if not submissions:
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_EMPTY))
        if not isinstance(revision, RevisionContext):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.BATCH_CONTEXT_INVALID))
            raise _rejected(diagnostics)
        _validate_revision(revision, diagnostics)
        if any(item.code is AdmissionCode.BATCH_CONTEXT_INVALID for item in diagnostics):
            raise _rejected(diagnostics)

        known_versions: dict[str, ExistingReportVersion] = {}
        for version in existing_versions:
            prior = known_versions.get(version.report_version_id)
            if prior is not None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))
            else:
                known_versions[version.report_version_id] = version
        if revision.supersedes_version_id is not None:
            prior = known_versions.get(revision.supersedes_version_id)
            if prior is None:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_TARGET_MISSING))
            elif prior.report_id != revision.report_id or prior.report_version_id == revision.report_version_id:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SUPERSESSION_IDENTITY_INVALID))
            elif prior.revision_identity == revision.revision_identity:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        same_revision_versions = [
            item for item in existing_versions
            if item.source_identity == revision.source_identity and item.revision_identity == revision.revision_identity        ]
        if any(item.report_version_id != revision.report_version_id for item in same_revision_versions):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.SOURCE_REVISION_REUSED))

        existing_version = known_versions.get(revision.report_version_id)
        if existing_version is not None and (
            existing_version.report_id != revision.report_id
            or existing_version.source_identity != revision.source_identity
            or existing_version.revision_identity != revision.revision_identity
            or not isinstance(existing_version.source_artifact_sha256, str)
            or normalize_sha256(existing_version.source_artifact_sha256) != normalize_sha256(revision.source_artifact_sha256)
            or existing_version.extraction_standard_id != revision.extraction_standard_id
        ):
            diagnostics.append(AdmissionDiagnostic(AdmissionCode.EXISTING_VERSION_CONFLICT))

        planned: list[PlannedFact] = []
        for submission in submissions:
            if isinstance(submission, CanonicalInputCandidate):
                submission = CandidateSubmission(candidate=submission)
            if not isinstance(submission, CandidateSubmission):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if not isinstance(submission.record_kind, SubmittedRecordKind):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            if submission.record_kind is SubmittedRecordKind.RAW_ROW:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.RAW_ROW_PROHIBITED))
                continue
            if submission.record_kind is SubmittedRecordKind.CALCULATED:
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CALCULATED_FACT_PROHIBITED))
                continue
            if not isinstance(submission.candidate, CanonicalInputCandidate):
                diagnostics.append(AdmissionDiagnostic(AdmissionCode.CANDIDATE_TYPE_INVALID))
                continue
            fact = _prepare_fact(submission, revision, diagnostics)
            if fact is not None:
                planned.append(fact)

        if diagnostics:
>           raise _rejected(diagnostics)
E           src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED,REPORT_TYPE_UNSUPPORTED

src\ingestion\canonical_admission.py:299: AdmissionRejected
=============================================== short test summary info ===============================================
FAILED src/tests/test_canonical_ingestion_admission.py::test_valid_batch_returns_immutable_writer_owned_executable_plan - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_identical_in_batch_duplicate_collapses_and_payload_conflict_rejects_all - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>0] - AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICA...
FAILED src/tests/test_canonical_ingestion_admission.py::test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>1] - AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICA...
FAILED src/tests/test_canonical_ingestion_admission.py::test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>2] - AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICA...
FAILED src/tests/test_canonical_ingestion_admission.py::test_economically_identical_duplicates_with_different_provenance_reject_order_independently[<lambda>3] - AssertionError: assert <AdmissionCode.REPORT_TYPE_UNSUPPORTED: 'REPORT_TYPE_UNSUPPORTED'> is <AdmissionCode.DUPLICA...
FAILED src/tests/test_canonical_ingestion_admission.py::test_source_zero_and_approved_zero_fallback_have_distinct_states - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_blank_observation_builds_candidate_only_through_explicit_approved_fallback_path - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_unapproved_or_inconsistent_zero_fallback_is_rejected - AssertionError: assert <AdmissionCode.ZERO_FALLBACK_APPROVAL_MISSING: 'ZERO_FALLBACK_APPROVAL_MISSING'> in {<Admiss...
FAILED src/tests/test_canonical_ingestion_admission.py::test_existing_identical_fact_is_unchanged_and_conflict_is_rejected - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_correction_uses_new_version_and_preserves_the_prior_version - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_missing_and_ambiguous_identities_reject_the_batch - AssertionError: assert <AdmissionCode.MAPPING_AMBIGUOUS: 'MAPPING_AMBIGUOUS'> in {<AdmissionCode.REPORT_TYPE_UNSUPP...
FAILED src/tests/test_canonical_ingestion_admission.py::test_other_metric_requires_its_exact_approved_identity - AssertionError: assert <AdmissionCode.OTHER_APPROVAL_MISSING: 'OTHER_APPROVAL_MISSING'> in {<AdmissionCode.REPORT_T...
FAILED src/tests/test_canonical_ingestion_admission.py::test_unwrapped_raw_observation_is_rejected_and_no_transaction_side_effects_exist - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED
FAILED src/tests/test_canonical_ingestion_admission.py::test_plan_and_diagnostics_are_deterministic_independent_of_input_order - src.ingestion.canonical_admission.AdmissionRejected: REPORT_TYPE_UNSUPPORTED,REPORT_TYPE_UNSUPPORTED
15 failed, 120 passed in 245.99s (0:04:05)