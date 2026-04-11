#!/usr/bin/env python3
"""
Validate markdown links in project-standard.
Checks:
  - No dead internal links
  - No dead links to other project-standard docs
  - Relative paths are correct
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

INTERNAL_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def validate_file_links(file_path: Path) -> list[str]:
    """Check all links in a markdown file."""
    errors = []
    content = file_path.read_text()
    lines = content.splitlines()
    
    file_dir = file_path.parent
    
    for lineno, line in enumerate(lines, 1):
        for title, url in INTERNAL_LINK.findall(line):
            # Skip external URLs and anchors
            if url.startswith(("http://", "https://", "mailto:", "#")):
                continue
            # Skip image links (we don't have image validation)
            if title.lower() in ("img", "image", "icon"):
                continue
            
            # Resolve relative path
            target = (file_dir / url).resolve()
            
            if not target.exists():
                # Try with .md extension
                if not target.with_suffix(".md").exists():
                    errors.append(
                        f"{file_path.relative_to(ROOT)}:{lineno}: "
                        f"BROKEN LINK: [{title}]({url}) → not found"
                    )
    
    return errors


def main():
    print("🔗 Validating markdown links...\n")
    
    all_errors = []
    md_files = list(ROOT.rglob("*.md"))
    
    for md in md_files:
        # Skip node_modules and .git
        if ".git" in md.parts or "node_modules" in md.parts:
            continue
        all_errors.extend(validate_file_links(md))
    
    # Also check perspective-config references
    config_example = ROOT / "references" / "perspective-config.example.yaml"
    if config_example.exists():
        print(f"Config example exists: {config_example.relative_to(ROOT)}")
    
    print(f"Checked {len(md_files)} markdown files")
    
    if all_errors:
        print(f"\n❌ {len(all_errors)} BROKEN LINKS:")
        for e in all_errors:
            print(f"  {e}")
        return 1
    else:
        print("\n✅ All links valid!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
