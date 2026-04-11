# Security Perspective Inspection Standards

> **Core Question: Is this project vulnerable to common attacks?**

Security perspective focuses on **defensive posture** — does the project protect its users and data from known threat vectors? This complements the Tech perspective (which asks "is the code clean?") by asking "is the code safe to run and expose to untrusted input?"

---

## Inspection Dimensions

### 1. Injection Attacks

**Can attackers inject malicious content through user input?**

- [ ] All user input is validated: type, length, format, range
- [ ] Parameterized/prepared queries for ALL database operations
- [ ] Output is contextually escaped (HTML, URL, SQL, shell)
- [ ] File uploads validate type, size, and content (not just extension)
- [ ] No `exec()`, `eval()`, `system()` with user-supplied input
- [ ] Command injection prevented at every boundary

**Typical Problems:**
- String concatenation in SQL queries (`f"SELECT * FROM users WHERE id={uid}"`)
- Raw HTML rendered from user input without sanitization
- File upload accepts any extension, content not verified
- `eval()` used for "convenience" in configuration parsing

### 2. Cross-Site Scripting (XSS)

**Can attackers steal user sessions or execute scripts in other browsers?**

- [ ] All user input rendered in HTML is escaped/encoded
- [ ] Content Security Policy (CSP) headers configured
- [ ] `httpOnly` and `secure` flags on session cookies
- [ ] Template engines auto-escape by default (or explicitly configured)
- [ ] DOM-based XSS prevented: no `innerHTML` with user input
- [ ] Input validation rejects known malicious patterns

**Typical Problems:**
- `dangerouslySetInnerHTML` used without sanitization
- User input reflected in error messages without encoding
- No CSP header, allowing inline scripts
- HTTP (not HTTPS) with sensitive cookies

### 3. Authentication & Session Management

**Can attackers bypass authentication or hijack sessions?**

- [ ] Strong password hashing: bcrypt/scrypt/argon2 (not MD5/SHA1)
- [ ] JWT tokens expire appropriately (access: ≤15min, refresh: ≤7d)
- [ ] API keys hashed when stored, never stored in plain text
- [ ] Session tokens are random, unguessable, and rotated after login
- [ ] Multi-factor authentication available for sensitive operations
- [ ] Failed login attempts are rate-limited and logged

**Typical Problems:**
- Passwords hashed with MD5 or SHA1
- JWT secret hardcoded or weak
- No rate limiting on login endpoints
- Tokens don't expire or refresh is too long

### 4. Sensitive Data Exposure

**Are secrets, tokens, and PII properly protected?**

- [ ] No credentials, API keys, or tokens in source code
- [ ] Secrets loaded from environment variables at runtime
- [ ] Sensitive data encrypted at rest (databases, files)
- [ ] TLS required for all external communications
- [ ] No sensitive data in URLs, logs, or error messages
- [ ] Data retention and deletion policies are enforced

**Typical Problems:**
- API keys committed to git (even in private repos)
- Passwords in database without hashing
- Sensitive data in console logs or error traces
- Secrets baked into Docker images
- No TLS for internal service-to-service communication

### 5. Dependency Vulnerabilities

**Are known vulnerabilities in third-party code being tracked?**

- [ ] No known CVEs in direct or transitive dependencies
- [ ] Automated CVE scanning in CI (e.g., `npm audit`, `safety check`, `trivy`)
- [ ] Dependencies pinned to exact versions in production
- [ ] New vulnerabilities in existing deps trigger alerts
- [ ] Third-party code is reviewed before adoption
- [ ] Outdated dependencies are updated regularly (automated if possible)

**Typical Problems:**
- `latest` version used in production (unpredictable updates)
- Dependencies never audited after initial adoption
- Transitive deps introduce vulnerabilities not caught by audit
- Security advisories not monitored or acted upon

### 6. Access Control & Authorization

**Can users access resources they shouldn't?**

- [ ] RBAC/ABAC implemented: every action checks permissions
- [ ] Principle of least privilege: default-deny on all permissions
- [ ] No privilege escalation: users can't raise their own permissions
- [ ] Admin endpoints protected separately from user endpoints
- [ ] Resource ownership verified before access (can User A access Resource B?)
- [ ] API rate limiting prevents enumeration attacks

**Typical Problems:**
- Hidden endpoints accessible without auth ("security through obscurity")
- IDOR vulnerabilities: `DELETE /api/notes/123` without verifying ownership
- Horizontal privilege escalation: User A accesses User B's data
- No permission checks on state-changing operations

### 7. Compliance & Legal

**Does the project meet relevant regulatory and legal requirements?**

- [ ] GDPR: If handling EU user data, privacy policy + data processing terms exist
- [ ] HIPAA: If handling US health data, BAA + security controls documented
- [ ] SOC2: If enterprise customers, audit readiness documented
- [ ] PCI-DSS: If handling payment data, compliance scope documented
- [ ] Data retention policies: How long data is kept, how it's deleted
- [ ] Consent management: Users can access, correct, delete their data
- [ ] Privacy by Design: Data minimization, purpose limitation documented
- [ ] For AI/ML: Model cards document training data provenance and limitations
- [ ] Cookie/content privacy policies for sites with tracking

**Typical Problems:**
- Collecting more data than needed ("just in case")
- No data retention policy — data kept forever
- No way for users to export or delete their data
- AI model trained on data without licensing rights
- Cookie banners without actual consent tracking

### 8. Threat Modeling

**Has the project been systematically analyzed for threats?**

- [ ] STRIDE threat model applied: for each component, consider Spoofing, Tampering, Repudiation, Information Disclosure, DoS, Elevation of Privilege
- [ ] Data flow diagram exists: shows how data moves through the system
- [ ] Trust boundaries identified: where untrusted input enters the system
- [ ] Security architecture document describes defensive layers
- [ ] Abuse cases documented: how could an attacker misuse this feature?
- [ ] New features go through security design review before implementation
- [ ] Incident response plan exists and is tested

**Typical Problems:**
- No threat modeling — security is reactive only
- Data flow diagram doesn't exist or is outdated
- Trust boundaries not documented — unclear what is "inside" vs "outside"
- Abuse cases not considered — "users wouldn't do that"
- Security review only happens after a breach

---

## Output Template

```markdown
## 🔒 Security Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Injection & XSS
| Check | Status | Finding |
|-------|--------|---------|
| SQL Injection | ✅ Pass / ❌ Fail | ... |
| Command Injection | ✅ Pass / ❌ Fail | ... |
| XSS | ✅ Pass / ❌ Fail | ... |

### Auth & Sessions
| Check | Status | Finding |
|-------|--------|---------|
| Password Hashing | ✅ Pass / ❌ Fail | ... |
| Token Expiry | ✅ Pass / ❌ Fail | ... |
| Rate Limiting | ✅ Pass / ❌ Fail | ... |

### Data Protection
| Check | Status | Finding |
|-------|--------|---------|
| Secrets in Code | ✅ Pass / ❌ Fail | ... |
| TLS | ✅ Pass / ❌ Fail | ... |
| Sensitive in Logs | ✅ Pass / ❌ Fail | ... |

### Dependency Health
| Check | Status | Finding |
|-------|--------|---------|
| Known CVEs | ✅ Pass / ❌ Fail | N vulnerabilities |
| CVE Scanning | ✅ Pass / ❌ Fail | ... |
| Outdated Deps | ⚠️ N major behind | ... |

### Compliance & Legal
| Check | Status | Finding |
|-------|--------|---------|
| GDPR / Privacy | ✅/❌/N/A | ... |
| Data retention policy | ✅/❌ | ... |
| User data rights | ✅/❌ | ... |
| AI model provenance | ✅/❌/N/A | ... |

### Threat Modeling
| Check | Status | Finding |
|-------|--------|---------|
| Data flow diagram | ✅/❌ | ... |
| Trust boundaries | ✅/❌ | ... |
| Abuse cases | ✅/❌ | ... |
| Security design review | ✅/❌ | ... |

### Priority Fixes
1. [Most critical]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | No known vulnerabilities, all critical checks pass |
| Good | 75-89 | Minor issues, no critical or high severity |
| Acceptable | 60-74 | Some vulnerabilities, no unpatched critical issues |
| Poor | <60 | Critical vulnerabilities present or widespread bad practices |

---

## Perspective Weights by Project Type

| Business Form | Security Weight | Rationale |
|--------------|----------------|-----------|
| **Frontend** | 20% | XSS and data exposure are primary risks |
| **Backend** | 25% | Closest to untrusted input, most attack surface |
| **AI/Agent** | 20% | Model injection and data leakage concerns |
| **Infrastructure** | 30% | Security misconfigurations can compromise entire systems |
| **Content/Docs** | 10% | Lower risk, primarily static content |
| **Generic** | 20% | Default baseline |

---

## Checks Reference

> See [`references/check-registry/check-registry.md`](../check-registry/check-registry.md) for the complete list of 27 security checks with full descriptions.

**Check ID Map:**

| Dimension | Check IDs |
|-----------|-----------|
| Injection (INJ) | SEC_INJ_001, SEC_INJ_002, SEC_INJ_003 |
| XSS | SEC_XSS_001, SEC_XSS_002, SEC_XSS_003 |
| Auth | SEC_AUTH_001, SEC_AUTH_002, SEC_AUTH_003, SEC_AUTH_004 |
| Secrets | SEC_SECRET_001, SEC_SECRET_002, SEC_SECRET_003 |
| TLS | SEC_TLS_001, SEC_TLS_002 |
| Dependencies (DEP) | SEC_DEP_001, SEC_DEP_002, SEC_DEP_003 |
| Compliance (COMPLY) | SEC_COMPLY_001, SEC_COMPLY_002, SEC_COMPLY_003, SEC_COMPLY_004 |
| Threat Modeling (THREAT) | SEC_THREAT_001, SEC_THREAT_002, SEC_THREAT_003 |
| Access Control (ACCESS) | SEC_ACCESS_001, SEC_ACCESS_002 |

---

## Relationship with Other Perspectives

```
Security Perspective (Defensive)
        │
        ├── Complements Tech perspective
        │   (Tech says "code works" but doesn't guarantee "code is safe")
        │
        ├── Validates Product requirements
        │   (Product promises "user data is protected" — is it?)
        │
        └── Drives Project inspection scope
            (Security incidents → post-mortem → updated project standards)
```
