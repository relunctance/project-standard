# Documentation Perspective Inspection Standards

> **Core Question: Can users succeed and contributors build without asking for help?**

Documentation perspective focuses on **communicating intent, usage, and architecture** — not just what the code does, but why and how. Great code is worthless if no one knows how to use it. Good documentation reduces support burden, accelerates adoption, and enables contributions.

---

## Inspection Dimensions

### 1. User Onboarding

**Can a new user get started without reading code or asking questions?**

- [ ] README has: one-sentence description, quick start (≤5 steps), typical use case example
- [ ] Installation prerequisites are clear and minimal
- [ ] First-run experience works as documented (not "it says X but you need Y")
- [ ] Common beginner mistakes are anticipated and documented
- [ ] "Copy-paste and it works" — no hidden dependencies
- [ ] Demo/sandbox environment available for experimentation

**Typical Problems:**
- README has "Getting Started" but it requires installing 8 dependencies first
- Quick start examples are pseudo-code, not runnable
- No indication of what version to use
- "Works on my machine" — environment-specific issues not documented

### 2. Usage Reference

**Can users find detailed guidance for every feature?**

- [ ] Complete API reference (all endpoints, parameters, return types, error codes)
- [ ] CLI reference with examples for every command and flag
- [ ] Configuration guide: every config option, its type, default, and effect
- [ ] Cookbook/recipes for common tasks (authentication, deployment, scaling)
- [ ] Migration guide for all major version upgrades (with examples)
- [ ] Troubleshooting section: common errors and how to fix them

**Typical Problems:**
- API docs are auto-generated but not explained (what does this endpoint *do*?)
- Missing error codes — error message says "invalid input" with no code
- Configuration options listed but effect not explained
- Migration from v1→v2 requires reading source code to understand breaking changes

### 3. Architecture Documentation

**Can contributors understand the system design?**

- [ ] Architecture decision records (ADRs) explain why key decisions were made
- [ ] System overview diagram shows components and relationships
- [ ] Data flow documented: how data enters, transforms, and exits the system
- [ ] Decision rationale preserved — not just what was decided but why
- [ ] Security architecture documented: trust boundaries, auth flows, data sensitivity
- [ ] Deployment architecture: how the system is deployed, scaled, and operated
- [ ] Glossary of terms for domain-specific concepts

**Typical Problems:**
- Architecture diagram exists but is outdated — shows components that don't exist
- "The previous engineer knows how it works" — no knowledge transfer
- New contributors spend weeks reverse-engineering the codebase
- Security model is "trust me, it's fine"

### 4. Contributor Guide

**Can someone start contributing within 30 minutes of forking?**

- [ ] CONTRIBUTING.md with development setup (one script to get running)
- [ ] Code style guide (or auto-formatter config committed)
- [ ] Branch naming and commit conventions (or linked to external standard)
- [ ] PR template with: what to include, how to test, what "ready" means
- [ ] Code review culture documented: what reviewers look for, what gets approved
- [ ] "Good first issue" or "help wanted" label strategy
- [ ] How to run tests locally: one command to verify changes
- [ ] How to run the full CI locally before opening PR

**Typical Problems:**
- CONTRIBUTING.md is a TODO list, not a guide
- No one reviews PRs — contributions die in limbo
- Code style is subjective — different reviewers have different standards
- Running tests locally requires 10 steps and specific env vars

### 5. Maintenance Documentation

**Can future maintainers keep the project running without guesswork?**

- [ ] RUNBOOK.md: how to deploy, monitor, scale, rollback, and recover from failure
- [ ] Incident response plan: who to call, what to do first, how to communicate
- [ ] Dependency update process: how to safely update dependencies
- [ ] Release process: how to cut a release, test it, and publish it
- [ ] Governance: who can merge, how decisions are made, how to become a maintainer
- [ ] Roadmap or current milestones: what's being worked on and why

**Typical Problems:**
- Release process is "you just know" — institutional knowledge only
- No rollback plan — if deployment breaks, everyone panics
- Dependencies never updated — security debt accumulates silently
- No roadmap — contributors don't know what's important

### 6. Documentation Quality

**Is the documentation itself well-maintained?**

- [ ] Docs are versioned alongside code (when code changes, docs are updated)
- [ ] Docs are tested (links checked, code examples run)
- [ ] Docs are discoverable: search works, navigation is clear, structure is logical
- [ ] Docs distinguish between: tutorial (learn), how-to (do X), reference (lookup), explanation (understand)
- [ ] Terminology is consistent — the same thing is not called different names in different places
- [ ] External resources (links, screenshots) are kept up to date
- [ ] Doc issues are tracked and triaged (not just "PRs welcome")

**Typical Problems:**
- Documentation rot: last updated 2 years ago, code has changed significantly
- Links go to 404 pages
- Screenshots show old UI
- "TODO: add examples" left in docs
- Docs exist but are impossible to find (no search, buried in README)

---

## Output Template

```markdown
## 📚 Documentation Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### User Onboarding
| Check | Status | Finding |
|-------|--------|---------|
| README quick start | ✅/❌ | ... |
| Prerequisites clear | ✅/❌ | ... |
| First-run works | ✅/❌ | ... |
| Common mistakes covered | ✅/❌ | ... |

### Usage Reference
| Check | Status | Finding |
|-------|--------|---------|
| API reference | ✅/❌ | ... |
| CLI reference | ✅/❌ | ... |
| Configuration guide | ✅/❌ | ... |
| Migration guide | ✅/❌/N/A | ... |
| Troubleshooting | ✅/❌ | ... |

### Architecture Docs
| Check | Status | Finding |
|-------|--------|---------|
| ADRs / decision records | ✅/❌ | ... |
| System diagram | ✅/❌ | ... |
| Security architecture | ✅/❌ | ... |
| Glossary | ✅/❌ | ... |

### Contributor Guide
| Check | Status | Finding |
|-------|--------|---------|
| CONTRIBUTING.md | ✅/❌ | ... |
| Dev setup (one cmd) | ✅/❌ | ... |
| Code style guide | ✅/❌ | ... |
| PR template | ✅/❌ | ... |
| "Good first issue" | ✅/❌ | ... |

### Maintenance Docs
| Check | Status | Finding |
|-------|--------|---------|
| RUNBOOK.md | ✅/❌ | ... |
| Incident response | ✅/❌ | ... |
| Release process | ✅/❌ | ... |
| Roadmap | ✅/❌ | ... |

### Documentation Quality
| Check | Status | Finding |
|-------|--------|---------|
| Docs versioned with code | ✅/❌ | ... |
| Link checker | ✅/❌ | ... |
| Last updated | date | 🟢 Fresh / 🟡 Stale / 🔴 Abandoned |
| Search / navigation | ✅/❌ | ... |

### Priority Improvements
1. [Biggest onboarding blocker]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Comprehensive, well-organized, tested docs for all user and contributor needs |
| Good | 75-89 | Good coverage, minor gaps in reference or contributor docs |
| Acceptable | 60-74 | Basic docs exist, significant gaps in onboarding or reference |
| Poor | <60 | Docs are missing, outdated, or unusable |

---

## Documentation Types

| Type | Purpose | Questions Answered |
|------|---------|-------------------|
| **Tutorial** | Learn by doing | "How do I get started?" |
| **How-to Guide** | Achieve a specific goal | "How do I do X?" |
| **Reference** | Look up facts | "What does this parameter do?" |
| **Explanation** | Understand concepts | "Why does it work this way?" |
| **Architecture** | Understand design | "How is this organized and why?" |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 20% | User-facing — onboarding and reference matter |
| **Backend** | 15% | API docs + architecture are primary docs |
| **AI/Agent** | 20% | Prompts, model usage, and limitations need clear docs |
| **Infrastructure** | 15% | Operator docs (runbooks) are critical |
| **Content/Docs** | 40% | Documentation IS the product |
| **Generic** | 20% | Default baseline |

---

## Relationship with Other Perspectives

```
Documentation Perspective (Communication)
        │
        ├── Enables User adoption
        │   (Good onboarding → more users succeed without support)
        │
        ├── Enables Contributor onboarding
        │   (Good contributor docs → more contributions)
        │
        ├── Validates Product completeness
        │   (Can't document what doesn't exist)
        │
        └── Informs Project maintenance
            (Good maintenance docs → sustainable project)
```
