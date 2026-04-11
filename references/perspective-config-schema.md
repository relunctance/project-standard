# Perspective Configuration Schema

> This document defines the complete schema for `perspective-config.yaml` — the configuration file that controls which perspectives are active, how they are weighted, and which checks are customized for a specific project.

---

## Full Schema

```yaml
# perspective-config.yaml
# Place this file at the root of the repository being scanned

version: "1.0"                          # Schema version (required)
kind: "perspective-config"             # Resource kind (required)

# ─────────────────────────────────────────────
# Scan Mode
# ─────────────────────────────────────────────
scan_mode: "full"                      # "quick" | "full"
                                          # quick = 5 required perspectives only
                                          # full = all activated perspectives

# ─────────────────────────────────────────────
# Project Identity
# ─────────────────────────────────────────────
project:
  name: "my-project"                  # Project name (for display)
  business_form: "backend"             # "frontend" | "backend" | "ai-agent" | "infrastructure" | "content" | "generic"
  tech_stack: "python"               # "python" | "typescript" | "go" | "rust" | "java" | "php"
  overrides:                           # Override auto-detected project type
    business_form: "backend"         # Force a specific business form
    tech_stack: "typescript"         # Force a specific tech stack

# ─────────────────────────────────────────────
# Perspective Activation
# ─────────────────────────────────────────────
perspectives:
  # ── Required (cannot be disabled) ──────────
  # These are always active and cannot be turned off
  required:
    - user
    - product
    - tech
    - security
    - testing

  # ── Type-Required (active based on project type) ──
  # These activate automatically based on business_form
  # Set to true to activate, false to disable for this project
  type_required:
    observability: true               # Backend/Infrastructure/AI-Agent default
    reliability: true                 # Backend/Infrastructure/AI-Agent default
    integration: true                # Backend/Infrastructure/AI-Agent default
    performance: true                 # Backend/Infrastructure/AI-Agent default
    cost_efficiency: true            # AI-Agent/Infrastructure default
    compatibility: true              # Backend/Frontend default
    documentation: true              # Content/Docs default
    i18n: false                      # Frontend/Content/Docs default
    accessibility: false             # Frontend/Content/Docs default
    business_compliance: true        # All types default

  # ── Optional (opt-in) ─────────────────────
  # These are off by default; enable per-project
  optional:
    market_influence: false          # Enable for open source/public projects
    business_sustainability: false    # Enable for long-lived projects
    industry_vertical: false         # Enable for regulated industries

# ─────────────────────────────────────────────
# Perspective Weight Overrides
# ─────────────────────────────────────────────
weights:
  # Override perspective weights for this project
  # Useful when the default weights don't match project priorities
  # Values must sum to 100%
  user: 25
  product: 20
  project: 15
  tech: 25
  observability: 15
  reliability: 15
  integration: 10
  performance: 10
  cost_efficiency: 10
  compatibility: 10
  documentation: 10
  i18n: 5
  accessibility: 10
  business_compliance: 15
  market_influence: 5
  business_sustainability: 10
  # industry_vertical: 15  # Only if activated above

# ─────────────────────────────────────────────
# Quick Scan Overrides
# ─────────────────────────────────────────────
quick_scan:
  # Override which perspectives are included in quick scan
  # Default: user, product, tech, security, testing (required)
  # This lets teams add perspectives they consider essential
  additional_perspectives:
    - observability                # Add if project needs production visibility
    - performance                  # Add if latency is critical

  # Or override entirely (use instead of additional_perspectives)
  # perspectives:
  #   - user
  #   - product
  #   - tech
  #   - security
  #   - testing
  #   - observability

  # Severity threshold for quick scan
  # Only include findings at or above this severity
  min_severity: "high"           # "critical" | "high" | "medium" | "low"

# ─────────────────────────────────────────────
# Check Overrides
# ─────────────────────────────────────────────
checks:
  # Disable specific checks that don't apply to this project
  # Format: {perspective}_{dimension}_{check_id}
  disabled:
    - "security_integration_deprecated_lib"  # Using an old but maintained library
    - "testing_coverage_100_percent"         # 100% coverage not practical for this project
    - "i18n_rtl_support"                     # No RTL language users

  # Mark checks as N/A (not applicable) without disabling
  not_applicable:
    - "reliability_multi_region"             # Single-region deployment intentional
    - "compatibility_legacy_browser"          # Legacy browser support explicitly dropped

  # Override severity for specific checks
  severity_overrides:
    "security_injection_sql_001":
      severity: "critical"                  # Upgrade to critical
      reason: "Financial data exposure risk"
    "performance_bundle_size":
      severity: "low"                       # Downgrade to low
      reason: "Internal tool, not user-facing"

  # Override auto_actionable for specific checks
  auto_actionable_overrides:
    "tech_dead_code_001":
      auto_actionable: false                # Dead code removal needs human review
      reason: "Code might be called via dynamic reflection"

# ─────────────────────────────────────────────
# Industry Vertical Configuration
# ─────────────────────────────────────────────
industry_vertical:
  enabled: false                          # Set to true to activate

  # Choose base module
  base: "healthcare"                      # "healthcare" | "finance" | "education" | "government" | "ecommerce" | "media" | "iot" | "custom"

  # For custom: reference your custom module
  # custom_module: "./configs/custom-industry-module.yaml"

  # Override inherited checks
  overrides:
    - check_id: "HIPAA_001"
      status: "not_applicable"
      reason: "No PHI processed — patient data stays in separate system"

  # Organization-specific checks
  additions:
    - id: "ACME_INTERNAL_001"
      description: "All external API calls must be logged to company SIEM"
      severity: "high"
      dimension: "audit_logging"

# ─────────────────────────────────────────────
# Scan Behavior
# ─────────────────────────────────────────────
scan:
  # Files/directories to exclude from scanning
  exclude:
    - "node_modules/"
    - "vendor/"
    - "dist/"
    - "build/"
    - ".venv/"
    - "coverage/"
    - "*.test.js"
    - "*.spec.ts"

  # Only scan these paths (mutually exclusive with exclude)
  # include:
  #   - "src/"
  #   - "tests/"
  #   - "scripts/"

  # Timeout per perspective (ms)
  timeout_per_perspective_ms: 300000     # 5 minutes default

  # Fail scan on first critical finding?
  fail_fast: false                       # If true, stop at first critical finding

  # Confidence threshold
  # Findings below this confidence are flagged for human review
  min_confidence: 0.6                    # 0.0 - 1.0

# ─────────────────────────────────────────────
# Auto-Fix Behavior
# ─────────────────────────────────────────────
auto_fix:
  # Enable/disable auto-fix entirely
  enabled: true

  # Auto-fix risk threshold
  # Only auto-fix findings with risk <= this level
  max_risk: "medium"                   # "low" | "medium" | "high" | "critical"

  # Require confirmation for specific fix actions
  confirm_required_for:
    - "delete_dead_code"
    - "remove_dep"
    - "infrastructure_change"
    - "config_change"

  # Never auto-fix these check IDs
  never_auto_fix:
    - "security_crypto_weak"
    - "security_auth_bypass"

# ─────────────────────────────────────────────
# Notification Settings
# ─────────────────────────────────────────────
notification:
  # When to send notifications
  trigger: "changes"                    # "changes" | "always" | "critical_only"

  # What to include in notification
  include:
    - "summary"                        # Overall score and grade
    - "critical_findings"              # Critical severity findings
    - "high_severity_trend"            # Trend for high severity
    - "reopened_findings"              # Findings that came back

  # Notification channel (platform-specific)
  channel:
    type: "feishu"                     # "feishu" | "slack" | "email" | "terminal"
    # For Feishu:
    chat_id: "oc_xxxxx"               # Group chat ID or user open_id
    # For Slack:
    # channel: "#project-alerts"
    # webhook_url: "https://hooks.slack.com/..."
```

---

## Quick Reference: Common Configurations

### Open Source Project (Public)
```yaml
scan_mode: "full"
perspectives:
  optional:
    market_influence: true
    business_sustainability: true
```

### Internal Tool
```yaml
scan_mode: "quick"
perspectives:
  type_required:
    observability: true
    performance: false
    i18n: false
    accessibility: false
```

### Healthcare/FHIPAA Project
```yaml
perspectives:
  optional:
    industry_vertical: true
industry_vertical:
  enabled: true
  base: "healthcare"
```

### AI/Agent Project
```yaml
project:
  business_form: "ai-agent"
perspectives:
  type_required:
    cost_efficiency: true
    observability: true
```

---

## Environment Variable Overrides

Config can be overridden via environment variables for CI/CD:

```bash
# Override scan mode
export AUTO_EVOLVE_SCAN_MODE=quick

# Override notification channel
export AUTO_EVOLVE_NOTIFY_CHANNEL=feishu
export AUTO_EVOLVE_FEISHU_CHAT_ID=oc_xxxxx

# Disable auto-fix entirely
export AUTO_EVOLVE_AUTO_FIX=false

# Override fail_fast
export AUTO_EVOLVE_FAIL_FAST=true

# Override min_confidence
export AUTO_EVOLVE_MIN_CONFIDENCE=0.8
```

Environment variables take precedence over config file values.

---

## Config Validation

On scan start, config is validated:

```python
class ConfigValidator:
    def validate(self, config: dict) -> list[ValidationError]:
        errors = []

        # Check required fields
        if "version" not in config:
            errors.append("version is required")

        # Check weights sum to 100%
        if "weights" in config:
            total = sum(config["weights"].values())
            if abs(total - 100.0) > 0.01:
                errors.append(f"Weights must sum to 100%, got {total}")

        # Check perspective names are valid
        valid_perspectives = [
            "user", "product", "project", "tech", "security", "testing",
            "observability", "reliability", "integration", "performance",
            "cost_efficiency", "compatibility", "documentation",
            "i18n", "accessibility", "business_compliance",
            "market_influence", "business_sustainability", "industry_vertical"
        ]
        for name in config.get("perspectives", {}).get("disabled", []):
            if name not in valid_perspectives:
                errors.append(f"Unknown perspective: {name}")

        # Check scan_mode is valid
        if config.get("scan_mode") not in ("quick", "full"):
            errors.append("scan_mode must be 'quick' or 'full'")

        return errors
```
