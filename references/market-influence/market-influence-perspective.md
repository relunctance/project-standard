# Market Influence Perspective Inspection Standards

> **Core Question: Does the project have visibility and traction in its target market?**

Market Influence focuses on **external visibility and community traction** — how well known is the project, is it gaining or losing attention, and does the community actively engage with it? This is distinct from Business Sustainability (which asks "can this project survive financially?").

---

## Inspection Dimensions

### 1. Community Engagement

**Is the project gaining or losing attention?**

- [ ] Stars trend: ≥10% MoM growth indicates healthy momentum
- [ ] Forks/stars ratio > 0.1: people clone to experiment, signals interest beyond passive stars
- [ ] Contributors: ≥3 active contributors signals sustainable, non-solo maintenance
- [ ] Subscribers/watchers indicate sustained interest
- [ ] Issue velocity: open issues growing faster than closing = declining health
- [ ] Recent activity confirmed by commits in last 30 days

**Typical Problems:**
- Stars growing from bot activity, not real users
- High stars but no active contributors (single point of failure)
- Stars plateau after launch (failed to sustain momentum)
- Issue backlog growing with no responses

### 2. Ecosystem Adoption

**Is the project being used and depended on by others?**

- [ ] Listed in package managers (npm/pypi/crates.io) with public download stats
- [ ] Other projects explicitly depend on it (check package.json/requirements.txt dependents)
- [ ] Forked by organizations beyond individual developers (org forks > personal forks)
- [ ] Integrated into other products, tools, or platforms (plugins, themes, extensions)
- [ ] Tutorials, blog posts, or case studies exist outside official docs
- [ ] Cross-referenced in comparison articles with competitor tools

**Typical Problems:**
- Downloads only from CI bots (not real users)
- No integration examples in other major projects
- Adoption driven entirely by personal network
- Package has zero external dependents

### 3. Competitive Visibility

**How does the project appear relative to alternatives?**

- [ ] Clear differentiation statement: "Why use this vs X"
- [ ] Benchmarks or performance comparisons available (with methodology)
- [ ] Listed in competitor comparisons by third parties
- [ ] Mentions in industry newsletters, podcasts, or conference talks
- [ ] Featured in curated lists (GitHub Explore, Awesome lists, Open Source Friday)
- [ ] SEO-friendly: searchable by relevant keywords, good search ranking

**Typical Problems:**
- README claims superiority without evidence or benchmarks
- Not listed in any competitor comparison articles
- No differentiation from established alternatives
- Hidden behind obscure search terms

### 4. Brand Credibility

**Does the project inspire trust and professionalism?**

- [ ] Has a logo, consistent visual identity, professional landing page
- [ ] Changelog and release notes are detailed and dated
- [ ] SECURITY.md exists with vulnerability reporting process
- [ ] Code of Conduct present (signals community maturity)
- [ ] No viral negative incidents (security failures, license controversies, maintainer drama)
- [ ] Maintainer responds to issues and PRs in reasonable time

**Typical Problems:**
- No logo or visual identity (looks amateur)
- No SECURITY policy — vulnerability disclosure is ad hoc
- License changes that burn community trust
- Known security incidents without public post-mortem

### 5. Content Quality

**Can potential users discover, evaluate, and adopt the project?**

- [ ] README has clear: what it is, why use it, quick start, examples
- [ ] Documented use cases with runnable code examples
- [ ] API or CLI reference documentation is complete
- [ ] Migration guide exists for major version upgrades
- [ ] CONTRIBUTING.md with clear development setup instructions
- [ ] Demo, screenshot, or video available for visual products

**Typical Problems:**
- README is a wall of text with no structure
- No quick start — users can't get started in <5 minutes
- Screenshots outdated or missing for visual products
- Broken links or outdated examples

---

## Output Template

```markdown
## 📊 Market Influence Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Community Engagement
| Metric | Value | Trend | Assessment |
|--------|-------|-------|------------|
| Stars (total) | X | +Y (30d) | 🟢 Growing / 🟡 Stable / 🔴 Declining |
| Forks/Stars ratio | X | — | 🟢 Healthy / 🟡 Low / 🔴 Concern |
| Active Contributors | N | — | 🟢 Thriving / 🟡 Limited / 🔴 Solo |
| Last meaningful commit | date | — | 🟢 Active / 🟡 Stale / 🔴 Abandoned |
| Issue response time | X days | — | 🟢 Responsive / 🟡 Slow / 🔴 Ignored |

### Ecosystem Adoption
| Metric | Value | Assessment |
|--------|-------|------------|
| Downloads (30d) | X | 🟢 Popular / 🟡 Moderate / 🔴 Low |
| Dependents (direct) | N | 🟢 Ecosystem / 🟡 Some / 🔴 Isolated |
| Integrations | N | 🟢 Rich / 🟡 Limited / 🔴 None |
| External content | N posts | 🟢 Covered / 🟡 Sparse / 🔴 None |

### Competitive Visibility
| Check | Status |
|-------|--------|
| Differentiation statement | ✅/❌ |
| Benchmarks available | ✅/❌ |
| Third-party mentions | N |
| Featured listings | N |

### Brand & Content
| Check | Status |
|-------|--------|
| Professional branding | ✅/❌ |
| SECURITY.md | ✅/❌ |
| Code of Conduct | ✅/❌ |
| Quick start guide | ✅/❌ |

### Priority Actions
1. [Most impactful gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Strong visibility, active ecosystem, clear competitive edge |
| Good | 75-89 | Healthy growth, some adoption, no critical gaps |
| Acceptable | 60-74 | Limited traction, needs more outreach or differentiation |
| Poor | <60 | Low visibility, no clear market fit, risk of abandonment |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 10% | UI/UX matters more than marketing hype |
| **Backend** | 10% | Technical merit drives adoption, not marketing |
| **AI/Agent** | 15% | Ecosystem effects (model access, skill store) matter |
| **Infrastructure** | 10% | Reliability and performance drive adoption |
| **Content/Docs** | 25% | Visibility IS the product |
| **Generic** | 10% | Default baseline |

---

## Relationship with Other Perspectives

```
Market Influence (External Visibility)
        │
        ├── Validates Product promises
        │   (Product claims "widely adopted" — is it actually?)
        │
        ├── Complements Project health
        │   (Active maintenance + community = trust signal)
        │
        └── Informs Business Sustainability
            (Influence without revenue = popularity contest)
```
