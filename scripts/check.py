#!/usr/bin/env python3
"""Check that the Zen of AI has one ground truth and that the skill covers it.

The 21 lines live in skills/zen-of-ai/SKILL.md. README.md carries a copy for
readers. This check fails when the copy differs, when a line is missing from
the rules table, or when the skill header breaks the Agent Skills format.

Run from anywhere: python3 scripts/check.py [repo-root]
Exit code 0 means every check passed. Exit code 1 lists what failed.
"""

import re
import sys
from pathlib import Path

EXPECTED_LINES = 21
SKILL_NAME = "zen-of-ai"
MAX_DESCRIPTION = 1024


def zen_block(text):
    """Return the lines of the first ```text fenced block, or None."""
    match = re.search(r"^```text\n(.*?)^```$", text, re.S | re.M)
    if match is None:
        return None
    return [line.rstrip() for line in match.group(1).rstrip("\n").split("\n")]


def frontmatter(text):
    """Return the key and value pairs of the leading --- block."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if match is None:
        return {}
    pairs = {}
    for line in match.group(1).split("\n"):
        key, sep, value = line.partition(":")
        if sep:
            pairs[key.strip()] = value.strip()
    return pairs


def table_lines(text):
    """Return the Line cell of each numbered row of the rules table."""
    section = text.split("## The lines as working rules", 1)
    if len(section) < 2:
        return []
    body = section[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\| (\d+) \| (.*?) \| .* \|$", body, re.M)
    return [(int(number), line) for number, line in rows]


def check(root):
    failures = []
    skill_path = root / "skills" / SKILL_NAME / "SKILL.md"
    readme_path = root / "README.md"
    for path in (skill_path, readme_path, root / "LICENSE"):
        if not path.is_file():
            failures.append(f"missing file: {path.relative_to(root)}")
    if failures:
        return failures

    skill = skill_path.read_text(encoding="utf-8")
    readme = readme_path.read_text(encoding="utf-8")

    skill_zen = zen_block(skill)
    readme_zen = zen_block(readme)
    if skill_zen is None:
        return ["SKILL.md has no ```text block holding the Zen"]
    if readme_zen is None:
        failures.append("README.md has no ```text block holding the Zen")
    elif readme_zen != skill_zen:
        failures.append("the Zen in README.md differs from the Zen in SKILL.md")

    lines = [line for line in skill_zen if line]
    if len(lines) != EXPECTED_LINES:
        failures.append(f"the Zen has {len(lines)} lines, expected {EXPECTED_LINES}")

    rows = table_lines(skill)
    if [number for number, _ in rows] != list(range(1, len(rows) + 1)):
        failures.append("the rules table is not numbered 1, 2, 3 and so on")
    if [line for _, line in rows] != lines:
        failures.append("the rules table does not hold every Zen line, word for word and in order")

    header = frontmatter(skill)
    if header.get("name") != SKILL_NAME:
        failures.append(f"SKILL.md name is {header.get('name')!r}, expected {SKILL_NAME!r}")
    description = header.get("description", "")
    if not description:
        failures.append("SKILL.md has no description")
    elif len(description) > MAX_DESCRIPTION:
        failures.append(f"SKILL.md description is {len(description)} characters, limit {MAX_DESCRIPTION}")

    if "MIT License" not in (root / "LICENSE").read_text(encoding="utf-8"):
        failures.append("LICENSE is not the MIT License")
    return failures


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    failures = check(root)
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1
    print(f"OK: {EXPECTED_LINES} lines, one ground truth, README and rules table match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
