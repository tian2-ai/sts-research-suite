#!/usr/bin/env python3
"""Verify the Regeneron STS Research Suite package against CHECKSUMS.sha256."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "CHECKSUMS.sha256"

def files() -> set[str]:
    return {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p != MANIFEST and p.name != ".DS_Store"
            and not p.name.startswith("._") and p.suffix != ".pyc"
            and "__pycache__" not in p.parts}

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def main() -> int:
    if not MANIFEST.is_file():
        print("FAIL: CHECKSUMS.sha256 is missing", file=sys.stderr)
        return 1
    expected = {}
    for number, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            digest, rel = line.split("  ", 1)
        except ValueError:
            print(f"FAIL: malformed checksum line {number}", file=sys.stderr)
            return 1
        expected[rel] = digest
    actual = files()
    failures = [f"missing: {p}" for p in sorted(set(expected) - actual)]
    failures += [f"unlisted: {p}" for p in sorted(actual - set(expected))]
    failures += [f"modified: {p}" for p in sorted(actual & set(expected))
                 if sha256(ROOT / p) != expected[p]]
    if failures:
        print("Package verification failed:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1
    print(f"Package verification passed: {len(expected)} files")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
