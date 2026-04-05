# Project Inspection Standards

> **Core Question: Is this project being managed and maintained well?**

A project can have great code and great features, but poor management leads to rot over time.

---

## 1. Learnings Loop

- [ ] Previous inspection findings are tracked (not forgotten)
- [ ] Same mistakes are not repeated (check learnings history)
- [ ] Feedback from rejections is incorporated into future decisions
- [ ] Good decisions are also recorded (why something worked)

**Questions to ask**:
- "What did the last inspection find? Was it fixed?"
- "Has this type of issue appeared before? How many times?"
- "What did the owner reject? Why?"

## 2. Inspection Rhythm

- [ ] There is a regular inspection schedule (not "when we remember")
- [ ] The schedule is enforced (automated if possible)
- [ ] Results are compared to previous rounds (trend tracking)
- [ ] Auto-evolve or equivalent tool is configured and running

**Questions to ask**:
- "When was the last inspection? Is there a pattern?"
- "Is the schedule document somewhere?"

## 3. Configuration Rationality

- [ ] No over-engineering (too many config options, unnecessary layers)
- [ ] No under-engineering (missing essential configurations)
- [ ] Configuration is documented (what each option does)
- [ ] Sensitive config is not committed to git (uses env vars or secrets manager)

**Questions to ask**:
- "Are there configs that nobody understands?"
- "Are there configs that are always set to default?"

## 4. Dependency Health

- [ ] Dependencies are not outdated (check for known old versions)
- [ ] No known security vulnerabilities (run security audit)
- [ ] No unnecessary dependencies (bloat from "just in case")
- [ ] Dependency tree is understood (no surprise transitive dependencies)

**Questions to ask**:
- "When were dependencies last updated?"
- "Are there any known CVEs?"
- "Are there unused dependencies?"

## 5. Git Practices

- [ ] Commit messages are meaningful (not "fix" or "update")
- [ ] No giant PRs (break up changes >400 lines)
- [ ] Version tags exist for releases (v1.0.0 format)
- [ ] No committed secrets (run secret scanning)

## 6. Documentation Health

- [ ] Documentation is updated when code changes
- [ ] CHANGELOG exists for user-facing projects
- [ ] Architecture decisions are documented (ADRs or equivalent)
- [ ] Onboarding docs exist for new contributors
