## Task: Fix error-code sanitization in operational logging (PR #31)

Repository: `D:\winprojects\analyzer`

Current branch: `fix/log-diagnostics-ui-20261230` (verify before making changes).

### 1. Problem

GitHub Actions reported:

- 3082 tests passed.
- 1 test failed.
- Failing test: `src/tests/test_service_operation_logging.py::test_service_operation_sanitizes_exception_type_metadata`

Actual output:

`error_code=EXCEPTION_UNSAFE_PASSWORD_PRIVATE-VALUE`

Expected output:

`error_code=EXCEPTION_UNSAFE_PASSWORD_PRIVATE_VALUE`

The fallback error-code generation does not sanitize hyphens in exception class names.

### 2. Required implementation

Inspect these three files:

1. `src/core/service_operation_logging.py`
2. `src/api/operation_logging.py`
3. `src/ui/operation_logging.py`

Locate the existing error-code generation logic inside the exception-handling code.

Apply the same correction consistently in all three modules.

Requirements:

- Preserve valid explicit `exc.code` values exactly as they are.
- When no valid explicit code exists, generate a fallback code using the exception class name.
- Convert the exception class name to uppercase.
- Replace every sequence of characters outside `[A-Z0-9_]` with `_`.
- Strip leading and trailing underscores.
- Prefix the result with `EXCEPTION_`.
- Use `UNKNOWN` if sanitization produces an empty name.
- Ensure the resulting code respects the existing maximum length and `_ERROR_CODE_RE` validation.
- Do not weaken or remove existing sanitization or security controls.
- Avoid unnecessary refactoring.

Expected example:

`Unsafe_password_private-value` → `EXCEPTION_UNSAFE_PASSWORD_PRIVATE_VALUE`

### 3. Tests

Inspect the existing tests before changing them.

Run:

```powershell
pytest src/tests/test_service_operation_logging.py src/tests/test_api_operation_logging.py src/tests/test_ui_operation_logging.py -q
```

Add or update focused regression tests where necessary to verify:

- Hyphens and other invalid characters are replaced safely.
- Valid explicit error codes remain unchanged.
- Empty or fully invalid exception names produce a safe fallback.
- All three logging implementations behave consistently.

Then run the complete test suite:

```powershell
pytest -q
```

Report the exact test counts, failures, and warnings.

### 4. Scope restrictions

- Do not modify the production database.
- Do not run database migrations.
- Do not make live market-provider requests.
- Do not merge any PR.
- Do not create another branch or PR.
- Do not commit or push changes. Leave modifications in the working tree for user review.
- Do not modify unrelated files.
- Do not overwrite or discard existing user changes.

### 5. Final report

Provide:

1. Files modified.
2. Exact implementation changes.
3. Focused test results.
4. Full test-suite results.
5. Warning count and details.
6. Any remaining problems.

Judge completion by actual code and test results, not by a claim that the task is finished.