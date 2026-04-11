# Scoring Algorithm

> This document defines the **standardized scoring methodology** used across all 14 perspectives. Every perspective must use this algorithm so that scores are comparable and aggregable.

---

## Core Concept: Weighted Check System

Each perspective contains **N check items** across **M dimensions**. Each check item has:
- **Status**: Pass (✅), Fail (❌), Warning (⚠️), N/A
- **Severity**: Critical, High, Medium, Low
- **Weight**: Influence on the dimension score

---

## Step 1: Check Item Score

For each check item, compute a raw score:

| Status | Score |
|--------|-------|
| Pass | 100 |
| Warning | 50 |
| Fail | 0 |
| N/A | Not counted (excluded from denominator) |

---

## Step 2: Severity Multiplier

Apply severity multiplier to the raw score:

| Severity | Multiplier |
|----------|-----------|
| Critical | 2.0× |
| High | 1.5× |
| Medium | 1.0× |
| Low | 0.5× |

**Formula:**
```
check_score = base_score × severity_multiplier
```

> Note: Scores are capped at 100. A Critical Pass = 100 (not 200).

---

## Step 3: Dimension Score

Group check items into dimensions (e.g., "Injection", "Auth", "Data Protection" in Security).

```
dimension_score = Σ(check_scores) / Σ(max_possible_scores)
```

Where max possible score = 100 × severity_multiplier for each non-N/A check.

Express as percentage: `dimension_score × 100`

---

## Step 4: Perspective Score

Combine dimension scores using dimension weights:

```
perspective_score = Σ(dimension_score × dimension_weight) / Σ(dimension_weights)
```

All weights are normalized so they sum to 100%.

---

## Step 5: Final Grade

Map perspective score to grade:

| Score Range | Grade | Label |
|-------------|-------|-------|
| 90–100 | Excellent | 🟢 |
| 75–89 | Good | 🟢 |
| 60–74 | Acceptable | 🟡 |
| 40–59 | Poor | 🔴 |
| 0–39 | Critical | 🔴 |

---

## Perspective-Level Aggregation

When combining multiple perspectives into a project-wide score:

```
project_score = Σ(perspective_score × perspective_weight) / Σ(perspective_weights)
```

Weights are defined per project type in `project-types.md`.

---

## Quick Scan vs Full Scan

**Quick Scan** (5 mandatory perspectives):
```
project_score = (
  User × 0.20 +
  Product × 0.20 +
  Tech × 0.25 +
  Security × 0.20 +
  Testing × 0.15
)
```
*(Weights normalized to 100%; perspectives marked as "Required" above)*

**Full Scan** (all 14 perspectives):
```
project_score = Σ(perspective_score × perspective_weight)
```

---

## Trend Calculation

For scan-over-scan comparison:

```
trend = current_score - previous_score
trend_percent = (trend / previous_score) × 100
```

| Trend | Indicator |
|-------|-----------|
| > +5% | ⬆️ Significantly improved |
| +1 to +5% | ↗️ Slightly improved |
| -1 to +1% | → Stable |
| -5 to -1% | ↘️ Slightly degraded |
| < -5% | ⬇️ Significantly degraded |

---

## Override Rules

### Critical Issue Override

If **any Critical-severity check fails**, the overall grade is capped at **"Poor"** regardless of weighted score.

Rationale: A single critical vulnerability (e.g., SQL injection) makes the project unacceptable regardless of other strengths.

### Perspective-Level Exemptions

If a perspective has **>50% N/A checks** (due to project type), that perspective is excluded from the aggregate and weights are re-normalized.

Example: A pure static HTML site has 0 API endpoints → API security checks marked N/A → those checks excluded.

---

## Output Schema

Every scanner must output findings in this format:

```json
{
  "perspective": "security",
  "version": "1.0",
  "scan_timestamp": "2026-04-11T12:00:00+08:00",
  "overall_score": 82.5,
  "grade": "Good",
  "dimensions": [
    {
      "name": "injection",
      "score": 100.0,
      "weight": 20,
      "checks": [
        {
          "id": "SQL_INJECTION_001",
          "description": "Parameterized queries used for all DB operations",
          "status": "pass",
          "severity": "critical",
          "evidence": ["queries use psycopg2.execute() with params", "..."],
          "auto_actionable": true
        }
      ]
    }
  ],
  "summary": {
    "total_checks": 45,
    "passed": 38,
    "failed": 5,
    "warnings": 2,
    "na": 0
  },
  "critical_failures": [],
  "recommendations": [
    {
      "priority": 1,
      "dimension": "injection",
      "check_id": "CMD_INJECTION_003",
      "description": "Shell command constructed from user input without sanitization",
      "suggested_fix": "Use subprocess.run with shell=False and pass args as list"
    }
  ]
}
```

---

## Scanner Implementation Contract

All perspective scanners must:

1. **Return the JSON schema above** — consumer code parses this, never source-specific fields
2. **Always compute a numeric score** — even if checks are all N/A, return a defined score (0 for nothing, 100 for perfect)
3. **Mark N/A checks explicitly** — do not omit fields
4. **Include severity** — if not defined, default to Medium
5. **Be deterministic** — same scan of same code must produce same score
6. **Include evidence** — every pass/fail/warn must have evidence array (can be empty for auto-passed checks)
