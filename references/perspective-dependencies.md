# Perspective Dependency Definitions

> This document defines explicit dependencies between perspectives and their data flow. Used by auto-evolve to determine scanner execution order.

---

## Dependency Graph (Machine-Readable)

```yaml
# perspective_dependencies.yaml

version: "1.0"

# Execution level (0 = parallel, higher = runs later)
execution_levels:
  user: 0
  product: 0
  project: 0
  tech: 0
  security: 1        # depends on tech (code patterns)
  testing: 1         # depends on tech (code structure)
  compatibility: 1   # depends on tech (code patterns)
  integration: 2       # depends on security (CVE data)
  performance: 2      # depends on tech + previous_scan
  observability: 2     # depends on previous_scan
  reliability: 2       # depends on previous_scan
  market_influence: 2  # depends on external API
  business_sustainability: 2
  business_compliance: 2
  cost_efficiency: 2
  industry_vertical: 2
  documentation: 3     # depends on most others (final output)
  i18n: 3             # depends on documentation
  accessibility: 3     # depends on documentation

# Data dependencies
data_flow:
  tech:
    output: ["code_patterns", "file_structure", "complexity_metrics"]
    consumed_by: ["security", "testing", "compatibility", "performance"]

  security:
    output: ["vulnerability_list", "CVE_data", "secret_exposures"]
    consumed_by: ["integration", "documentation"]

  testing:
    output: ["coverage_report", "flaky_tests", "test_gaps"]
    consumed_by: ["documentation"]

  integration:
    output: ["dependency_health", "license_conflicts"]
    consumed_by: ["security", "documentation"]

  performance:
    output: ["latency_metrics", "bottlenecks", "budget_violations"]
    consumed_by: ["documentation", "cost_efficiency"]

  previous_scan:
    output: ["historical_trends", "previous_scores"]
    consumed_by: ["performance", "observability", "reliability", "market_influence"]

  external_api:
    output: ["stars_count", "download_stats", "community_signals"]
    consumed_by: ["market_influence", "business_sustainability"]
```

---

## Detailed Dependency Descriptions

### Level 0: No Dependencies (Purely Internal)

#### User
- **Depends on:** Nothing
- **Reads:** README, CLI help text, error messages, onboarding docs
- **Emits:** UX quality score, onboarding completion rate

#### Product
- **Depends on:** Nothing
- **Reads:** README, feature list, changelog, issue tracker
- **Emits:** Delivery gap analysis, feature completeness score

#### Project
- **Depends on:** Nothing
- **Reads:** Learnings directory, inspection history, version files
- **Emits:** Project health score, learning loop metrics

#### Tech
- **Depends on:** Nothing
- **Reads:** Source code (all languages), build files, config files
- **Emits:** Code quality metrics, duplication report, complexity analysis
- **Used by:** Security, Testing, Compatibility, Performance

---

### Level 1: Depends on Level 0 (Code Analysis)

#### Security
- **Depends on:** Tech (code patterns, dependencies)
- **Reads:** Tech output + dependency manifests (package.json, requirements.txt)
- **Emits:** Vulnerability list, CVE data, hardcoded secret locations
- **Note:** Can run in parallel with Testing and Compatibility

#### Testing
- **Depends on:** Tech (code structure, testability analysis)
- **Reads:** Tech output + test files
- **Emits:** Coverage gaps, flaky test list, CI status
- **Note:** Can run in parallel with Security and Compatibility

#### Compatibility
- **Depends on:** Tech (API contracts, version references)
- **Reads:** Tech output + changelog, migration guides
- **Emits:** Compatibility gaps, breaking change list
- **Note:** Can run in parallel with Security and Testing

---

### Level 2: Depends on Level 1 + External Data

#### Integration
- **Depends on:** Security (CVE data from vulnerability scan)
- **Reads:** Security output + dependency tree + license files
- **Emits:** Dependency health report, license conflict list
- **Note:** Needs CVE severity from Security before finalizing

#### Performance
- **Depends on:** Tech (algorithmic efficiency) + Previous Scan (for trends)
- **Reads:** Tech output + performance benchmarks + previous scan history
- **Emits:** Latency metrics, budget violations, bottleneck analysis

#### Observability
- **Depends on:** Previous Scan (for trend comparison)
- **Reads:** Monitoring config + previous scan + logs
- **Emits:** Observability gap analysis, alert quality score

#### Reliability
- **Depends on:** Previous Scan (for incident history)
- **Reads:** Previous scan + deployment history + incident reports
- **Emits:** Reliability score, RTO/RPO assessment

#### Market Influence
- **Depends on:** External API (GitHub, npm, etc.)
- **Reads:** GitHub API (stars, forks, contributors) + npm downloads
- **Emits:** Community health metrics, competitive position

#### Business Sustainability
- **Depends on:** External data (funding signals, contributor graphs)
- **Reads:** Contributor diversity + funding info + governance docs
- **Emits:** Sustainability risk score, bus factor analysis

#### Business/Compliance
- **Depends on:** External DB (license DB, privacy regulations)
- **Reads:** License files + dependency manifests + privacy policy
- **Emits:** Compliance checklist, license conflict report

#### Cost Efficiency
- **Depends on:** Cost monitoring API (cloud billing)
- **Reads:** Cloud cost reports + resource utilization
- **Emits:** Cost optimization suggestions, waste report

#### Industry Vertical
- **Depends on:** Regulatory DB (for vertical-specific rules)
- **Reads:** Vertical-specific compliance docs + regulatory DB
- **Emits:** Regulatory gap analysis

---

### Level 3: Aggregators (Depends on Most Others)

#### Documentation
- **Depends on:** All perspectives (for comprehensive output)
- **Reads:** All scanner outputs
- **Emits:** Comprehensive documentation gap analysis
- **Note:** Always runs last — aggregates all findings

#### i18n
- **Depends on:** Documentation (content to localize)
- **Reads:** Documentation output + locale files
- **Emits:** i18n completeness score, missing translations

#### Accessibility
- **Depends on:** Documentation (content to evaluate)
- **Reads:** Documentation output + accessibility audit tools
- **Emits:** WCAG compliance score, accessibility findings

---

## Data Contract Between Scanners

### Tech → Security

```json
{
  "from": "tech",
  "to": "security",
  "data": {
    "files_scanned": 150,
    "languages": ["python", "javascript"],
    "dependencies": [
      {"name": "requests", "version": "2.28.0"},
      {"name": "express", "version": "4.18.0"}
    ],
    "code_patterns": {
      "sql_queries": ["src/db.py:42", "src/users.py:15"],
      "exec_calls": ["src/utils.py:8"],
      "innerHTML_usage": []
    }
  }
}
```

### Security → Integration

```json
{
  "from": "security",
  "to": "integration",
  "data": {
    "vulnerabilities": [
      {
        "dependency": "requests",
        "cve_id": "CVE-2023-XXXXX",
        "severity": "high",
        "fix_available": true
      }
    ],
    "hardcoded_secrets": [
      {"file": "src/config.py", "line": 42, "type": "api_key"}
    ]
  }
}
```

---

## Conflict Markers

When data flows between scanners, conflicts are explicitly marked:

```json
{
  "finding": {
    "id": "INT_DEP_003",
    "perspective": "integration",
    "depends_on": ["SEC_DEP_001"],
    "conflict_with": ["SEC_DEP_001"],
    "conflict_reason": "Same vulnerability flagged by two perspectives",
    "resolution": "Integration records version outdated, Security records CVE severity"
  }
}
```

---

## Execution Configuration in auto-evolve

```python
SCANNER_EXECUTION_CONFIG = {
    "parallelism": {
        0: 4,  # Level 0: 4 scanners in parallel
        1: 3,  # Level 1: 3 scanners in parallel
        2: 6,  # Level 2: 6 scanners in parallel
        3: 1,  # Level 3: 3 scanners sequentially
    },
    "timeout_per_scanner": {
        "tech": 300,      # seconds
        "security": 180,
        "market_influence": 60,  # API calls are fast
        "documentation": 120,
    },
    "retry_policy": {
        "max_retries": 3,
        "backoff_seconds": 5,
        "retry_on": ["APIError", "Timeout"]
    }
}
```
