# project-standard

**The Eight-Perspective Project Inspection Standard Library** — the evaluation engine behind auto-evolve.

> Every project, eight lenses: User → Product → Project → Tech → Market → Security → Performance → Testing. One consistent standard.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://img.shields.io/badge/Python-3.10+-blue.svg)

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

project-standard gives project evaluation a **shared language** — eight perspectives + consistent standards = comparable, trackable inspection results.

---

## 🎯 Key Features

### Eight-Perspective Inspection Framework

Not eight teams' work — eight lenses for one person to examine any project:

| Perspective | Ask Yourself | Finds |
|-------------|--------------|-------|
| 👤 **User** | Is it pleasant to use? | CLI design, error messages, learning curve |
| 📦 **Product** | Does it deliver what it promises? | README vs reality, unresolved pain points |
| 🏗 **Project** | Is it managed well? | Learnings loop, inspection rhythm |
| ⚙️ **Tech** | Is the code healthy? | Duplicates, complexity, dependencies |
| 📊 **Market** | Does it have market presence? | Stars growth, ecosystem adoption, competitive edge |
| 🔒 **Security** | Is it vulnerable to attacks? | Injection, XSS, auth, dependency vulnerabilities |
| ⚡ **Performance** | Is it efficient under load? | Latency, memory leaks, query efficiency |
| 🧪 **Testing** | Is it protected from regressions? | Unit coverage, integration tests, CI enforcement |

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
│   └── user-perspective.md          ← User experience checklist
├── market/
│   └── market-perspective.md          ← Market presence + competitive edge
├── security/
│   └── security-perspective.md       ← Security audit checklist
├── performance/
│   └── performance-perspective.md     ← Performance efficiency checklist
├── testing/
│   └── testing-perspective.md         ← Test coverage + quality checklist
├── product-requirements.md            ← Product promises vs reality
├── project-inspection.md            ← Project health checklist
├── project-types.md                ← Two-level taxonomy v2.0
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

| Business Form | User | Product | Project | Tech | Market | Security | Perf | Test |
|--------------|------|---------|---------|------|--------|----------|------|------|
| **Frontend** | 35% | 25% | 10% | 15% | 5% | 15% | 15% | 20% |
| **Backend** | 25% | 20% | 15% | 20% | 5% | 20% | 15% | 15% |
| **AI/Agent** | 25% | 30% | 10% | 15% | 10% | 15% | 10% | 15% |
| **Infrastructure** | 15% | 20% | 15% | 20% | 5% | 20% | 20% | 15% |
| **Content/Docs** | 30% | 35% | 10% | 5% | 10% | 5% | 5% | 5% |
| **Generic** | 25% | 25% | 15% | 15% | 5% | 15% | 15% | 15% |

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
       │ Eight-perspective framework + reference docs
       │
auto-evolve      ← Executes inspection (athlete)
       ↓
  findings → gap analysis → closed-loop improvement
```

---

## Related Projects

- [auto-evolve](https://github.com/relunctance/auto-evolve) — Eight-perspective automated inspection engine
- [SoulForce](https://github.com/relunctance/soul-force) — AI Agent memory evolution system
- [hawk-bridge](https://github.com/relunctance/hawk-bridge) — OpenClaw context memory integration

---

## License

MIT
