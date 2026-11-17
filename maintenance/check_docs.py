"""Quarterly external-source monitor for music-dev-base.

HTTP sources are fingerprinted by content. GitHub sources are inspected via the
GitHub API: default-branch commit, latest release/tag and selected file blobs.
No third-party code or firmware is downloaded for execution.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urljoin

TITLE = "[docs-monitor] External source updates"
LEGACY_TITLES = {TITLE, "[docs-monitor] Documentation updates"}
MARKER = "<!-- docs-monitor-state:"
ROOT = Path(__file__).resolve().parent
MAX_BYTES = 64 * 1024 * 1024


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


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def fingerprint_http(data, content_type, url):
    if "html" in content_type:
        page = Page()
        page.feed(data.decode("utf-8", errors="replace"))
        visible = " ".join(" ".join(page.parts).split())
        links = sorted(set(urljoin(url, link) for link in page.links))
        data = (visible + "\n" + "\n".join(links)).encode()
    return hashlib.sha256(data).hexdigest()


def fetch_http(url):
    request = urllib.request.Request(url, headers={"User-Agent": "music-dev-base-source-monitor/2.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        data = response.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("Document exceeds 64 MiB limit")
        return {"kind": "http", "url": response.url,
                "sha256": fingerprint_http(data, response.headers.get("Content-Type", ""), response.url)}


def gh_json(endpoint):
    result = subprocess.run(["gh", "api", endpoint], text=True, capture_output=True)
    if result.returncode == 0:
        return json.loads(result.stdout) if result.stdout.strip() else None
    message = (result.stderr or result.stdout).strip()
    if "404" in message:
        return None
    raise RuntimeError(message[:400])


def github_observation(source):
    repo = source["repo"]
    metadata = gh_json(f"repos/{repo}")
    if metadata is None:
        raise ValueError("Repository unavailable or not visible to this workflow token")
    branch = metadata["default_branch"]
    commit = gh_json(f"repos/{repo}/commits/{branch}")
    release = gh_json(f"repos/{repo}/releases/latest")
    tags = gh_json(f"repos/{repo}/tags?per_page=1") or []
    blobs = {}
    for path in source.get("files", []):
        file_data = gh_json(f"repos/{repo}/contents/{path}?ref={branch}")
        blobs[path] = file_data.get("sha") if file_data else None
    release_data = None
    if release:
        release_data = {
            "tag_name": release.get("tag_name"),
            "name": release.get("name"),
            "published_at": release.get("published_at"),
            "updated_at": release.get("updated_at"),
            "assets": [{"name": asset.get("name"), "size": asset.get("size"),
                        "updated_at": asset.get("updated_at")}
                       for asset in release.get("assets", [])],
        }
    return {
        "kind": "github",
        "repo": repo,
        "default_branch": branch,
        "commit": commit.get("sha") if commit else None,
        "latest_release": release_data,
        "latest_tag": tags[0].get("name") if tags else None,
        "files": blobs,
    }


def gh_issue(*args, payload=None):
    command = ["gh", "api", *args]
    if payload is not None:
        command += ["--input", "-"]
    result = subprocess.run(command, input=json.dumps(payload) if payload is not None else None,
                            text=True, capture_output=True, check=True)
    return json.loads(result.stdout) if result.stdout.strip() else None


def tracking_issue(repo):
    pages = gh_issue(f"repos/{repo}/issues?state=all&per_page=100", "--paginate", "--slurp")
    matches = [issue for page in pages for issue in page
               if issue.get("title") in LEGACY_TITLES
               and issue.get("user", {}).get("login") == "github-actions[bot]"
               and "pull_request" not in issue]
    return min(matches, key=lambda issue: issue["number"]) if matches else None


def load_state(issue):
    if not issue:
        return {"schema_version": 2, "observations": {}}
    match = re.search(re.escape(MARKER) + r"(.*?)-->", issue.get("body") or "", re.S)
    if not match:
        raise ValueError("Tracking issue has no readable state; refusing to overwrite")
    state = json.loads(match.group(1))
    if state.get("schema_version") != 2:
        # v1 stored bare URL hashes. Re-baseline once rather than comparing unlike data.
        return {"schema_version": 2, "observations": {}}
    return state


def main():
    repo = os.environ["GH_REPO"]
    issue = tracking_issue(repo)
    previous = load_state(issue).get("observations", {})
    sources = json.loads((ROOT / "sources.json").read_text())["sources"]
    observations, changes, errors = {}, [], []

    for source in sources:
        source_id = source["id"]
        try:
            value = fetch_http(source["url"]) if source["kind"] == "http" else github_observation(source)
            value["fingerprint"] = digest(value)
            observations[source_id] = value
            if source_id not in previous:
                changes.append((source["name"], "initial baseline"))
            elif previous[source_id].get("fingerprint") != value["fingerprint"]:
                changes.append((source["name"], "source changed"))
        except Exception as error:
            errors.append((source["name"], str(error)[:400]))
            if source_id in previous:
                observations[source_id] = previous[source_id]

    state = {"schema_version": 2, "observations": observations}
    report = [
        "# External source monitoring", "",
        "Checked: " + datetime.now(timezone.utc).isoformat(), "",
        "Monitors external documentation plus GitHub source metadata; it does not modify sources.",
        "Review changes and update knowledge cards through a PR or a reviewed direct commit.", "",
        "## Changes",
    ]
    report += [f"- {name}: {reason}" for name, reason in changes] or ["- No source changes detected."]
    report += ["", "## Unavailable sources"]
    report += [f"- {name}: {reason}" for name, reason in errors] or ["- None."]
    report += ["", "GitHub observations include default-branch commit, latest release/tag and selected file blob SHAs.",
               "HTTP observations use a content hash; dynamic pages may cause false positives.",
               "Successful state is preserved if a later fetch fails.", "",
               MARKER + json.dumps(state, sort_keys=True) + " -->"]
    body = "\n".join(report)
    Path("documentation-report.md").write_text(body)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a") as output:
            output.write(body.split(MARKER)[0])
    if changes or errors or not issue:
        if issue:
            gh_issue(f"repos/{repo}/issues/{issue['number']}", "--method", "PATCH",
                     payload={"title": TITLE, "body": body, "state": "open"})
        else:
            gh_issue(f"repos/{repo}/issues", "--method", "POST", payload={"title": TITLE, "body": body})
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
