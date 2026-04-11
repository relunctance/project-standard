# Industry Vertical Perspective

> Vertical-specific compliance and quality standards. Each industry has unique regulatory requirements that generic project standards cannot cover.

---

## Dimension Overview

Industry vertical standards address:
1. **Regulatory Compliance** — Domain-specific laws and regulations
2. **Data Handling** — How sensitive data is processed, stored, transmitted
3. **Audit Trail** — Required logging and record-keeping
4. **Certification** — Industry-standard certifications and standards

---

## Vertical Modules

### Healthcare (HIPAA / FDA / HL7 / FHIR)

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_HLTH_001 | PHI (Protected Health Information) is encrypted at rest | Critical | Yes |
| IND_HLTH_002 | PHI is encrypted in transit (TLS 1.2+) | Critical | Yes |
| IND_HLTH_003 | Audit logs capture all PHI access events | Critical | No |
| IND_HLTH_004 | Business Associate Agreement (BAA) signed with all vendors handling PHI | High | No |
| IND_HLTH_005 | Patient data retention and deletion policies documented | High | No |
| IND_HLTH_006 | HIPAA breach notification procedure exists and tested | Critical | No |
| IND_HLTH_007 | FDA 21 CFR Part 11 compliance for electronic records (if applicable) | High | No |
| IND_HLTH_008 | HL7 FHIR resources validated against spec version in use | High | Yes |

#### Data Handling

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_HLTH_101 | No PHI in logs, error messages, or analytics | Critical | Yes |
| IND_HLTH_102 | De-identification procedures for data used in testing | High | No |
| IND_HLTH_103 | Data backfill uses synthetic/test data only | High | Yes |

---

### Finance (PCI-DSS / SOC 2 / SOX / GLBA / FINRA)

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_FIN_001 | PCI-DSS scope defined and documented | Critical | No |
| IND_FIN_002 | Cardholder data (PAN) never stored; only tokenized references | Critical | Yes |
| IND_FIN_003 | PCI DSS cryptography requirements implemented (key management) | Critical | No |
| IND_FIN_004 | SOC 2 audit evidence available and current | High | No |
| IND_FIN_005 | SOX application-level controls documented | High | No |
| IND_FIN_006 | GLBA Safeguards Rule: data security program documented | High | No |
| IND_FIN_007 | FINRA communication review controls in place (if broker-dealer) | High | No |

#### Audit Trail

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_FIN_101 | All financial transactions logged with immutable audit trail | Critical | No |
| IND_FIN_102 | Logs are retained for regulatory period (min 7 years for some contexts) | High | No |
| IND_FIN_103 |privileged access to financial systems logged and reviewed | High | No |
| IND_FIN_104 | Segregation of duties enforced in financial workflows | Critical | No |

---

### Education (FERPA / COPPA / Title IV)

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_EDU_001 | FERPA: Parent/student consent mechanisms for data collection | High | No |
| IND_EDU_002 | FERPA: Directory information opt-out respected | High | No |
| IND_EDU_003 | COPPA: Age verification or parental consent for users under 13 | Critical | No |
| IND_EDU_004 | COPPA: Data minimization for children's data (no behavioral profiling) | Critical | No |
| IND_EDU_005 | Student records access limited to legitimate educational interest | High | No |
| IND_EDU_006 | Third-party ed-tech vendors have data sharing agreements | High | No |

---

### Government (FedRAMP / FISMA / NIST / Section 508)

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_GOV_001 | FedRAMP authorization status documented (if cloud service) | Critical | No |
| IND_GOV_002 | FIPS 140-2 validated cryptography in use | Critical | No |
| IND_GOV_003 | NIST SP 800-53 controls implemented and evidence available | High | No |
| IND_GOV_004 | AC/IA/AU controls from NIST framework applied | High | No |
| IND_GOV_005 | Data sovereignty requirements met (FedRAMP Authorized cloud region) | Critical | No |

#### Accessibility (Section 508 / WCAG)

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_GOV_101 | Section 508 compliance self-assessment completed | High | No |
| IND_GOV_102 | VPAT (Voluntary Product Accessibility Template) published | High | No |
| IND_GOV_103 | Government user authentication via PIV/CAC card support (if required) | High | No |

---

### IoT / Embedded (IEC 62443 / FDA IoT / ETSI EN 303 645)

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_IOT_001 | IEC 62443 security level targets defined per device class | High | No |
| IND_IOT_002 | Firmware update mechanism is signed and verified | Critical | Yes |
| IND_IOT_003 | No hardcoded credentials in firmware | Critical | Yes |
| IND_IOT_004 | FDA IoT cybersecurity guidance followed (if medical device adjacent) | Critical | No |
| IND_IOT_005 | ETSI EN 303 645 cyber security requirements implemented | High | No |

#### Operational Security

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_IOT_101 | Device telemetry authenticated and encrypted | Critical | Yes |
| IND_IOT_102 | Default credentials must be changed on first use | Critical | Yes |
| IND_IOT_103 | Network attack surface minimized (unnecessary ports/services disabled) | High | Yes |
| IND_IOT_104 | IoT device identity and certificate management in place | High | No |

---

## Custom Vertical Module

For domains not listed above, create a new module following this template:

```markdown
### {Vertical Name} ({Relevant Regulations})

#### Regulatory Compliance

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_{ABBR}_001 | {Description} | {Critical/High/Medium/Low} | {Yes/No} |

#### Data Handling

| Check ID | Description | Severity | Auto-Actionable |
|---------|-------------|----------|----------------|
| IND_{ABBR}_101 | {Description} | {Critical/High/Medium/Low} | {Yes/No} |
```

### Adding a Custom Vertical

1. Add vertical-specific check IDs to this document
2. Register all `IND_*` checks in `../check-registry/check-registry.md`
3. Add vertical to `perspective-config.yaml` → `industry_vertical` → `vertical: "your-vertical"`
4. Document regulatory basis in the check description

---

## Output Template

When running a scan with Industry Vertical enabled, the report section should include:

```json
{
  "vertical": "healthcare",
  "regulations": ["HIPAA", "FDA 21 CFR Part 11"],
  "checks_passed": 6,
  "checks_failed": 2,
  "critical_issues": 1,
  "findings": [
    {
      "check_id": "IND_HLTH_003",
      "regulation": "HIPAA",
      "description": "Audit logs capture all PHI access events",
      "severity": "critical",
      "passed": false,
      "evidence": "Missing event type: patient record export",
      "remediation": "Add audit log for patient record export operations"
    }
  ]
}
```

---

## Evaluation Criteria

| Grade | Criteria |
|-------|----------|
| **Excellent** | All vertical-specific checks pass; third-party certifications current |
| **Good** | ≤2 minor findings, no critical issues |
| **Acceptable** | Critical findings addressed within SLA; certifications in progress |
| **Poor** | Critical issues unaddressed; regulatory risk exposed |
| **Non-compliant** | Major regulatory violations; certification revoked or denied |

---

## Perspective Weights

| Project Type | Weight | Notes |
|-------------|--------|-------|
| Healthcare / Medical | 30% | HIPAA/FDA core compliance |
| Finance / Fintech | 30% | PCI-DSS/SOC 2 core compliance |
| Government / Public Sector | 30% | FedRAMP/FISMA required |
| Education / EdTech | 20% | FERPA/COPPA primary concern |
| IoT / Embedded | 25% | IEC 62443 + regulatory per device class |
| Any vertical with PHI/PII | 25% | Data protection adds weight |
