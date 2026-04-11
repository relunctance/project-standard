# Version Migration Strategy

> This document defines how project-standard evolves without breaking existing scans, learnings, and integrations.

---

## Versioning Model

### Three-Level Versioning

```
{major}.{minor}.{patch}
```

| Level | When to Bump | Example |
|-------|--------------|---------|
| **patch** | Bug fixes, typos, clarifications (no check changes) | 1.0.0 → 1.0.1 |
| **minor** | New checks added (backward compatible) | 1.0.0 → 1.1.0 |
| **major** | Check removed, renamed, or semantic change (breaking) | 1.0.0 → 2.0.0 |

---

## Check ID Stability Rules

| Change Type | Breaking? | Action Required |
|------------|----------|----------------|
| Add new check | No | Assign new number, add to registry |
| Deprecate check | Yes (minor→major) | Move to Deprecated section, set `replaced_by` |
| Remove check | Yes (major) | Move to Deprecated section first |
| Rename check | Yes (major) | Add `renamed_to`, keep old ID in Deprecated |
| Merge checks | Yes (major) | Deprecate both, add merged check |
| Split check | Yes (major) | Deprecate old, add new with new ID |

---

## Deprecation Process

When a check must be changed:

### Step 1: Mark as Deprecated (not removed)

```yaml
# In check-registry.md
deprecated_checks:
  - id: OLD_CHECK_001
    deprecated_at: "2026-04-11"
    reason: "Superseded by NEW_CHECK_001"
    replaced_by: NEW_CHECK_001
    sunset_at: "2026-07-11"  # 3 months later
```

### Step 2: Notify in Release Notes

```
## v1.1.0 (2026-04-11)

### Deprecated
- `OLD_CHECK_001` → use `NEW_CHECK_001` instead (sunset: 2026-07-11)

### New Checks
- `NEW_CHECK_001` — replaces OLD_CHECK_001 with improved logic
```

### Step 3: Scanner Compatibility

Scanners should:
- Still emit findings for deprecated checks during sunset period
- Include a `deprecated: true` flag in the finding
- Emit findings for replacement check (if applicable)

```python
# Scanner output
{
    "check_id": "OLD_CHECK_001",
    "deprecated": true,
    "replaced_by": "NEW_CHECK_001",
    "sunset_date": "2026-07-11",
    ...
}
```

### Step 4: After Sunset

After sunset date:
- Scanner stops emitting deprecated check
- Old scan results with deprecated check IDs remain valid
- New scans use replacement check

---

## Scan History Compatibility

Existing scan results must remain valid across version upgrades.

### Rule: Never Reindex

A scan result stored at version 1.0 must:
- Be readable by version 1.1 and 2.0 scanners
- Be re-scored using the scoring algorithm (not manually adjusted)
- Be comparable with newer scans (same schema)

### Score Recomputation

When perspective standards change:
1. Old scan scores are **not** automatically recomputed
2. Trend calculation uses **effective version** of each scan
3. Comparison shows "measured with v1.0 standards" vs "measured with v1.1 standards"

```json
{
  "scan_id": "scan-2026-04-01",
  "perspective_version": "1.0.0",
  "overall_score": 82.5,
  "note": "Recomputed at v1.1.0? false"
}
```

### Learning Store Compatibility

Decisions stored for check patterns:
- Stored by check ID → if check ID changes, stored decisions are orphaned
- Solution: decisions store `check_id` + `check_hash` (content fingerprint)

```json
{
  "decision": "skipped",
  "check_id": "SEC_INJ_001",
  "check_hash": "sha256:abc123...",  // Stable even if ID changes
  "check_content": "All DB queries use parameterized queries"
}
```

On migration:
1. Compare `check_hash` to detect renamed checks
2. Carry forward decisions to new check IDs with same hash
3. Log orphaned decisions for human review

---

## Scanner Version Compatibility

### Perspective Version Declaration

Every scanner must declare which version of the perspective it implements:

```python
class SecurityScanner:
    PERSPECTIVE_NAME = "security"
    PERSPECTIVE_VERSION = "1.1.0"  # Major.Minor.Patch
    MIN_COMPATIBLE_VERSION = "1.0.0"  # Oldest version this scanner supports
```

### Compatibility Matrix

| Scanner Version | Supports Perspectives | Notes |
|----------------|-------------------|-------|
| 1.0.0 | security 1.0.x | Initial release |
| 1.1.0 | security 1.0.x, 1.1.x | Handles both via compatibility shim |
| 2.0.0 | security 2.0.x only | Breaking change, no back-compat |

### Auto-Evolve Compatibility Check

```python
def check_compatibility(scanner_versions: dict, perspective_versions: dict) -> list[str]:
    errors = []
    for perspective, scanner_ver in scanner_versions.items():
        min_ver = get_min_compatible(perspective)
        if compare_versions(scanner_ver, min_ver) < 0:
            errors.append(
                f"Scanner v{scanner_ver} for {perspective} "
                f"requires perspective ≥ {min_ver}"
            )
    return errors
```

---

## Release Process

### Pre-Release Checklist

- [ ] All new checks have IDs assigned (no duplicates)
- [ ] All new checks documented in check-registry.md
- [ ] Deprecated checks moved to Deprecated section with sunset date
- [ ] Breaking changes documented in CHANGELOG.md
- [ ] Scanner implementations updated (if needed)
- [ ] Compatibility tests pass

### Release Tagging

```bash
git tag -a v1.1.0 -m "Add PERF_BUDGET checks, deprecate OLD_CHECK"
git push origin v1.1.0
```

### Post-Release

- [ ] GitHub Release created with changelog
- [ ] auto-evolve notified of new version (via learnings)
- [ ] Scanner implementations updated to new version
- [ ] Deprecated check findings emitted for sunset period

---

## Rollback

If a breaking change causes problems:

1. **Scanner level**: Revert scanner to previous version (supports older perspective)
2. **Scan results**: Old results preserved, not affected
3. **Learnings**: Orphaned decisions flagged for review
4. **No rollback of perspective standard**: forward-only
