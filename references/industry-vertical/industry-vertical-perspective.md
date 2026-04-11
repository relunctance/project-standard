# Industry Vertical Perspective Inspection Standards

> **Core Question: Does the project meet industry-specific regulatory and quality requirements?**

Industry Vertical perspective focuses on **domain-specific compliance and quality standards** — does the project meet requirements that apply to its specific industry? This is not a default perspective — it must be **activated per-project** and **customized by the team** based on their industry.

---

## How This Perspective Works

Unlike other perspectives which are always applicable, Industry Vertical is a **pluggable framework**:

1. **Activate** the perspective for a project by specifying the industry type
2. **Inherit** the base checks for that industry
3. **Extend** with organization-specific requirements
4. **Override** any check that doesn't apply (with documented reason)

The scanner reads a `industry-vertical.yaml` in the repo root:

```yaml
version: "1.0"
industry: healthcare          # Activated industry type
organization: acme-health    # Organization override tag
extends: []                  # Additional industry modules to include

# Override any inherited check
overrides:
  - check_id: HIPAA_001
    status: not_applicable
    reason: "No PHI processed — patient data stays in separate system"

# Organization-specific additions
additions:
  - id: ACME_INTERNAL_001
    description: "All external API calls must be logged to internal SIEM"
    severity: high
    dimension: audit_logging
```

---

## Supported Industry Base Modules

### Healthcare / HealthTech

| Check Category | Description |
|---------------|-------------|
| HIPAA Compliance | Protected Health Information (PHI) handling, BAA requirements |
| FDA Software | 21 CFR Part 11 (electronic records), software as medical device |
| Clinical Data | De-identification requirements, clinical trial data handling |
| Patient Safety | Alert fatigue, clinical decision support safety |

**Base Checks (HIPAA):**
- [ ] BAA signed with all cloud/service vendors handling PHI
- [ ] PHI encrypted at rest and in transit
- [ ] Access to PHI is logged and audited
- [ ] Minimum necessary access: only data needed for the task
- [ ] Patient right to access/deletion implemented
- [ ] Breach notification procedure documented

### Financial Services / FinTech

| Check Category | Description |
|---------------|-------------|
| PCI-DSS | Payment card data handling, cardholder data protection |
| SOC 2 | Security, availability, confidentiality, processing integrity |
| KYC/AML | Customer identification, anti-money laundering |
| Regulatory Reporting | Required disclosures, transaction reporting |

**Base Checks (PCI-DSS):**
- [ ] Cardholder data is not stored (only payment token retained)
- [ ] Card data never appears in logs
- [ ] Payment processing uses PCI-compliant third parties
- [ ] Card data environment is isolated from other systems
- [ ] Annual PCI assessment performed

### Education / EdTech

| Check Category | Description |
|---------------|-------------|
| FERPA | Student education records privacy |
| COPPA | Children's Online Privacy Protection (under 13) |
| Accessibility (IDEA) | Individualized education program requirements |
| Academic Integrity | Plagiarism detection, exam proctoring |

**Base Checks (FERPA):**
- [ ] Student consent required before data collection
- [ ] Directory information opt-out respected
- [ ] Parent/eligible student access to records implemented
- [ ] Third-party disclosure agreements in place
- [ ] Student data deletion rights implemented

### Government / CivicTech

| Check Category | Description |
|---------------|-------------|
| FedRAMP | US federal cloud security authorization |
| Section 508 | Government digital accessibility |
| Records Management | Federal records retention and destruction |
| Accessibility (Section 508) | Federal IT accessibility requirements |

**Base Checks (Section 508):**
- [ ] Conformance level documented (A, AA, or AAA target)
- [ ] All digital content accessible to assistive technology
- [ ] Alternative formats available on request
- [ ] Accessibility testing included in CI

### E-Commerce / Retail

| Check Category | Description |
|---------------|-------------|
| Consumer Protection | Return policies, price accuracy, advertising truthfulness |
| PCI-DSS | Payment card processing |
| Data Privacy | CCPA/CPRA compliance for California residents |
| Product Safety | Recall notification systems |

**Base Checks (Consumer Protection):**
- [ ] Return policy clearly stated before purchase
- [ ] Price displayed includes all fees (no surprise charges at checkout)
- [ ] Advertising claims substantiated
- [ ] Product recall system exists

### Media / Entertainment

| Check Category | Description |
|---------------|-------------|
| Content Rights | Licensing, territorial restrictions |
| GDPR/Media | Right to be forgotten for media platforms |
| Age Ratings | Content rating disclosure |
| Advertising | Native advertising clearly labeled |

### IoT / Connected Devices

| Check Category | Description |
|---------------|-------------|
| FDA (connected devices) | Software as Medical Device registration |
| Consumer IoT | NIST IoT security guidelines |
| FCC | Radio frequency compliance |
| Safety Standards | Electrical/mechanical safety testing |

### Custom / Internal

Organizations can create their own base module by:
1. Copying the `custom` template
2. Defining their organization's specific checks
3. Versioning the module in their internal artifact repository

---

## Customization Framework

### Defining Custom Checks

```yaml
version: "1.0"
industry: custom
organization: acme-corp

dimensions:
  - name: custom_dimension
    weight: 30
    checks:
      - id: ACME_001
        description: "All services must emit standardized metrics to company Observability platform"
        severity: high
        auto_actionable: true
      - id: ACME_002
        description: "All user-facing strings must be reviewed by Legal before shipping"
        severity: medium
        auto_actionable: false
        requires_human_review: true
```

### Versioning Custom Modules

Custom modules should be versioned:
- Semantic versioning: `1.0.0`, `1.1.0`, `2.0.0`
- Breaking changes always bump major version
- Version is pinned in `industry-vertical.yaml`

---

## Output Template

```markdown
## 🏢 Industry Vertical Perspective Results

**Industry:** [industry name]
**Organization:** [organization tag or N/A]
**Module Version:** [version]

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Industry Compliance
| Check | Status | Finding |
|-------|--------|---------|
| [ID] | ✅ Pass / ❌ Fail / ⚠️ Warning / N/A | ... |

### Organization-Specific
| Check | Status | Finding |
|-------|--------|---------|
| [ACME_001] | ✅/❌ | ... |

### Priority Actions
1. [Most critical compliance gap]
2. [Next]
...
```

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 10% | Industry requirements often apply regardless of frontend type |
| **Backend** | 20% | Business logic often contains regulated data/processes |
| **AI/Agent** | 20% | AI/ML in regulated industries (healthcare, finance) adds complexity |
| **Infrastructure** | 15% | Cloud/infrastructure compliance often industry-specific |
| **Content/Docs** | 5% | Content itself rarely regulated unless health/education |
| **Generic** | 10% | Default baseline |

> **Note:** When no industry is specified, this perspective is excluded from scoring and marked as "Not Activated."

---

## Activation Guide

To activate for a project:

1. Determine the relevant industry module (or create a custom one)
2. Create `industry-vertical.yaml` at the repo root
3. Review inherited checks and override any that don't apply
4. Add organization-specific checks
5. Scanner will automatically pick up the config

```yaml
# Example: Activating for a healthcare project
version: "1.0"
industry: healthcare
extends:
  - healthcare
```

---

## Relationship with Other Perspectives

```
Industry Vertical (Domain Compliance)
        │
        ├── Overlaps with Security
        │   (HIPAA, PCI-DSS, SOC2 all have security requirements)
        │   → Industry Vertical adds regulatory context; Security handles technical implementation
        │
        ├── Overlaps with Documentation
        │   (Regulated industries require compliance documentation)
        │   → Industry Vertical defines what docs are required; Documentation handles quality
        │
        ├── Overlaps with Testing
        │   (FDA requires software validation documentation)
        │   → Industry Vertical defines what must be tested; Testing handles how
        │
        └── Informs Business Sustainability
            (Non-compliance is existential risk — fines, license revocation)
```
