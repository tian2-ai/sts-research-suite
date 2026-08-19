#!/usr/bin/env python3
"""Self-contained release smoke checks for sts-research-suite."""
from __future__ import annotations
import json
import py_compile
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for relative in (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json",
                 "plugins/sts-research-suite/.codex-plugin/plugin.json",
                 "plugins/sts-research-suite/.claude-plugin/plugin.json"):
    with (ROOT / relative).open(encoding="utf-8") as handle:
        json.load(handle)
subprocess.run(["python3", str(ROOT / "plugins/sts-research-suite/scripts/verify_package.py")], check=True)
skills = sorted((ROOT / "plugins/sts-research-suite/skills").glob("*/SKILL.md"))
assert len(skills) == 11, f"expected 11 skills, found {len(skills)}"
for path in (ROOT / "plugins/sts-research-suite").rglob("*.py"):
    py_compile.compile(str(path), doraise=True)
print("Marketplace validation passed: sts-research-suite, skills=11")
