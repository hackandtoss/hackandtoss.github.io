#!/usr/bin/env python3
"""Sync merged upstream pull requests for hackandtoss into _data/opensource.yml.

Uses only the Python standard library so it runs quickly in GitHub Actions
without installing packages. Preserves custom summaries already written in
_data/opensource.yml while automatically adding newly merged upstream PRs.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("OSS_GITHUB_USER", "hackandtoss")
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "_data" / "opensource.yml"
API_BASE = "https://api.github.com"


def github_get(url: str, token: str | None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USERNAME}-oss-sync",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def unquote_yaml(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        inner = value[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def quote_yaml(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value).strip()
    escaped = cleaned.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def parse_existing(path: Path) -> dict[tuple[str, int], dict[str, str]]:
    """Parse existing _data/opensource.yml entries to preserve custom fields."""
    if not path.exists():
        return {}

    entries: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line == "merged:":
            continue
        if line.startswith("- "):
            if current:
                entries.append(current)
            current = {}
            line = line[2:].strip()
        if current is not None and ":" in line:
            key, val = line.split(":", 1)
            current[key.strip()] = unquote_yaml(val)
    if current:
        entries.append(current)

    by_key: dict[tuple[str, int], dict[str, str]] = {}
    for entry in entries:
        repo = entry.get("repo")
        pr_str = entry.get("pr")
        if repo and pr_str and pr_str.isdigit():
            by_key[(repo, int(pr_str))] = entry
    return by_key


def fetch_merged_prs(username: str, token: str | None) -> list[dict]:
    query = f"author:{username} type:pr is:merged -user:{username}"
    items: list[dict] = []
    for page in range(1, 11):
        params = urllib.parse.urlencode(
            {
                "q": query,
                "sort": "updated",
                "order": "desc",
                "per_page": 100,
                "page": page,
            }
        )
        data = github_get(f"{API_BASE}/search/issues?{params}", token)
        batch = data.get("items", [])
        items.extend(batch)
        if len(batch) < 100:
            break
    return items


def fetch_repo_language(repo: str, cache: dict[str, str], token: str | None) -> str:
    if repo in cache:
        return cache[repo]
    try:
        info = github_get(f"{API_BASE}/repos/{repo}", token)
        lang = info.get("language") or "Code"
    except urllib.error.URLError:
        lang = "Code"
    cache[repo] = lang
    return lang


def render_yaml(records: list[dict[str, object]]) -> str:
    lines = ["merged:"]
    for idx, rec in enumerate(records):
        if idx > 0:
            lines.append("")
        lines.append(f"  - repo: {quote_yaml(str(rec['repo']))}")
        lines.append(f"    pr: {rec['pr']}")
        lines.append(f"    url: {quote_yaml(str(rec['url']))}")
        lines.append(f"    language: {quote_yaml(str(rec['language']))}")
        if rec.get("area"):
            lines.append(f"    area: {quote_yaml(str(rec['area']))}")
        lines.append(f"    summary: {quote_yaml(str(rec['summary']))}")
    return "\n".join(lines) + "\n"


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or None
    existing = parse_existing(DATA_FILE)

    items = fetch_merged_prs(USERNAME, token)
    if not items and existing:
        print(
            "Error: GitHub Search API returned 0 merged PRs while existing entries exist; refusing to overwrite.",
            file=sys.stderr,
        )
        return 1

    lang_cache: dict[str, str] = {
        repo: entry["language"]
        for (repo, _), entry in existing.items()
        if entry.get("language")
    }

    records: list[dict[str, object]] = []
    seen: set[tuple[str, int]] = set()
    for item in items:
        pr_meta = item.get("pull_request") or {}
        merged_at = pr_meta.get("merged_at")
        if not merged_at:
            continue
        repo_url = item.get("repository_url", "")
        prefix = f"{API_BASE}/repos/"
        if not repo_url.startswith(prefix):
            continue
        repo = repo_url[len(prefix) :]
        pr_num = int(item["number"])
        key = (repo, pr_num)
        if key in seen:
            continue
        seen.add(key)

        prev = existing.get(key, {})
        language = prev.get("language") or fetch_repo_language(repo, lang_cache, token)
        summary = prev.get("summary") or str(item.get("title", "")).strip()
        if summary and not summary.endswith((".", "!", "?")):
            summary = f"{summary}."

        rec: dict[str, object] = {
            "repo": repo,
            "pr": pr_num,
            "url": item["html_url"],
            "language": language,
            "summary": summary,
            "_merged_at": merged_at,
        }
        if prev.get("area"):
            rec["area"] = prev["area"]
        records.append(rec)

    records.sort(key=lambda r: str(r["_merged_at"]), reverse=True)

    output = render_yaml(records)
    old_output = DATA_FILE.read_text(encoding="utf-8") if DATA_FILE.exists() else ""
    if output == old_output:
        print(f"No changes ({len(records)} merged PRs).")
        return 0

    DATA_FILE.write_text(output, encoding="utf-8", newline="\n")
    print(f"Updated {DATA_FILE} with {len(records)} merged PRs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
