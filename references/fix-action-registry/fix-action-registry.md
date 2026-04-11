# Auto-Fix Action Registry

> This document defines the **standardized fix action vocabulary** — every finding's `suggested_fix` maps to a defined `fix_action`. The auto-evolve executor can take any `fix_action` and execute it without human intervention (subject to confirmation rules).

---

## Design Principles

1. **Atomic actions** — each action is a single, reversible step
2. **Idempotent** — running the same action twice produces the same result
3. **Self-contained** — action includes everything needed to execute
4. **Reversible where possible** — rollback instructions stored alongside action

---

## Fix Action Taxonomy

### Category: `code_substitution`

Replace code patterns with safer equivalents.

| fix_action | Finding Pattern | Before | After | Reversible |
|-----------|---------------|--------|-------|------------|
| `substitute_env_var` | Hardcoded secrets | `password = "secret"` | `password = os.environ["PASSWORD"]` | ✅ (backup original) |
| `parameterize_query` | SQL string concat | `f"SELECT * FROM t WHERE id={uid}"` | `cursor.execute("SELECT * FROM t WHERE id=%s", [uid])` | ✅ |
| `use_secure_random` | Insecure RNG | `random.random()` for security | `secrets.token_bytes(16)` | ✅ |
| `add_timeout` | Missing timeout | `requests.get(url)` | `requests.get(url, timeout=5)` | ✅ |
| `use_context_var` | Global for concurrency | `global_db_conn` | `ctx.db_conn` | ✅ |
| `replace_eval` | `eval()` usage | `eval(user_input)` | `json.loads(user_input)` | ✅ |
| `replace_exec` | `exec()` usage | `exec(code_str)` | AST parse + compile only | ❌ |

### Category: `dependency_update`

Fix dependency issues.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `upgrade_dep` | Outdated dep | `npm install dep@latest` | ✅ (pin old version) |
| `pin_dep_version` | Unpinned dep | Add exact version to lockfile | ✅ |
| `remove_dep` | Unused dep | Remove from package.json/requirements.txt | ✅ |
| `replace_dep` | Vulnerable dep | Replace with secure alternative | ⚠️ (test required) |
| `add_dep_audit` | No audit CI | Add `npm audit` to CI pipeline | ✅ |

### Category: `config_change`

Modify configuration files.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `set_env_var` | Missing env var | Add to `.env.example` | ✅ |
| `enable_flag` | Feature disabled | Toggle flag in config | ✅ |
| `add_cors_config` | Missing CORS | Add CORS whitelist to config | ✅ |
| `set_rate_limit` | No rate limit | Add rate limit config | ✅ |
| `enable_tls` | Insecure connection | Set `ssl: true` in config | ✅ |
| `add_retry_policy` | No retry | Add retry config with backoff | ✅ |

### Category: `test_generation`

Add or update tests.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `add_unit_test` | Missing test coverage | Generate test from function signature | ✅ |
| `add_integration_test` | No integration test | Generate API integration test | ✅ |
| `add_error_test` | Untested error path | Generate test for error branch | ✅ |
| `add_regression_test` | Bug without test | Add test that would have caught this bug | ✅ |
| `mark_skipped_fix` | Flaky test skipped | Remove `.skip`, fix underlying issue | ⚠️ |

### Category: `doc_generation`

Add or update documentation.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `add_readme_section` | Missing README section | Append section from template | ✅ |
| `add_api_doc` | Undocumented API | Add JSDoc/OpenAPI annotation | ✅ |
| `add_migration_guide` | Missing migration doc | Generate migration steps | ✅ |
| `update_changelog` | No changelog entry | Add entry to CHANGELOG.md | ✅ |
| `add_security_policy` | Missing SECURITY.md | Create SECURITY.md from template | ✅ |

### Category: `infrastructure_change`

Modify infrastructure code.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `add_health_check` | No liveness probe | Add `/healthz` endpoint | ✅ |
| `add_circuit_breaker` | No circuit breaker | Add circuit breaker to client | ✅ |
| `enable_backup` | No backup configured | Add backup script to cron | ✅ |
| `add_index` | Missing DB index | Generate `CREATE INDEX` migration | ⚠️ (test on copy first) |
| `scale_up` | Resource under-provisioned | Increase instance size | ✅ |
| `add_monitoring` | No metrics exposed | Add `/metrics` endpoint | ✅ |

### Category: `code_restructure`

Refactor code structure.

| fix_action | Finding Pattern | Behavior | Reversible |
|-----------|---------------|----------|------------|
| `extract_function` | Long function | Split into smaller functions | ⚠️ |
| `inline_function` | Over-abstracted | Inline trivial functions | ✅ |
| `remove_dead_code` | Unused code | Delete unreachable code | ⚠️ (archive first) |
| `add_error_boundary` | No error handling | Wrap in try/catch | ✅ |
| `add_logging` | Missing logs | Add structured log statements | ✅ |

---

## Action Metadata Schema

Each fix_action in the registry includes:

```yaml
fix_action: parameterize_query
category: code_substitution
description: Replace SQL string concatenation with parameterized queries

# What the action does
behavior:
  scan_pattern: "f\"SELECT.*\{.*\}\""
  replacement_template: "cursor.execute(\"SELECT * FROM {table} WHERE {col}=%s\", [{var}])"
  file_extensions: [".py"]

# Execution requirements
requires:
  language: python
  db_driver: psycopg2  # optional, for verification

# Reversibility
rollback:
  type: git_revert
  description: Revert the file to pre-action commit

# Safety checks before execution
preconditions:
  - check: "No string formatting in WHERE clause"
    assertion: "pattern not in SQL string"
  - check: "Variables are sanitized"
    assertion: "all vars are in params list"

# What to verify after execution
postconditions:
  - check: "Query still returns same results"
    query: "SELECT * FROM {table} WHERE {col}={val}" == "SELECT * FROM {table} WHERE {col}=%s"
  - check: "No SQL injection possible"
    tool: "bandit"  # run bandit to verify

# Risk level for auto-execution
auto_executable: true  # if true, can run without human confirmation (unless finding is CRITICAL)
confidence: high        # high / medium / low
```

---

## Finding → Fix Action Mapping Examples

```json
{
  "finding_id": "SEC_SQL_001",
  "description": "SQL query uses string concatenation with user input",
  "fix_action": "parameterize_query",
  "confidence": "high",
  "auto_executable": true,
  "evidence": ["f'SELECT * FROM users WHERE id={user_id}'"]
},
{
  "finding_id": "SEC_SECRET_001",
  "description": "API key hardcoded in source file",
  "fix_action": "substitute_env_var",
  "confidence": "high",
  "auto_executable": false,
  "reason": "Requires team to define the env var name",
  "confirmation_required": true
},
{
  "finding_id": "PERF_INDEX_001",
  "description": "Table scan on large dataset, no index on foreign key",
  "fix_action": "add_index",
  "confidence": "medium",
  "auto_executable": false,
  "reason": "Index creation on large table can lock",
  "confirmation_required": true,
  "alternatives": ["create_index_concurrently (PostgreSQL)", "add_read_replica"]
},
{
  "finding_id": "TEST_MISSING_001",
  "description": "Core function has no unit tests",
  "fix_action": "add_unit_test",
  "confidence": "medium",
  "auto_executable": true,
  "note": "Generate basic test; human should review generated test"
}
```

---

## Execution Engine Interface

```python
class FixActionExecutor:
    def can_execute(self, fix_action: str) -> bool:
        """Check if this executor can handle the given action."""

    def execute(self, finding: Finding, context: ScanContext) -> ExecutionResult:
        """
        Execute the fix action.
        Returns: succeeded / failed / needs_confirmation / needs_modification
        """

    def verify(self, finding: Finding, result: ExecutionResult) -> bool:
        """Verify the fix actually resolved the finding."""
```

---

## Conflict Resolution

When multiple fix_actions could apply to the same finding:

1. **Prefer highest confidence** — use the action with highest confidence score
2. **Prefer reversible** — if confidence equal, prefer reversible action
3. **Prefer auto_executable** — if both reversible, prefer one that doesn't need confirmation
4. **Escalate if conflict** — if actions conflict (e.g., `delete_dead_code` vs `keep_for_reference`), escalate
