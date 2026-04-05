# Git Collaboration Standards

> Good git practice enables team collaboration and traceability.

---

## Branching Strategy

```
main          ───────────────────────────────●──────
                          release/v1.0
release/v1.0  ───────●──────●──────●──────●
                    ↑       ↑       ↑
                 feature  feature  bugfix
feature/xxx  ───────●──────
```

| Branch | Naming | Protected | Merge To |
|--------|--------|---------|---------|
| main | - | ✅ No direct push | - |
| release/* | release/v1.0.0 | ✅ PR Required | main |
| feature/* | feature/<ticket>-short-desc | ✅ PR Required | release |
| bugfix/* | bugfix/<ticket>-desc | ✅ PR Required | release |
| hotfix/* | hotfix/<ticket>-desc | ✅ PR Required | main + release |

## Commit Message Format (Conventional Commits)

```
<type>(<scope>): <short description>

[optional body explaining what changed and why]

[optional footer: Closes #ticket]
```

### Type Reference

| Type | When to Use |
|------|------------|
| feat | New feature |
| fix | Bug fix |
| docs | Documentation only |
| style | Formatting, whitespace (no logic change) |
| refactor | Code restructure without behavior change |
| test | Adding or updating tests |
| chore | Build scripts, CI, dependencies |
| perf | Performance improvements |
| ci | CI configuration |

### Examples

```
feat(order): add order creation endpoint

- Support phone + SMS login
- Support WeChat third-party login
- Login session valid for 7 days

Closes #123
```

```
fix(payment): fix signature verification failure

Callback URL was truncated causing signature mismatch.
Changed to use full URL.

Closes #456
```

## PR Standards

- **Title**: `[<ticket>] <type>: <short description>` — e.g., `[ORD-123] feat: implement order creation`
- **Description**: Must include test coverage, scope of change, multi-endpoint impact
- **Review**: At least 1 approval required before merge
- **Size**: No PRs > 400 lines — break into smaller PRs
- **Linked**: Use `Closes #ticket` or `Fixes #ticket` to link issues

## Version Convention

```
v<major>.<minor>.<patch>
  major: Breaking Change (incompatible API change)
  minor: New feature (backward compatible)
  patch: Bug fix (backward compatible)
```

## Security Hard Rules

- ❌ Never push directly to main
- ❌ Never commit secrets (tokens, keys, passwords)
- ❌ Never commit node_modules/, vendor/, __pycache__/
- ❌ Never commit local env files (.env.local, .env.development)
- ❌ Never commit real data in test/seed files
