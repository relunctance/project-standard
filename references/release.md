# Release Standards

> A release is not just a deploy — it's a promise to users.

---

## Pre-Release Checklist

All must pass before release:

- [ ] All P0/P1 defects resolved
- [ ] Core functionality regression tests pass
- [ ] Performance meets SLA (p95 < Xms)
- [ ] Security scan: no Critical/High vulnerabilities
- [ ] Code coverage meets minimum threshold
- [ ] Changelog updated with meaningful entries
- [ ] Rollback plan documented and tested
- [ ] Support team notified of changes
- [ ] Deprecation notices sent for breaking changes

## Version Naming

```
v<major>.<minor>.<patch>

  major: Breaking Change (incompatible API/behavior change)
  minor: New Feature (backward compatible)
  patch: Bug Fix (backward compatible)
```

**Rules:**
- Start at v0.1.0 for initial development
- v1.0.0 only when API is stable
- Patch for fixes, minor for features, major for breaking changes
- Never change a released version number

## Semantic Versioning Quick Reference

| Change | Version Bump | Example |
|--------|-------------|---------|
| Fix a bug | patch | v1.2.3 → v1.2.4 |
| Add new feature | minor | v1.2.3 → v1.3.0 |
| Breaking change | major | v1.2.3 → v2.0.0 |

## Release Notes Template

```markdown
## v<version> (<date>)

### Breaking Changes
- [What changed and how to migrate]

### New Features
- [Feature 1]
- [Feature 2]

### Bug Fixes
- [Fix 1]
- [Fix 2]

### Deprecations
- [What to stop using and what to use instead]
```

## Hotfix Process

1. Create branch from: main (emergency) or release branch (standard)
2. Apply minimal fix
3. Fast-track review (1-2 people)
4. Deploy to production
5. Merge back to main and all active release branches
6. Document in changelog
