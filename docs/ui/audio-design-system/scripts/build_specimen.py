"""Regenerate the self-contained preview: python scripts/build_specimen.py."""
import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = {name: json.loads((root / (name + ".json")).read_text()) for name in ("tokens", "components", "layouts")}
ids = {part["id"] for part in data["components"]["components"]}
assert len(ids) == len(data["components"]["components"])
for recipe in data["layouts"]["layouts"] + data["layouts"]["compositions"]:
    assert recipe["mode"] in data["tokens"]["modes"]
    assert sum(recipe["columns"]) == 100
    assert recipe["primaryComponent"] in ids
    assert set(recipe.get("components", ())) <= ids
html = (root / "scripts/specimen.html").read_text().replace(
    "__MODEL__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"), 1
)
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
if parser.parse_args().check:
    assert (root / "index.html").read_text() == html, "Stale preview: regenerate it"
else:
    (root / "index.html").write_text(html)
