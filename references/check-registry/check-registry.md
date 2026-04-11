# Check Registry

> **Official registry of all check IDs across all 19 perspectives.** Every check has a unique, stable ID. No duplicates, no reuse.

---

## ID Format

```
{PERSPECTIVE}_{DIMENSION}_{NUMBER}
```

| Part | Format | Example |
|------|--------|---------|
| PERSPECTIVE | 3-4 uppercase letters | `SEC`, `PERF`, `TEST` |
| DIMENSION | 2-3 uppercase letters | `INJ`, `AUTH`, `COV` |
| NUMBER | 3 digits, starting at 001 | `001`, `002` |

**Examples:**
- `SEC_INJ_001` — Security → Injection → 001
- `PERF_LAT_001` — Performance → Latency → 001
- `TEST_COV_001` — Testing → Coverage → 001

**Dimension abbreviations per perspective:**

| Perspective | Abbr | Dimensions & Abbreviations |
|------------|------|--------------------------|
| User | USR | `CLI`, `ERR`, `ONB`, `DOC` |
| Product | PRD | `PROM`, `LEAK`, `GAP` |
| Project | PRJ | `LEARN`, `INSP`, `VERSION` |
| Tech | TECH | `DUPE`, `COMPLEX`, `DEP`, `NAMING` |
| Market Influence | MKT | `COMM`, `ADOPT`, `COMP`, `BRAND`, `CONTENT` |
| Business Sustainability | BIZ | `FUND`, `GOV`, `MAINT`, `RISK`, `COMM`, `LEGAL` |
| Security | SEC | `INJ`, `XSS`, `AUTH`, `SECRET`, `TLS`, `DEP`, `COMPLY`, `THREAT`, `ACCESS` |
| Performance | PERF | `LAT`, `RES`, `SCALE`, `DB`, `NET`, `LOAD`, `BUDGET` |
| Testing | TEST | `COV`, `UNIT`, `INTEG`, `MAINT`, `CI`, `STRAT` |
| Integration | INT | `DEP`, `API`, `COMPAT`, `PROTO`, `ISOL`, `BLOAT` |
| Observability | OBS | `LOG`, `METRIC`, `TRACE`, `HEALTH`, `ERROR`, `DASH` |
| Documentation | DOC | `ONB`, `REF`, `ARCH`, `CONTRIB`, `MAINT` |
| i18n | I18N | `STR`, `LOC`, `EXPAND`, `RTL`, `CONTENT`, `DETECT` |
| Accessibility | A11Y | `KEYBD`, `SCREEN`, `COLOR`, `MOTOR`, `COG`, `ASSIST` |
| Reliability | REL | `SLA`, `FAULT`, `BACKUP`, `DEPLOY`, `DEP` |
| Cost Efficiency | COST | `COMPUTE`, `DATA`, `THIRD`, `AI`, `CI`, `VIS` |
| Compatibility | COMP | `API`, `BACK`, `FORWARD`, `DEP`, `PLATFORM`, `DATA` |
| Business/Compliance | BC | `LICENSE`, `PRIVACY`, `REGUL`, `IP`, `PBUILD`, `GOV` |
| Industry Vertical | IND | (custom per module) |

---

## Active Checks by Perspective

### User (USR)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| USR_ERR_001 | Error messages are actionable and user-friendly | Medium | No |
| USR_ERR_002 | No raw stack traces exposed to end users | High | Yes |
| USR_ERR_003 | Error messages include recovery suggestions | Medium | No |
| USR_CLI_001 | CLI has `--help` and `--version` flags | High | Yes |
| USR_CLI_002 | CLI uses consistent command structure | Low | No |
| USR_ONB_001 | Quick start guide completes in ≤5 steps | High | No |
| USR_ONB_002 | Prerequisites are clearly stated | Medium | No |
| USR_DOC_001 | README has working code examples | High | No |
| USR_DOC_002 | Common mistakes are documented | Medium | No |

### Security (SEC)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| SEC_INJ_001 | All DB queries use parameterized queries | Critical | Yes |
| SEC_INJ_002 | No shell command injection via user input | Critical | Yes |
| SEC_INJ_003 | No eval/exec with untrusted input | Critical | Yes |
| SEC_XSS_001 | User input is contextually escaped | High | No |
| SEC_XSS_002 | CSP headers configured | Medium | Yes |
| SEC_XSS_003 | No `innerHTML` with user input | High | Yes |
| SEC_AUTH_001 | Passwords hashed with bcrypt/scrypt/argon2 | Critical | No |
| SEC_AUTH_002 | JWT tokens expire appropriately | High | No |
| SEC_AUTH_003 | Session tokens are random and rotated | High | No |
| SEC_AUTH_004 | Login endpoints are rate-limited | High | Yes |
| SEC_SECRET_001 | No hardcoded secrets in source | Critical | Yes |
| SEC_SECRET_002 | Secrets loaded from environment variables | High | Yes |
| SEC_SECRET_003 | API keys hashed when stored | High | No |
| SEC_TLS_001 | External connections use TLS | High | Yes |
| SEC_TLS_002 | `verify=False` not used in production | High | Yes |
| SEC_DEP_001 | No known CVEs in dependencies | Critical | No |
| SEC_DEP_002 | CVE scanning runs in CI | High | Yes |
| SEC_DEP_003 | Dependencies are pinned to exact versions | Medium | Yes |
| SEC_COMPLY_001 | GDPR: data processing terms exist | High | No |
| SEC_COMPLY_002 | GDPR: right to access/deletion implemented | High | No |
| SEC_COMPLY_003 | HIPAA: BAA signed with vendors | High | No |
| SEC_COMPLY_004 | PCI: cardholder data not stored | Critical | No |
| SEC_THREAT_001 | Data flow diagram exists | Medium | No |
| SEC_THREAT_002 | Trust boundaries identified | Medium | No |
| SEC_THREAT_003 | Abuse cases documented | Medium | No |
| SEC_ACCESS_001 | RBAC: every action checks permissions | High | No |
| SEC_ACCESS_002 | No IDOR vulnerabilities | Critical | No |

### Performance (PERF)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| PERF_LAT_001 | P50 latency < 200ms | Medium | No |
| PERF_LAT_002 | P99 latency < 1000ms | Medium | No |
| PERF_LAT_003 | TTFB < 500ms | Medium | No |
| PERF_RES_001 | No memory leaks under sustained load | High | No |
| PERF_RES_002 | Connection pooling used | Medium | Yes |
| PERF_RES_003 | Lazy loading for expensive resources | Medium | Yes |
| PERF_SCALE_001 | Stateless design (horizontal scaling) | Medium | No |
| PERF_SCALE_002 | Rate limiting configured | High | Yes |
| PERF_SCALE_003 | Queue-based processing for long tasks | Medium | No |
| PERF_DB_001 | All query WHERE columns indexed | High | No |
| PERF_DB_002 | No N+1 query patterns | High | Yes |
| PERF_DB_003 | Pagination used for large result sets | Medium | Yes |
| PERF_NET_001 | HTTP requests batched/parallelized | Medium | No |
| PERF_NET_002 | Response caching configured | Medium | Yes |
| PERF_NET_003 | Compression enabled for large payloads | Medium | Yes |
| PERF_LOAD_001 | Load tests at expected peak + margin | High | No |
| PERF_LOAD_002 | Performance budgets defined in JSON | High | No |
| PERF_LOAD_003 | Performance budgets enforced in CI | Critical | Yes |

### Testing (TEST)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| TEST_COV_001 | Core logic coverage ≥ 80% | High | No |
| TEST_COV_002 | Critical paths have explicit tests | Critical | No |
| TEST_COV_003 | Edge cases (null, empty, max) tested | Medium | Yes |
| TEST_UNIT_001 | Unit tests run in < 100ms each | Low | No |
| TEST_UNIT_002 | Dependencies mocked in unit tests | Medium | Yes |
| TEST_UNIT_003 | Tests are isolated (no shared state) | High | Yes |
| TEST_INTEG_001 | API endpoints tested end-to-end | High | No |
| TEST_INTEG_002 | Database operations tested with transactions | High | No |
| TEST_INTEG_003 | Auth flows tested end-to-end | High | No |
| TEST_MAINT_001 | No commented-out tests | Low | Yes |
| TEST_MAINT_002 | Flaky tests are tracked and fixed | Medium | No |
| TEST_CI_001 | Tests run in CI pipeline | Critical | No |
| TEST_CI_002 | Coverage reported in CI | High | Yes |
| TEST_CI_003 | PR blocked if tests fail | High | No |
| TEST_STRAT_001 | Frontend has E2E tests for critical flows | High | No |
| TEST_STRAT_002 | Backend has API contract tests | High | No |
| TEST_STRAT_003 | Security paths have explicit negative tests | High | No |

---

## Industry Vertical (IND)

### Healthcare (HIPAA / HL7 FHIR)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_HLTH_001 | PHI encrypted at rest | Critical | Yes |
| IND_HLTH_002 | PHI encrypted in transit (TLS 1.2+) | Critical | Yes |
| IND_HLTH_003 | Audit logs capture all PHI access events | Critical | No |
| IND_HLTH_004 | BAA signed with vendors handling PHI | High | No |
| IND_HLTH_005 | Patient data retention and deletion policies documented | High | No |
| IND_HLTH_006 | HIPAA breach notification procedure exists | Critical | No |
| IND_HLTH_007 | FDA 21 CFR Part 11 compliance for electronic records | High | No |
| IND_HLTH_008 | HL7 FHIR resources validated against spec version | High | Yes |
| IND_HLTH_101 | No PHI in logs, error messages, or analytics | Critical | Yes |
| IND_HLTH_102 | De-identification procedures for test data | High | No |
| IND_HLTH_103 | Data backfill uses synthetic/test data only | High | Yes |

### Finance (PCI-DSS / SOC 2 / SOX)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_FIN_001 | PCI-DSS scope defined and documented | Critical | No |
| IND_FIN_002 | Cardholder data never stored; only tokenized | Critical | Yes |
| IND_FIN_003 | PCI DSS key management implemented | Critical | No |
| IND_FIN_004 | SOC 2 audit evidence available and current | High | No |
| IND_FIN_005 | SOX application-level controls documented | High | No |
| IND_FIN_006 | GLBA Safeguards Rule: data security program documented | High | No |
| IND_FIN_007 | FINRA communication review controls in place | High | No |
| IND_FIN_101 | All financial transactions logged with immutable audit trail | Critical | No |
| IND_FIN_102 | Logs retained for regulatory period (min 7 years) | High | No |
| IND_FIN_103 | Privileged access to financial systems logged | High | No |
| IND_FIN_104 | Segregation of duties enforced in financial workflows | Critical | No |

### Education (FERPA / COPPA)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_EDU_001 | FERPA: Parent/student consent for data collection | High | No |
| IND_EDU_002 | FERPA: Directory information opt-out respected | High | No |
| IND_EDU_003 | COPPA: Age verification or parental consent for under 13 | Critical | No |
| IND_EDU_004 | COPPA: No behavioral profiling of children | Critical | No |
| IND_EDU_005 | Student records access limited to educational interest | High | No |
| IND_EDU_006 | Third-party ed-tech vendors have data sharing agreements | High | No |

### Government (FedRAMP / FISMA / Section 508)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_GOV_001 | FedRAMP authorization status documented | Critical | No |
| IND_GOV_002 | FIPS 140-2 validated cryptography in use | Critical | No |
| IND_GOV_003 | NIST SP 800-53 controls implemented | High | No |
| IND_GOV_004 | AC/IA/AU controls from NIST framework applied | High | No |
| IND_GOV_005 | Data sovereignty requirements met | Critical | No |
| IND_GOV_101 | Section 508 compliance self-assessment completed | High | No |
| IND_GOV_102 | VPAT published | High | No |
| IND_GOV_103 | Government user authentication via PIV/CAC support | High | No |

### IoT / Embedded (IEC 62443 / FDA IoT / ETSI EN 303 645)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_IOT_001 | IEC 62443 security levels defined per device class | High | No |
| IND_IOT_002 | Firmware update mechanism signed and verified | Critical | Yes |
| IND_IOT_003 | No hardcoded credentials in firmware | Critical | Yes |
| IND_IOT_004 | FDA IoT cybersecurity guidance followed | Critical | No |
| IND_IOT_005 | ETSI EN 303 645 requirements implemented | High | No |
| IND_IOT_101 | Device telemetry authenticated and encrypted | Critical | Yes |
| IND_IOT_102 | Default credentials must be changed on first use | Critical | Yes |
| IND_IOT_103 | Network attack surface minimized | High | Yes |
| IND_IOT_104 | IoT device identity and certificate management in place | High | No |

---

## Deprecated Checks

When a check is deprecated, it moves here with a `deprecated_at` date and `replaced_by` reference.

| Deprecated ID | Replaced By | Deprecated At | Reason |
|--------------|-------------|--------------|--------|
| SEC_DEP_OLD_001 | SEC_DEP_001 | 2026-04-01 | Superseded by new CVE scanning |
| TEST_COV_LEGACY | TEST_COV_001 | 2026-04-01 | New coverage definition |

---

## Adding New Checks

1. **Pick next number** in the dimension: if `SEC_INJ_001` and `SEC_INJ_002` exist, yours is `SEC_INJ_003`
2. **Add to this registry** with all required fields
3. **Add to perspective doc** in the checklist
4. **Register in scanner** implementation
5. **No duplicates** — if your check is similar to an existing one, reference it with `related_to: {CHECK_ID}`

---

## Version

This registry is at **version 1.0**. See `VERSION_MIGRATION.md` for upgrade policy.
