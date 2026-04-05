# Communication Standards

> Good communication prevents mistakes. Great communication prevents meetings.

---

## Meeting Standards

| Meeting Type | Frequency | Duration | Required Attendees |
|-------------|----------|---------|-------------------|
| Daily standup | Daily | 15 min | Team |
| Weekly sync | Weekly | 30 min | Team leads |
| Sprint planning | Bi-weekly | 2 hours | Full team |
| Retrospective | Bi-weekly | 1 hour | Full team |
| All-hands | Monthly | 1 hour | All company |

### Meeting Rules

- [ ] Meeting has a clear agenda sent 24h in advance
- [ ] Meeting has a designated facilitator
- [ ] Meeting has a designated note-taker
- [ ] Notes published within 24h of meeting
- [ ] Action items have owners and due dates

## Async Communication Principles

> When in doubt, write it down. Written communication scales.

- **Default to async** — synchronous meetings are expensive (multiply attendees × hourly rate)
- **Write the context** — assume reader hasn't attended the meeting
- **Make decisions explicit** — state what was decided and why
- **State the ask** — "Please review by Friday" not "Let me know your thoughts"

## Decision Communication

| Decision Type | Communication Method | Audience |
|-------------|-------------------|---------|
| Architectural | Architecture Decision Record (ADR) | Tech lead + team |
| Product | PR description + product doc | Product + relevant devs |
| Process | Team announcement + updated docs | Affected teams |
| Emergency | Slack/IM + follow-up email | All stakeholders |

## Architecture Decision Record (ADR) Template

```markdown
# ADR-<number>: <title>

## Status
[Proposed | Accepted | Deprecated | Superseded]

## Context
[What is the issue? What is the situation?]

## Decision
[What is the decision?]

## Consequences
### Positive
- ...

### Negative
- ...

### Neutral
- ...

## Alternatives Considered
1. [Alternative 1] — [Why rejected]
2. [Alternative 2] — [Why rejected]
```
