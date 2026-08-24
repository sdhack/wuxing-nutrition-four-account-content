#!/usr/bin/env python3
"""Validate the portable skill package with Python's standard library."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "SKILL.md",
    "CHANGELOG.md",
    "agents/openai.yaml",
    "references/accounts.md",
    "references/daily-sop.md",
    "references/pain-and-claims.md",
    "references/platform-output.md",
    "references/douyin-6grid-image-prompts.md",
    "scripts/validate_package.py",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


for relative_path in REQUIRED:
    if not (ROOT / relative_path).is_file():
        fail(f"missing {relative_path}")

skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
frontmatter = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill_text, re.DOTALL)
if not frontmatter:
    fail("SKILL.md has invalid YAML frontmatter boundaries")

header = frontmatter.group(1)
if not re.search(r"^name:\s*wuxing-nutrition-four-account-content\s*$", header, re.MULTILINE):
    fail("SKILL.md name does not match the package directory")
if not re.search(r"^description:\s*\S.+$", header, re.MULTILINE):
    fail("SKILL.md description is missing")
if re.search(r"[A-Za-z]:[\\/]Users[\\/]", skill_text, re.IGNORECASE):
    fail("SKILL.md contains a machine-specific absolute path")
if "$master-copywriting" not in skill_text:
    fail("master-copywriting dependency is not declared")

print(f"PASS: {ROOT.name} is structurally portable")
sys.exit(0)
