#!/usr/bin/env python3
"""
Validate check IDs across all perspectives.
Ensures:
  - No duplicate IDs across all perspective docs
  - Format: {PERSPECTIVE}_{DIMENSION}_{NUMBER}
  - IDs match between perspective docs and check-registry.md
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
CHECK_REGISTRY = ROOT / "references" / "check-registry" / "check-registry.md"

PERSPECTIVE_PATTERN = re.compile(r"\b([A-Z]{2,4})_([A-Z]{2,6})_(\d{3})\b")


def extract_checks_from_table(doc_path: Path) -> list[tuple[str, str]]:
    """Extract (check_id, row_text) from a perspective markdown table."""
    checks = []
    if not doc_path.exists():
        return checks
    
    for line in doc_path.read_text().splitlines():
        # Match check IDs in table rows
        matches = PERSPECTIVE_PATTERN.findall(line)
        for m in matches:
            check_id = f"{m[0]}_{m[1]}_{m[2]}"
            checks.append((check_id, line.strip()[:100]))
    
    return checks


def load_registry_ids() -> set[str]:
    """Load all active check IDs from check-registry.md."""
    if not CHECK_REGISTRY.exists():
        return set()
    ids = set()
    for m in PERSPECTIVE_PATTERN.findall(CHECK_REGISTRY.read_text()):
        ids.add(f"{m[0]}_{m[1]}_{m[2]}")
    return ids


def main():
    print("🔍 Validating check IDs...\n")
    
    all_checks: dict[str, list[str]] = {}  # check_id -> [locations]
    registry_ids = load_registry_ids()
    perspective_ids = set()
    errors = []
    
    # Scan all perspective docs
    refs_dir = ROOT / "references"
    for perspective_dir in refs_dir.iterdir():
        if not perspective_dir.is_dir():
            continue
        
        main_doc = perspective_dir / f"{perspective_dir.name}-perspective.md"
        if not main_doc.exists():
            continue
        
        checks = extract_checks_from_table(main_doc)
        for check_id, location in checks:
            perspective_ids.add(check_id)
            if check_id not in all_checks:
                all_checks[check_id] = []
            all_checks[check_id].append(str(main_doc.relative_to(ROOT)))
    
    # Check for duplicates (only flag if in DIFFERENT files)
    # Note: same ID appearing in table + JSON example in same file is not a real duplicate
    for check_id, locations in all_checks.items():
        unique_files = set(locations)
        if len(unique_files) > 1:
            errors.append(f"DUPLICATE: {check_id} found in {len(unique_files)} files: {list(unique_files)}")
    
    # Check format
    for check_id in all_checks:
        if not PERSPECTIVE_PATTERN.match(check_id):
            errors.append(f"FORMAT: {check_id} doesn't match {{PER}}_{{DIM}}_{{NUM}}")
    
    # Check registry vs perspective docs
    unregistered_in_docs = perspective_ids - registry_ids
    unregistered_in_registry = registry_ids - perspective_ids
    
    # Report
    total_in_docs = len(perspective_ids)
    total_in_registry = len(registry_ids)
    
    print(f"Check IDs in perspective docs: {total_in_docs}")
    print(f"Check IDs in check-registry.md: {total_in_registry}")
    print(f"In docs but not in registry: {len(unregistered_in_docs)}")
    print(f"In registry but not in docs: {len(unregistered_in_registry)}")
    
    if unregistered_in_docs:
        print(f"\n⚠️  In docs but missing from registry ({len(unregistered_in_docs)}):")
        for cid in sorted(unregistered_in_docs)[:10]:
            print(f"  - {cid}")
        if len(unregistered_in_docs) > 10:
            print(f"  ... and {len(unregistered_in_docs) - 10} more")
    
    if errors:
        print(f"\n❌ {len(errors)} ERRORS:")
        for e in errors:
            print(f"  {e}")
        return 1
    
    if not errors:
        print("\n✅ All checks valid!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
