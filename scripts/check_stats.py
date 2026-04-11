#!/usr/bin/env python3
"""
Check statistics tool for project-standard.
Provides:
  - Total check count per perspective
  - Severity distribution
  - Auto-actionable ratio
  - Dimension breakdown
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent.parent
CHECK_REGISTRY = ROOT / "references" / "check-registry" / "check-registry.md"

PERSPECTIVE_PATTERN = re.compile(r"\b([A-Z]{2,4})_([A-Z]{2,6})_(\d{3})\b")


def parse_registry_table(content: str) -> list[dict]:
    """Parse checks from registry markdown table."""
    checks = []
    lines = content.splitlines()
    headers = []
    in_active = False
    
    for line in lines:
        stripped = line.strip()
        
        if "## Active Checks" in stripped:
            in_active = True
            continue
        if stripped.startswith("## "):
            in_active = False
            continue
        
        if stripped.startswith("| Check ID"):
            headers = [h.strip() for h in stripped.split("|")[1:-1]]
            continue
        
        if stripped.startswith("|") and in_active:
            cols = [c.strip() for c in stripped.split("|")[1:-1]]
            if len(cols) >= 4 and cols[0] and not cols[0].startswith("-") and cols[0] != "Check ID":
                row = dict(zip(headers, cols))
                checks.append(row)
    
    return checks


def get_perspective_from_id(check_id: str) -> str:
    """Extract perspective abbreviation from check ID."""
    parts = check_id.split("_")
    return parts[0] if parts else "???"


def main():
    print("📊 Check Statistics\n")
    print("=" * 60)
    
    if not CHECK_REGISTRY.exists():
        print(f"❌ {CHECK_REGISTRY.relative_to(ROOT)} not found")
        return 1
    
    content = CHECK_REGISTRY.read_text()
    checks = parse_registry_table(content)
    
    if not checks:
        print("No checks found in registry")
        return 1
    
    # Aggregate stats
    by_perspective = defaultdict(list)
    by_severity = defaultdict(int)
    by_auto_actionable = defaultdict(int)
    by_dimension = defaultdict(lambda: defaultdict(int))
    
    for check in checks:
        check_id = check.get("Check ID", "")
        if not check_id or check_id == "Check ID":
            continue
        
        persp = get_perspective_from_id(check_id)
        severity = check.get("Severity", "Unknown")
        aa = check.get("Auto-Actionable", "Unknown")
        dim = check_id.split("_")[1] if "_" in check_id else "???"
        
        by_perspective[persp].append(check_id)
        by_severity[severity] += 1
        by_auto_actionable[aa] += 1
        by_dimension[dim][persp] += 1
    
    # Print overall
    total = sum(len(v) for v in by_perspective.values())
    print(f"Total checks: {total}\n")
    
    # By perspective
    print("By Perspective:")
    print("-" * 40)
    # Sort by count descending
    for persp in sorted(by_perspective.keys()):
        count = len(by_perspective[persp])
        bar = "█" * count
        print(f"  {persp:<6} {count:>3}  {bar}")
    
    # By severity
    print(f"\nBy Severity:")
    print("-" * 40)
    sev_colors = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Low": "🟢"}
    for sev in ["Critical", "High", "Medium", "Low"]:
        count = by_severity.get(sev, 0)
        pct = count / total * 100 if total else 0
        bar = "█" * count
        emoji = sev_colors.get(sev, "⚪")
        print(f"  {emoji} {sev:<8} {count:>3} ({pct:5.1f}%)")
    
    # By auto-actionable
    print(f"\nBy Auto-Actionable:")
    print("-" * 40)
    yes_count = by_auto_actionable.get("Yes", 0)
    no_count = by_auto_actionable.get("No", 0)
    print(f"  ✅ Yes: {yes_count} ({yes_count/total*100:.1f}%)")
    print(f"  ❌ No:  {no_count} ({no_count/total*100:.1f}%)")
    
    # Top dimensions
    print(f"\nTop Dimensions (by count):")
    print("-" * 40)
    dim_totals = {dim: sum(v.values()) for dim, v in by_dimension.items()}
    for dim, count in sorted(dim_totals.items(), key=lambda x: -x[1])[:10]:
        print(f"  {dim:<8} {count:>3}")
    
    print("\n" + "=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
