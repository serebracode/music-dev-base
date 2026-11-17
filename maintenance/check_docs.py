"""Compare official documentation pages and selected GitHub READMEs.
No source code is executed. Persistent state lives in one bot-owned issue.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin
from datetime import datetime, timezone

TITLE = "[docs-monitor] Documentation updates"
MARKER = "<!-- docs-monitor-state:"
ROOT = Path(__file__).resolve().parent

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag == "a":
            href = dict(attrs).get("href", "")
            if re.search(r"manual|guide|pdf|download|firmware|midi|sysex|release|support", href, re.I):
                self.links.append(href)
    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
    def handle_data(self, value):
        if not self.skip:
            self.parts.append(value)

def fingerprint(data, content_type, url):
    if "html" in content_type:
        page = Page()
        page.feed(data.decode("utf-8", errors="replace"))
        # Remove executable markup; preserve visible text and relevant link targets.
        normalized = " ".join(" ".join(page.parts).split())
        links = sorted(set(urljoin(url, x) for x in page.links))
        data = (normalized + "\n" + "\n".join(links)).encode()
    return hashlib.sha256(data).hexdigest()

def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "music-dev-base-docs-monitor/1.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        # Bound memory for large manuals without silently accepting truncation.
        data = response.read(64 * 1024 * 1024 + 1)
        if len(data) > 64 * 1024 * 1024:
            raise ValueError("Document exceeds 64 MiB limit")
        return fingerprint(data, response.headers.get("Content-Type", ""), response.url)

def gh(*args, payload=None):
    command = ["gh", "api", *args]
    if payload is not None:
        command += ["--input", "-"]
    result = subprocess.run(command, input=json.dumps(payload) if payload is not None else None,
                            text=True, capture_output=True, check=True)
    return json.loads(result.stdout) if result.stdout.strip() else None

def compare(previous, observations):
    state = dict(previous)
    changes, errors = [], []
    for url, value in observations.items():
        if "error" in value:
            errors.append((url, value["error"]))
            continue  # Never replace a good baseline with an HTTP error.
        digest = value["sha256"]
        if url not in previous:
            changes.append((url, "initial baseline"))
        elif previous[url] != digest:
            changes.append((url, "content or documentation links changed"))
        state[url] = digest
    return state, changes, errors

def main():
    repo = os.environ["GH_REPO"]
    # Paginate so a large repository does not lose its baseline.
    pages = gh(f"repos/{repo}/issues?state=all&per_page=100", "--paginate", "--slurp")
    matches = [x for page in pages for x in page
               if x.get("title") == TITLE and x.get("user", {}).get("login") == "github-actions[bot]"
               and "pull_request" not in x]
    issue = min(matches, key=lambda x: x["number"]) if matches else None
    previous = {}
    if issue:
        body = issue.get("body") or ""
        match = re.search(re.escape(MARKER) + r"(.*?)-->", body, re.S)
        if not match:
            raise ValueError("Tracking issue has no readable state; refusing to overwrite")
        previous = json.loads(match.group(1))
    observations = {}
    sources = json.loads((ROOT / "sources.json").read_text())
    for source in sources:
        url = source["url"]
        try:
            observations[url] = {"sha256": fetch(url)}
        except Exception as error:
            observations[url] = {"error": str(error)[:300]}
    state, changes, errors = compare(previous, observations)
    report = ["# Documentation monitoring", "",
              "Checked: " + datetime.now(timezone.utc).isoformat(),
              "", "Heuristic change detection, not a confirmed new document version.",
              "Review changes and update source cards through a PR.", "", "## Changes"]
    report += [f"- {url}: {reason}" for url, reason in changes] or ["- No content changes detected."]
    report += ["", "## Unavailable sources"]
    report += [f"- {url}: {reason}" for url, reason in errors] or ["- None."]
    report += ["", "Good hashes are preserved on failures. First successful fetch establishes a baseline.",
               "Dynamic pages may produce false positives; JavaScript-only pages may hide changes.",
               "", MARKER + json.dumps(state, sort_keys=True) + " -->"]
    body = "\n".join(report)
    Path("documentation-report.md").write_text(body)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a") as output:
            output.write(body.split(MARKER)[0])
    # No notifications or issue edits for an unchanged healthy check.
    if changes or errors or not issue:
        if issue:
            gh(f"repos/{repo}/issues/{issue['number']}", "--method", "PATCH",
               payload={"body": body, "state": "open"})
        else:
            gh(f"repos/{repo}/issues", "--method", "POST", payload={"title": TITLE, "body": body})
    if errors:
        sys.exit(1)  # A failed check remains visible in Actions and in the issue.

if __name__ == "__main__":
    main()
