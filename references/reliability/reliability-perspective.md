# Reliability / Resilience Perspective Inspection Standards

> **Core Question: When things fail, does the system fail gracefully and recover quickly?**

Reliability/Resilience perspective focuses on **fault tolerance and recovery** — can the system survive component failures, network partitions, and unexpected load? This complements Performance (which asks "is it fast?") by asking "does it stay available when things go wrong?"

---

## Inspection Dimensions

### 1. Availability & SLA

**What availability commitments exist and are they met?**

- [ ] SLA is formally defined: uptime percentage, max downtime window, latency guarantees
- [ ] SLA is communicated to users (public-facing SLA document or status page)
- [ ] Historical uptime is tracked and reported (past 12 months)
- [ ] SLA violation incident post-mortems are published
- [ ] Actual uptime vs SLA target is measured and reported
- [ ] Redundancy level is documented: single-region vs multi-region vs multi-cloud

**Typical Problems:**
- No formal SLA — "we try to stay up"
- SLA says 99.9% but no one tracks actual uptime
- SLA violations go unacknowledged
- Single-region deployment with no failover

### 2. Fault Tolerance

**Does the system continue operating when components fail?**

- [ ] No single point of failure: every critical component has a backup
- [ ] Database replication: primary failure auto-promotes replica
- [ ] Load balancer health checks remove unhealthy instances
- [ ] Service mesh or circuit breakers prevent cascade failures
- [ ] Graceful degradation: service degrades functionality rather than failing completely
- [ ] "Death tests" exist: tests that verify behavior when systems fail in specific ways

**Typical Problems:**
- Single database instance with no replication
- No circuit breaker — one slow downstream service freezes everything
- No health check — unhealthy instances stay in load balancer
- "Works on my machine" — local-only testing never validates fault tolerance

### 3. Backup & Disaster Recovery

**Can the system recover from data loss or complete site failure?**

- [ ] Backup policy is documented: what is backed up, how often, where
- [ ] Backups are tested: restore演练 performed quarterly
- [ ] Recovery Point Objective (RPO) is defined and met
- [ ] Recovery Time Objective (RTO) is defined and tested
- [ ] Backup data is encrypted and integrity-checked
- [ ] Disaster Recovery (DR) runbook exists and is tested annually
- [ ] DR environment is provisioned and can take load within RTO

**Typical Problems:**
- "We have backups" but never tested restoring
- Backups stored in same region as primary — regional failure = backup also lost
- No DR environment — recovery tested on production
- RTO/RPO defined but not communicated to stakeholders

### 4. Error Handling & Chaos

**Are error paths tested and documented?**

- [ ] All external API calls have timeout, retry with backoff, and circuit breaker
- [ ] Retry logic is idempotent — retrying the same operation doesn't cause duplicate side effects
- [ ] Dead letter queues exist for failed async operations
- [ ] Uncaught exceptions are caught at the boundary (not leaked to users)
- [ ] Error messages shown to users are friendly and actionable
- [ ] Errors are logged with sufficient context for debugging

**Typical Problems:**
- No timeout on HTTP calls — hangs forever
- Retry without idempotency — payment charged twice
- Raw exception stack traces shown to users
- Errors silently swallowed — "it's probably fine"

### 5. Deployment & Rollback

**Can the system be safely deployed and quickly reverted?**

- [ ] Blue-green or canary deployment strategy used
- [ ] Automated rollback triggered when health checks fail
- [ ] Rollback can be performed in < RTO
- [ ] Database migrations are backward-compatible (not breaking existing instances)
- [ ] Feature flags allow disabling features without redeployment
- [ ] Deployment process is documented and reproducible (not "I just ran some scripts")
- [ ] Pre-deployment checks: smoke tests, integration tests, synthetic monitoring

**Typical Problems:**
- Manual deployment — "I ran the deploy script on the server"
- No rollback — "we can't go back, we have to fix forward"
- Breaking database migration deployed without compatibility layer
- Feature flags don't actually disable the feature — just hides it

### 6. Dependency Failure Handling

**What happens when a critical dependency is unavailable?**

- [ ] Circuit breakers prevent calls to failed services
- [ ] Fallback data or behavior is defined and tested
- [ ] Cached responses are used when primary data source is down
- [ ] Dependency health is monitored and alerts fire when error rate spikes
- [ ] Cross-region/cross-cloud failover is possible for critical dependencies
- [ ] Dependency SLA is documented and matches system's RTO/RPO

**Typical Problems:**
- No fallback — dependency failure = application failure
- Cached data goes stale — users see outdated information without knowing
- Dependency SLA doesn't match application SLA — mismatch causes outages
- Critical dependency with no redundancy: "we trust them to stay up"

---

## Output Template

```markdown
## 🔄 Reliability / Resilience Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Availability & SLA
| Check | Status | Finding |
|-------|--------|---------|
| SLA defined | ✅/❌ | X% uptime target |
| Uptime tracked | ✅/❌ | Actual: X% (past 12m) |
| Redundancy level | N/A | Single / Dual / Multi-region |
| SLA violations post-mortems | ✅/❌ | N violations |

### Fault Tolerance
| Check | Status | Finding |
|-------|--------|---------|
| No single point of failure | ✅/❌ | ... |
| Database replication | ✅/❌ | ... |
| Circuit breakers | ✅/❌ | ... |
| Graceful degradation | ✅/❌ | ... |
| Death tests | ✅/❌ | N tests |

### Backup & DR
| Check | Status | Finding |
|-------|--------|---------|
| RPO defined | ✅/❌ | X minutes |
| RTO defined | ✅/❌ | X minutes |
| Backup tested | ✅/❌ | Last test: date |
| DR runbook | ✅/❌ | ... |
| Cross-region backup | ✅/❌ | ... |

### Deployment Safety
| Check | Status | Finding |
|-------|--------|---------|
| Blue-green/canary | ✅/❌ | ... |
| Automated rollback | ✅/❌ | ... |
| Rollback time | ✅/❌ | X minutes |
| Feature flags | ✅/❌ | ... |
| Migration compatibility | ✅/❌ | ... |

### Priority Actions
1. [Most critical reliability gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | RTO/RPO met, DR tested, no single points of failure |
| Good | 75-89 | Minor reliability gaps, all critical paths protected |
| Acceptable | 60-74 | Basic fault tolerance, DR untested |
| Poor | <60 | Frequent outages, no DR plan, no rollback capability |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 10% | Static content, low failure impact |
| **Backend** | 25% | Core availability — failures affect all users |
| **AI/Agent** | 20% | Model service availability directly impacts UX |
| **Infrastructure** | 35% | Reliability is the primary product — must be rock solid |
| **Content/Docs** | 5% | Static content, low real-time availability requirement |
| **Generic** | 20% | Default baseline |

---

## Relationship with Other Perspectives

```
Reliability / Resilience (Fault Tolerance)
        │
        ├── Validates Performance under failure
        │   (Slow degradation is better than sudden failure)
        │
        ├── Depends on Observability
        │   (Can't detect failures without proper monitoring)
        │
        ├── Enables Business Sustainability
        │   (Unreliable systems have high maintenance cost)
        │
        └── Informs Security incident response
            (Recovery from compromise requires working backups)
```
