# Business / Compliance Perspective Inspection Standards

> **Core Question: Does the project comply with legal, regulatory, and licensing requirements?**

Business/Compliance perspective focuses on **legal and regulatory obligations** — does the project meet its legal requirements around licensing, data privacy, and regulatory compliance? This is distinct from Security (which asks "is the system secure?") by asking "is the project legally compliant?"

---

## Inspection Dimensions

### 1. License Compliance

**Is the project using open source and third-party software legally?**

- [ ] All dependencies have licenses that are compatible with the project's license
- [ ] License conflicts are identified: e.g., GPL code in MIT project, AGPL restrictions
- [ ] All code has clear provenance: no code copied without attribution
- [ ] Commercial/proprietary dependencies are identified and tracked
- [ ] License compliance is checked automatically in CI (e.g., FOSSA, Licensee, TLDR)
- [ ] Outbound licensing is clearly stated: under what license is this project published?
- [ ] Contributor License Agreements (CLAs) are collected for significant contributions
- [ ] Trademark policy exists if the project name is brand-sensitive

**Typical Problems:**
- GPL dependency sneaks into a "permissive" project — creates viral license obligation
- Code copied from StackOverflow without noting original license
- No CLA — contributor claims ownership after their code is used commercially
- Proprietary dependency mixed into open source project without license clarification

### 2. Data Privacy

**Does the project handle personal data in compliance with privacy laws?**

- [ ] Privacy policy exists and accurately describes data collection practices
- [ ] GDPR (EU): Data processing terms, right to access, right to erasure implemented
- [ ] CCPA/CPRA (California): Sale of data opt-out, "do not share" requirements
- [ ] COPPA (children under 13): Parental consent required, data minimization
- [ ] LGPD (Brazil), PDPA (Thailand), PIPL (China) if applicable to user base
- [ ] Data minimization: only data needed for the function is collected
- [ ] Consent is obtained before collecting personal data
- [ ] Users can access, correct, and delete their data
- [ ] Privacy policy is available in all supported languages

**Typical Problems:**
- Collecting more data than needed ("we might need it later")
- No way for users to delete their data
- Privacy policy says one thing, actual practice is different
- Third-party analytics collecting data without user consent
- Data shared with third parties not disclosed in privacy policy

### 3. Regulatory Compliance

**Does the project meet industry-specific regulatory requirements?**

- [ ] Applicable regulations are identified: GDPR, HIPAA, PCI-DSS, SOX, etc.
- [ ] Controls required by regulation are implemented and documented
- [ ] Compliance is audited periodically (self-audit or third-party)
- [ ] Regulatory changes are monitored and acted upon
- [ ] Compliance evidence is preserved (audit logs, records)
- [ ] For regulated industries: compliance documentation is version-controlled

**Typical Problems:**
- GDPR applies but no data retention policy exists
- Healthcare data processed without understanding HIPAA requirements
- PCI scope not defined — card data may be touching systems not in PCI boundary
- Regulation changed but system not updated (e.g., Schrems II invalidation of Privacy Shield)

### 4. Intellectual Property

**Is the project's intellectual property properly managed?**

- [ ] Copyright notices are present in source files
- [ ] Third-party code is clearly marked and attributed
- [ ] No patent claims in the project or documentation that could deter use
- [ ] Forks and derivatives are clearly identified
- [ ] Export control compliance: cryptographic software reviewed for ECCN classification
- [ ] Open source compliance: no license terms that conflict with commercial use

**Typical Problems:**
- Copyright year not updated (indicates inactive maintenance)
- Boilerplate license text copied but not actually applied to the code
- "All rights reserved" while claiming to be open source
- Patent threats in README or documentation — deters contributors

### 5. Security & Privacy by Design

**Are privacy and compliance built into the system, not bolted on?**

- [ ] Privacy impact assessment performed for new features handling personal data
- [ ] Data is encrypted at rest and in transit
- [ ] Access to personal data is logged and auditable
- [ ] Data retention schedules are enforced automatically
- [ ] Anonymization/pseudonymization applied where full data is not needed
- [ ] Vendor assessments performed for third-party services handling data
- [ ] Incident response plan includes breach notification obligations

**Typical Problems:**
- Privacy impact assessment only done after feature is shipped
- Encryption added post-hoc — existing data not migrated to encrypted storage
- Data retention not enforced — data grows forever
- Third-party vendor collects data without disclosure or contract

### 6. Governance & Accountability

**Is there clear accountability for compliance?**

- [ ] Data Controller and Data Processor roles are defined (GDPR)
- [ ] Privacy officer or legal contact is designated for compliance questions
- [ ] Compliance obligations are documented and tracked
- [ ] Regular compliance training for team members handling personal data
- [ ] Third-party processor agreements (DPAs) are in place for all data processors
- [ ] Annual review of compliance status performed

**Typical Problems:**
- No one knows who owns compliance — "I thought you handled it"
- DPAs missing with key vendors (cloud provider, analytics, etc.)
- Compliance reviewed only when something breaks
- Training never done — team doesn't know their obligations

---

## Output Template

```markdown
## ⚖️ Business / Compliance Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### License Compliance
| Check | Status | Finding |
|-------|--------|---------|
| Dependency license compatibility | ✅/❌ | N conflicts |
| License check in CI | ✅/❌ | Tool: ... |
| CLA collection | ✅/❌ | ... |
| Copyright notices | ✅/❌ | ... |
| Outbound license stated | ✅/❌ | ... |

### Data Privacy
| Check | Status | Finding |
|-------|--------|---------|
| Privacy policy exists | ✅/❌ | ... |
| GDPR compliance | ✅/❌ | ... |
| CCPA compliance | ✅/❌ | ... |
| User data rights (access/delete) | ✅/❌ | ... |
| Data minimization | ✅/❌ | ... |
| Third-party vendor DPAs | ✅/❌ | ... |

### Regulatory Compliance
| Check | Status | Finding |
|-------|--------|---------|
| Applicable regulations identified | ✅/❌ | ... |
| Controls implemented | ✅/❌ | ... |
| Periodic audit | ✅/❌ | ... |
| Compliance evidence preserved | ✅/❌ | ... |

### Intellectual Property
| Check | Status | Finding |
|-------|--------|---------|
| Copyright notices | ✅/❌ | ... |
| Third-party attribution | ✅/❌ | ... |
| Export control | ✅/❌ | ... |
| Patent risk | ✅/❌ | ... |

### Privacy by Design
| Check | Status | Finding |
|-------|--------|---------|
| Privacy impact assessment | ✅/❌ | ... |
| Encryption at rest | ✅/❌ | ... |
| Retention enforcement | ✅/❌ | ... |
| Anonymization applied | ✅/❌ | ... |

### Governance
| Check | Status | Finding |
|-------|--------|---------|
| Data Controller/Processor defined | ✅/❌ | ... |
| Privacy officer designated | ✅/❌ | ... |
| Annual compliance review | ✅/❌ | ... |

### Priority Actions
1. [Most critical compliance gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Full compliance, automated checks, no known violations |
| Good | 75-89 | Minor compliance gaps, no regulatory risk |
| Acceptable | 60-74 | Some gaps, no active violations, action plan exists |
| Poor | <60 | Active compliance violations or significant regulatory risk |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 15% | Privacy policy and license compliance matter for user-facing sites |
| **Backend** | 15% | API and data handling have privacy implications |
| **AI/Agent** | 20% | Training data licensing and model IP are complex compliance areas |
| **Infrastructure** | 15% | Underlying infrastructure has compliance implications |
| **Content/Docs** | 10% | Content licensing and attribution are the primary concerns |
| **Generic** | 15% | Default baseline |

> **Note:** For projects in regulated industries (healthcare, finance, government), this perspective should be combined with **Industry Vertical** and weight increased accordingly.

---

## Relationship with Other Perspectives

```
Business / Compliance (Legal Obligations)
        │
        ├── Overlaps with Security
        │   (Privacy violations are security incidents; encryption is a shared concern)
        │   → Security handles technical controls; Compliance handles legal obligations
        │
        ├── Overlaps with Business Sustainability
        │   (Legal risk affects project viability)
        │   → Business Sustainability handles governance/funding; Compliance handles legal obligations
        │
        ├── Overlaps with Integration
        │   (Dependency license conflicts)
        │   → Integration handles dependency compatibility; Compliance handles license legal conflicts
        │
        └── Drives Industry Vertical requirements
            (Most Industry Vertical regulations are compliance-based)
```
