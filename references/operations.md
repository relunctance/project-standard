# Operations Standards

> Operations is where good architecture meets reality.

---

## Monitoring & Alerting Standards

### The Four Golden Signals

| Signal | What to Measure | Alert When |
|--------|----------------|-----------|
| **Latency** | p50, p95, p99 response time | p95 > Xms |
| **Traffic** | Requests per second, throughput | Sudden spikes/drops |
| **Errors** | Error rate (5xx, exceptions) | Error rate > 1% |
| **Saturation** | CPU, memory, disk, queue depth | > 80% |

### Alerting Principles

- **Every alert must have an owner** — who responds at 3am?
- **Every alert must have a runbook** — step-by-step resolution
- **No alert without action** — if you don't know what to do, don't alert
- **Alert on symptoms, not causes** — "service is down" not "database CPU is high"

## Deployment Standards

- [ ] Zero-downtime deployment (blue-green or canary)
- [ ] Rollback plan exists and tested
- [ ] Deployment is automated (no manual steps)
- [ ] Deployment frequency: at least weekly
- [ ] Mean time to recovery (MTTR) < 1 hour
- [ ] Change failure rate < 5%

## On-Call Standards

| Item | Standard |
|------|----------|
| Response time | P1 alert: 15 minutes |
| Escalation | Unresponsive → team lead → on-call manager |
| Handoff | Written shift handoff with open issues |
| Compensation | Pay for on-call hours + incident response |
| Blameless postmortem | After every P0/P1 incident |

## Runbook Template

```markdown
# Service: <name>

## Overview
One-paragraph description of service and responsibility.

## Architecture
Link to architecture diagram.

## Common Issues

| Symptom | Diagnosis | Resolution |
|---------|-----------|-----------|
| High latency | Check database queries | Scale horizontally |

## Emergency Contacts
| Role | Name | Phone |
|------|------|-------|
| Primary | | |
| Secondary | | |
```
