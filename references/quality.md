# Quality Standards

> Quality is not a phase — it's a continuous practice.

---

## Test Standards

### Test Layering

| Layer | Target | Description |
|-------|--------|-------------|
| **Unit** | 70% | Core business logic, pure functions, data transformations |
| **Integration** | 20% | Cross-module interactions, database reads/writes, API calls |
| **E2E** | 10% | Critical user journeys, happy path, key business flows |

### Coverage Requirements

| Module Type | Coverage Required |
|------------|-----------------|
| Core logic (Logic/Service) | **100%** |
| Data access (Dao/Repository) | **100%** |
| Utility/Helpers | 90% |
| Controllers/API routes | 80% |
| **Overall project** | ≥ 80% |

**Coverage is measured on source code directories only.** Excluded: vendor/, migrations/, config/, routes/, bootstrap/, storage/.

### Core Test Scenarios

| Scenario | Type | Why It Matters |
|----------|------|----------------|
| Parameter validation (boundary values) | Unit | Catches invalid input handling |
| Transaction rollback on exception | Unit | Ensures data consistency |
| Idempotency (repeat = same result) | Unit | Safe to retry |
| State change chains | Unit | Business rules work correctly |
| API auth (unauthenticated/no-permission) | Integration | Security |
| API pagination/filtering | Integration | Usability |
| Cross-module business flow | Integration | Integration correctness |
| Core user journey | E2E | Delivers user value |

## Defect Standards

### Defect Severity

| Severity | Definition | Resolution SLA |
|----------|------------|---------------|
| 🔴 **P0** | Core feature unavailable, data corruption | 4 hours |
| 🟠 **P1** | Major feature broken, major flow blocked | 24 hours |
| 🟡 **P2** | Minor feature broken, workaround exists | 72 hours |
| 🟢 **P3** | Cosmetic issue, no functional impact | 2 weeks |

### Defect Escape Rate

- Target: < 5% of defects escape to production
- Track: P0/P1 escapes vs total found in QA

## Release Quality Gates

All must pass before release:

- [ ] All P0/P1 defects are resolved
- [ ] Core functionality regression tests pass
- [ ] Performance tests meet SLA (p95 < Xms)
- [ ] Security scan shows no Critical/High vulnerabilities
- [ ] Code coverage meets minimum threshold
- [ ] Pending tech debt items are documented
