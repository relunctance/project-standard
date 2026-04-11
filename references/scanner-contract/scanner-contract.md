# Perspective Scanner Contract

> This document defines the **standardized interface** for implementing a perspective scanner. Any scanner that conforms to this contract can be loaded and executed by the auto-evolve engine without modification.

---

## Design Principles

1. **One scanner, one perspective** — each scanner implements exactly one perspective
2. **Stateless** — scanners should not maintain state between calls
3. **Deterministic** — same input always produces same output
4. **Self-contained** — scanner reads code from disk, returns structured data
5. **Fail gracefully** — if scanner encounters an error, it returns partial results with error flag

---

## Scanner Interface

### Python Implementation

```python
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
import json

@dataclass
class ScanContext:
    """Context passed to every scanner call."""
    repo_path: Path                    # Root of the repository being scanned
    project_type: str                 # e.g., "backend", "frontend", "ai-agent"
    tech_stack: str                   # e.g., "python", "typescript"
    scan_mode: str                   # "quick" or "full"
    perspective_config: dict           # Loaded from perspective-config.yaml
    learnings: dict                   # Previous decisions for this project
    previous_scan: Optional[dict]      # Previous scan result for trend calculation

@dataclass
class Check:
    """A single check item within a dimension."""
    id: str                          # Unique check ID: "{PERSPECTIVE}_{DIMENSION}_{NUMBER}"
    description: str                 # Human-readable description
    status: str                      # "pass" | "fail" | "warning" | "na"
    severity: str                    # "critical" | "high" | "medium" | "low"
    evidence: list[str]              # Supporting evidence (file paths, code snippets, metrics)
    auto_actionable: bool            # Can this be auto-fixed?
    dimension: str                    # Which dimension this check belongs to

@dataclass
class Dimension:
    """A group of related checks."""
    name: str                        # e.g., "injection", "auth", "coverage"
    weight: float                    # 0.0-1.0, relative weight within perspective
    checks: list[Check]

@dataclass
class Finding:
    """A finding that requires attention."""
    id: str                          # Unique finding ID
    perspective: str                 # e.g., "security", "testing"
    dimension: str                   # e.g., "injection"
    check_id: str                    # Which check produced this
    description: str                 # Human-readable finding
    severity: str                   # "critical" | "high" | "medium" | "low"
    impact_score: float             # 0.0-1.0, impact on project
    evidence: list[str]              # Code snippets, file paths, metrics
    suggested_fix: str              # Human-readable suggestion
    fix_action: str                 # Maps to fix-action-registry.md
    auto_actionable: bool            # Can auto-evolve fix this?
    confidence: float               # 0.0-1.0, confidence in this finding

@dataclass
class ScanResult:
    """Output of a scanner run."""
    perspective: str                 # e.g., "security"
    version: str                     # Scanner version (for compatibility)
    scan_timestamp: str             # ISO8601 timestamp
    duration_ms: int               # How long the scan took

    # Scoring
    overall_score: float             # 0.0-100.0
    grade: str                      # "excellent" | "good" | "acceptable" | "poor"

    # Structure
    dimensions: list[Dimension]
    findings: list[Finding]
    summary: dict                  # {total_checks, passed, failed, warnings, na}

    # Error handling
    errors: list[str]              # Non-fatal errors encountered
    scanner_errors: Optional[str]     # Fatal scanner error, if any

    # Metadata
    perspective_version: str         # Version of the perspective standard used
    scanner_version: str            # Version of this scanner implementation

    def to_json(self) -> str:
        """Serialize to JSON matching scoring-algorithm.md schema."""
        return json.dumps({
            "perspective": self.perspective,
            "version": self.version,
            "scan_timestamp": self.scan_timestamp,
            "duration_ms": self.duration_ms,
            "overall_score": self.overall_score,
            "grade": self.grade,
            "dimensions": [
                {
                    "name": d.name,
                    "score": self._compute_dimension_score(d),
                    "weight": d.weight,
                    "checks": [
                        {
                            "id": c.id,
                            "description": c.description,
                            "status": c.status,
                            "severity": c.severity,
                            "evidence": c.evidence,
                            "auto_actionable": c.auto_actionable
                        } for c in d.checks
                    ]
                } for d in self.dimensions
            ],
            "findings": [
                {
                    "id": f.id,
                    "perspective": f.perspective,
                    "dimension": f.dimension,
                    "check_id": f.check_id,
                    "description": f.description,
                    "severity": f.severity,
                    "impact_score": f.impact_score,
                    "evidence": f.evidence,
                    "suggested_fix": f.suggested_fix,
                    "fix_action": f.fix_action,
                    "auto_actionable": f.auto_actionable,
                    "confidence": f.confidence
                } for f in self.findings
            ],
            "summary": self.summary,
            "errors": self.errors,
            "scanner_errors": self.scanner_errors
        }, indent=2)

    def _compute_dimension_score(self, dimension: Dimension) -> float:
        """Compute score for a dimension using scoring algorithm."""
        # Implementation per scoring-algorithm.md
        pass
```

### Abstract Base Class

```python
from abc import ABC, abstractmethod

class PerspectiveScanner(ABC):
    """
    All perspective scanners must inherit from this base class
    and implement the scan() method.
    """

    # Class-level attributes (override in subclass)
    PERSPECTIVE_NAME: str            # e.g., "security"
    PERSPECTIVE_VERSION: str         # e.g., "1.0"
    SCANNER_VERSION: str            # e.g., "1.2.0"

    @abstractmethod
    def scan(self, context: ScanContext) -> ScanResult:
        """
        Execute the scan and return structured results.

        Args:
            context: ScanContext with repo path, project type, config, learnings

        Returns:
            ScanResult conforming to the schema in scoring-algorithm.md

        The scan must:
        1. Read code from context.repo_path
        2. Run checks defined in the perspective standard
        3. Return ScanResult with findings, scores, and evidence
        """
        pass

    @abstractmethod
    def get_dimensions(self) -> list[Dimension]:
        """
        Return the list of dimensions this scanner implements.
        Each dimension contains the list of checks.
        """
        pass

    def can_handle(self, perspective: str) -> bool:
        """Return True if this scanner handles the given perspective."""
        return self.PERSPECTIVE_NAME == perspective

    def supports_scan_mode(self, mode: str) -> bool:
        """
        Return True if this scanner should run in the given mode.
        Quick scan mode = only critical/high severity checks.
        """
        if mode == "quick":
            # Quick scan: skip low-severity and informational checks
            return True
        return True  # Full scan: run all checks
```

---

## Scanner Lifecycle

```
┌─────────────────────────────────────────────────────────┐
│  Auto-Evolve Engine                                        │
│                                                              │
│  1. Load scanner registry                                   │
│     → Discover all PerspectiveScanner subclasses              │
│     → Filter by activated perspectives                       │
│     → Filter by scan_mode (quick vs full)                  │
│                                                              │
│  2. For each scanner:                                      │
│     → context = build_context(repo_path, scan_mode)         │
│     → result = scanner.scan(context)                        │
│     → store result in scan_history                         │
│     → if result.blocking_findings:                         │
│         → confirmation_engine.request(user, finding)         │
│     → if confirmed:                                         │
│         → fix_engine.execute(finding.fix_action)            │
│                                                              │
│  3. Aggregate all results                                   │
│     → compute project_score (weighted)                      │
│     → generate report                                       │
└─────────────────────────────────────────────────────────┘
```

---

## Scanner Registry

```python
# scanner_registry.py

SCANNER_REGISTRY: dict[str, type[PerspectiveScanner]] = {}

def register_scanner(perspective_name: str):
    """Decorator to register a scanner."""
    def decorator(cls: type[PerspectiveScanner]):
        SCANNER_REGISTRY[perspective_name] = cls
        return cls
    return decorator

def get_scanner(perspective_name: str) -> Optional[type[PerspectiveScanner]]:
    return SCANNER_REGISTRY.get(perspective_name)

def load_all_scanners():
    """Auto-discover all scanners in the scanners/ directory."""
    import pkgutil
    import importlib
    for _, module_name, _ in pkgutil.iter_modules(["scanners/"]):
        importlib.import_module(f"scanners.{module_name}")
```

---

## Execution Model

### Parallel vs Sequential

| Perspective Group | Execution | Rationale |
|------------------|-----------|-----------|
| User, Product, Project | Sequential | These read similar files (README, configs) — run together |
| Tech, Security, Testing | Parallel | Independent file reads — can run concurrently |
| Integration, Compatibility | Parallel | Independent of code — run concurrently |
| Observability, Reliability | Parallel | Independent — run concurrently |

```python
async def run_scanners(
    repo_path: Path,
    activated_perspectives: list[str],
    scan_mode: str,
) -> list[ScanResult]:
    """Run all activated scanners."""

    # Group scanners by execution mode
    sequential_group = ["user", "product", "project"]
    parallel_group = [
        "tech", "security", "testing",
        "integration", "compatibility",
        "observability", "reliability",
        "performance", "cost_efficiency",
        "documentation", "i18n", "accessibility",
        "market_influence", "business_sustainability",
        "industry_vertical", "business_compliance"
    ]

    results = []

    # Run sequential group first
    for perspective in sequential_group:
        if perspective in activated_perspectives:
            result = await run_single(perspective, repo_path, scan_mode)
            results.append(result)

    # Run parallel group concurrently
    perspective_tasks = [
        run_single(p, repo_path, scan_mode)
        for p in parallel_group
        if p in activated_perspectives
    ]
    parallel_results = await asyncio.gather(*perspective_tasks)
    results.extend(parallel_results)

    return results
```

---

## Input/Output Contract

### Input: What Scanners Receive

```
repo_path/
├── src/                   # Source code (scanner reads these files)
├── tests/                # Test files
├── docs/                 # Documentation
├── configs/              # Configuration files
├── perspective-config.yaml  # Project-specific perspective overrides
└── industry-vertical.yaml # Industry-specific checks (if any)
```

### Output: What Scanners Return

See `ScanResult` dataclass above. Output must conform to the JSON schema defined in `scoring-algorithm.md`.

---

## Dependency Between Scanners

Some scanners depend on outputs of other scanners:

```
Market Influence scanner
  ← needs: GitHub API data (external)

Integration scanner
  ← needs: package manifest (package.json, requirements.txt)

Security scanner
  ← needs: Integration scanner output (dependency CVE data)
  ← needs: Tech scanner output (code patterns)

Performance scanner
  ← needs: Tech scanner output (code complexity)
  ← needs: previous scan (for trend)

Observability scanner
  ← needs: previous scan (for trend)
```

**Dependency resolution:**

```python
def resolve_dependencies(scanners: list[PerspectiveScanner]) -> list[list[str]]:
    """
    Return execution order grouped by dependency level.
    [[level_0], [level_1], [level_2]]
    Level 0 = no dependencies (parallel)
    Level 1 = depends on level 0
    Level 2 = depends on level 1
    """
    pass  # Topological sort by declared dependencies
```

---

## Error Handling

Scanners must handle errors gracefully:

| Error Type | Behavior |
|-----------|----------|
| File not found | Mark check as `na`, continue |
| Parse error | Mark check as `warning`, log error, continue |
| External API failure | Mark check as `warning`, log error, continue |
| Out of memory | Return partial result with `scanner_errors` set |
| Timeout | Mark check as `na`, log timeout |

```python
try:
    result = scanner.scan(context)
except Exception as e:
    return ScanResult(
        perspective=scanner.PERSPECTIVE_NAME,
        errors=[str(e)],
        scanner_errors=f"Fatal error: {e}",
        findings=[],
        dimensions=[],
        ...
    )
```

---

## Scanner Discovery

Auto-evolve discovers scanners via:

1. **Package discovery** — `scanners/` directory
2. **Decorator registration** — `@register_scanner("security")`
3. **Config activation** — `perspective-config.yaml` determines which scanners to run

```python
# Example: security_scanner.py

@register_scanner("security")
class SecurityScanner(PerspectiveScanner):
    PERSPECTIVE_NAME = "security"
    PERSPECTIVE_VERSION = "1.0"
    SCANNER_VERSION = "1.2.0"

    DEPENDS_ON = ["integration", "tech"]

    def scan(self, context: ScanContext) -> ScanResult:
        # Implementation
        ...

    def get_dimensions(self) -> list[Dimension]:
        return [
            Dimension(name="injection", weight=0.20, checks=[...]),
            Dimension(name="auth", weight=0.15, checks=[...]),
            ...
        ]
```
