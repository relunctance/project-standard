# Architecture Design Standards

> Architecture decisions shape the entire system. Bad architecture is expensive to fix.

---

## Architecture Review Triggers

Architecture review is required when:

| Trigger | Description | Required |
|---------|-------------|---------|
| New project | Initial architecture design | ✅ Required |
| Major refactor | Restructuring core modules | ✅ Required |
| New technology | Adding unfamiliar tech stack | ✅ Required |
| Performance issues | System cannot meet SLAs | ✅ Required |
| Scale milestone | 10x growth expected | ✅ Required |
| Security incident | After any security breach | ✅ Required |
| Quarterly review | Regular architecture health check | 🟡 Recommended |

---

## Architecture Review Dimensions

### 1. System Boundaries

- [ ] Clear separation between internal and external interfaces
- [ ] Well-defined module boundaries with single responsibility
- [ ] No circular dependencies between modules
- [ ] Clear data ownership (who owns which data)

### 2. Module Architecture

- [ ] Modules are independently deployable
- [ ] No God modules (modules that know everything)
- [ ] Feature modules are isolated from shared infrastructure
- [ ] Clear dependency direction (high-level modules don't depend on low-level)

### 3. Core Algorithms

- [ ] Critical paths have documented algorithms
- [ ] Time complexity acceptable for scale requirements
- [ ] Space complexity within resource constraints
- [ ] Edge cases handled (null, empty, max load)

### 4. Technology Selection

- [ ] Technology choice matches problem type (CPU-bound vs I/O-bound vs memory-bound)
- [ ] Team has capacity to maintain chosen technology
- [ ] Community/long-term support is active
- [ ] License is acceptable for the use case

### 5. Error Handling & Resilience

- [ ] Graceful degradation when components fail
- [ ] Circuit breakers for external dependencies
- [ ] Retry policies with exponential backoff
- [ ] Timeout everywhere external calls are made
- [ ] Bulkhead pattern for isolating failures

### 6. Observability

- [ ] Structured logging at every entry/exit point
- [ ] Distributed tracing for cross-service calls
- [ ] Metrics: latency, error rate, saturation
- [ ] Health check endpoints for all services
- [ ] Alerting configured for critical paths

### 7. Data Architecture

- [ ] Data ownership is clearly assigned
- [ ] Database selection matches access patterns
- [ ] Indexing strategy documented
- [ ] Data retention and cleanup policies defined

---

## Architecture Review Report Template

```markdown
## System: [Name]

### Architecture Diagram
[Link or description]

### Key Decisions

| Decision | Rationale | Alternative Considered | Decision Date |
|----------|-----------|----------------------|---------------|
| | | | |

### Module Inventory

| Module | Responsibility | Dependencies | Owner |
|--------|--------------|--------------|--------|
| | | | |

### Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| | | | |

### Open Questions

1. [Question]
```

---

## Anti-Patterns (Never Do These)

- ❌ Don't build a "general-purpose" platform before understanding real requirements
- ❌ Don't use the same database for OLTP and OLAP workloads without separation
- ❌ Don't make every service call synchronous — use async where appropriate
- ❌ Don't hardcode configuration values — use config management
- ❌ Don't skip architecture review for "small" features — small features have big consequences
