(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_recovery_artifact_parser.py src\tests\test_recovery_artifact_schemas_v1.py src\tests\test_recovery_artifact_resource_boundaries_v1.py
...................................................................F.................F..FF.F...F............. [ 53%]
....................FF.........................................................................               [100%]
===================================================== FAILURES =====================================================
_________________ test_manifest_accepts_index_attachment_to_inventoried_table_before_registry_gate _________________

    def test_manifest_accepts_index_attachment_to_inventoried_table_before_registry_gate():
        artifact = _manifest_artifact()
        objects = artifact["payload"]["expected_inventory"]["objects"]
        objects.append({
            "object_type": "index", "object_name": "synthetic_index",
            "attached_to": "synthetic_forbidden_table", "requiredness": "FORBIDDEN",
            "canonical_definition": None, "definition_sha256": None,
            "variance_policy": "EXACT_ONLY", "allowed_variances": [],
        })
        objects.sort(key=lambda item: (item["object_type"].encode("utf-8"), item["object_name"].encode("utf-8")))
        with pytest.raises(ArtifactInputError) as caught:
>           _validate_manifest(artifact["payload"])

src\tests\test_recovery_artifact_schemas_v1.py:510:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

payload = {'manifest_id': 'manifest-test-1', 'manifest_version': '1.0.0', 'status': 'DRAFT', 'target_lineage': 'CLEAN_V1', ...}

    def _validate_manifest(payload: Any) -> None:
        unsupported: list[str] = []
        p = _exact(payload, "payload", {
            "manifest_id", "manifest_version", "status", "target_lineage", "source_evidence",
            "sqlite_compatibility", "canonicalization", "expected_inventory", "data_invariants",
            "integrity_baseline", "postconditions", "recovery_scope", "backup_restore",
            "verifier_requirement", "approval_policy",
        })
        _str(p["manifest_id"], "payload.manifest_id", 1, 128)
        _str(p["manifest_version"], "payload.manifest_version", 1, 64)
        _enum(p["status"], "payload.status", {"DRAFT", "REVIEWED", "APPROVED_FOR_MATCHING", "RETIRED"})
        _str(p["target_lineage"], "payload.target_lineage", 1, 128)
        _validate_source_evidence(p["source_evidence"])

        q = _exact(p["sqlite_compatibility"], "payload.sqlite_compatibility", {
            "minimum_version", "maximum_version", "required_compile_options",
            "forbidden_compile_options", "required_capabilities",
        })
        _str(q["minimum_version"], "payload.sqlite_compatibility.minimum_version")
        if q["maximum_version"] is not None:
            _str(q["maximum_version"], "payload.sqlite_compatibility.maximum_version")
        for name in ("required_compile_options", "forbidden_compile_options", "required_capabilities"):
            _strings(q[name], "payload.sqlite_compatibility." + name, sorted_unique=True)

        q = _exact(p["canonicalization"], "payload.canonicalization", {
            "profile_id", "profile_version", "algorithm", "inventory_algorithm",
            "object_digest_algorithm", "object_domain_prefix",
        })
        for name in ("profile_id", "profile_version", "inventory_algorithm"):
            _str(q[name], "payload.canonicalization." + name)
        if q["algorithm"] != "RFC8785-JCS" or q["object_digest_algorithm"] != "SHA-256":
            _fail("payload.canonicalization", "algorithm profile is not V1")
        if q["object_domain_prefix"] != "ANALYZER-SQLITE-OBJECT-V1\n":
            _fail("payload.canonicalization.object_domain_prefix", "does not match V1")

        inv = _exact(p["expected_inventory"], "payload.expected_inventory", {"objects", "unknown_object_policy"})
        if inv["unknown_object_policy"] != "REJECT_UNLESS_EXPLICITLY_LISTED":
            _fail("payload.expected_inventory.unknown_object_policy", "unsupported policy")
        seen_objects: list[tuple[str, str]] = []
        attached_references: list[tuple[str, str, str]] = []
        canonical_owner_references: list[tuple[str, str, str]] = []
        for i, raw in enumerate(_array(inv["objects"], "payload.expected_inventory.objects", 1)):
            path = f"payload.expected_inventory.objects[{i}]"
            item = _exact(raw, path, {
                "object_type", "object_name", "attached_to", "requiredness", "canonical_definition",
                "definition_sha256", "variance_policy", "allowed_variances",
            })
            kind = _enum(item["object_type"], path + ".object_type", {
                "table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"
            })
            name = _str(item["object_name"], path + ".object_name")
            seen_objects.append((kind, name))
            if kind in {"index", "trigger"}:
                attached_to = _str(item["attached_to"], path + ".attached_to")
                attached_references.append((kind, name, attached_to))
            elif item["attached_to"] is not None:
                _fail(path + ".attached_to", "must be null for object types other than index or trigger")
            requiredness = _enum(item["requiredness"], path + ".requiredness", {"REQUIRED", "OPTIONAL", "FORBIDDEN"})
            if requiredness == "FORBIDDEN":
                if item["canonical_definition"] is not None or item["definition_sha256"] is not None:
                    _fail(path, "FORBIDDEN object must have null definition and digest")
            else:
                if not isinstance(item["canonical_definition"], dict):
                    _fail(path + ".canonical_definition", "must be an object")
                _validate_canonical_definition(kind, item["canonical_definition"], path + ".canonical_definition")
                if kind == "sequence":
                    canonical_owner_references.append((kind, name, item["canonical_definition"]["table_name"]))
                elif kind == "shadow_table":
                    canonical_owner_references.append((kind, name, item["canonical_definition"]["owning_virtual_table"]))
                _sha(item["definition_sha256"], path + ".definition_sha256")
                # Shape is checked here; canonical parser identity and semantic equivalence remain registry-gated.
                unsupported.append(f"{path}.canonical_definition requires the approved versioned canonical parser profile (G4/G10)")
            _enum(item["variance_policy"], path + ".variance_policy", {"EXACT_ONLY", "ALLOWLISTED_VARIANCE"})
            variances = _array(item["allowed_variances"], path + ".allowed_variances")
            if item["variance_policy"] == "EXACT_ONLY" and variances:
                _fail(path + ".allowed_variances", "must be empty under EXACT_ONLY")
            if item["variance_policy"] == "ALLOWLISTED_VARIANCE" and not variances:
                _fail(path + ".allowed_variances", "must be non-empty under ALLOWLISTED_VARIANCE")
            _validate_variances(variances, path + ".allowed_variances")
            if variances:
                unsupported.append(path + ".allowed_variances requires the approved versioned field-path allowlist (G4)")
        if seen_objects != sorted(set(seen_objects), key=lambda pair: (pair[0].encode("utf-8"), pair[1].encode("utf-8"))):
            _fail("payload.expected_inventory.objects", "descriptors must be unique and sorted by (object_type, object_name)")

        object_types_by_name: dict[str, set[str]] = {}
        for object_type, object_name in seen_objects:
            object_types_by_name.setdefault(object_name, set()).add(object_type)
        for source_type, source_name, target_name in attached_references:
            allowed_targets = {"table"} if source_type == "index" else {"table", "view"}
            if not object_types_by_name.get(target_name, set()).intersection(allowed_targets):
                _fail(
                    f"payload.expected_inventory.{source_type}:{source_name}.attached_to",
                    "must reference an inventoried table (index) or table/view (trigger)",
                )
        for source_type, source_name, target_name in canonical_owner_references:
            allowed_target = "table" if source_type == "sequence" else "virtual_table"
            if allowed_target not in object_types_by_name.get(target_name, set()):
                _fail(
                    f"payload.expected_inventory.{source_type}:{source_name}.canonical_definition",
                    f"must reference an inventoried {allowed_target}",
                )

        # Validate the complete structural invariant contract before applying the G2 registry gate.
        invariant_ids: set[str] = set()
        for i, raw in enumerate(_array(p["data_invariants"], "payload.data_invariants")):
            path = f"payload.data_invariants[{i}]"
            item = _exact(raw, path, {
                "invariant_id", "query_id", "query_version", "read_only", "parameters",
                "expected_result", "comparator", "tolerance", "description",
            })
            invariant_id = _str(item["invariant_id"], path + ".invariant_id")
            if invariant_id in invariant_ids:
                _fail(path + ".invariant_id", "must be unique within Manifest")
            invariant_ids.add(invariant_id)
            _str(item["query_id"], path + ".query_id")
            _str(item["query_version"], path + ".query_version")
            if item["read_only"] is not True:
                _fail(path + ".read_only", "must be exactly true")
            for field in ("parameters", "expected_result"):
                if not isinstance(item[field], dict):
                    _fail(path + "." + field, "must be a typed JSON object")
                _typed_value(item[field], path + "." + field)
            comparator = _enum(item["comparator"], path + ".comparator", {"EXACT", "EQUALS", "COUNT_EQUALS", "SET_EQUALS"})
            if item["tolerance"] is not None:
                _int(item["tolerance"], path + ".tolerance")
            if comparator == "EXACT" and item["tolerance"] is not None:
                _fail(path + ".tolerance", "must be null for EXACT comparator")
            _str(item["description"], path + ".description", 1, 1024)
            unsupported.append(path + " requires the approved query registry (G2)")

        base = _exact(p["integrity_baseline"], "payload.integrity_baseline", {
            "integrity_check_expected", "foreign_key_check_expected", "comparison_policy", "baseline_id",
        })
        if base["integrity_check_expected"] != ["ok"] or base["foreign_key_check_expected"] != [] or base["comparison_policy"] != "EXACT":
            _fail("payload.integrity_baseline", "does not match the exact V1 baseline")
        _str(base["baseline_id"], "payload.integrity_baseline.baseline_id")

        post_ids: list[str] = []
        for i, raw in enumerate(_array(p["postconditions"], "payload.postconditions")):
            path = f"payload.postconditions[{i}]"
            item = _exact(raw, path, {"postcondition_id", "check_id", "parameters", "expected_result", "description"})
            post_ids.append(_str(item["postcondition_id"], path + ".postcondition_id"))
            _str(item["check_id"], path + ".check_id")
            if not isinstance(item["parameters"], dict) or not isinstance(item["expected_result"], dict):
                _fail(path, "parameters and expected_result must be typed JSON objects")
            _str(item["description"], path + ".description")
        if len(post_ids) != len(set(post_ids)):
            _fail("payload.postconditions", "postcondition_id must be unique")

        scope = _exact(p["recovery_scope"], "payload.recovery_scope", {"target_lineage", "operations", "forbidden_operations"})
        if scope["target_lineage"] != p["target_lineage"]:
            _fail("payload.recovery_scope.target_lineage", "must equal Manifest target_lineage")
        operations = _array(scope["operations"], "payload.recovery_scope.operations", 1)
        operation_ids: list[str] = []
        for i, raw in enumerate(operations):
            path = f"payload.recovery_scope.operations[{i}]"
            item = _exact(raw, path, {"operation_id", "operation_type", "target_objects", "inputs", "preconditions", "postconditions", "description"})
            operation_ids.append(_str(item["operation_id"], path + ".operation_id"))
            _str(item["operation_type"], path + ".operation_type")
            _strings(item["target_objects"], path + ".target_objects")
            if not isinstance(item["inputs"], dict):
                _fail(path + ".inputs", "must be an object")
            for field in ("preconditions", "postconditions"):
                _array(item[field], path + "." + field)
            _str(item["description"], path + ".description")
        if len(operation_ids) != len(set(operation_ids)):
            _fail("payload.recovery_scope.operations", "operation_id must be unique")
        _strings(scope["forbidden_operations"], "payload.recovery_scope.forbidden_operations", sorted_unique=True)
        required_forbidden = {"INFER_MIGRATION_HISTORY", "INSERT_SYNTHETIC_HISTORY", "DELETE_UNKNOWN_OBJECT", "OVERWRITE_SOURCE_BACKUP"}
        if not required_forbidden.issubset(set(scope["forbidden_operations"])):
            _fail("payload.recovery_scope.forbidden_operations", "required forbidden operation is absent")

        backup = _exact(p["backup_restore"], "payload.backup_restore", {
            "restore_plan_id", "backup_method_id", "wal_policy", "backup_retention",
            "restore_method_id", "rollback_required", "source_backup_immutable",
        })
        _str(backup["restore_plan_id"], "payload.backup_restore.restore_plan_id")
        _str(backup["backup_method_id"], "payload.backup_restore.backup_method_id")
        _enum(backup["wal_policy"], "payload.backup_restore.wal_policy", {"SQLITE_CONSISTENT_SNAPSHOT_REQUIRED"})
        _str(backup["backup_retention"], "payload.backup_restore.backup_retention")
        _str(backup["restore_method_id"], "payload.backup_restore.restore_method_id")
        if backup["rollback_required"] is not True or backup["source_backup_immutable"] is not True:
            _fail("payload.backup_restore", "rollback_required and source_backup_immutable must be true")

        verifier = _exact(p["verifier_requirement"], "payload.verifier_requirement", {
            "verifier_id", "minimum_version", "accepted_build_sha256", "capability_profile_id",
        })
        _str(verifier["verifier_id"], "payload.verifier_requirement.verifier_id")
        _str(verifier["minimum_version"], "payload.verifier_requirement.minimum_version")
        hashes = _strings(verifier["accepted_build_sha256"], "payload.verifier_requirement.accepted_build_sha256", 1, sorted_unique=True)
        for i, digest in enumerate(hashes):
            _sha(digest, f"payload.verifier_requirement.accepted_build_sha256[{i}]")
        _str(verifier["capability_profile_id"], "payload.verifier_requirement.capability_profile_id")

        policy = _exact(p["approval_policy"], "payload.approval_policy", {
            "required_approver_count", "allowed_identity_schemes", "variance_approval_required", "approval_scope",
        })
        _int(policy["required_approver_count"], "payload.approval_policy.required_approver_count", 1)
        _strings(policy["allowed_identity_schemes"], "payload.approval_policy.allowed_identity_schemes", 1, sorted_unique=True)
        if policy["variance_approval_required"] is not True:
            _fail("payload.approval_policy.variance_approval_required", "must be true")
        if policy["approval_scope"] != "EXACT_SNAPSHOT_AND_OPERATION_SET":
            _fail("payload.approval_policy.approval_scope", "unsupported approval scope")

        # No runtime registries are loaded by Milestone A. A syntactically valid
        # identifier cannot be promoted to a trusted lineage/capability/operation/
        # backup/verifier/identity profile merely because it is a non-empty string.
        unsupported.append(
            "Manifest requires the independently approved G1/G3/G4/G5/G6/G10 registries; "
            "structural field checks do not establish registry membership"
        )
>       raise _UnsupportedComponent("; ".join(unsupported))
E       src.preflight.recovery_artifact_schemas_v1._UnsupportedComponent: Manifest requires the independently approved G1/G3/G4/G5/G6/G10 registries; structural field checks do not establish registry membership

src\preflight\recovery_artifact_schemas_v1.py:729: _UnsupportedComponent
__________________________ test_report_exact_match_rejects_not_run_data_invariant_result ___________________________

    def test_report_exact_match_rejects_not_run_data_invariant_result():
        payload = _report_payload()
        payload["data_invariant_results"] = [{
            "invariant_id": "invariant-1",
            "query_id": "query-1",
            "query_version": "1",
            "status": "NOT_RUN",
            "expected_result_sha256": None,
            "actual_result_sha256": None,
            "row_count": None,
            "diagnostic_code": "NOT_EXECUTED",
            "evidence_ref": None,
        }]
        payload["match_result"] = "EXACT_MATCH"
>       with pytest.raises(ArtifactInputError, match="EXACT_MATCH is forbidden"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'EXACT_MATCH is forbidden'
E         Actual message: 'INVALID_ARTIFACT_SCHEMA: payload.match_result: EXACT_MATCH requires all invariant/integrity checks and object results to PASS/MATCH and an EXACT baseline'

src\tests\test_recovery_artifact_schemas_v1.py:787: AssertionError
__________________________ test_report_exact_match_rejects_unavailable_integrity_evidence __________________________

    def test_report_exact_match_rejects_unavailable_integrity_evidence():
        payload = _report_payload()
        payload["integrity_results"]["integrity_check"]["status"] = "NOT_RUN"
        payload["match_result"] = "EXACT_MATCH"
>       with pytest.raises(ArtifactInputError, match="EXACT_MATCH is forbidden"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'EXACT_MATCH is forbidden'
E         Actual message: 'INVALID_ARTIFACT_SCHEMA: payload.match_result: EXACT_MATCH requires all invariant/integrity checks and object results to PASS/MATCH and an EXACT baseline'

src\tests\test_recovery_artifact_schemas_v1.py:820: AssertionError
____________________ test_report_matching_result_rejects_failed_integrity_or_different_baseline ____________________

    def test_report_matching_result_rejects_failed_integrity_or_different_baseline():
        payload = _report_payload()
        payload["integrity_results"]["integrity_check"]["status"] = "FAIL"
        payload["integrity_results"]["integrity_check"]["rows"] = ["not ok"]
        payload["match_result"] = "EXPLAINED_VARIANCE"
>       with pytest.raises(ArtifactInputError, match="cannot produce a matching result"):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'cannot produce a matching result'
E         Actual message: 'INVALID_ARTIFACT_SCHEMA: payload.match_result: EXPLAINED_VARIANCE requires at least one variance result, passing invariant/integrity checks, an EXACT baseline, and only MATCH/EXPLAINED_VARIANCE object results'

src\tests\test_recovery_artifact_schemas_v1.py:829: AssertionError
________________________ test_report_explained_variance_requires_matching_variance_evidence ________________________

    def test_report_explained_variance_requires_matching_variance_evidence():
        payload = _report_payload()
        payload["match_result"] = "EXPLAINED_VARIANCE"
        with pytest.raises(ArtifactInputError, match="at least one variance result"):
            _validate_report(payload)

        payload["object_results"][0]["status"] = "EXPLAINED_VARIANCE"
        with pytest.raises(ArtifactInputError, match="requires at least one variance_id"):
            _validate_report(payload)

        payload["object_results"][0]["variance_ids"] = ["variance-1"]
>       _validate_report(payload)

src\tests\test_recovery_artifact_schemas_v1.py:853:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\preflight\recovery_artifact_schemas_v1.py:998: in _validate_report
    _fail(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

path = 'payload.match_result'
message = 'EXPLAINED_VARIANCE requires at least one variance result, passing invariant/integrity checks, an EXACT baseline, and only MATCH/EXPLAINED_VARIANCE object results'
check_id = 'INVALID_ARTIFACT_SCHEMA'

    def _fail(path: str, message: str, check_id: str = "INVALID_ARTIFACT_SCHEMA") -> None:
>       raise ArtifactInputError(check_id, f"{path}: {message}")
E       src.preflight.recovery_artifacts.ArtifactInputError: INVALID_ARTIFACT_SCHEMA: payload.match_result: EXPLAINED_VARIANCE requires at least one variance result, passing invariant/integrity checks, an EXACT baseline, and only MATCH/EXPLAINED_VARIANCE object results

src\preflight\recovery_artifact_schemas_v1.py:20: ArtifactInputError
________________________ test_report_not_checked_object_result_requires_matching_limitation ________________________

    def test_report_not_checked_object_result_requires_matching_limitation():
        payload = _report_payload()
        payload["object_results"][0]["status"] = "NOT_CHECKED"
        payload["object_results"][0]["diagnostic_code"] = "OBJECT_NOT_CHECKED"
        with pytest.raises(ArtifactInputError, match="each NOT_CHECKED result requires"):
            _validate_report(payload)

        payload["limitations"] = [{
            "limitation_id": "limitation-1",
            "severity": "WARNING",
            "check_id": "OBJECT_CAPTURE",
            "diagnostic_code": "DIFFERENT_DIAGNOSTIC",
            "description": "Does not correspond to the object result",
        }]
        with pytest.raises(ArtifactInputError, match="same diagnostic_code"):
            _validate_report(payload)

        payload["limitations"][0]["diagnostic_code"] = "OBJECT_NOT_CHECKED"
>       _validate_report(payload)

src\tests\test_recovery_artifact_schemas_v1.py:910:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

payload = {'preflight_id': 'preflight-1', 'snapshot': {'backup_set_id': 'backup-set-1', 'members': [{'role': 'MAIN_DB', 'logical...rtifact_id': 'artifact-1', 'artifact_sha256': '1111111111111111111111111111111111111111111111111111111111111111'}, ...}

    def _validate_report(payload: Any) -> None:
        unsupported: list[str] = []
        p = _exact(payload, "payload", {
            "preflight_id", "snapshot", "environment", "manifest_reference", "observed_inventory",
            "schema_fingerprint", "object_results", "data_invariant_results", "integrity_results",
            "history_observation", "limitations", "match_result", "recommendation", "authorization_reference",
        })
        _str(p["preflight_id"], "payload.preflight_id")
        snap = _exact(p["snapshot"], "payload.snapshot", {
            "snapshot_id", "source_locator", "backup_artifact_id", "byte_length", "sha256_before",
            "sha256_after", "stabilized_at_utc", "backup_method_id", "wal_sidecar_state",
            "snapshot_consistency_evidence_id", "backup_set_id", "members", "set_manifest_sha256",
        })
        for field in ("snapshot_id", "source_locator", "backup_artifact_id", "backup_method_id", "snapshot_consistency_evidence_id", "backup_set_id"):
            _str(snap[field], "payload.snapshot." + field)
        _sha(snap["set_manifest_sha256"], "payload.snapshot.set_manifest_sha256")
        _validate_backup_set(snap)
        _int(snap["byte_length"], "payload.snapshot.byte_length")
        _sha(snap["sha256_before"], "payload.snapshot.sha256_before")
        _sha(snap["sha256_after"], "payload.snapshot.sha256_after")
        if snap["sha256_before"] != snap["sha256_after"]:
            _fail("payload.snapshot", "sha256_before and sha256_after must match")
        _utc(snap["stabilized_at_utc"], "payload.snapshot.stabilized_at_utc")
        _enum(snap["wal_sidecar_state"], "payload.snapshot.wal_sidecar_state", {
            "NOT_APPLICABLE", "COORDINATED_SET_INCLUDED", "CHECKPOINTED_BY_APPROVED_METHOD", "UNKNOWN"
        })

        env = _exact(p["environment"], "payload.environment", {
            "os_name", "os_version", "runtime_name", "runtime_version", "sqlite_version",
            "sqlite_source_id", "sqlite_compile_options", "verifier_id", "verifier_version",
            "verifier_build_sha256", "capability_profile_id", "capability_results",
        })
        for field in ("os_name", "os_version", "runtime_name", "runtime_version", "sqlite_version", "verifier_id", "verifier_version", "capability_profile_id"):
            _str(env[field], "payload.environment." + field)
        if env["sqlite_source_id"] is not None:
            _str(env["sqlite_source_id"], "payload.environment.sqlite_source_id")
        _strings(env["sqlite_compile_options"], "payload.environment.sqlite_compile_options", sorted_unique=True)
        _sha(env["verifier_build_sha256"], "payload.environment.verifier_build_sha256")
        capability_ids: list[str] = []
        for i, raw in enumerate(_array(env["capability_results"], "payload.environment.capability_results")):
            path = f"payload.environment.capability_results[{i}]"
            item = _exact(raw, path, {"capability_id", "available", "evidence"})
            capability_ids.append(_str(item["capability_id"], path + ".capability_id"))
            _bool(item["available"], path + ".available")
            if item["evidence"] is not None:
                _str(item["evidence"], path + ".evidence")
        if capability_ids != sorted(set(capability_ids), key=lambda s: s.encode("utf-8")):
            _fail("payload.environment.capability_results", "must be unique and sorted by capability_id")

        ref = _exact(p["manifest_reference"], "payload.manifest_reference", {"manifest_id", "manifest_version", "artifact_id", "artifact_sha256"})
        for field in ("manifest_id", "manifest_version", "artifact_id"):
            _str(ref[field], "payload.manifest_reference." + field)
        _sha(ref["artifact_sha256"], "payload.manifest_reference.artifact_sha256")

        inv = _exact(p["observed_inventory"], "payload.observed_inventory", {"raw_capture", "canonical_objects", "capture_complete"})
        raw_capture = _exact(inv["raw_capture"], "payload.observed_inventory.raw_capture", {
            "encoding", "media_type", "canonical_json", "raw_capture_sha256", "capture_complete", "capture_method_id",
        })
        if raw_capture["encoding"] != "UTF-8" or raw_capture["media_type"] != "application/json":
            _fail("payload.observed_inventory.raw_capture", "unsupported raw-capture encoding or media type")
        if not isinstance(raw_capture["canonical_json"], dict):
            _fail("payload.observed_inventory.raw_capture.canonical_json", "must be a typed JSON object")
        _typed_value(raw_capture["canonical_json"], "payload.observed_inventory.raw_capture.canonical_json")
        declared_capture_digest = _sha(raw_capture["raw_capture_sha256"], "payload.observed_inventory.raw_capture.raw_capture_sha256")
        actual_capture_digest = hashlib.sha256(canonical_json_bytes(raw_capture["canonical_json"])).hexdigest()
        if declared_capture_digest != actual_capture_digest:
            _fail("payload.observed_inventory.raw_capture.raw_capture_sha256", "does not match JCS bytes of canonical_json", "DIGEST_MISMATCH")
        _bool(raw_capture["capture_complete"], "payload.observed_inventory.raw_capture.capture_complete")
        _str(raw_capture["capture_method_id"], "payload.observed_inventory.raw_capture.capture_method_id")
        _bool(inv["capture_complete"], "payload.observed_inventory.capture_complete")
        if raw_capture["capture_complete"] is not inv["capture_complete"]:
            _fail("payload.observed_inventory.capture_complete", "must match raw_capture.capture_complete")
        unsupported.append("payload.observed_inventory.raw_capture requires the approved capture-method registry (G5)")
        canonical_keys: list[tuple[str, str]] = []
        for i, raw in enumerate(_array(inv["canonical_objects"], "payload.observed_inventory.canonical_objects")):
            path = f"payload.observed_inventory.canonical_objects[{i}]"
            item = _exact(raw, path, {"object_type", "object_name", "object_sha256", "canonical_definition"})
            kind = _enum(item["object_type"], path + ".object_type", {"table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"})
            name = _str(item["object_name"], path + ".object_name")
            canonical_keys.append((kind, name))
            _sha(item["object_sha256"], path + ".object_sha256")
            if not isinstance(item["canonical_definition"], dict):
                _fail(path + ".canonical_definition", "must be an object")
            _validate_canonical_definition(kind, item["canonical_definition"], path + ".canonical_definition")
            unsupported.append(path + ".canonical_definition requires the approved canonical parser profile (G4/G10)")
        if canonical_keys != sorted(set(canonical_keys), key=lambda pair: (pair[0].encode("utf-8"), pair[1].encode("utf-8"))):
            _fail("payload.observed_inventory.canonical_objects", "must be unique and sorted")

        fp = _exact(p["schema_fingerprint"], "payload.schema_fingerprint", {
            "algorithm", "canonicalizer_id", "canonicalizer_version", "object_count", "root_sha256", "complete",
        })
        if fp["algorithm"] != "SHA-256":
            _fail("payload.schema_fingerprint.algorithm", "must be SHA-256")
        _str(fp["canonicalizer_id"], "payload.schema_fingerprint.canonicalizer_id")
        _str(fp["canonicalizer_version"], "payload.schema_fingerprint.canonicalizer_version")
        _int(fp["object_count"], "payload.schema_fingerprint.object_count")
        _sha(fp["root_sha256"], "payload.schema_fingerprint.root_sha256")
        _bool(fp["complete"], "payload.schema_fingerprint.complete")

        # Validate closed-world result rows; semantic comparison remains registry-gated.
        object_pairs: list[tuple[str, str]] = []
        object_result_statuses: list[str] = []
        not_checked_diagnostics: list[str] = []
        for i, raw in enumerate(_array(p["object_results"], "payload.object_results")):
            path = f"payload.object_results[{i}]"
            item = _exact(raw, path, {
                "object_type", "object_name", "expected_definition_sha256", "observed_definition_sha256",
                "status", "variance_ids", "diagnostic_code", "evidence_ref",
            })
            kind = _enum(item["object_type"], path + ".object_type", {"table", "index", "trigger", "view", "sequence", "virtual_table", "shadow_table"})
            name = _str(item["object_name"], path + ".object_name")
            object_pairs.append((kind, name))
            for field in ("expected_definition_sha256", "observed_definition_sha256"):
                if item[field] is not None:
                    _sha(item[field], path + "." + field)
            object_status = _enum(item["status"], path + ".status", {
                "MATCH", "EXPLAINED_VARIANCE", "MISMATCH", "MISSING", "UNEXPECTED", "UNSUPPORTED", "NOT_CHECKED",
            })
            object_result_statuses.append(object_status)
            variance_ids = _strings(item["variance_ids"], path + ".variance_ids")
            if object_status == "EXPLAINED_VARIANCE" and not variance_ids:
                _fail(path + ".variance_ids", "EXPLAINED_VARIANCE requires at least one variance_id")
            for field in ("diagnostic_code", "evidence_ref"):
                if item[field] is not None:
                    _str(item[field], path + "." + field)
            if object_result_statuses[-1] == "NOT_CHECKED":
                if item["diagnostic_code"] is None:
                    _fail(path + ".diagnostic_code", "NOT_CHECKED requires a diagnostic code linked to a Report limitation")
                not_checked_diagnostics.append(item["diagnostic_code"])
        if len(object_pairs) != len(set(object_pairs)):
            _fail("payload.object_results", "duplicate object result pair")

        limitations = _array(p["limitations"], "payload.limitations")
        limitation_ids: set[str] = set()
        limitation_diagnostics: list[str] = []
        for i, raw in enumerate(limitations):
            path = f"payload.limitations[{i}]"
            item = _exact(raw, path, {
                "limitation_id", "severity", "check_id", "diagnostic_code", "description",
            })
            limitation_id = _str(item["limitation_id"], path + ".limitation_id")
            if limitation_id in limitation_ids:
                _fail(path + ".limitation_id", "must be unique within Report")
            limitation_ids.add(limitation_id)
            _enum(item["severity"], path + ".severity", {"INFO", "WARNING", "BLOCKING"})
            _str(item["check_id"], path + ".check_id")
            if item["diagnostic_code"] is not None:
                limitation_diagnostics.append(_str(item["diagnostic_code"], path + ".diagnostic_code"))
            _str(item["description"], path + ".description")
        remaining_limitation_diagnostics = list(limitation_diagnostics)
        for diagnostic in not_checked_diagnostics:
            if diagnostic not in remaining_limitation_diagnostics:
                _fail(
                    "payload.object_results",
                    "each NOT_CHECKED result requires a Report limitation with the same diagnostic_code",
                )
            remaining_limitation_diagnostics.remove(diagnostic)

        data_results = _array(p["data_invariant_results"], "payload.data_invariant_results")
        data_result_ids: set[str] = set()
        data_result_statuses: list[str] = []
        for i, raw in enumerate(data_results):
            path = f"payload.data_invariant_results[{i}]"
            item = _exact(raw, path, {
                "invariant_id", "query_id", "query_version", "status", "expected_result_sha256",
                "actual_result_sha256", "row_count", "diagnostic_code", "evidence_ref",
            })
            invariant_id = _str(item["invariant_id"], path + ".invariant_id")
            if invariant_id in data_result_ids:
                _fail(path + ".invariant_id", "must be unique within Report")
            data_result_ids.add(invariant_id)
            for field in ("query_id", "query_version"):
                _str(item[field], path + "." + field)
            data_result_statuses.append(
                _enum(item["status"], path + ".status", {"PASS", "FAIL", "ERROR", "NOT_RUN", "UNSUPPORTED"})
            )
            for field in ("expected_result_sha256", "actual_result_sha256"):
                if item[field] is not None:
                    _sha(item[field], path + "." + field)
            if item["row_count"] is not None:
                _int(item["row_count"], path + ".row_count")
            for field in ("diagnostic_code", "evidence_ref"):
                if item[field] is not None:
                    _str(item[field], path + "." + field)
        if data_results:
            unsupported.append("payload.data_invariant_results requires the approved query registry (G2)")

        integrity = _exact(p["integrity_results"], "payload.integrity_results", {"integrity_check", "foreign_key_check", "baseline_comparison"})
        integrity_statuses: list[str] = []
        for check_name in ("integrity_check", "foreign_key_check"):
            check = _exact(integrity[check_name], "payload.integrity_results." + check_name, {
                "status", "rows", "diagnostic_code", "executed_capability_id",
            })
            check_status = _enum(
                check["status"],
                "payload.integrity_results." + check_name + ".status",
                {"PASS", "FAIL", "ERROR", "NOT_RUN"},
            )
            integrity_statuses.append(check_status)
            rows = _array(check["rows"], "payload.integrity_results." + check_name + ".rows")
            if check_name == "integrity_check":
                for i, row in enumerate(rows):
                    _str(row, f"payload.integrity_results.integrity_check.rows[{i}]", 0)
                if check_status == "PASS" and rows != ["ok"]:
                    _fail(
                        "payload.integrity_results.integrity_check.rows",
                        'PASS requires the exact successful result ["ok"]',
                    )
                if check_status == "FAIL" and (not rows or rows == ["ok"]):
                    _fail(
                        "payload.integrity_results.integrity_check.rows",
                        "FAIL requires a nonempty preserved result other than [\"ok\"]",
                    )
            else:
                if check_status == "PASS" and rows:
                    _fail(
                        "payload.integrity_results.foreign_key_check.rows",
                        "PASS requires an empty foreign_key_check result",
                    )
                if check_status == "FAIL" and not rows:
                    _fail(
                        "payload.integrity_results.foreign_key_check.rows",
                        "FAIL requires at least one preserved foreign-key violation row",
                    )
                for i, row in enumerate(rows):
                    row_path = f"payload.integrity_results.foreign_key_check.rows[{i}]"
                    typed_row = _exact(row, row_path, {"table", "rowid", "parent", "fkid"})
                    _str(typed_row["table"], row_path + ".table")
                    if typed_row["rowid"] is not None:
                        _int(typed_row["rowid"], row_path + ".rowid", SAFE_INTEGER_MIN)
                    _str(typed_row["parent"], row_path + ".parent")
                    _int(typed_row["fkid"], row_path + ".fkid")
            if check["diagnostic_code"] is not None:
                _str(check["diagnostic_code"], "payload.integrity_results." + check_name + ".diagnostic_code")
            if check["executed_capability_id"] is not None:
                _str(check["executed_capability_id"], "payload.integrity_results." + check_name + ".executed_capability_id")
        baseline_comparison = _enum(
            integrity["baseline_comparison"],
            "payload.integrity_results.baseline_comparison",
            {"EXACT", "DIFFERENT", "UNAVAILABLE"},
        )

        _validate_history_observation(p["history_observation"])

        match_result = _enum(
            p["match_result"],
            "payload.match_result",
            {"EXACT_MATCH", "EXPLAINED_VARIANCE", "MISMATCH", "INDETERMINATE", "BLOCKED"},
        )
        if match_result == "EXACT_MATCH" and (
            any(status != "PASS" for status in data_result_statuses)
            or any(status != "PASS" for status in integrity_statuses)
            or baseline_comparison != "EXACT"
            or any(status != "MATCH" for status in object_result_statuses)
        ):
            _fail(
                "payload.match_result",
                "EXACT_MATCH requires all invariant/integrity checks and object results to PASS/MATCH and an EXACT baseline",
            )
        if match_result == "EXPLAINED_VARIANCE" and (
            not any(status == "EXPLAINED_VARIANCE" for status in object_result_statuses)
            or any(status != "PASS" for status in data_result_statuses)
            or any(status != "PASS" for status in integrity_statuses)
            or baseline_comparison != "EXACT"
            or any(status not in {"MATCH", "EXPLAINED_VARIANCE"} for status in object_result_statuses)
        ):
            _fail(
                "payload.match_result",
                "EXPLAINED_VARIANCE requires at least one variance result, passing invariant/integrity checks, an EXACT baseline, and only MATCH/EXPLAINED_VARIANCE object results",
            )
        if match_result in {"EXACT_MATCH", "EXPLAINED_VARIANCE"} and (
            any(status == "FAIL" for status in integrity_statuses)
            or baseline_comparison == "DIFFERENT"
        ):
            _fail(
                "payload.match_result",
                "integrity FAIL or a DIFFERENT baseline cannot produce a matching result",
            )
        rec = _exact(p["recommendation"], "payload.recommendation", {"action", "summary", "proposed_operation_ids"})
        _enum(rec["action"], "payload.recommendation.action", {"NO_ACTION", "REVIEW_REQUIRED", "STOP"})
        _str(rec["summary"], "payload.recommendation.summary", 1, 2048)
        _strings(rec["proposed_operation_ids"], "payload.recommendation.proposed_operation_ids")
        if p["authorization_reference"] is not None:
            auth_ref = _exact(p["authorization_reference"], "payload.authorization_reference", {
                "authorization_id", "artifact_id", "artifact_sha256", "decision", "received_at_utc",
            })
            _str(auth_ref["authorization_id"], "payload.authorization_reference.authorization_id")
            _str(auth_ref["artifact_id"], "payload.authorization_reference.artifact_id")
            _sha(auth_ref["artifact_sha256"], "payload.authorization_reference.artifact_sha256")
            _enum(auth_ref["decision"], "payload.authorization_reference.decision", {"APPROVE_EXACT_SCOPE", "REJECT"})
            _utc(auth_ref["received_at_utc"], "payload.authorization_reference.received_at_utc")
            unsupported.append("payload.authorization_reference is association-only and requires cross-artifact binding")
        if unsupported:
>           raise _UnsupportedComponent("; ".join(unsupported))
E           src.preflight.recovery_artifact_schemas_v1._UnsupportedComponent: payload.observed_inventory.raw_capture requires the approved capture-method registry (G5)

src\preflight\recovery_artifact_schemas_v1.py:1025: _UnsupportedComponent
_____________________ test_authorization_binding_fails_closed_for_explained_variance_approval ______________________

    def test_authorization_binding_fails_closed_for_explained_variance_approval():
        manifest = _manifest_artifact()
        report = _report_artifact_for_manifest(manifest)
        report["payload"]["match_result"] = "EXPLAINED_VARIANCE"
        report["integrity"]["digest"] = envelope_digest(report)
        authorization = _authorization_artifact_for(report, manifest)
        authorization["payload"]["decision"] = "APPROVE_EXACT_SCOPE"
        authorization["integrity"]["digest"] = envelope_digest(authorization)
        with pytest.raises(ArtifactInputError) as caught:
            validate_authorization_artifact_binding(authorization, report, manifest)
>       assert caught.value.check_id == "UNSUPPORTED_SCHEMA_COMPONENT"
E       AssertionError: assert 'INVALID_ARTIFACT_SCHEMA' == 'UNSUPPORTED_SCHEMA_COMPONENT'
E
E         - UNSUPPORTED_SCHEMA_COMPONENT
E         + INVALID_ARTIFACT_SCHEMA

src\tests\test_recovery_artifact_schemas_v1.py:1204: AssertionError
_________________________ test_exact_match_approval_rejects_nonempty_approved_variance_ids _________________________

    def test_exact_match_approval_rejects_nonempty_approved_variance_ids():
        manifest = _manifest_artifact()
        report = _report_artifact_for_manifest(manifest)
        report["payload"]["match_result"] = "EXACT_MATCH"
        report["integrity"]["digest"] = envelope_digest(report)
        authorization = _authorization_artifact_for(report, manifest)
        authorization["payload"]["decision"] = "APPROVE_EXACT_SCOPE"
        authorization["payload"]["approved_variance_ids"] = ["variance-1"]
        authorization["integrity"]["digest"] = envelope_digest(authorization)
        with pytest.raises(ArtifactInputError) as caught:
            validate_authorization_artifact_binding(authorization, report, manifest)
>       assert caught.value.check_id == "ARTIFACT_BINDING_MISMATCH"
E       AssertionError: assert 'INVALID_ARTIFACT_SCHEMA' == 'ARTIFACT_BINDING_MISMATCH'
E
E         - ARTIFACT_BINDING_MISMATCH
E         + INVALID_ARTIFACT_SCHEMA

src\tests\test_recovery_artifact_schemas_v1.py:1218: AssertionError
============================================= short test summary info ==============================================
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_manifest_accepts_index_attachment_to_inventoried_table_before_registry_gate - src.preflight.recovery_artifact_schemas_v1._UnsupportedComponent: Manifest requires the independently approved G...
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_report_exact_match_rejects_not_run_data_invariant_result - AssertionError: Regex pattern did not match.
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_report_exact_match_rejects_unavailable_integrity_evidence - AssertionError: Regex pattern did not match.
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_report_matching_result_rejects_failed_integrity_or_different_baseline - AssertionError: Regex pattern did not match.
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_report_explained_variance_requires_matching_variance_evidence - src.preflight.recovery_artifacts.ArtifactInputError: INVALID_ARTIFACT_SCHEMA: payload.match_result: EXPLAINED_VA...
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_report_not_checked_object_result_requires_matching_limitation - src.preflight.recovery_artifact_schemas_v1._UnsupportedComponent: payload.observed_inventory.raw_capture require...
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_authorization_binding_fails_closed_for_explained_variance_approval - AssertionError: assert 'INVALID_ARTIFACT_SCHEMA' == 'UNSUPPORTED_SCHEMA_COMPONENT'
FAILED src/tests/test_recovery_artifact_schemas_v1.py::test_exact_match_approval_rejects_nonempty_approved_variance_ids - AssertionError: assert 'INVALID_ARTIFACT_SCHEMA' == 'ARTIFACT_BINDING_MISMATCH'
8 failed, 196 passed in 21.70s