# Integration Perspective Inspection Standards

> **Core Question: Does the project integrate cleanly and safely with its dependencies and external systems?**

Integration perspective focuses on **dependency health and external system compatibility** — are third-party dependencies managed safely, are API contracts stable, and can the project evolve without breaking its integrations? This is distinct from Security (which asks "is anything vulnerable?") and Tech (which asks "is the code clean?").

---

## Inspection Dimensions

### 1. Dependency Health

**Are third-party dependencies safe, up-to-date, and maintainable?**

- [ ] All dependencies have a known, acceptable license
- [ ] Direct and transitive dependencies have no known critical CVEs
- [ ] Dependencies are pinned to exact versions (not `latest` or ranges) in production
- [ ] Automated CVE scanning runs in CI (`npm audit`, `safety check`, `trivy`)
- [ ] Dependencies are actively maintained (no abandoned packages with no substitute)
- [ ] Outdated dependencies are updated regularly (automated if possible)
- [ ] New dependency additions are reviewed (who approved this and why)

**Typical Problems:**
- `^1.2.3` or `latest` in production lock file — unpredictable updates
- Transitive dependency introduces a GPL license into an MIT project
- Abandoned package with 0 maintainers still in dependency tree
- New dependency added without code review ("I needed it so I installed it")
- CVE in transitive dep not detected until a real incident

### 2. API Contract Stability

**Can the project change without breaking its consumers?**

- [ ] Public API has a versioned contract (v1, v2) with deprecation policy
- [ ] Breaking changes always bump the major version
- [ ] API changelog documents what changed between versions
- [ ] Migration guide exists for each breaking change
- [ ] Internal implementation details are clearly separated from public interfaces
- [ ] Webhooks/events have contract documentation and versioning

**Typical Problems:**
- No API versioning — breaking changes silently deployed
- Internal APIs used externally and then broken without notice
- Webhook payloads changed without warning
- No deprecation period — features removed without migration path

### 3. API Compatibility

**Does the project correctly consume and produce data from/to external systems?**

- [ ] API responses are validated against documented schemas
- [ ] Unknown fields in API responses are handled gracefully (not silently ignored or crashed on)
- [ ] API request timeouts and retry policies are configured
- [ ] Rate limiting from external APIs is respected
- [ ] OAuth/API key rotation is supported without downtime
- [ ] External API errors are handled gracefully (not surfaced as raw 500 errors to users)

**Typical Problems:**
- `JSON.parse` on external data with no schema validation
- No timeout on external API calls — hangs forever
- API returns new field that client doesn't expect and crashes
- Rate limit hit with no backoff — banned from the API
- External API breaking change immediately breaks the project

### 4. Protocol & Format Compatibility

**Does the project handle data formats and protocols correctly?**

- [ ] File format parsers validate input before processing (no silently corrupted data)
- [ ] Character encoding is explicitly handled (UTF-8 everywhere, not platform default)
- [ ] Timezone handling is explicit (UTC storage, local display)
- [ ] Number formats (decimal separators, large number formats) handled correctly
- [ ] Binary protocols have schema versioning (ProtoBuf, Avro)
- [ ] Breaking changes in serialization formats have migration paths

**Typical Problems:**
- Parsers accept any input without validation
- CSV files with different line endings crash the import
- Date "01/02/2024" interpreted differently by US vs EU systems
- Large numbers (>2^53) lose precision in JSON number format
- Serialization format changed without version bump, breaking existing data

### 5. Dependency Isolation

**Can dependency failures be contained?**

- [ ] External service failures don't crash the main application
- [ ] Circuit breakers prevent cascade failures from external APIs
- [ ] Feature flags can disable non-critical integrations without redeployment
- [ ] Dependency health is monitored (alert when a dep goes down or misbehaves)
- [ ] Fallback behavior is defined: what happens when integration is unavailable
- [ ] No tight coupling: integrations use well-defined interfaces

**Typical Problems:**
- Single dependency crash brings down the entire application
- No circuit breaker — one slow API freezes all threads
- Hardcoded dependency URLs — can't redirect to fallback
- Integration failure produces raw error, no graceful degradation

### 6. Dependency Bloat

**Does the project avoid unnecessary dependencies?**

- [ ] Dependency count is tracked and kept reasonable
- [ ] Each dependency earns its place: alternative not lighter/smaller?
- [ ] Built-in language features used instead of adding a package
- [ ] Polyfills avoided: only include if target environment doesn't support
- [ ] Heavy framework choices are justified (React vs vanilla JS for simple page)
- [ ] Native binaries/platform-specific packages don't bloat cross-platform builds

**Typical Problems:**
- Full webpack-bundle-analzer to analyze deps that could be manually audited
- Moment.js imported for date formatting (date-fns is 1/10th the size)
- Polyfill.io script loaded from untrusted CDN for minor browser support
- "It's only 100KB" — multiplied by many dependencies = bloated bundle

---

## Output Template

```markdown
## 🔗 Integration Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Dependency Health
| Check | Status | Finding |
|-------|--------|---------|
| License compatibility | ✅/❌ | ... |
| Known CVEs | ✅/❌ | N critical / N high |
| Version pinning | ✅/❌ | ... |
| CVE scanning in CI | ✅/❌ | ... |
| Active maintenance | ✅/❌ | ... |

### API Contracts
| Check | Status | Finding |
|-------|--------|---------|
| Versioned API | ✅/❌ | ... |
| Breaking change policy | ✅/❌ | ... |
| Changelog | ✅/❌ | ... |
| Migration guides | ✅/❌ | ... |

### Compatibility & Isolation
| Check | Status | Finding |
|-------|--------|---------|
| Schema validation | ✅/❌ | ... |
| Timeout + retry | ✅/❌ | ... |
| Circuit breakers | ✅/❌ | ... |
| Graceful degradation | ✅/❌ | ... |
| Feature flags | ✅/❌ | ... |

### Dependency Bloat
| Metric | Value | Assessment |
|--------|-------|------------|
| Direct deps | N | 🟢 Lean / 🟡 Moderate / 🔴 Bloated |
| Bundle/deployment size | X MB | ... |

### Priority Actions
1. [Most critical integration risk]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | All deps healthy, contracts stable, failures contained |
| Good | 75-89 | Minor dependency issues, no critical vulnerabilities |
| Acceptable | 60-74 | Some outdated deps or contract instability, no breakage |
| Poor | <60 | Critical CVE, broken contracts, or cascading failure risk |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 15% | npm ecosystem is large, many supply chain risks |
| **Backend** | 20% | Most exposed to external systems and dependency failures |
| **AI/Agent** | 20% | Model hub, data source, and tool integrations are critical |
| **Infrastructure** | 25% | Integrations with cloud APIs, databases, and third-party services are core |
| **Content/Docs** | 5% | Few dependencies, primarily static |
| **Generic** | 15% | Default baseline |

---

## Relationship with Other Perspectives

```
Integration Perspective (External Dependencies)
        │
        ├── Validates Security posture
        │   (Dependency CVEs are a Security issue, not just a Tech issue)
        │
        ├── Informs Performance
        │   (Heavy dependencies slow things down)
        │
        └── Complements Project health
            (Dependency rot accelerates project decay)
```
