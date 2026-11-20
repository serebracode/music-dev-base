#!/usr/bin/env python3
"""Legacy-card migration helper.

The repository migration is complete. This helper is intentionally conservative:
it reports legacy cards and never invents licences, reuse classes or verification.
Use the current template for new cards.
"""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
legacy = []
for path in sorted((ROOT / "sources").rglob("*.md")):
    if path.name == "AGENTS.md" or path.name.startswith("README") or path.name.startswith("CATALOG"):
        continue
    if not path.read_text(encoding="utf-8").startswith("---\n"):
        legacy.append(path.relative_to(ROOT).as_posix())
if legacy:
    print("Legacy cards require manual conversion:\n" + "\n".join(legacy))
    raise SystemExit(1)
print("No legacy source cards found.")
