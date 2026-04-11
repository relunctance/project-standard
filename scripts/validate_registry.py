#!/usr/bin/env python3
"""
Validate check-registry.md consistency.
Checks:
  - All active checks have required fields (ID, Description, Severity, Auto-Actionable)
  - Deprecated checks have replacement references
  - No duplicate IDs in registry
  - Severity values are valid
  - Auto-Actionable values are valid
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
CHECK_REGISTRY = ROOT / "references" / "check-registry" / "check-registry.md"

VALID_SEVERITIES = {"Critical", "High", "Medium", "Low"}
VALID_AUTO_ACTIONABLE = {"Yes", "No"}


def parse_registry_table(content: str) -> tuple[list[dict], list[dict]]:
    """Parse active and deprecated checks from registry markdown table."""
    active = []
    deprecated = []
    
    lines = content.splitlines()
    in_active = False
    in_deprecated = False
    headers = []
    
    for line in lines:
        stripped = line.strip()
        
        if "## Active Checks" in stripped:
            in_active = True
            in_deprecated = False
            continue
        if "## Deprecated" in stripped:
            in_active = False
            in_deprecated = True
            continue
        
        # Detect table header
        if stripped.startswith("| Check ID"):
            headers = [h.strip() for h in stripped.split("|")[1:-1]]
            continue
        
        # Parse table row
        if stripped.startswith("|") and in_active:
            cols = [c.strip() for c in stripped.split("|")[1:-1]]
            if len(cols) >= 4 and cols[0] and not cols[0].startswith("-"):
                active.append(dict(zip(headers, cols)))
        
        if stripped.startswith("|") and in_deprecated:
            cols = [c.strip() for c in stripped.split("|")[1:-1]]
            if len(cols) >= 3 and cols[0] and not cols[0].startswith("-"):
                deprecated.append({"Deprecated ID": cols[0], "Replaced By": cols[1], "Reason": cols[2] if len(cols) > 2 else ""})
    
    return active, deprecated


def main():
    print("📋 Validating check-registry.md...\n")
    
    if not CHECK_REGISTRY.exists():
        print(f"❌ {CHECK_REGISTRY.relative_to(ROOT)} not found")
        return 1
    
    content = CHECK_REGISTRY.read_text()
    active, deprecated = parse_registry_table(content)
    
    errors = []
    warnings = []
    
    # Check all required fields
    for i, check in enumerate(active):
        check_id = check.get("Check ID", "")
        
        if not check_id or check_id == "Check ID":
            continue
        
        # Required fields
        for field in ["Description", "Severity", "Auto-Actionable"]:
            if field not in check or not check[field]:
                errors.append(f"{check_id}: Missing '{field}'")
        
        # Valid severity
        severity = check.get("Severity", "")
        if severity and severity not in VALID_SEVERITIES:
            errors.append(f"{check_id}: Invalid severity '{severity}' (must be one of {VALID_SEVERITIES})")
        
        # Valid auto-actionable
        aa = check.get("Auto-Actionable", "")
        if aa and aa not in VALID_AUTO_ACTIONABLE:
            errors.append(f"{check_id}: Invalid Auto-Actionable '{aa}' (must be Yes or No)")
    
    # Check deprecated checks have replacement
    for dep in deprecated:
        dep_id = dep.get("Deprecated ID", "")
        replaced_by = dep.get("Replaced By", "")
        
        if dep_id == "Deprecated ID":
            continue
        
        if not replaced_by:
            warnings.append(f"{dep_id}: Deprecated but no 'Replaced By' field")
    
    # Check for duplicate IDs across active and deprecated
    all_ids = [c.get("Check ID", "") for c in active]
    all_ids += [d.get("Deprecated ID", "") for d in deprecated]
    seen = set()
    for cid in all_ids:
        if cid and cid != "Check ID":
            if cid in seen:
                errors.append(f"DUPLICATE ID in registry: {cid}")
            seen.add(cid)
    
    # Summary
    print(f"Active checks: {len(active) - 1}")  # -1 for header row
    print(f"Deprecated checks: {len(deprecated) - 1}")  # -1 for header row
    
    if errors:
        print(f"\n❌ {len(errors)} ERRORS:")
        for e in errors:
            print(f"  {e}")
    
    if warnings:
        print(f"\n⚠️  {len(warnings)} WARNINGS:")
        for w in warnings:
            print(f"  {w}")
    
    if not errors and not warnings:
        print("\n✅ Registry valid!")
        return 0
    elif not errors:
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
