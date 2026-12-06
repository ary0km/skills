#!/usr/bin/env python3
"""Ensure README only links to included core skills and their files exist."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
readme = (ROOT / "README.md").read_text(encoding="utf-8")
links = re.findall(r"\]\((skills/[^)]+)\)", readme)
expected = {
    "skills/offline-html-ui/SKILL.md",
    "skills/baseline-ui/SKILL.md",
    "skills/ui-skills-root/SKILL.md",
}
assert set(links) == expected, f"unexpected README skill links: {links}"
assert all((ROOT / link).is_file() for link in links), "README links to missing files"
assert "npx skills add ary0km/skills --skill offline-html-ui --skill baseline-ui --skill ui-skills-root" in readme
print("PASS: README documents exactly three existing core skills and their focused install command")
