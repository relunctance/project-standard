# Observability Perspective Inspection Standards

> **Core Question: Can you understand what the system is doing when something goes wrong?**

Observability perspective focuses on **internal visibility** — when a bug occurs or behavior is unexpected, can you diagnose it quickly using logs, metrics, and traces? A system is observable if its external outputs (logs, metrics, traces) contain enough information to reconstruct internal state without deploying new code.

---

## Inspection Dimensions

### 1. Structured Logging

**Are logs useful for debugging?**

- [ ] All log entries include: timestamp, log level, correlation ID, user/session ID
- [ ] Log levels used correctly: ERROR for failures needing action, WARN for degradation, INFO for significant events, DEBUG for development
- [ ] No sensitive data in logs (passwords, tokens, PII) — proper redaction
- [ ] Log format is structured (JSON) for machine parsing, human-readable when pretty-printed
- [ ] Log volume is sustainable (no verbose DEBUG logging in production)
- [ ] Key business events are logged (user signup, purchase, deletion)
- [ ] Errors include context: what was the input, what was the expected output, stack trace

**Typical Problems:**
- `console.log("here")` left in production code
- Logs are plain text — can't be queried or filtered by field
- ERROR and DEBUG used interchangeably
- No correlation ID — can't trace a request across services
- Secrets printed in logs

### 2. Metrics & Monitoring

**Are system health metrics exposed and monitored?**

- [ ] RED metrics exposed for every service: Rate (requests/sec), Errors (error rate), Duration (latency)
- [ ] USE metrics for every resource: Utilization, Saturation, Errors
- [ ] Key business metrics tracked: active users, conversion rate, error rate by feature
- [ ] Alerting rules defined: P99 latency > threshold, error rate > X%, memory > Y%
- [ ] Alerts have runbooks: when this fires, do this
- [ ] Dashboards are readable by on-call engineers at 3am
- [ ] No alert fatigue: alerts are actionable, not noise

**Typical Problems:**
- No metrics exposed (what is the service even doing?)
- Alerts fire constantly — team ignores them ("cry wolf")
- No runbooks — on-call has no idea what to do
- Metrics dashboard exists but no one knows what "good" looks like
- Memory usage tracked but not alerted on

### 3. Distributed Tracing

**Can you trace a request across service boundaries?**

- [ ] Every service generates a trace ID on incoming request, propagates to downstream calls
- [ ] Trace IDs are included in logs for correlation
- [ ] All external API calls are traced (database, cache, downstream services)
- [ ] Sampling strategy defined: 100% for errors, 1-10% for successful traces
- [ ] Trace visualization tool available (Jaeger, Zipkin, Honeycomb, Datadog)
- [ ] Span attributes include: service name, operation, user ID, correlation ID
- [ ] No PII in trace attributes

**Typical Problems:**
- No trace context propagation — each service is a black box
- Trace IDs not in logs — can't correlate traces and logs
- 100% sampling in production — overwhelming volume
- Traces collected but never looked at (why collect them?)
- Trace spans missing — not all operations instrumented

### 4. Health Checks & Probes

**Can the system be checked for liveness and readiness?**

- [ ] Liveness probe: `/healthz` — is the process alive? (restart if failing)
- [ ] Readiness probe: `/ready` — can the service accept traffic? (remove from load balancer if failing)
- [ ] Startup probe: `/init` — is initialization complete? (for slow-starting services)
- [ ] Health endpoints don't require authentication (k8s needs them without auth)
- [ ] Health checks test critical dependencies (DB connectivity, cache)
- [ ] Degraded mode: service can report "degraded" (working but limited) vs "unhealthy"

**Typical Problems:**
- `/health` returns 200 even when database is down (doesn't actually check anything)
- No readiness probe — service stays in load balancer during startup (crashes)
- Health check hits external dependency that's slow (causes false failures)
- No distinction between liveness and readiness

### 5. Error Tracking

**Are errors tracked, grouped, and alertable?**

- [ ] Errors are captured in an error tracking system (Sentry, Bugsnag, Rollbar)
- [ ] Errors are grouped by root cause, not by raw stack trace
- [ ] New error groups alert the team (not just silently collected)
- [ ] Error tracking includes: frequency, user impact, first/last occurrence, stack trace
- [ ] Errors are resolved and marked as closed (not left open forever)
- [ ] Regression detection: same error appearing after being marked fixed
- [ ] Errors include breadcrumb trail: what did the user do before the error

**Typical Problems:**
- No error tracking system — errors only visible in logs
- All errors grouped as one item — can't distinguish between different issues
- Errors never closed — thousands of stale issues
- New error fires and nobody knows for days

### 6. Dashboard & On-Call

**Is system state visible and on-call manageable?**

- [ ] Service-level dashboard shows key metrics at a glance
- [ ] On-call rotation exists and is respected
- [ ] On-call runbooks exist for top 10 most frequent alerts
- [ ] Mean Time to Acknowledgment (MTTA) tracked
- [ ] Mean Time to Resolution (MTTR) tracked and improved
- [ ] Post-mortems conducted for significant incidents (blameless)
- [ ] Post-mortem action items are tracked and resolved

**Typical Problems:**
- No dashboards — on-call must grep logs to understand service health
- No on-call rotation — same person always on-call (burnout)
- On-call gets paged for every anomaly (noisy)
- Post-mortems written but action items never completed
- Blame culture makes post-mortems ineffective

---

## Output Template

```markdown
## 📡 Observability Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Logging
| Check | Status | Finding |
|-------|--------|---------|
| Structured logs | ✅/❌ | ... |
| Correlation ID | ✅/❌ | ... |
| PII redaction | ✅/❌ | ... |
| Business events | ✅/❌ | ... |

### Metrics & Monitoring
| Check | Status | Finding |
|-------|--------|---------|
| RED/USE metrics | ✅/❌ | ... |
| Alerting rules | ✅/❌ | ... |
| Runbooks | ✅/❌ | ... |
| Alert fatigue | 🟢/🟡/🔴 | ... |

### Distributed Tracing
| Check | Status | Finding |
|-------|--------|---------|
| Trace propagation | ✅/❌ | ... |
| Trace logging correlation | ✅/❌ | ... |
| Sampling strategy | ✅/❌ | ... |
| Trace tool available | ✅/❌ | ... |

### Health Checks
| Check | Status | Finding |
|-------|--------|---------|
| Liveness probe | ✅/❌ | ... |
| Readiness probe | ✅/❌ | ... |
| Dependency checks | ✅/❌ | ... |

### Error Tracking
| Check | Status | Finding |
|-------|--------|---------|
| Error tracking system | ✅/❌ | ... |
| Grouping quality | ✅/❌ | ... |
| Alerting on new errors | ✅/❌ | ... |
| Backlog management | ✅/❌ | ... |

### On-Call Health
| Metric | Value | Assessment |
|--------|-------|------------|
| On-call rotation | ✅/❌ | ... |
| MTTA | X min | ... |
| MTTR | X min | ... |
| Post-mortems (30d) | N | ... |
| Action item closure | X% | ... |

### Priority Improvements
1. [Most impactful gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Full observability: logs, metrics, traces, error tracking all in place |
| Good | 75-89 | Most observability components in place, minor gaps |
| Acceptable | 60-74 | Basic observability, significant gaps in diagnostics capability |
| Poor | <60 | System is a black box — debugging requires guesswork |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 15% | Browser console is primary debug tool, limited server visibility |
| **Backend** | 25% | Full observability is critical for distributed systems |
| **AI/Agent** | 20% | Model behavior is opaque — need extra observability effort |
| **Infrastructure** | 30% | Failures are silent and catastrophic without proper observability |
| **Content/Docs** | 5% | Static content has minimal observability needs |
| **Generic** | 20% | Default baseline |

---

## Relationship with Other Perspectives

```
Observability (Internal Visibility)
        │
        ├── Enables Performance diagnosis
        │   (Can't optimize what you can't measure)
        │
        ├── Enables Security incident response
        │   (Can't investigate breaches without audit logs)
        │
        ├── Validates Project health
        │   (MTTR and alert frequency = project stability signal)
        │
        └── Complements Testing
            (Observability catches what tests miss in production)
```
