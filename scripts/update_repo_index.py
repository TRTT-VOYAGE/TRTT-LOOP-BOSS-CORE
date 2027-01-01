"""Generate a live Markdown index of TRTT-VOYAGE-owned, non-fork repositories.

Uses only Python's standard library. The output is written only after every API
page has been fetched and validated, so a failed request cannot publish a
partial inventory.
"""

import json
import urllib.request
from datetime import datetime, timezone


USERNAME = "TRTT-VOYAGE"
API_ROOT = "https://api.github.com"
OUTPUT_PATH = "MASTER-REPO-INDEX.md"
PER_PAGE = 100


def fetch_owned_original_repositories(username=USERNAME):
    """Fetch every page and retain only repositories whose fork flag is false."""
    repositories = []
    page = 1

    while True:
        url = (
            f"{API_ROOT}/users/{username}/repos"
            f"?type=owner&sort=updated&per_page={PER_PAGE}&page={page}"
        )
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "TRTT-Master-Original-Repository-Indexer",
            },
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))

        if not isinstance(payload, list):
            raise ValueError(f"GitHub API page {page} did not return a list.")
        if not payload:
            break

        repositories.extend(repo for repo in payload if not repo.get("fork"))
        page += 1

    return repositories


def _table_cell(value):
    """Keep generated Markdown tables structurally valid."""
    if value is None or value == "":
        value = "—"
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def build_markdown(repositories, synced_at):
    """Render the complete inventory as a Markdown table."""
    lines = [
        f"# 👑 {USERNAME} — Master Original Repository Index",
        "",
        "**Architect:** Abu Taher (@TRTT-VOYAGE)",
        f"**Last Auto-Synced (UTC):** {synced_at}",
        f"**Total Original Repositories:** {len(repositories)} (forks excluded)",
        "",
        "| # | Repository Name | Primary Language | Stars | Last Updated | Description |",
        "| :---: | :--- | :--- | :---: | :---: | :--- |",
    ]

    for number, repository in enumerate(repositories, start=1):
        name = _table_cell(repository.get("name"))
        url = _table_cell(repository.get("html_url"))
        language = _table_cell(repository.get("language") or "Docs/Config")
        stars = _table_cell(repository.get("stargazers_count", 0))
        updated = _table_cell((repository.get("updated_at") or "—")[:10])
        description = _table_cell(repository.get("description"))
        lines.append(
            f"| {number} | [{name}]({url}) | {language} | "
            f"{stars} | `{updated}` | {description} |"
        )

    lines.extend(
        [
            "",
            "> Source: GitHub REST API user-repositories endpoint; all pages are",
            "> fetched with `per_page=100`, and entries with `fork=true` are excluded.",
            "> This live API index is separate from the curated fleet target registry.",
            "",
        ]
    )
    return "\n".join(lines)


def _without_sync_timestamp(markdown):
    return "\n".join(
        line
        for line in markdown.splitlines()
        if not line.startswith("**Last Auto-Synced (UTC):**")
    )


def write_index_if_changed(markdown, output_path=OUTPUT_PATH):
    """Write only when inventory content changes; preserve the prior sync time otherwise."""
    try:
        with open(output_path, "r", encoding="utf-8") as existing_file:
            previous = existing_file.read()
    except FileNotFoundError:
        previous = None

    if previous is not None and _without_sync_timestamp(previous) == _without_sync_timestamp(markdown):
        return False

    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(markdown)
    return True


def main():
    repositories = fetch_owned_original_repositories()
    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    markdown = build_markdown(repositories, synced_at)
    changed = write_index_if_changed(markdown)
    status = "updated" if changed else "unchanged"
    print(f"{status}: {len(repositories)} original repositories (forks excluded).")


if __name__ == "__main__":
    main()
