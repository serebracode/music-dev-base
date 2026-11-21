#!/usr/bin/env python3
"""Collect auditable preview candidates from public GitHub project READMEs.

This tool never downloads or stores image binaries.  It records links to source
images only, so a human or agent can decide whether a candidate is an actual
screen (rather than a logo or badge) and whether it may be embedded.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
import posixpath
import re
import socket
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from build import ROOT, load_cards

OUTPUT = ROOT / "maintenance" / "preview-candidates.json"
MARKDOWN_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^\s)]+)(?:\s+[^)]*)?\)")
HTML_IMAGE = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"'][^>]*>", re.I)
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg")


def github_repo(url: str | None) -> str | None:
    if not url:
        return None
    parsed = urlparse(url)
    if parsed.netloc.lower() not in {"github.com", "www.github.com"}:
        return None
    bits = [part for part in parsed.path.split("/") if part]
    if len(bits) < 2:
        return None
    return f"{bits[0]}/{bits[1].removesuffix('.git')}"


def request_json(url: str, token: str | None) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "music-dev-base-preview-audit"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


FETCH_ERRORS = (HTTPError, URLError, TimeoutError, socket.timeout, OSError, KeyError, ValueError)


def readme(repo: str, token: str | None) -> tuple[str, str, str]:
    try:
        payload = request_json(f"https://api.github.com/repos/{repo}/readme", token)
        content = base64.b64decode(payload["content"]).decode("utf-8", errors="replace")
        return content, payload.get("html_url", f"https://github.com/{repo}#readme"), payload.get("path", "README.md")
    except HTTPError as exc:
        # Unauthenticated GitHub API access is limited to 60 requests/hour.
        # The raw endpoint avoids that limit for public default-branch READMEs.
        if exc.code != 403:
            raise
        headers = {"User-Agent": "music-dev-base-preview-audit"}
        raw = f"https://raw.githubusercontent.com/{repo}/HEAD/README.md"
        with urlopen(Request(raw, headers=headers), timeout=20) as response:
            return response.read().decode("utf-8", errors="replace"), f"https://github.com/{repo}#readme", "README.md"


def absolute_image(repo: str, readme_path: str, value: str) -> str | None:
    value = value.strip().strip("<>")
    if value.startswith(("http://", "https://")):
        return value
    if value.startswith(("data:", "#", "/")):
        return None
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(readme_path), value))
    if resolved.startswith("../") or resolved == "..":
        return None
    return f"https://raw.githubusercontent.com/{repo}/HEAD/{resolved}"


def score(value: str, alt: str) -> int:
    text = f"{value} {alt}".casefold()
    result = 0
    if any(word in text for word in ("screenshot", "screen", "demo", "example", "gallery", "preview", "ui", "gui")):
        result += 40
    if any(word in text for word in ("assets", "image", "images", "media")):
        result += 10
    if any(word in text for word in ("badge", "shield", "logo", "icon", "avatar", "star")):
        result -= 60
    if not value.casefold().split("?")[0].endswith(IMAGE_EXTENSIONS):
        result -= 10
    return result


def extract(repo: str, readme_path: str, text: str) -> list[dict]:
    found: dict[str, dict] = {}
    for alt, raw in MARKDOWN_IMAGE.findall(text):
        image_url = absolute_image(repo, readme_path, raw)
        if image_url:
            found[image_url] = {"image_url": image_url, "alt": alt, "score": score(raw, alt)}
    for raw in HTML_IMAGE.findall(text):
        image_url = absolute_image(repo, readme_path, raw)
        if image_url and image_url not in found:
            found[image_url] = {"image_url": image_url, "alt": "", "score": score(raw, "")}
    return sorted(found.values(), key=lambda item: (-item["score"], item["image_url"]))


def collect() -> dict:
    token = os.environ.get("GITHUB_TOKEN")
    cache: dict[str, tuple[str, str, str] | Exception] = {}
    rows = []
    for card in load_cards():
        repo = github_repo(card.get("url"))
        row = {
            "id": card["id"],
            "card": card["path"],
            "source_url": card.get("url"),
            "status": "manual-source" if not repo else "no-candidate",
            "readme_url": None,
            "candidates": [],
        }
        if repo:
            try:
                if repo not in cache:
                    try:
                        cache[repo] = readme(repo, token)
                    except FETCH_ERRORS as exc:
                        cache[repo] = exc
                cached = cache[repo]
                if isinstance(cached, Exception):
                    raise cached
                text, readme_url, readme_path = cached
                row["readme_url"] = readme_url
                row["candidates"] = extract(repo, readme_path, text)
                if row["candidates"]:
                    row["status"] = "candidate-found"
            except FETCH_ERRORS as exc:
                row["status"] = "fetch-failed"
                row["error"] = str(exc)
        rows.append(row)
    return {
        "schema_version": 1,
        "description": "Generated preview candidates. Candidates are external references, not approved embeds or local copies.",
        "cards": sorted(rows, key=lambda row: row["id"]),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    payload = json.dumps(collect(), ensure_ascii=False, indent=2) + "\n"
    args.output.write_text(payload, encoding="utf-8")
    print(f"Wrote {args.output}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
