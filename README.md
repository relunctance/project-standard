# project-standard

**Knowledge Base — Project Inspection Standards**

> ⚠️ **This repository contains ONLY knowledge (standards, schemas, reference docs).** It has no code. Code implementations live in [auto-evolve](https://github.com/relunctance/auto-evolve).

---

**The Nineteen-Perspective Project Inspection Standard Library** — the evaluation engine behind auto-evolve.

> Every project, nineteen lenses: User → Product → Project → Tech → Market Influence → Business Sustainability → Security → Performance → Testing → Integration → Observability → Documentation → i18n → Accessibility → Reliability → Cost Efficiency → Compatibility → Industry Vertical → Business/Compliance. One consistent standard.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**中文**: [README.zh-CN.md](README.zh-CN.md)

---

## ✨ Why project-standard?

```
"Is this project any good?"
  ↓
Developer A: "Code looks fine"
Developer B: "Features are implemented"
Developer C: "I think it's usable"
```

No common language → Everyone talks past each other.

project-standard gives project evaluation a **shared language** — nineteen perspectives + consistent standards = comparable, trackable inspection results.

---

## 🎯 Key Features

### Nineteen-Perspective Inspection Framework

Not nineteen teams' work — nineteen lenses for one person to examine any project:

| Perspective | Ask Yourself | Finds |
|-------------|--------------|-------|
| 👤 **User** | Is it pleasant to use? | CLI design, error messages, learning curve |
| 📦 **Product** | Does it deliver what it promises? | README vs reality, unresolved pain points |
| 🏗 **Project** | Is it managed well? | Learnings loop, inspection rhythm |
| ⚙️ **Tech** | Is the code healthy? | Duplicates, complexity, dependencies |
| 📊 **Market Influence** | Is it visible and growing? | Stars, ecosystem, competitive edge |
| 💼 **Business Sustainability** | Can it survive long-term? | Funding, governance, maintenance plan |
| 🔒 **Security** | Is it vulnerable to attacks? | Injection, XSS, auth, threat modeling |
| ⚡ **Performance** | Is it efficient under load? | Latency budgets, memory, scalability |
| 🧪 **Testing** | Is it protected from regressions? | Coverage, tooling matrix, CI enforcement |
| 🔗 **Integration** | Does it integrate cleanly? | Dependency health, API contracts |
| 📡 **Observability** | Can you diagnose it when it breaks? | Logs, metrics, traces, alerting |
| 📚 **Documentation** | Can users and contributors succeed? | Onboarding, reference, architecture |
| 🌍 **i18n** | Can global users use it? | Locale, RTL, cultural localization |
| ♿ **Accessibility** | Can users with disabilities use it? | WCAG, keyboard nav, screen reader |
| 🔄 **Reliability** | Does it fail gracefully? | SLA, failover, backup, disaster recovery |
| 💰 **Cost Efficiency** | Is it cost-effective? | Compute, storage, AI/ML, CI/CD costs |
| 🔀 **Compatibility** | Can it evolve without breaking users? | API versioning, backward/forward compat |
| 🏢 **Industry Vertical** | Does it meet industry requirements? | Healthcare/Finance/Education/Government/IoT |
| ⚖️ **Business/Compliance** | Is it legally compliant? | License compliance, data privacy, IP |

### Two-Level Project Taxonomy (12+ project types)

```
Level 1: Business Form (determines inspection focus)
  ├── Frontend     → Web / Mobile / Desktop / Plugin / Mini-app
  ├── Backend      → REST API / Microservice / CLI / DevOps / Middleware
  ├── AI/Agent    → Skill / Agent / ML Pipeline / AI Service
  ├── Infrastructure → IoT / Blockchain / Data Pipeline
  ├── Content     → SSG Docs / API Docs / Static Blog
  └── Generic

Level 2: Tech Stack (determines specific check items)
  Python / JavaScript-TS / Go / Rust / Java / PHP / Solidity / ...
```

Each business form has **different perspective weights** — Mobile App cares most about UX, IoT firmware cares most about technical stability.

### Seamless auto-evolve Integration

```
auto-evolve scan
    ↓
project-standard auto-detects project type
    ↓
Loads corresponding reference docs as evaluation criteria
    ↓
Outputs evidence-based inspection report
```

No manual configuration needed — project-standard is auto-evolve's built-in standard library.

---

## 📂 Complete Reference Docs

```
references/
├── user/
│   └── user-perspective.md              ← User experience checklist
├── market-influence/
│   └── market-influence-perspective.md  ← Community traction + competitive visibility
├── business-sustainability/
│   └── business-sustainability-perspective.md ← Funding + governance + longevity
├── security/
│   └── security-perspective.md          ← Security audit + compliance + threat modeling
├── performance/
│   └── performance-perspective.md       ← Performance budgets + efficiency
├── testing/
│   └── testing-perspective.md           ← Test coverage + tooling matrix
├── integration/
│   └── integration-perspective.md      ← Dependency health + API contracts + compatibility
├── observability/
│   └── observability-perspective.md     ← Logs + metrics + tracing + alerting
├── documentation/
│   └── documentation-perspective.md    ← Onboarding + reference + architecture
├── i18n/
│   └── i18n-perspective.md            ← Locale support + RTL + content localization
├── accessibility/
│   └── accessibility-perspective.md     ← Keyboard nav + screen reader + contrast
├── reliability/
│   └── reliability-perspective.md       ← SLA + failover + backup + disaster recovery
├── cost-efficiency/
│   └── cost-efficiency-perspective.md ← Compute + storage + AI/ML + CI/CD costs
├── compatibility/
│   └── compatibility-perspective.md    ← API versioning + backward/forward compatibility
├── industry-vertical/
│   └── industry-vertical-perspective.md ← Healthcare/Finance/Education/Government/IoT/Custom
├── business-compliance/
│   └── business-compliance-perspective.md ← License compliance + data privacy + IP + regulatory
├── scoring-algorithm.md               ← Unified scoring methodology
├── arbitration-rules.md            ← Perspective boundaries + conflict resolution
├── user-interaction-protocol.md    ← When/how to ask user for confirmation
├── perspective-dependencies.md      ← Scanner execution order + data flow
├── version-migration.md           ← Version evolution + breaking change policy
├── check-registry/
│   └── check-registry.md         ← All check IDs (source of truth)
├── fix-action-registry/            ← Standardized auto-fix actions
├── scanner-contract/
│   └── scanner-contract.md        ← Interface specification (knowledge only)
├── report-generator/               ← Report format specs (knowledge only, code in auto-evolve)
├── scan-history/                  ← Scan history storage + trend format
├── CONTRIBUTING.md                 ← Quick start guide for contributors
├── scan-history/                  ← Scan history storage + trend format
├── perspective-config-schema.md     ← perspective-config.yaml完整schema
├── auto-evolve-integration.md      ← How auto-evolve loads and executes
├── product-requirements.md            ← Product promises vs reality
├── project-inspection.md            ← Project health checklist
├── project-types.md                ← Two-level taxonomy v2.0 + Quick/Full scan + required/optional
├── code-standards.md              ← Code quality + naming conventions
├── architecture.md                 ← Architecture standards + review template
├── security.md                     ← Security guidelines
├── git-workflow.md                ← Git workflow + PR template
├── quality.md                     ← Test tiers + 100% coverage requirement
├── risk-management.md             ← Risk management + Pre-mortem method
├── product-design.md               ← Product design + Jobs anti-entropy principles
├── metrics.md                     ← Product metrics system
└── inspection-template.md          ← Inspection report template
```

---

## 🚀 Quick Start

### With auto-evolve (recommended)

```bash
clawhub install project-standard
clawhub install auto-evolve

# Done — auto-evolve auto-loads the standard library
python3 scripts/auto-evolve.py scan --dry-run
```

### Standalone as inspection reference

```bash
cat references/user/user-perspective.md
cat references/code-standards.md
```

---

## 🔍 Project Type Weight Reference

| Business Form | User | Product | Project | Tech | Mkt Inf | Biz Sus | Sec | Perf | Test | Integr | Observ | Docs | i18n | a11y | Rel | Cost | Compat | Ind | B/C |
|--------------|------|---------|---------|------|---------|---------|-----|------|------|--------|--------|------|------|------|-----|------|-------|-----|-----|
| **Frontend** | 35% | 25% | 10% | 15% | 5% | 5% | 15% | 10% | 20% | 10% | 10% | 10% | 5% | 15% | — | — | 10% | — | 10% |
| **Backend** | 25% | 20% | 15% | 20% | 5% | 10% | 20% | 15% | 15% | 15% | 15% | 5% | — | — | 20% | — | 20% | — | 15% |
| **AI/Agent** | 25% | 30% | 10% | 15% | 10% | 10% | 15% | 10% | 15% | 15% | 15% | 5% | 5% | 5% | 15% | 25% | 15% | — | 15% |
| **Infrastructure** | 15% | 20% | 15% | 20% | 5% | 15% | 20% | 20% | 15% | 20% | 20% | 5% | — | — | 25% | 20% | 20% | — | 15% |
| **Content/Docs** | 30% | 35% | 10% | 5% | 10% | 5% | 5% | 5% | 5% | 5% | 5% | 40% | 10% | 5% | — | — | — | — | 10% |
| **Generic** | 25% | 25% | 15% | 15% | 5% | 10% | 15% | 15% | 15% | 10% | 10% | 10% | 5% | 5% | 10% | 10% | 10% | — | 15% |

*— = Type-required (active only for that project type) | Ind = Industry Vertical (opt-in)*

---

## 💡 Signature Check Items

### Pre-mortem Risk Management

> "Assume the project already failed — why?" This finds 30% more problems than traditional risk assessment.

```
┌─────────────────────────────────────┐
│  👥 PEOPLE  │ ⚙️ PROCESS │ 💻 TECH │ 🌍 EXTERNAL  │
│  Key person left  │  Aggressive timeline  │  Scaling failed   │  Market shift   │
└─────────────────────────────────────┘
```

### Jobs Anti-Entropy Product Principles

> "Don't ask users what they want — they don't know until you show them."

- **Focus is saying no** (cut 350 ideas, ship 10)
- **Redefine the category** (not first to market, but best execution)
- **Perfect the invisible** (good wood on the cabinet back)

### Test Tiers + 100% Coverage Requirement

| Tier | Ratio | Covers |
|------|-------|--------|
| Unit | 70% | Core logic, utility functions |
| Integration | 20% | Cross-module interactions |
| E2E | 10% | Core user paths |

Core logic (Logic/Service/Dao) requires **100% coverage**.

---

## 🏗 Relationship with auto-evolve

```
project-standard  ← Defines standards (referee)
       ↑
       │ Nineteen-perspective framework + reference docs
       │
auto-evolve      ← Executes inspection (athlete)
       ↓
  findings → gap analysis → closed-loop improvement
```

---

## Related Projects

- [auto-evolve](https://github.com/relunctance/auto-evolve) — Nineteen-perspective automated inspection engine
- [SoulForce](https://github.com/relunctance/soul-force) — AI Agent memory evolution system
- [hawk-bridge](https://github.com/relunctance/hawk-bridge) — OpenClaw context memory integration

---

## License

MIT
