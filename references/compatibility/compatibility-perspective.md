# Compatibility Perspective Inspection Standards

> **Core Question: Can the project evolve without breaking its users and dependencies?**

Compatibility perspective focuses on **backward/forward compatibility and API stability** — can the project make changes, upgrades, and refactors without forcing users to rewrite their code? This is distinct from Integration (which asks "does it work with external systems?") by asking "can it work with its own previous and future versions?"

---

## Inspection Dimensions

### 1. API Versioning & Stability

**Can consumers depend on the API without it breaking?**

- [ ] API is versioned: breaking changes always bump the major version
- [ ] API deprecation policy exists: how long are old versions supported?
- [ ] Changelog is maintained: every version documents what changed
- [ ] Migration guide exists for every breaking change
- [ ] Internal implementation changes that don't affect the contract are clearly distinguished
- [ ] Deprecation notices are sent in advance (not removed without warning)
- [ ] Stable/long-term support (LTS) versions are offered for enterprise users

**Typical Problems:**
- No API versioning — breaking changes deployed without version bump
- v1 deprecated and removed in 30 days — users have no time to migrate
- Breaking changes deployed as "minor updates"
- Changelog says "many changes" without specifics

### 2. Backward Compatibility

**Does the new version work with data/contracts from the old version?**

- [ ] Database migrations are backward-compatible (never lose data on rollback)
- [ ] Config file changes are backward-compatible (old config still works)
- [ ] Environment variable changes are backward-compatible (old vars still recognized)
- [ ] CLI flags/commands are backward-compatible (old commands still work)
- [ ] API requests: old request formats are still accepted
- [ ] Browser/client compatibility: old clients still work with new server

**Typical Problems:**
- Database migration that drops columns still referenced by old code
- New required field breaks existing API callers
- Old CLI flags silently ignored instead of deprecated with warning

### 3. Forward Compatibility

**Can older versions of the system work with newer data/systems?**

- [ ] Data stored in a format that older versions can read
- [ ] New API fields are optional/ignored by older clients
- [ ] New database columns have defaults that older code understands
- [ ] Protocol versions are negotiated (newer and older can agree on common version)
- [ ] Webhook/event payloads don't change in breaking ways between minor versions

**Typical Problems:**
- New server requires new client — old clients break on server upgrade
- Database column added as NOT NULL without default — old code can't insert
- Protocol change forces all clients to upgrade simultaneously

### 4. Dependency Compatibility

**Can the project upgrade dependencies without breaking?**

- [ ] Dependency upgrade policy: how to test compatibility before upgrading
- [ ] Lock file committed to prevent unexpected breaking upgrades
- [ ] Dependency upgrades are tested in CI before merging
- [ ] Breaking dependency upgrades are identified and documented
- [ ] Major dependency upgrades require explicit approval
- [ ] Transitive dependency conflicts are resolved systematically

**Typical Problems:**
- `npm update` run in production causing unexpected breaking changes
- Major version upgrades merged without testing
- Transitive dependency conflict resolution is "just keep removing stuff until it works"

### 5. Platform Compatibility

**Does the project work across all supported platforms?**

- [ ] Supported platforms (OS, architecture, browsers) are documented
- [ ] Tested on all supported platforms in CI
- [ ] Platform-specific code paths are isolated and tested
- [ ] New platform support doesn't break existing platforms
- [ ] Graceful degradation on unsupported platforms (don't crash, show clear message)

**Typical Problems:**
- Works on macOS, fails silently on Linux (or vice versa)
- Only tested on one browser — breaks on others
- Node.js version requirement not enforced
- Architecture-specific binaries not available for all platforms

### 6. Data Migration & Format Evolution

**Can data evolve without breaking existing data?**

- [ ] Schema migrations are additive: new columns/tables are optional
- [ ] Existing data can be migrated incrementally (not require downtime)
- [ ] Import/export formats are stable (old exports can be imported into new version)
- [ ] Cache formats are versioned (old cache invalidated on upgrade)
- [ ] Log format changes are backward-compatible (old parsers still work)

**Typical Problems:**
- Schema migration requires downtime and manual intervention
- Old exported data can't be imported into new version
- Cache not invalidated on upgrade — stale data served
- Breaking change in data pipeline with no migration path

---

## Output Template

```markdown
## 🔄 Compatibility Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### API Stability
| Check | Status | Finding |
|-------|--------|---------|
| Versioned API | ✅/❌ | Current: vN |
| Deprecation policy | ✅/❌ | N months grace period |
| Changelog | ✅/❌ | ... |
| Migration guides | ✅/❌ | ... |
| LTS offering | ✅/❌ | ... |

### Backward Compatibility
| Check | Status | Finding |
|-------|--------|---------|
| Database migrations | ✅/❌ | ... |
| Config files | ✅/❌ | ... |
| CLI compatibility | ✅/❌ | ... |
| API request compatibility | ✅/❌ | ... |

### Dependency Compatibility
| Check | Status | Finding |
|-------|--------|---------|
| Lock file committed | ✅/❌ | ... |
| Upgrade tested in CI | ✅/❌ | ... |
| Major upgrade approval | ✅/❌ | ... |
| Transitive conflict resolution | ✅/❌ | ... |

### Platform Support
| Check | Status | Finding |
|-------|--------|---------|
| Supported platforms documented | ✅/❌ | ... |
| CI tests on all platforms | ✅/❌ | ... |
| Graceful degradation | ✅/❌ | ... |

### Priority Actions
1. [Most critical compatibility gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Full versioning, backward AND forward compatible, migrations tested |
| Good | 75-89 | Backward compatible, deprecation policy exists, minor gaps |
| Acceptable | 60-74 | Some compatibility gaps, migration paths exist |
| Poor | <60 | Regular breaking changes, no deprecation policy, no migration support |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 15% | API and browser compatibility matter; breaking changes affect users directly |
| **Backend** | 25% | API stability is the contract with consumers; most critical |
| **AI/Agent** | 20% | Model API changes affect prompt engineering and integrations |
| **Infrastructure** | 20% | Breaking changes can cascade across entire stack |
| **Content/Docs** | 5% | Primarily static; compatibility concerns are minimal |
| **Generic** | 15% | Default baseline |

---

## Relationship with Other Perspectives

```
Compatibility (Evolution Safety)
        │
        ├── Enables safe upgrades (relates to Project inspection)
        │   (Compatibility failures make upgrades dangerous)
        │
        ├── Validates Integration compatibility
        │   (Breaking changes ripple through the dependency graph)
        │
        └── Informs Business Sustainability
            (Compatibility issues increase maintenance burden)
```
