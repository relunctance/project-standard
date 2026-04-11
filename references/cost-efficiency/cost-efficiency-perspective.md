# Cost Efficiency Perspective Inspection Standards

> **Core Question: Is the project running at appropriate cost for the value it delivers?**

Cost Efficiency perspective focuses on **resource economics** — is the project spending the right amount on infrastructure, compute, data, and third-party services relative to the value it provides? This is distinct from Performance (which asks "is it fast?") by asking "is the speed worth the cost?"

---

## Inspection Dimensions

### 1. Compute Cost Optimization

**Is compute resource usage efficient relative to load?**

- [ ] CPU utilization is monitored: average utilization > 70% indicates efficient sizing
- [ ] Memory usage is monitored: no significant over-provisioning
- [ ] Right-sizing applied: instances/services match actual load, not peak guess
- [ ] Spot/preemptible instances used for fault-tolerant workloads
- [ ] Reserved instances/plans used for baseline load when commitment is cost-effective
- [ ] Auto-scaling policies are defined and tested
- [ ] Cold start costs are understood and minimized

**Typical Problems:**
- Production running on over-provisioned instances (50% idle CPU)
- No auto-scaling — paying for peak capacity 24/7
- Expensive on-demand instances for predictable baseline load
- Spot instances for stateful workloads — data loss on preemption

### 2. Data & Storage Cost

**Is storage and data transfer usage optimized?**

- [ ] Data retention policy enforced: data is deleted when no longer needed
- [ ] Appropriate storage tiering: hot vs cold vs archive storage
- [ ] Compression applied for large datasets
- [ ] Data transfer costs are monitored (egress between regions/clouds)
- [ ] Caching reduces repeated data fetching
- [ ] Database query efficiency reduces unnecessary data transfer
- [ ] Backup storage costs are tracked and optimized

**Typical Problems:**
- Data kept forever — storage costs grow unbounded
- All data in hot storage — cold data paying hot prices
- No compression on large text/BLOB data
- Cross-region data transfer for every request

### 3. Third-Party Service Cost

**Are third-party API and service costs justified?**

- [ ] Third-party costs are tracked per service/feature
- [ ] Expensive APIs have caching to reduce call volume
- [ ] Free tier usage is maximized before paying
- [ ] API call volume is monitored for anomalies (potential abuse or bug)
- [ ] Subscription tiers match actual usage — not over-paying for unused features
- [ ] Open source alternatives evaluated before paid services

**Typical Problems:**
- No tracking — costs grow until surprise bill
- Repeated expensive API calls without caching
- Paid API used when free alternative exists
- Legacy paid subscription with features no longer used

### 4. AI/ML Cost (when applicable)

**Are AI/ML inference and training costs controlled?**

- [ ] Model inference cost per request is tracked
- [ ] Batch processing used for non-real-time workloads
- [ ] Model distillation applied to reduce inference cost
- [ ] Caching applied to repeated/similar queries
- [ ] Prompt compression to reduce token count and cost
- [ ] Model selection balances accuracy vs cost (not always using largest model)
- [ ] Training costs are amortized and tracked against value

**Typical Problems:**
- Expensive frontier model used for tasks that smaller models handle fine
- No prompt caching — same context fetched repeatedly
- Fine-tuning done unnecessarily when prompt engineering would suffice
- Real-time inference for batch workloads

### 5. CI/CD Cost

**Are build and deployment costs reasonable?**

- [ ] Build time is optimized: parallelization, caching, incremental builds
- [ ] Unnecessary builds eliminated: no rebuild when only docs changed
- [ ] Build infrastructure right-sized: not paying for massive runners for small PRs
- [ ] Artifact caching reduces rebuild time and cost
- [ ] Build minutes tracked and reported
- [ ] Flaky tests that cause rebuilds are fixed (not ignored)

**Typical Problems:**
- 40-minute builds because nothing is cached
- Full rebuild for every PR regardless of changed files
- Expensive macOS runners for Linux-only projects
- Flaky tests causing 3+ rebuilds per PR

### 6. Cost Visibility & Governance

**Are costs visible and governed?**

- [ ] Cost per team/project/component tracked
- [ ] Budget alerts configured when cost exceeds threshold
- [ ] Cost reports are reviewed regularly (monthly)
- [ ] Cost is a first-class metric in project dashboard
- [ ] New expensive infrastructure requires approval (not just "it was cheap to add")
- [ ] Cost efficiency trends tracked over time

**Typical Problems:**
- No cost tracking — finance discovers surprises
- No budget alerts — cost spike only noticed in monthly bill
- "It's only $X/month" — ignoring growth trajectory
- Infrastructure added without cost review ("we need this feature")

---

## Output Template

```markdown
## 💰 Cost Efficiency Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Compute Efficiency
| Metric | Value | Assessment |
|--------|-------|------------|
| Avg CPU utilization | X% | 🟢 Efficient / 🟡 Under-utilized / 🔴 Over-provisioned |
| Instance right-sizing | ✅/❌ | ... |
| Spot/reserved usage | ✅/❌ | ... |
| Auto-scaling | ✅/❌ | ... |

### Data & Storage
| Metric | Value | Assessment |
|--------|-------|------------|
| Storage cost (30d) | $X | ... |
| Data egress (30d) | $X | ... |
| Retention policy | ✅/❌ | ... |
| Tiering applied | ✅/❌ | ... |

### Third-Party Services
| Service | Monthly Cost | Status |
|---------|-------------|--------|
| ... | ... | ... |

### AI/ML Costs (if applicable)
| Metric | Value |
|--------|-------|
| Inference cost / 1K req | $X |
| Avg tokens / req | N |
| Cache hit rate | X% |
| Model selection | ... |

### CI/CD Costs
| Metric | Value |
|--------|-------|
| Build minutes (30d) | N |
| Avg build time | X min |
| Artifact cache hit rate | X% |

### Cost Visibility
| Check | Status |
|-------|--------|
| Cost per component tracked | ✅/❌ |
| Budget alerts configured | ✅/❌ |
| Monthly review process | ✅/❌ |

### Priority Actions
1. [Highest cost saving opportunity]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | All costs tracked, optimized, and trending down |
| Good | 75-89 | Minor inefficiencies, no budget overruns |
| Acceptable | 60-74 | Some waste, costs managed but not optimized |
| Poor | <60 | Significant waste, budget overruns, no visibility |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 10% | Frontend hosting is typically cheap, not primary cost driver |
| **Backend** | 15% | Compute costs can be significant for high-traffic services |
| **AI/Agent** | 30% | AI inference/training is typically the dominant cost |
| **Infrastructure** | 25% | Cloud infrastructure costs can be the primary expense |
| **Content/Docs** | 5% | Hosting is minimal cost, rarely a concern |
| **Generic** | 15% | Default baseline |

---

## Relationship with Other Perspectives

```
Cost Efficiency (Resource Economics)
        │
        ├── Depends on Performance budgets
        │   (Cost efficiency must not violate performance SLAs)
        │
        ├── Enables Business Sustainability
        │   (High costs undermine project viability)
        │
        └── Informs Technology choices
            (Cheaper alternatives should be evaluated when making tech decisions)
```
