# project-standard — Quick Reference Card

> One page to answer: "What perspectives apply to my project, and what do I get from them?"

---

## The 19 Perspectives at a Glance

```
┌─────────────────────────────────────────────────────────────┐
│ REQUIRED (always on)                                         │
│  👤 User   📦 Product   🏗 Project   ⚙️ Tech   🔒 Security   │
│  🧪 Testing                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ TYPE-REQUIRED (based on project type)                       │
│  ⚡ Performance  🔗 Integration  📡 Observability           │
│  📚 Documentation  🌍 i18n  ♿ Accessibility               │
│  🔄 Reliability  💰 Cost Efficiency  🔀 Compatibility       │
│  ⚖️ Business/Compliance                                    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ OPTIONAL (enable explicitly)                                 │
│  📊 Market Influence  💼 Business Sustainability            │
│  🏢 Industry Vertical                                       │
└─────────────────────────────────────────────────────────────┘
```

---

## Project Type → Active Perspectives

| Project Type | Required | Type-Required | Optional |
|-------------|----------|--------------|----------|
| **Frontend** | User, Product, Tech, Security, Testing | All 10 type-required | Market |
| **Backend / API** | User, Product, Tech, Security, Testing | All 10 type-required | — |
| **AI / Agent** | User, Product, Tech, Security, Testing | All 10 type-required | Market, B.Sustain |
| **CLI / DevOps** | User, Product, Tech, Security, Testing | All 10 type-required | — |
| **Infra / IoT** | User, Product, Tech, Security, Testing | All 10 type-required | Market, Industry |
| **Library / SDK** | Product, Tech, Security, Testing | Compat, Documentation | Market |
| **Content / Docs** | User, Product, Documentation | i18n, Accessibility | — |

---

## Severity Cheat Sheet

| Emoji | Severity | What it means | Auto-fix? |
|-------|----------|--------------|-----------|
| 🔴 | **Critical** | Security breach / data loss risk / broken production | Usually No |
| 🟠 | **High** | Significant issue, fix recommended soon | Sometimes |
| 🟡 | **Medium** | Quality improvement, not urgent | Sometimes |
| 🟢 | **Low** | Nicety, optional enhancement | Sometimes |

---

## Interaction Tiers

| Tier | Trigger | What happens |
|------|---------|-------------|
| **1** 🚫 | Critical severity OR not auto-fixable | Always asks user |
| **2** ⚠️ | High severity OR confidence < 70% | Asks if low confidence |
| **3** ℹ️ | Others | Just notifies |

**Quick reply:** `1`=confirm `2`=modify `3`=skip `4`=ignore `5`=escalate

---

## Scanner Execution Order

```
Level 0 (parallel):    User  Product  Project  Tech
Level 1 (parallel):    Security  Testing  Compatibility
Level 2 (parallel):    Integration  Performance  Observability
                       Reliability  Market  Cost Efficiency
                       Business Compl.  Industry Vertical
Level 3 (sequential):   Documentation  i18n  Accessibility
```

---

## Check ID Format

```
{SEC}_{INJ}_{001}
 ↑      ↑     ↑
Persp  Dim  Number
```

| Prefix | Perspective | Prefix | Perspective |
|--------|------------|--------|------------|
| USR | User | OBS | Observability |
| PRD | Product | DOC | Documentation |
| PRJ | Project | I18N | i18n |
| TECH | Tech | A11Y | Accessibility |
| MKT | Market Influence | REL | Reliability |
| BIZ | Business Sustainability | COST | Cost Efficiency |
| SEC | Security | COMP | Compatibility |
| PERF | Performance | BC | Business/Compliance |
| TEST | Testing | IND | Industry Vertical |
| INT | Integration | | |

---

## Arbitration Quick Rules

| Conflict | Winner |
|---------|--------|
| Security vs Performance | **Security** |
| Performance vs Cost | **Performance** (user-facing) |
| Integration vs Tech (deps) | **Integration** (no CVEs) |
| Business vs Tech (license) | **Business/Compliance** (veto) |
| i18n/a11y vs Product | **i18n/a11y** (WCAG mandatory) |

---

## File Quick Guide

| File | What it does |
|------|-------------|
| `perspective-config.yaml` | Tell auto-evolve which perspectives to run |
| `check-registry.md` | Master list of all 71 check IDs |
| `arbitration-rules.md` | Who wins when perspectives conflict |
| `scoring-algorithm.md` | How scores are calculated |
| `scanner-contract.md` | How to write a new scanner |

---

## Stats

```
Total checks:   71
Critical:       11 (15.5%)
High:           34 (47.9%)
Auto-fixable:   27 (38.0%)
```

---

## Common Commands

```bash
# Validate everything
python3 scripts/validate_check_ids.py
python3 scripts/validate_links.py
python3 scripts/validate_registry.py

# See check statistics
python3 scripts/check_stats.py

# Current version
cat VERSION
```
