# Auto-Evolve Integration Guide

> This document explains how auto-evolve loads and executes the project-standard inspection framework.

---

## Architecture Overview

```
auto-evolve
    │
    ├── Load project-standard         (standards + reference docs)
    │
    ├── Detect project type            (business form + tech stack)
    │
    ├── Load perspective-config.yaml   (project-specific overrides)
    │
    ├── Build scan manifest           (which perspectives + checks active)
    │
    ├── For each perspective:
    │       │
    │       ├── Load scanner module   (perspective_scanner.py)
    │       ├── Pass ScanContext     (repo_path, config, learnings)
    │       └── Receive ScanResult   (findings, scores, evidence)
    │
    ├── Aggregate results             (weighted project score)
    │
    ├── Filter for confirmations     (user-interaction-protocol)
    │
    ├── Execute fix actions           (fix-action-registry)
    │
    ├── Store in scan_history        (scan-history-storage)
    │
    └── Report + Notify
```

---

## Loading project-standard

### Directory Structure

```
~/.openclaw/extensions/project-standard/
├── references/
│   ├── user/
│   │   └── user-perspective.md
│   ├── security/
│   │   └── security-perspective.md
│   └── ...
├── scoring-algorithm.md
├── arbitration-rules.md
├── scanner-contract.md
├── fix-action-registry.md
├── user-interaction-protocol.md
└── project-standard.skills/
    └── auto-evolve-plugin/     # Optional auto-evolve integration module
```

### Loading Code

```python
from pathlib import Path
import yaml

PROJECT_STANDARD_ROOT = Path("~/.openclaw/extensions/project-standard").expanduser()

def load_perspective_doc(perspective_name: str) -> str:
    """Load perspective markdown document."""
    doc_path = PROJECT_STANDARD_ROOT / "references" / perspective_name / f"{perspective_name}-perspective.md"
    return doc_path.read_text()

def load_perspective_config(repo_path: Path) -> dict:
    """Load project-specific perspective config."""
    config_path = repo_path / "perspective-config.yaml"
    if config_path.exists():
        return yaml.safe_load(config_path.read_text())
    return {}

def load_all_perspectives() -> dict[str, str]:
    """Load all perspective documents."""
    perspectives = {}
    refs_dir = PROJECT_STANDARD_ROOT / "references"
    for persp_dir in refs_dir.iterdir():
        if persp_dir.is_dir():
            doc_path = persp_dir / f"{persp_dir.name}-perspective.md"
            if doc_path.exists():
                perspectives[persp_dir.name] = doc_path.read_text()
    return perspectives
```

---

## Project Type Detection

```python
PROJECT_TYPE_SIGNALS = {
    "frontend": {
        "dirs": ["pages/", "components/", "src/", "web/", "app/"],
        "files": ["package.json", "vite.config.ts", "next.config.js"],
        "content": ["<!DOCTYPE html>", "import React"]
    },
    "backend": {
        "dirs": ["routes/", "controllers/", "api/", "services/", "handlers/"],
        "files": ["requirements.txt", "go.mod", "Cargo.toml", "Dockerfile"],
        "content": ["@app.route", "def handler", "func (r *Request)"]
    },
    "ai-agent": {
        "dirs": ["skills/", "agents/", "prompts/", "models/"],
        "files": ["SKILL.md", "agent.json", "model_card.md"],
        "content": ["system://", "{{role}}", "# Agent"]
    },
    "infrastructure": {
        "dirs": ["terraform/", "ansible/", "k8s/", "deploy/"],
        "files": ["Dockerfile", "docker-compose", "Makefile", "skaffold.yaml"],
        "content": ["FROM alpine", "kubectl apply", "resource \"aws_"]
    },
    "content": {
        "dirs": ["docs/", "content/", "_posts/", "blog/"],
        "files": ["mkdocs.yml", "docusaurus.config.js", "config.toml"],
        "content": ["---", "title:", "menu:"]
    }
}

def detect_project_type(repo_path: Path) -> tuple[str, str]:
    """Detect business form and tech stack from repo structure."""
    scores = defaultdict(float)

    for form, signals in PROJECT_TYPE_SIGNALS.items():
        for pattern in signals.get("dirs", []):
            if (repo_path / pattern).exists():
                scores[form] += 3
        for pattern in signals.get("files", []):
            if list(repo_path.glob(pattern)):
                scores[form] += 2
        for pattern in signals.get("content", []):
            # Search in first 10 files for content signals
            for f in list(repo_path.rglob("*"))[:50]:
                if f.is_file():
                    try:
                        if pattern in f.read_text()[:10000]:
                            scores[form] += 1
                    except:
                        pass

    if not scores:
        return "generic", "unknown"

    best_form = max(scores, key=scores.get)

    # Detect tech stack
    tech_stack = detect_tech_stack(repo_path)

    return best_form, tech_stack
```

---

## Perspective Activation

```python
def build_activated_perspectives(
    project_type: str,
    config: dict
) -> list[str]:
    """Determine which perspectives are active for this project."""

    # Start with required
    active = ["user", "product", "tech", "security", "testing"]

    # Type-required mapping
    TYPE_REQUIRED = {
        "backend": ["observability", "reliability", "integration",
                    "performance", "compatibility"],
        "frontend": ["documentation", "i18n", "accessibility"],
        "ai-agent": ["observability", "reliability", "integration",
                      "performance", "cost_efficiency"],
        "infrastructure": ["observability", "reliability", "integration",
                           "performance", "cost_efficiency"],
        "content": ["documentation", "i18n", "accessibility"],
        "generic": []
    }

    type_required = TYPE_REQUIRED.get(project_type, [])

    # Check config overrides
    configured = config.get("perspectives", {}).get("type_required", {})
    for persp in type_required:
        if configured.get(persp, True):  # Default True
            if persp not in active:
                active.append(persp)

    # Optional
    if config.get("perspectives", {}).get("optional", {}).get("market_influence"):
        active.append("market_influence")
    if config.get("perspectives", {}).get("optional", {}).get("business_sustainability"):
        active.append("business_sustainability")
    if config.get("perspectives", {}).get("optional", {}).get("industry_vertical"):
        active.append("industry_vertical")

    return active
```

---

## Scanner Loading & Execution

```python
import asyncio

async def run_scan(repo_path: Path, scan_mode: str = "full") -> dict:
    """Main scan orchestration."""

    # 1. Detect project type
    business_form, tech_stack = detect_project_type(repo_path)

    # 2. Load perspective config
    config = load_perspective_config(repo_path)

    # 3. Determine active perspectives
    active_perspectives = build_activated_perspectives(
        business_form, config
    )

    # 4. Build scan context
    context = ScanContext(
        repo_path=repo_path,
        project_type=business_form,
        tech_stack=tech_stack,
        scan_mode=scan_mode,
        perspective_config=config,
        learnings=load_learnings(repo_path),
        previous_scan=get_latest_scan(repo_path)
    )

    # 5. Load all perspective standards
    perspective_docs = load_all_perspectives()

    # 6. Run scanners
    scanner_results = await run_scanners(
        active_perspectives,
        perspective_docs,
        context
    )

    # 7. Aggregate scores
    project_score = aggregate_scores(scanner_results, config.get("weights", {}))

    # 8. Filter for confirmations
    blocking_findings = [
        f for result in scanner_results
        for f in result.findings
        if f.severity in ("critical", "high") and not f.auto_actionable
    ]

    # 9. Request confirmations
    confirmed_findings = []
    for finding in blocking_findings:
        decision = await confirmation_engine.request(finding, context)
        if decision == "confirmed":
            confirmed_findings.append(finding)
        elif decision == "skipped":
            pass
        elif decision == "ignored":
            add_to_ignored(finding)

    # 10. Execute fixes
    executed_fixes = fix_engine.execute(confirmed_findings, context)

    # 11. Store scan history
    scan_record = build_scan_record(scanner_results, project_score, executed_fixes)
    store_scan(repo_path, scan_record)

    return scan_record
```

---

## GitHub Actions Integration

```yaml
# .github/workflows/auto-evolve.yml
name: Auto-Evolve Scan

on:
  push:
    branches: [master, main]
  pull_request:
    types: [opened, synchronize, reopened]
  schedule:
    - cron: '0 */4 * * *'  # Every 4 hours

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.10'

      - name: Install dependencies
        run: |
          pip install openai requests pyyaml

      - name: Run Auto-Evolve
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          AUTO_EVOLVE_SCAN_MODE: ${{ github.event_name == 'schedule' && 'full' || 'quick' }}
        run: |
          python scripts/auto-evolve.py scan \
            --repo "${{ github.workspace }}" \
            --scan-mode "${{ env.AUTO_EVOLVE_SCAN_MODE }}" \
            --output "${{ github.workspace }}/.auto-evolve/scan_history"

      - name: Upload scan history
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: auto-evolve-scan-${{ github.run_number }}
          path: .auto-evolve/
          retention-days: 30
```

---

## CLI Reference

```bash
# Basic scan
python scripts/auto-evolve.py scan --repo /path/to/repo

# Quick scan (5 required perspectives)
python scripts/auto-evolve.py scan --repo /path/to/repo --scan-mode quick

# Full scan (all activated perspectives)
python scripts/auto-evolve.py scan --repo /path/to/repo --scan-mode full

# Scan with custom config
python scripts/auto-evolve.py scan \
  --repo /path/to/repo \
  --config /path/to/perspective-config.yaml

# Dry run (no auto-fixes)
python scripts/auto-evolve.py scan --repo /path/to/repo --dry-run

# View scan history
python scripts/auto-evolve.py history --repo /path/to/repo --last 10

# View trends
python scripts/auto-evolve.py trends --repo /path/to/repo --window 30d

# Approve pending fixes
python scripts/auto-evolve.py confirm --iteration <id>

# Reject pending fixes
python scripts/auto-evolve.py reject --iteration <id> --reason "Not appropriate"
```

---

## Configuration File Priority

Settings are loaded in this order (later overrides earlier):

1. Built-in defaults (project-standard)
2. `~/.auto-evolve/config.yaml` (user global config)
3. `perspective-config.yaml` in repo root (project-specific)
4. Environment variables (CI/CD overrides)

---

## End-to-End Flow Example

```
$ python scripts/auto-evolve.py scan --repo . --scan-mode full

🔍 Auto-Evolve Scanner v4.4
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Project: auto-evolve (backend / python)
  Scan mode: full
  Activated: 12 perspectives
  Config: perspective-config.yaml ✓

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Scanning: [User] → [Product] → [Tech]
         [Security] → [Testing] → [Observability]...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✅ User Perspective          88.2  (Good)
  ✅ Product Perspective       82.5  (Good)
  ⚠️  Tech Perspective         74.1  (Acceptable)
  🔴 Security Perspective      68.3  (Acceptable)
  ✅ Testing Perspective       91.0  (Excellent)
  ...

  📊 Overall Score: 81.4 (Good)
  📈 Trend: ↗️ +3.1% vs last scan

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔒 Blocking Findings (2 require confirmation):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  [1] SECURITY / High
      Hardcoded API key in src/config.py:42
      Fix: substitute_env_var
      → 确认后执行 / 跳过 / 永久忽略

  [2] TECH / Medium
      Dead code in src/utils.py (200 lines unused)
      Fix: remove_dead_code
      → 确认后执行 / 跳过 / 永久忽略

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🤖 Auto-fix: 15 findings ready to auto-fix
🤔 Confirm: 2 findings need your confirmation
📝 Report: Scan complete, stored in .auto-evolve/

[操作选项] 回复数字:
1 = 执行全部确认项
2 = 逐个确认
3 = 查看详情
```
