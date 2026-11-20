#!/usr/bin/env python3
"""Validate source metadata, generated files and relative Markdown links."""
from __future__ import annotations
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

import jsonschema
from build import ROOT, SCHEMA, load_cards, split_frontmatter

def error(message, errors):
    errors.append(message)

def validate_cards(errors):
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    cards = load_cards()
    ids = {}
    urls = {}
    for card in cards:
        path = card["path"]
        payload = {k: v for k, v in card.items() if k != "path"}
        try:
            jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(payload)
        except jsonschema.ValidationError as exc:
            error(f"{path}: schema: {exc.message}", errors)
        if card["id"] in ids:
            error(f"duplicate id {card['id']}: {ids[card['id']]} and {path}", errors)
        ids[card["id"]] = path
        if card.get("url"):
            urls.setdefault(card["url"].rstrip("/").casefold(), []).append(card)
    for key, group in urls.items():
        if len(group) < 2:
            continue
        canonical_ids = {c.get("canonical") for c in group if c.get("canonical")}
        group_ids = {c["id"] for c in group}
        if not canonical_ids or not canonical_ids.issubset(group_ids):
            error("duplicate URL without valid canonical relation: " + key + " -> " + ", ".join(c["path"] for c in group), errors)
    for card in cards:
        if card.get("canonical") and card["canonical"] not in ids:
            error(f"{card['path']}: unknown canonical id {card['canonical']}", errors)
    return cards

LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
def validate_links(errors):
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for raw in LINK.findall(text):
            target = raw.strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            clean = unquote(parsed.path)
            if not clean:
                continue
            resolved = (path.parent / clean).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                error(f"{path.relative_to(ROOT)}: link leaves repository: {target}", errors)
                continue
            if not resolved.exists():
                error(f"{path.relative_to(ROOT)}: broken link: {target}", errors)

def main():
    errors = []
    cards = validate_cards(errors)
    validate_links(errors)
    result = subprocess.run([sys.executable, str(ROOT / "maintenance" / "build.py"), "--check"], text=True, capture_output=True)
    if result.returncode:
        error(result.stderr.strip() or result.stdout.strip(), errors)
    if errors:
        print("\n".join(f"ERROR: {x}" for x in errors), file=sys.stderr)
        return 1
    print(f"Validated {len(cards)} source cards, generated artifacts and relative links.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
