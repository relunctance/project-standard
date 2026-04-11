# Business Sustainability Perspective Inspection Standards

> **Core Question: Can the project survive and sustain itself long-term?**

Business Sustainability focuses on **financial and organizational viability** — does the project have the resources, funding, and governance to continue existing? A project can have millions of stars and still die tomorrow if there's no funding, governance, or maintenance plan.

---

## Inspection Dimensions

### 1. Funding & Revenue

**Does the project have sustainable financial backing?**

- [ ] Active funding source: VC, corporate sponsor, foundation, or paid product
- [ ] OpenCollective / GitHub Sponsors / Patreon with active donations
- [ ] Paid tier or commercial license generating revenue
- [ ] Corporate sponsor with documented maintenance commitment
- [ ] Grant funding for open source (CFI, OSTIF, foundation grants)
- [ ] Revenue sufficient to pay at least one maintainer's time

**Typical Problems:**
- Entirely volunteer-maintained with no funding
- Single corporate sponsor who can withdraw support at any time
- Funding tied to one person who could leave
- No revenue model — "we'll figure it out later"

### 2. Governance & Decision-Making

**Is there a clear governance structure?**

- [ ] Documented governance model (Benevolent Dictator / RFC process / TOC / BDFL)
- [ ] Defined decision-making process for changes and releases
- [ ] Code of Conduct enforced, not just present
- [ ] Contributor License Agreement (CLA) or DCO for contributions
- [ ] Succession plan if lead maintainer leaves
- [ ] Clear OWNERS file for code areas of responsibility

**Typical Problems:**
- Dictatorship with no succession — project dies if BDFL burns out
- No contribution guidelines — ad hoc decisions
- No CoC or CoC exists but isn't enforced
- Conflicting maintainers with no escalation path

### 3. Maintenance Sustainability

**Can the project be maintained long-term?**

- [ ] At least 2 maintainers with merge rights
- [ ] Bus factor ≥ 2 (at least 2 people understand each critical component)
- [ ] Documentation for release process and project governance
- [ ] Test suite prevents regression, enabling safe contributions
- [ ] Dependencies actively maintained (no abandoned deps)
- [ ] Technical roadmap or milestone planning exists

**Typical Problems:**
- Single point of failure: one person controls everything
- No bus factor — one person leaving kills the project
- Dependencies abandoned, causing security/update debt
- No roadmap — project drifts without direction

### 4. Risk Management

**What are the existential risks to the project?**

- [ ] License is business-friendly and won't change unexpectedly
- [ ] No vendor lock-in that could kill the project overnight
- [ ] Security incident response plan exists (see also: Security Perspective)
- [ ] Backup plan if primary hosting/service fails
- [ ] Trademark policy prevents confusion about "official" vs forks
- [ ] Exit strategy documented (what happens if maintainers quit)

**Typical Problems:**
- License changed unexpectedly, killing commercial adoption
- Vendor lock-in (e.g., proprietary data format only works with one cloud)
- No trademark policy — forks confuse users about "official" version
- No exit plan — project silently dies when maintainers burn out

### 5. Community Health

**Is the contributor community healthy and growing?**

- [ ] New contributors joining regularly (not just the same 3 people)
- [ ] Diverse contributor base (not all from one company or country)
- [ ] Healthy PR merge rate (PRs not sitting unmerged for months)
- [ ] Community events: contributors summit, meetups, conference talks
- [ ] Recognition system for contributors (changelog mentions, contributors page)
- [ ] Onboarding support for new contributors (tagged "good first issue")

**Typical Problems:**
- Same 2-3 people doing everything
- Contributors all from one company (company dies = project dies)
- PR backlog growing with no response
- No path for new contributors to get involved
- Contributor burnout and churn

### 6. Legal & Compliance

**Are there any legal or compliance risks?**

- [ ] License is clearly stated and compatible with common use cases
- [ ] All dependencies have compatible licenses (no license conflicts)
- [ ] No untrusted or proprietary code without clear provenance
- [ ] Trademarks registered if project name is brand-sensitive
- [ ] Privacy policy for any data collection (telemetry, analytics)
- [ ] Export control compliance for cryptographic software

**Typical Problems:**
- Ambiguous license (MIT vs CC0 confusion)
- GPL dependency in "permissive" project causes license chain issues
- No privacy policy but telemetry sends data
- Trademark not protected, causing brand confusion

---

## Output Template

```markdown
## 💼 Business Sustainability Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Funding & Governance
| Check | Status | Details |
|-------|--------|---------|
| Funding source | ✅/❌ | ... |
| Governance model | ✅/❌ | ... |
| Succession plan | ✅/❌ | ... |
| Code of Conduct | ✅/❌ | ... |

### Maintenance Health
| Check | Status | Details |
|-------|--------|---------|
| Maintainer count | N (≥2 ideal) | ... |
| Bus factor | N | 🟢 Safe / 🟡 At risk / 🔴 Critical |
| Dependency health | ✅/❌ | ... |
| Roadmap | ✅/❌ | ... |

### Risk Assessment
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-------------|
| Maintainer departure | Low/Med/High | ... | ... |
| License change | Low/Med/High | ... | ... |
| Vendor lock-in | Low/Med/High | ... | ... |
| Dependency abandonment | Low/Med/High | ... | ... |

### Community Health
| Metric | Value | Assessment |
|--------|-------|------------|
| New contributors (30d) | N | 🟢 Growing / 🟡 Static / 🔴 Declining |
| Org diversity | N companies | 🟢 Diverse / 🟡 Concentrated / 🔴 Monoculture |
| PR merge rate | X% | 🟢 Healthy / 🟡 Slow / 🔴 Backlogged |
| Avg PR time to merge | X days | 🟢 Responsive / 🟡 Slow / 🔴 Stalled |

### Legal Compliance
| Check | Status |
|-------|--------|
| License clarity | ✅/❌ |
| Dependency license compatibility | ✅/❌ |
| Privacy policy | ✅/❌/N/A |

### Priority Actions
1. [Most critical sustainability risk]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Fully funded, strong governance, low existential risk |
| Good | 75-89 | Adequate funding/governance, minor risks identified |
| Acceptable | 60-74 | Some sustainability concerns, needs attention |
| Poor | <60 | High existential risk, critical gaps in funding or governance |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 5% | Less critical — UI projects can be replaced easily |
| **Backend** | 10% | Core infrastructure needs strong sustainability |
| **AI/Agent** | 10% | Model training requires significant resources |
| **Infrastructure** | 15% | Critical infrastructure needs strong guarantees |
| **Content/Docs** | 5% | Low sustainability risk if project dies |
| **Generic** | 10% | Default baseline |

---

## Relationship with Other Perspectives

```
Business Sustainability (Viability)
        │
        ├── Enables Market Influence
        │   (Can't build influence without stable backing)
        │
        ├── Depends on Project health
        │   (Technical debt accelerates burnout)
        │
        └── Drives Security and Performance investment
            (Sustainable projects can afford to invest in quality)
```
