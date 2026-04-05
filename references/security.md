# Security Standards

> Security is not an afterthought — it's a first-class requirement.

---

## Security Review Checklist

### Authentication & Authorization

- [ ] All APIs require authentication unless explicitly public
- [ ] JWT tokens have appropriate expiry (access: 15min, refresh: 7d)
- [ ] Passwords are hashed with bcrypt/scrypt/argon2 (never MD5/SHA1)
- [ ] API keys are hashed when stored
- [ ] Role-based access control (RBAC) implemented for multi-tenant systems
- [ ] No hardcoded credentials in source code
- [ ] Secrets loaded from environment/config, never committed to git

### Input Validation & Injection

- [ ] All user input is validated (type, length, format, range)
- [ ] Parameterized queries used for all database operations (no string concatenation)
- [ ] Output is escaped appropriately (HTML encoding, URL encoding)
- [ ] File uploads validated: type, size, content scanning
- [ ] Command injection prevented (no `exec`, `eval`, `system` with user input)

### Data Protection

- [ ] Sensitive data (PII, tokens, keys) is encrypted at rest
- [ ] TLS required for all external communications
- [ ] Database connections use SSL/TLS in production
- [ ] Data retention policies are documented and enforced
- [ ] Backup data is also encrypted
- [ ] No sensitive data in logs (mask tokens, IDs, emails)

### API Security

- [ ] Rate limiting on all public endpoints
- [ ] CORS configured with explicit allowed origins
- [ ] No sensitive data in URLs (use POST body for sensitive params)
- [ ] API versioning for breaking changes
- [ ] Deprecation notices before removing endpoints

### Dependency Security

- [ ] No known CVEs in dependencies (run `npm audit` / `safety check` / `trivy`)
- [ ] Third-party code is audited before adoption
- [ ] Dependencies are pinned with exact versions in production
- [ ] Regular dependency updates (automated if possible)

### Infrastructure Security

- [ ] Containers run as non-root user
- [ ] No debug ports open in production
- [ ] Secrets injected at runtime, not baked into images
- [ ] Network segmentation for databases and internal services
- [ ] WAF/CDN in front of public-facing services

### Incident Response

- [ ] Security incident response plan exists and is tested
- [ ] Logging captures security events (failed logins, privilege escalation)
- [ ] Backup and recovery tested quarterly
- [ ] Disclosure policy for vulnerabilities is documented

---

## Vulnerability Severity Ratings

| Severity | CVSS Score | Response Time |
|----------|-----------|--------------|
| 🔴 Critical | 9.0 - 10.0 | 24 hours |
| 🟠 High | 7.0 - 8.9 | 7 days |
| 🟡 Medium | 4.0 - 6.9 | 30 days |
| 🟢 Low | 0.1 - 3.9 | Next quarter |

---

## Common Security Mistakes

| Mistake | Why It Happens | How to Prevent |
|---------|---------------|----------------|
| SQL injection | String concatenation in queries | Always use parameterized queries |
| XSS | Unescaped user input in HTML | Context-aware output encoding |
| CSRF | No CSRF tokens on state-changing operations | Use SameSite cookies + CSRF tokens |
| Leaked secrets | ENV vars printed in logs | Secret scanning in CI |
| Over-privileged | Giving more permissions than needed | Principle of least privilege |
| No rate limiting | "We'll add it later" | Rate limiting is free, do it now |
