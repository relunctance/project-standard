# Performance Perspective Inspection Standards

> **Core Question: Does this project meet acceptable performance standards under load?**

Performance perspective focuses on **efficiency and responsiveness** — does the project perform well under expected load, or will it degrade or fail when users increase? A project can be functionally correct and still unacceptable if it takes 30 seconds to respond.

---

## Inspection Dimensions

### 1. Response Time

**Does the project respond within acceptable latency bounds?**

- [ ] P50 response time < 200ms for synchronous operations
- [ ] P99 response time < 1s for synchronous operations
- [ ] Time to First Byte (TTFB) < 500ms for HTTP responses
- [ ] Page load time < 3s on target hardware (for frontend)
- [ ] Cold start time < 5s for serverless/containerized deployments
- [ ] Performance budgets defined and enforced in CI

**Typical Problems:**
- No performance budgets in CI — degradation goes unnoticed
- Cold starts not measured or optimized
- Synchronous operations blocking on slow I/O
- No caching strategy, every request hits the database

### 2. Resource Efficiency

**Does the project use compute resources efficiently?**

- [ ] No memory leaks: memory usage stable under sustained load
- [ ] Connection pooling used for database and HTTP clients
- [ ] Lazy loading for expensive resources
- [ ] Large data structures chunked/paginated (not loaded entirely into memory)
- [ ] Appropriate data types chosen (not using 64-bit where 8-bit suffices)
- [ ] No N+1 query patterns loading data in loops

**Typical Problems:**
- Objects held in memory without release (session objects, caches)
- Database connections created per request instead of pooled
- Loading entire tables into memory for simple lookups
- Recursive algorithms on large datasets causing stack overflow

### 3. Scalability

**Will the project handle increased load gracefully?**

- [ ] Horizontal scaling is supported (stateless design)
- [ ] Rate limiting prevents single client from monopolizing resources
- [ ] Queue-based processing for long-running operations
- [ ] Database queries have appropriate indexes (no full table scans)
- [ ] Load testing performed at 2x expected peak
- [ ] Bottlenecks identified under sustained load

**Typical Problems:**
- In-memory state prevents horizontal scaling
- No rate limiting — one client can DoS the service
- Long-running tasks block request threads
- Full table scans on large datasets (O(n) instead of O(log n))

### 4. Database Efficiency

**Are database operations optimized?**

- [ ] All queries use appropriate indexes
- [ ] EXPLAIN ANALYZE used for complex queries
- [ ] No SELECT * in production queries — only fetch needed columns
- [ ] Pagination used for large result sets (not OFFSET without LIMIT)
- [ ] Batch operations preferred over row-by-row processing
- [ ] Read replicas used for read-heavy workloads

**Typical Problems:**
- Missing indexes on foreign keys and WHERE columns
- SELECT * loading all columns including BLOBs
- `for user in users: db.get_orders(user.id)` — classic N+1
- No LIMIT on queries that could return thousands of rows
- Unbounded query result sets causing memory spikes

### 5. Network & I/O Efficiency

**Are network calls and I/O operations optimized?**

- [ ] HTTP requests batched or parallelized where possible
- [ ] Response caching used (HTTP cache, Redis, in-memory)
- [ ] Compression enabled for large payloads (gzip, brotli)
- [ ] No blocking I/O in hot paths
- [ ] Timeout configured on all external calls
- [ ] Retry with exponential backoff for transient failures

**Typical Problems:**
- Sequential HTTP calls that could be parallelized
- No caching — every request fetches from origin
- Large payloads sent uncompressed
- No timeouts — requests hang indefinitely
- Retry storms from poorly configured retry logic

### 6. Load & Stress Testing

**Has the project been tested under realistic load?**

- [ ] Load tests run at expected peak + safety margin
- [ ] Performance metrics tracked over time (not just point-in-time)
- [ ] Degradation behavior tested: does it fail fast or hang?
- [ ] Memory behavior stable under sustained load (no leaks)
- [ ] Concurrent user load tested (not just sequential requests)
- [ ] Test results compared against performance budgets

**Typical Problems:**
- No load tests at all
- Load tests only test happy path, not edge cases
- No baseline metrics — degradation is invisible
- Test environment not representative of production

---

## Output Template

```markdown
## ⚡ Performance Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Response Time
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| P50 Latency | <200ms | Xms | 🟢/🟡/🔴 |
| P99 Latency | <1000ms | Xms | 🟢/🟡/🔴 |
| TTFB | <500ms | Xms | 🟢/🟡/🔴 |
| Cold Start | <5s | Xs | 🟢/🟡/🔴 |

### Resource Efficiency
| Check | Status | Finding |
|-------|--------|---------|
| Memory Stability | 🟢/🟡/🔴 | Stable / Leaking / Unknown |
| Connection Pooling | ✅/❌ | ... |
| Lazy Loading | ✅/❌ | ... |
| N+1 Queries | ✅/❌ | ... |

### Scalability
| Check | Status | Finding |
|-------|--------|---------|
| Stateless Design | ✅/❌ | ... |
| Rate Limiting | ✅/❌ | ... |
| Index Coverage | ✅/❌ | ... |
| Load Test Results | ✅/❌ | ... |

### Priority Optimizations
1. [Highest impact]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | All metrics within budget, stable under load |
| Good | 75-89 | Minor超标, no critical bottlenecks |
| Acceptable | 60-74 | Some performance issues, no failures at expected load |
| Poor | <60 | Performance budget failures or instability under load |

---

## Perspective Weights by Project Type

| Business Form | Performance Weight | Rationale |
|--------------|------------------|-----------|
| **Frontend** | 25% | User-perceived latency directly impacts UX |
| **Backend** | 20% | API latency affects all downstream consumers |
| **AI/Agent** | 15% | Training/inference have separate performance concerns |
| **Infrastructure** | 25% | Performance issues can cause system-wide failures |
| **Content/Docs** | 15% | Static content, lower performance sensitivity |
| **Generic** | 20% | Default baseline |

---

## Relationship with Other Perspectives

```
Performance Perspective (Efficiency)
        │
        ├── Validates Tech quality
        │   (Clean code + efficient algorithms = good performance)
        │
        ├── Informs Project priorities
        │   (Performance regressions become priority fixes)
        │
        └── Complements User perspective
            (Fast = good UX; slow = product failure even if correct)
```
