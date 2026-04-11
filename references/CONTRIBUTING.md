# Contributing to project-standard

> Want to add a new perspective? Improve an existing check? This guide gets you from zero to merged in 30 minutes.

---

## What You Can Contribute

| Contribution | Complexity | Example |
|-------------|-----------|---------|
| Add a new check | Easy | "Add check for missing `.env.example`" |
| Add a new dimension | Medium | "Add `Data Privacy` dimension to Security" |
| New perspective | Hard | "Create a new `Legal` perspective" |
| Improve existing check | Easy | "Make `SEC_SECRET_001` also detect API keys" |
| Fix wording/clarification | Easy | "Clarify severity of `TEST_COV_001`" |
| Add project type weight | Easy | "Add weights for new project type" |

---

## Contribution Workflow

```
Fork repo → Create branch → Make changes → Test locally → PR → Review → Merge
```

### Step 1: Fork and Clone

```bash
git clone https://github.com/relunctance/project-standard.git
cd project-standard
```

### Step 2: Create a Branch

```bash
git checkout -b feat/SEC-add-crypto-provenance
# Naming: feat/{perspective}-{short-description}
```

### Step 3: Make Your Changes

**For a new check:**

1. Add to `references/{perspective}/{perspective}-perspective.md`
2. Register in `references/check-registry/check-registry.md`
3. Assign check ID (next available number in dimension)

**For a new dimension:**

1. Add section to the perspective markdown doc
2. Add dimension to `DIMENSIONS` list
3. Add dimension weight to perspective weights table

**For a new perspective:**

1. Create `references/{new-perspective}/`
2. Add `{new-perspective}-perspective.md`
3. Add to `references/check-registry/check-registry.md`
4. Add to `README.md` perspective list
5. Add weights to `project-types.md`
6. Add to `arbitration-rules.md` ownership matrix

### Step 4: Run Local Checks

```bash
# Check ID uniqueness
python scripts/validate_check_ids.py

# Check all markdown links
python scripts/validate_links.py

# Check registry consistency
python scripts/validate_registry.py
```

### Step 5: Write a Good PR Description

```markdown
## What

Brief description of the change.

## Why

Why is this needed? (Link to issue if exists)

## How

How did you implement it?

## Testing

How did you test this? (No testing needed for doc-only changes)

## Breaking Changes

Any breaking changes? (Check ID changes, removed checks, etc.)
```

---

## Check ID Assignment Rules

1. **Never reuse numbers** — always assign the next available
2. **Never change existing IDs** — that breaks learnings and scan history
3. **Format:** `{PERSPECTIVE}_{DIMENSION}_{NUMBER}`

```
# Find the next available ID in your dimension
# Look at references/check-registry/check-registry.md

# If SEC_INJ_001 and SEC_INJ_002 exist → yours is SEC_INJ_003
```

---

## Document Format Requirements

Each perspective document must have:

### Required Sections

```markdown
## {Dimension Name}

### 1. Dimension Overview
What this dimension checks.

### 2. Required Checks
- [ ] Check description (severity: Critical/High/Medium/Low)
- [ ] Another check

### 3. Output Template
(The standard table format)

### 4. Evaluation Criteria
Grade thresholds: Excellent/Good/Acceptable/Poor

### 5. Perspective Weights
Table of weights by project type.
```

### Severity Definitions

| Severity | When to Use |
|----------|-------------|
| **Critical** | Security vulnerability, data loss risk, broken production |
| **High** | Significant issue, fix recommended soon |
| **Medium** | Quality improvement, not urgent |
| **Low** | Nicety, optional enhancement |

### Auto-Actionable Rules

| Auto-Actionable | When |
|----------------|------|
| **Yes** | Regex can detect, fix is deterministic (e.g., `substitute_env_var`) |
| **No** | Requires human judgment, context needed, fix is ambiguous |

---

## PR Review Checklist

Before submitting:

- [ ] Check ID is unique (no duplicates)
- [ ] New checks added to `check-registry.md`
- [ ] New dimension added to perspective doc with all required sections
- [ ] Weights updated in `project-types.md` if new perspective
- [ ] README.md updated if new perspective added
- [ ] `arbitration-rules.md` updated if new overlaps created
- [ ] No broken links in markdown
- [ ] No spelling errors
- [ ] Examples are runnable/realistic

---

## Common Mistakes

### ❌ Reusing a Check ID

```yaml
# WRONG — ID already exists
- SEC_INJ_001  # Duplicate!

# RIGHT — Use next available
- SEC_INJ_003
```

### ❌ Changing an Existing Check ID

```yaml
# WRONG — Breaks learnings and scan history
- SEC_SECRET_001  → renamed to SEC_SECRET_NEW

# RIGHT — Add new check, deprecate old
- SEC_SECRET_001  (deprecated, see replacement)
- SEC_SECRET_NEW
```

### ❌ Vague Check Descriptions

```yaml
# WRONG — What does "handled properly" mean?
- [ ] Errors are handled properly

# RIGHT — Specific and testable
- [ ] All exceptions are caught and logged with stack trace
- [ ] Uncaught exceptions return 500 with error ID (not raw stack trace)
```

### ❌ Overlapping Without Acknowledgment

```yaml
# WRONG — Two perspectives checking the same thing
# Security: SEC_DEP_001 — dependency has known CVE
# Integration: INT_DEP_003 — dependency is outdated

# RIGHT — Define the overlap explicitly in arbitration-rules.md
# Integration checks version outdated
# Security checks vulnerability severity
# They can both fire — different dimensions
```

---

## Getting Help

| Question | Where to Ask |
|---------|-------------|
| "Which perspective should this go in?" | Open an issue |
| "Is this check ID taken?" | Check `references/check-registry/check-registry.md` |
| "Does this overlap with existing checks?" | Check `references/arbitration-rules.md` |
| "How do I test my changes?" | Run `scripts/validate_*.py` |

---

## Files to Know

| File | Purpose |
|------|---------|
| `README.md` | High-level overview, perspective list |
| `references/check-registry/check-registry.md` | All check IDs (source of truth) |
| `references/{perspective}/*.md` | Perspective-specific standards |
| `references/arbitration-rules.md` | Boundary and overlap definitions |
| `references/project-types.md` | Weights per project type |
| `references/scoring-algorithm.md` | How scores are computed |
| `scripts/validate_*.py` | Local validation tools |
