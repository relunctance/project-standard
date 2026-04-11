# Cross-Perspective Arbitration Rules

> This document defines clear boundaries between perspectives, resolves conflicts where they overlap, and defines dependencies between scanners.

---

## Part 1: Perspective Boundaries

Each perspective owns specific check domains. Overlaps are explicitly defined.

### Ownership Matrix

```
PERSPECTIVE    OWNS                              SHARES WITH
───────────   ────────────────────────────────   ─────────────────────────────
User          CLI ergonomics, error UX,         Documentation (onboarding docs)
               onboarding experience

Product       README vs reality, feature gaps,    User (onboarding UX)
               delivered vs promised              Market (feature demand signals)

Project       Learnings loop, inspection         Product (delivery tracking)
               rhythm, version management        Business Sustainability (maintenance)

Tech          Code duplication, complexity,       Integration (dependency health)
               naming, build tooling            Security (CVE scanning)
                                             Testing (testability)

Market        Stars/forks, ecosystem adoption,   Product (user feedback signals)
Influence      competitive visibility            Business Sustainability (community health)

Business      Funding, governance, maintainer    Project (sustainability risk)
Sustainability longevity, bus factor            Market Influence (community size)
               community health

Security      Injection, XSS, auth, secrets,     Tech (secure coding)
               TLS, compliance, threat          Integration (CVE in deps)
               modeling                        Business Compliance (legal security)

Performance   Latency, memory, scalability,     Tech (algorithmic efficiency)
               database efficiency,             Reliability (slow = unreliable)
               performance budgets

Testing       Coverage, unit quality, CI,         Tech (testability)
               integration testing             Security (regression = vulnerability)

Integration  Dependency health, license         Tech (dep management)
               compatibility, API contracts    Security (supply chain)
               circuit breakers

Observability Logs, metrics, traces, health      Reliability (monitoring = observability)
               checks, error tracking           Security (audit logs)

Documentation Onboarding, API reference,        User (getting started)
               architecture docs, contrib       Project (runbook)
               guide

i18n          String externalization, RTL,     User (locale-sensitive UX)
               locale formatting, content       Documentation (multi-lang docs)
               localization

Accessibility Keyboard nav, screen reader,      User (inclusive UX)
               contrast, WCAG compliance        Documentation (accessible docs)

Reliability   SLA, failover, backup, DR,        Performance (slow = unreliable)
               deployment safety, chaos         Observability (incident detection)
               testing

Cost          Compute, storage, AI/ML costs,     Performance (cost vs perf trade-off)
Efficiency    CI/CD costs, third-party spend   Business Sustainability (unit economics)

Compatibility API versioning, backward compat,   Integration (version compatibility)
               dep upgrades, platform         Project (upgrade safety)
               support

Business/     License compliance, data         Security (privacy controls)
Compliance     privacy (GDPR/CCPA), IP,        Business Sustainability (legal risk)
               regulatory compliance

Industry      (custom per vertical module)     Security (regulatory security)
Vertical                                       Business Compliance (regulatory)
```

---

## Part 2: Explicit Overlap Rules

Where two perspectives share a domain, define who has **final say**.

### Overlap 1: Dependency Health

| Scope | Owner | Reason |
|-------|-------|--------|
| CVE vulnerability severity | Security | Security determines risk level |
| Dependency version outdated | Integration | Integration determines upgrade priority |
| License compatibility | Business/Compliance | Legal determines acceptable licenses |

**Resolution:** Security + Integration check the same code, but:
- Security emits `SEC_DEP_001` (vulnerability)
- Integration emits `INT_DEP_003` (outdated version)
- Both can fire independently

### Overlap 2: License Issues

| Scope | Owner | Reason |
|-------|-------|--------|
| License conflict (GPL in MIT project) | Business/Compliance | Legal risk is primary |
| License compatibility (permissive stack) | Integration | Technical compatibility |
| Outbound license declaration | Business/Compliance | Legal accountability |

**Resolution:** Business/Compliance has **veto power** on license findings. Integration findings can co-exist but compliance takes precedence.

### Overlap 3: Test Coverage vs Code Quality

| Scope | Owner | Reason |
|-------|-------|--------|
| Code is hard to test | Testing | Testing defines what "testable" means |
| Low test coverage due to complexity | Tech | Tech determines complexity threshold |
| Missing tests for security paths | Security | Security defines critical paths |

**Resolution:** Each emits its own check. If a finding conflicts (e.g., Tech says "complex code is fine", Testing says "too complex to test"), escalate via Project lead.

### Overlap 4: Performance Budget vs Cost Efficiency

| Scope | Owner | Reason |
|-------|-------|--------|
| P99 latency must be < 100ms | Performance | SLA commitment |
| Cost of reducing latency is too high | Cost Efficiency | Budget constraint |
| Trade-off decision | Project lead | Business decision |

**Resolution:** Performance sets the **minimum standard** (what's acceptable). Cost Efficiency suggests optimizations. Project lead decides conflicts.

---

## Part 3: Scanner Dependency Graph

Defines execution order between scanners.

```
Scanner Execution Order
═══════════════════════════════════════════════════════

Level 0 (No dependencies — parallel)
├── User
├── Product
├── Project
└── Tech

Level 1 (Depends on Level 0)
├── Security        ← needs Tech (code patterns)
├── Testing        ← needs Tech (code structure)
└── Compatibility  ← needs Tech (code patterns)

Level 2 (Depends on Level 1 + external data)
├── Integration    ← needs Security (CVE data)
├── Performance   ← needs Tech + previous scan
├── Observability ← needs previous scan
└── Reliability   ← needs previous scan

Level 3 (External data + business logic)
├── Market Influence  ← needs GitHub API/npm registry
├── Business Sustainability ← needs funding signals
├── Business/Compliance  ← needs license DB
├── Cost Efficiency    ← needs cost monitoring API
└── Industry Vertical  ← needs regulatory DB

Level 4 (User-facing, always last)
├── Documentation  ← needs all above
├── i18n          ← needs Documentation (content)
└── Accessibility ← needs Documentation (content)
```

### Dependency Resolution Code

```python
def resolve_dependencies(scanners: list[str]) -> list[list[str]]:
    """
    Topological sort of scanners by dependency.
    Returns list of levels, each level is parallelizable.
    """
    DEPENDENCIES = {
        "user": [],
        "product": [],
        "project": [],
        "tech": [],
        "security": ["tech"],
        "testing": ["tech"],
        "compatibility": ["tech"],
        "integration": ["security"],  # needs CVE data
        "performance": ["tech"],
        "observability": [],
        "reliability": [],
        "market_influence": [],  # external API
        "business_sustainability": [],
        "business_compliance": [],
        "cost_efficiency": [],
        "industry_vertical": [],
        "documentation": ["security", "testing", "performance"],
        "i18n": ["documentation"],
        "accessibility": ["documentation"],
    }

    # Topological sort with level assignment
    levels = []
    remaining = set(scanners)
    assigned = set()

    while remaining:
        # Find all scanners whose deps are all assigned
        ready = [
            s for s in remaining
            if all(d in assigned for d in DEPENDENCIES.get(s, []))
        ]
        if not ready:
            raise ValueError(f"Circular dependency in: {remaining}")
        levels.append(ready)
        assigned.update(ready)
        remaining -= set(ready)

    return levels
```

---

## Part 4: Conflict Resolution Flowchart

```
Finding detected
     │
     │ Which perspective?
     ▼
┌─────────────────────────────────────┐
│ Has another perspective already       │
│ flagged this same issue?            │
└─────────────┬───────────────────────┘
              │
    YES ─────┘ NO
      │        │
      ▼        ▼
Same issue   Check ownership
already     matrix
flagged     (Part 1)
      │        │
      ▼        ▼
Merge      Who owns
findings   this domain?
by ID         │
              ├─ Owner = Security
              │        Security wins
              │        (unless compliance)
              │
              ├─ Owner = Business/Compliance
              │        Compliance has veto
              │
              ├─ Owner = Project lead
              │        Escalate
              │
              └─ Shared domain
                       Use Overlap Rules (Part 2)
```

---

## Part 5: Escalation

When perspectives cannot resolve a conflict:

| Level | Who Decides | Timeframe |
|-------|-------------|-----------|
| 1 | Scanner auto-resolves via rules above | Immediate |
| 2 | Project lead reviews conflict notes | Within 24h |
| 3 | RFC process (open issue, community decides) | Within 1 week |

### Escalation Trigger

A finding is escalated when:
- Two perspectives have conflicting recommendations
- The conflict has no defined resolution in this document
- The decision has significant business impact

### Escalation Format

```json
{
  "escalation_id": "ESC-2026-04-11-001",
  "perspectives": ["security", "performance"],
  "issue": "Encrypting audit logs degrades write latency by 20ms",
  "perspective_a_position": "Must encrypt — compliance required",
  "perspective_b_position": "Latency budget exceeded — performance SLA at risk",
  "proposed_resolution": "Compress instead of encrypt, or accept latency regression",
  "decided_by": null,
  "decided_at": null,
  "resolution": null
}
```
