# Cross-Perspective Arbitration Rules

> When multiple perspectives flag conflicting requirements, these rules determine which perspective takes precedence.

---

## Conflict Types

### Type A: Resource Trade-offs
Security ↔ Performance ↔ Cost Efficiency

### Type B: Completeness vs Speed
Documentation ↔ Project (delivery pressure)

### Type C: External vs Internal
Market Influence ↔ Product ↔ Tech

### Type D: Coverage vs Maintenance
Integration (many deps) ↔ Tech (dependency management)

---

## Type A: Resource Trade-off Rules

**Rule A1: Security overrides Performance**
```
When: Security check requires additional validation/encryption that degrades performance
Decision: Security takes precedence
Rationale: Security failures are harder to detect and have higher blast radius
Override: If performance budget is critical, document the trade-off explicitly
```

**Rule A2: Performance overrides Cost Efficiency**
```
When: Better performance requires more expensive infrastructure
Decision: Check project type:
  - Backend/Infrastructure: Performance takes precedence if SLA is at risk
  - AI/Agent: Cost Efficiency can override if margins are thin
  - Frontend: Performance takes precedence (user-facing latency)
Override: Document the decision with business justification
```

**Rule A3: Cost Efficiency overrides Feature Scope**
```
When: Cost reduction requires removing or limiting features
Decision: Cost Efficiency takes precedence
Exception: Core features (defined in Product perspective as "must-have") cannot be cut
```

---

## Type B: Completeness vs Speed Rules

**Rule B1: Documentation cannot block shipping**
```
When: Documentation is incomplete but code is ready
Decision: Product perspective takes precedence — ship with TODO docs, track separately
Exception: Security-sensitive features require complete docs before release
Rationale: Users can read code; they can't ship with missing docs forever
```

**Rule B2: Testing cannot block shipping of critical fixes**
```
When: Hotfix is needed but test coverage is incomplete
Decision: Ship the fix, open a跟踪 issue for test coverage
Exception: Finance/healthcare/safety-critical systems — testing cannot be skipped
Rationale: Broken production has higher cost than missing tests
```

---

## Type C: External vs Internal Rules

**Rule C1: Market Influence validates Product priorities**
```
When: Product promises feature X but Market shows users want Y
Decision: Market Influence insight is advisory, not binding
Override: Project lead makes final call, documents rationale
Rationale: Market signals are leading indicators, not guarantees
```

**Rule C2: Tech constraints override Product desires**
```
When: Product wants feature X but Tech says it would break architecture
Decision: Tech takes precedence
Exception: Explicit architectural change approved through RFC process
Rationale: Technical debt accumulates silently; product pressure is visible
```

---

## Type D: Coverage vs Maintenance Rules

**Rule D1: Integration richness can override Tech dependency limits**
```
When: Adding a needed integration increases dependency count past Tech threshold
Decision: Integration takes precedence, but Tech must approve dependency health
Rationale: Missing integration blocks users; dependency count is a soft metric
Constraint: No new dependency with known CVEs or abandoned maintainers
```

---

## Escalation Process

When perspectives cannot resolve a conflict:

1. **Level 1: Scanner flags the conflict** — both perspectives note the trade-off
2. **Level 2: Project lead decides** — documented in project decision log
3. **Level 3: RFC process** — for architectural conflicts, open RFC and community decides

---

## Conflict Registry

When a conflict is resolved, record it:

```json
{
  "conflict_id": "SEC-PERF-001",
  "perspectives": ["security", "performance"],
  "dimension": "data_validation",
  "issue": "Encrypting audit logs degrades write latency by 20ms",
  "resolution": "security_priority",
  "decided_by": "project_lead",
  "timestamp": "2026-04-11T12:00:00+08:00",
  "rationale": "Audit log integrity is required for compliance; latency within SLA"
}
```

This registry feeds into learnings — the same conflict should not be re-litigated.

---

## Perspective Priority Matrix

| Decision Area | Primary | Secondary | Tiebreaker |
|-------------|---------|-----------|-----------|
| Security vulnerability | Security | — | Any Critical → Security wins |
| Performance regression | Performance | Cost Efficiency | SLA at risk → Performance wins |
| Dependency addition | Integration | Tech | No CVEs → Integration wins |
| Documentation scope | Documentation | Product | Security docs → Documentation wins |
| Feature cut | Product | Business Sustainability | Core features protected → Product wins |
| Architecture change | Tech | Product | RFC required → Tech wins |
| Market decision | Market Influence | Product | Advisory only | Product wins |
| i18n/a11y requirement | Accessibility/i18n | Product | WCAG AA mandatory | a11y/i18n wins |
| Test coverage | Testing | Tech | Core logic → Testing wins |
| Observability gap | Observability | Tech | Production incidents → Observability wins |
