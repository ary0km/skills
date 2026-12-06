#!/usr/bin/env python3
"""Validate required frontmatter in every skills/*/SKILL.md file."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        fail(f"no skills/*/SKILL.md files found under {SKILLS}")

    errors = []
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
        if not match:
            errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter block")
            continue

        lines = match.group(1).splitlines()
        fields = {}
        for index, line in enumerate(lines):
            item = re.match(r"^(name|description):\s*(.*?)\s*$", line)
            if not item:
                continue
            key, value = item.groups()
            value = value.strip()
            if value in (">", "|", ">-", "|-", ">+", "|+"):
                block = []
                for continuation in lines[index + 1:]:
                    if continuation.startswith((" ", "\t")):
                        block.append(continuation.strip())
                    elif not continuation:
                        continue
                    else:
                        break
                value = " ".join(part for part in block if part).strip()
            elif len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                value = value[1:-1].strip()
            if key in fields:
                errors.append(f"{path.relative_to(ROOT)}: duplicate frontmatter `{key}`")
            fields[key] = value

        for required in ("name", "description"):
            if not fields.get(required):
                errors.append(f"{path.relative_to(ROOT)}: required frontmatter `{required}` is missing or empty")
        if fields.get("name") and fields["name"] != path.parent.name:
            errors.append(f"{path.relative_to(ROOT)}: name `{fields['name']}` does not match directory `{path.parent.name}`")

    if errors:
        fail("\n".join(errors))
    print(f"PASS: validated name and description frontmatter in {len(skill_files)} skill files")


if __name__ == "__main__":
    main()
