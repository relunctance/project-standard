---
name: project-standard
description: |
  The Four-Perspective Project Inspection Standard Library.
  Use when: inspecting a project, architecture review, requirement alignment,
  code review, or running auto-evolve scan.
  Covers USER / PRODUCT / PROJECT / TECH perspectives with complete checklists.
  Triggers when user says: "inspect project", "project standards", "evaluate project", "review quality".
---

# project-standard

**The Four-Perspective Project Inspection Standard Library** — the evaluation engine behind auto-evolve.

> Any project, four lenses: User → Product → Project → Tech.

---

## Core Philosophy

**Four perspectives is not four teams' work — it's one person examining a project from four angles.**

| Perspective | Ask Yourself | Examples |
|------------|--------------|---------|
| 👤 **User** | Is it pleasant to use? | CLI design, error messages, learning curve |
| 📦 **Product** | Does it deliver what it promises? | README promises vs reality, pain points |
| 🏗 **Project** | Is it managed well? | Learnings loop, inspection rhythm |
| ⚙️ **Tech** | Is the code healthy? | Duplicates, test coverage, security |

---

## Two-Level Project Taxonomy (v2.0)

**Level 1: Business Form** determines *what to inspect*.
**Level 2: Tech Stack** determines *how to inspect*.

### Level 1 — Business Forms

| Form | Examples | Top Weights |
|------|---------|-------------|
| **Frontend** | Web / Mobile / Desktop / Plugin / Mini-app | User 35% / Tech 25% |
| **Backend** | REST API / Microservice / CLI / DevOps / Middleware | Tech 35% / User 25% |
| **AI/Agent** | Skill / Agent / ML Pipeline / AI Service | Product 30% / User 25% |
| **Infrastructure** | IoT / Blockchain / Data Pipeline | Tech 40% / Project 25% |
| **Content/Docs** | SSG / API Docs / Static Blog | Product 35% / User 30% |
| **Generic** | Anything else | Equal 25% each |

### Level 2 — Tech Stack

Does not change perspective weights, but determines *specific check items* (Python typing / Go error handling / Rust lifetimes).

→ See: [references/project-types.md](references/project-types.md)

---

## Four Perspectives Quick Reference

### 👤 User Perspective
**Core question: Is this tool pleasant to use?**

| Dimension | Checks |
|-----------|--------|
| CLI/Interaction | Intuitive flags? Reasonable defaults? Clear help? |
| Learning Curve | Quick start in 3 steps? Good examples? |
| Error Messages | Explains what went wrong + how to fix? |
| Fault Tolerance | Atomic operations? Rollback on failure? |
| Workflow | ≤3 steps for core operations? |

→ See: [references/user/user-perspective.md](references/user/user-perspective.md)

### 📦 Product Perspective
**Core question: Does it deliver what it promises?**

| Dimension | Checks |
|-----------|--------|
| README vs Reality | All claimed features actually implemented? |
| Pain Points | ❌-marked issues actively worked on? |
| Feature Completeness | No half-baked features? |
| Docs Consistency | Docs match code? |

→ See: [references/product-requirements.md](references/product-requirements.md)

### 🏗 Project Perspective
**Core question: Is it managed well?**

| Dimension | Checks |
|-----------|--------|
| Learnings Loop | Previous findings tracked? Same mistakes repeated? |
| Inspection Rhythm | Regular schedule? Not "scan when we remember"? |
| Config Rationality | No over/under-engineering? |
| Dependency Health | No outdated deps? Known CVEs? |

→ See: [references/project-inspection.md](references/project-inspection.md)

### ⚙️ Tech Perspective
**Core question: Is the code healthy?**

| Dimension | Checks |
|-----------|--------|
| Code Quality | DRY? Short functions? No magic numbers? |
| Architecture | Reasonable module coupling? |
| Test Coverage | Core logic has tests? |
| Performance/Security | No obvious bottlenecks or vulnerabilities? |

→ See: [references/code-standards.md](references/code-standards.md)

---

## auto-evolve Integration

auto-evolve loads this skill automatically as its evaluation engine:

```
auto-evolve scan
    ↓
Detect project type (Skill / CLI / Library / Web / ...)
    ↓
Apply perspective weights for this type
    ↓
Four-perspective inspection × reference docs
    ↓
Output grouped report by perspective + priority
```

---

## All Reference Docs

```
references/
├── user/
│   └── user-perspective.md          ← User experience checklist
├── product-requirements.md            ← Product promises vs reality
├── project-inspection.md            ← Project health checklist
├── project-types.md                ← Two-level taxonomy v2.0
├── code-standards.md              ← Code quality + naming conventions
├── architecture.md                 ← Architecture design + review template
├── security.md                     ← Security checklist
├── git-workflow.md                ← Git workflow + PR standards
├── quality.md                     ← Test tiers + coverage requirements
├── risk-management.md             ← Risk management + Pre-mortem
├── product-design.md               ← Product design + Jobs anti-entropy
├── metrics.md                     ← Product metrics system
├── inspection-template.md          ← Inspection report template
└── _meta.json
```

---

## Core Principles

1. **User First** — Bad UX means the product fails even if the tech is great
2. **Say It, Do It** — README promises must be fulfilled, docs must match code
3. **Continuous Improvement** — Regular inspection rhythm, learnings closed loop
4. **Tech in Service** — Technology serves product goals, not the other way around
