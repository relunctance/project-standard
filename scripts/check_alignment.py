#!/usr/bin/env python3
"""
Check alignment between check-registry.md and perspective docs.
Flags:
  - Checks in registry but not referenced in any perspective doc
  - Checks in perspective docs but not in registry (if any)
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
CHECK_REGISTRY = ROOT / "references" / "check-registry" / "check-registry.md"
PERSPECTIVE_PATTERN = re.compile(r"\b([A-Z]{2,4})_([A-Z]{2,6})_(\d{3})\b")


def load_registry_ids() -> set[str]:
    """Load all active check IDs from check-registry.md."""
    if not CHECK_REGISTRY.exists():
        return set()
    ids = set()
    for line in CHECK_REGISTRY.read_text().splitlines():
        m = PERSPECTIVE_PATTERN.search(line)
        if m:
            ids.add(f"{m.group(1)}_{m.group(2)}_{m.group(3)}")
    return ids


def load_doc_ids() -> dict[str, set[str]]:
    """Load all check IDs found in perspective docs, grouped by perspective."""
    by_perspective = {}
    
    refs_dir = ROOT / "references"
    for doc in refs_dir.rglob("*-perspective.md"):
        persp_name = doc.parent.name
        ids = set()
        
        for line in doc.read_text().splitlines():
            for m in PERSPECTIVE_PATTERN.findall(line):
                cid = f"{m[0]}_{m[1]}_{m[2]}"
                ids.add(cid)
        
        if ids:
            by_perspective[persp_name] = ids
    
    return by_perspective


def main():
    print("🔍 Checking Registry ↔ Perspective Doc Alignment\n")
    
    registry_ids = load_registry_ids()
    doc_ids_by_perspective = load_doc_ids()
    
    # All IDs found in docs
    all_doc_ids = set()
    for ids in doc_ids_by_perspective.values():
        all_doc_ids.update(ids)
    
    # Registry IDs not found in any doc
    missing_in_docs = registry_ids - all_doc_ids
    
    # Doc IDs not in registry (if any)
    extra_in_docs = all_doc_ids - registry_ids
    
    print(f"Check IDs in registry:       {len(registry_ids)}")
    print(f"Check IDs in perspective docs: {len(all_doc_ids)}")
    print()
    
    if missing_in_docs:
        print(f"⚠️  {len(missing_in_docs)} checks in registry but NOT referenced in any perspective doc:")
        
        # Group by perspective prefix
        by_prefix = {}
        for cid in sorted(missing_in_docs):
            prefix = cid.split("_")[0]
            if prefix not in by_prefix:
                by_prefix[prefix] = []
            by_prefix[prefix].append(cid)
        
        for prefix, cids in sorted(by_prefix.items()):
            print(f"\n  [{prefix}] ({len(cids)} checks)")
            for cid in cids[:5]:
                print(f"    {cid}")
            if len(cids) > 5:
                print(f"    ... and {len(cids) - 5} more")
        
        print()
        print("  → These checks exist in check-registry.md but perspective docs")
        print("    don't reference them. Add to the perspective doc's Output Template")
        print("    or create a '## Checks' section listing them.")
    else:
        print("✅ All registry checks are referenced in perspective docs!")
    
    if extra_in_docs:
        print(f"\n⚠️  {len(extra_in_docs)} checks in docs but NOT in registry:")
        for cid in sorted(extra_in_docs):
            print(f"    {cid}")
    
    if not missing_in_docs and not extra_in_docs:
        print("✅ Perfect alignment!")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
