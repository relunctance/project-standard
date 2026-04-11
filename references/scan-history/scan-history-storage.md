# Scan History Storage Format

> This document defines the **storage format** for scan history. Auto-evolve stores every scan result to enable trend analysis, regression detection, and project comparison.

---

## Storage Location

```
.auto-evolve/
├── config.yaml                    # User/project configuration
├── scan_history/
│   ├── projects/
│   │   ├── {owner-repo}/
│   │   │   ├── scans/
│   │   │   │   ├── scan-2026-04-11T12-00-00.json
│   │   │   │   ├── scan-2026-04-10T09-30-00.json
│   │   │   │   └── ...
│   │   │   └── trends/
│   │   │       ├── 30d.json        # 30-day trend summary
│   │   │       └── 90d.json        # 90-day trend summary
│   │   └── {other-repo}/
│   └── learnings/
│       ├── decisions.json          # User confirmation decisions
│       ├── patterns.json           # Learned patterns (auto-applied decisions)
│       └── ignored.json            # Permanently ignored findings
```

---

## Scan Result Storage Format

Each scan produces a JSON file:

```json
{
  "meta": {
    "scan_id": "scan-2026-04-11T12-00-00-a1b2c3",
    "repo": "relunctance/auto-evolve",
    "branch": "master",
    "scan_timestamp": "2026-04-11T12:00:00+08:00",
    "scan_mode": "full",
    "duration_ms": 45230,
    "scm_revision": "abc1234",
    "triggered_by": "schedule"
  },
  "project_type": {
    "business_form": "backend",
    "tech_stack": "python",
    "detected_from": ["routes/", "controllers/", "Dockerfile"]
  },
  "activated_perspectives": [
    "user", "product", "project", "tech", "security",
    "testing", "integration", "observability",
    "reliability", "performance",
    "compatibility", "business_compliance"
  ],
  "perspective_results": [
    {
      "perspective": "security",
      "version": "1.0",
      "overall_score": 78.5,
      "grade": "Good",
      "duration_ms": 5230,
      "blocking_findings": [
        {
          "id": "SEC_SECRET_001",
          "description": "API key hardcoded in src/config.py",
          "severity": "high",
          "fix_action": "substitute_env_var",
          "auto_actionable": false,
          "status": "pending_confirmation"
        }
      ]
    }
  ],
  "project_score": {
    "weighted_score": 81.2,
    "grade": "Good",
    "trend": {
      "direction": "up",
      "delta": "+3.1",
      "delta_percent": "+3.97%",
      "previous_scan_id": "scan-2026-04-10T09-30-00-d4e5f6"
    }
  },
  "summary": {
    "total_findings": 23,
    "critical": 0,
    "high": 3,
    "medium": 8,
    "low": 12,
    "auto_fixed": 15,
    "pending_confirmation": 3,
    "skipped": 5
  }
}
```

---

## Trend Calculation Storage

Computed trend data stored separately for fast retrieval:

```json
{
  "meta": {
    "project": "relunctance/auto-evolve",
    "window": "30d",
    "computed_at": "2026-04-11T12:05:00+08:00",
    "scan_count": 4
  },
  "overall_trend": {
    "current_score": 81.2,
    "average_score": 79.4,
    "best_score": 84.1,
    "worst_score": 76.3,
    "trend_direction": "improving",
    "improvement_rate": "+0.8 per scan"
  },
  "perspective_trends": {
    "security": {
      "current_score": 78.5,
      "trend": "improving",
      "findings_count_trend": "-2 per scan",
      "critical_resolved": 1
    },
    "testing": {
      "current_score": 85.0,
      "trend": "stable",
      "findings_count_trend": "0 per scan"
    }
  },
  "reopened_findings": [
    {
      "finding_id": "SEC_SECRET_001",
      "first_seen": "2026-04-01",
      "reopened_count": 3,
      "last_resolved": "2026-04-09"
    }
  ],
  "new_findings_by_week": [
    {"week": "2026-W14", "count": 8},
    {"week": "2026-W15", "count": 5},
    {"week": "2026-W16", "count": 3}
  ]
}
```

---

## Learnings Storage (Decisions)

```json
{
  "decisions": [
    {
      "decision_id": "dec-2026-04-11T12-15-00",
      "timestamp": "2026-04-11T12:15:00+08:00",
      "user": "tseng",
      "finding_id": "SEC_SECRET_001",
      "project": "relunctance/auto-evolve",
      "decision": "confirmed",
      "notes": "Will add env var manually",
      "applied_via": "manual"
    },
    {
      "decision_id": "dec-2026-04-10T09-30-00",
      "timestamp": "2026-04-10T09:30:00+08:00",
      "user": "tseng",
      "finding_id": "TEST_MISSING_001",
      "project": "relunctance/auto-evolve",
      "decision": "auto_applied",
      "applied_via": "pattern_replay"
    }
  ]
}
```

### Pattern Storage (Auto-Applied Decisions)

```json
{
  "patterns": [
    {
      "pattern": "SEC_SECRET_001",
      "description": "API key hardcoded in source",
      "first_decision": "2026-04-01",
      "last_decision": "2026-04-11",
      "decision_count": 5,
      "current_decision": "skip",
      "expires_at": "2026-10-11T12:00:00+08:00",
      "context": {
        "project_type": "backend",
        "tech_stack": "python"
      }
    },
    {
      "pattern": "TEST_MISSING_001",
      "description": "Core function has no unit tests",
      "first_decision": "2026-03-15",
      "last_decision": "2026-04-10",
      "decision_count": 12,
      "current_decision": "auto_applied",
      "expires_at": null,
      "context": {
        "project_type": "backend",
        "tech_stack": "python"
      }
    }
  ]
}
```

### Permanently Ignored Findings

```json
{
  "ignored": [
    {
      "finding_id": "DOC_README_001",
      "description": "README missing quick start section",
      "ignored_by": "tseng",
      "ignored_at": "2026-04-05T10:00:00+08:00",
      "reason": "Not applicable for CLI tool project",
      "expires_at": null
    }
  ]
}
```

---

## Branch Isolation

Scans are isolated by branch to prevent cross-contamination:

```
.auto-evolve/scan_history/projects/{owner-repo}/
├── branches/
│   ├── master/
│   │   └── scans/
│   │       └── scan-2026-04-11T12-00-00.json
│   ├── feature-auth/
│   │   └── scans/
│   │       └── scan-2026-04-11T11-30-00.json
│   └── main/
│       └── scans/
```

**Key rule:** Only `master`/`main` scans contribute to the project's official score and trend. Feature branch scans are temporary and can be deleted after merge.

---

## Data Retention Policy

| Data | Retention | Reason |
|------|----------|---------|
| Scan results | 12 months | Enough for 30d/90d trends |
| Trend summaries | 24 months | For annual comparison |
| Decisions/patterns | Indefinite | Knowledge accumulation |
| Ignored findings | Until manually cleared | User preference |
| Feature branch scans | 30 days | Temp only |

---

## Privacy

- Scan history is **local only** — not pushed to remote
- Include `.auto-evolve/` in `.gitignore`
- Support `--no-history` flag to disable history storage

---

## Query Interface

```python
class ScanHistory:
    """Query interface for scan history."""

    def get_latest_scan(self, repo: str, branch: str = "master") -> dict:
        """Get most recent scan for a repo."""

    def get_trend(self, repo: str, window: str = "30d") -> dict:
        """Get trend summary for a repo."""

    def get_findings_by_severity(
        self, repo: str, severity: str
    ) -> list[dict]:
        """Get all findings of a given severity across scans."""

    def get_reopened_findings(self, repo: str) -> list[dict]:
        """Find findings that were resolved but came back."""

    def compare_scans(self, repo: str, scan_id_a: str, scan_id_b: str) -> dict:
        """Compare two scans and return delta."""

    def export_project_report(
        self, repo: str, output_format: str = "markdown"
    ) -> str:
        """Export a project report for a given time period."""
```
