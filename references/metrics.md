# Metrics Standards

> **Core question: What gets measured gets managed.**

Metrics turn opinions into evidence and enable trend analysis over gut feelings.

---

## Core Metric Hierarchy

| Level | Metric | Why It Matters |
|-------|--------|---------------|
| **North Star** | One metric that best reflects customer value | Aligns entire team |
| **Leading** | Early indicators of NS movement | Allows quick response |
| **Lag** | Outcome metrics | Confirms if strategy worked |

### Example: E-commerce

| Level | Metric | Example Value |
|-------|--------|---------------|
| North Star | Monthly Active Buyers | 50,000 |
| Leading | New User Signup Rate | 1,200/day |
| Lag | Revenue | $120K/mo |

### Example: Developer Tool

| Level | Metric | Example Value |
|-------|--------|---------------|
| North Star | Weekly Active Users | 8,000 |
| Leading | CLI Install Count | 500/day |
| Lag | GitHub Stars | 2,400 |

## Product Metrics Checklist

- [ ] North Star metric defined and agreed upon
- [ ] 2-3 leading metrics support the NS
- [ ] Each metric has a defined measurement method
- [ ] Baseline established (before starting work)
- [ ] Targets set (SMART: Specific, Measurable, Achievable, Relevant, Time-bound)
- [ ] Dashboard exists and is reviewed regularly

## Vanity vs. Actionable Metrics

| Vanity Metric | Actionable Alternative |
|-------------|---------------------|
| "1M downloads" | "Monthly Active Users" |
| "10K GitHub stars" | "Weekly active developers" |
| "API calls" | "Successful API calls / error rate" |
| "Page views" | "Sign-up conversion rate" |

## A/B Testing Principles

- Always have a hypothesis before testing
- Test one variable at a time
- Minimum sample size must be reached before concluding
- Statistical significance: p < 0.05
- Document what you learned regardless of outcome
