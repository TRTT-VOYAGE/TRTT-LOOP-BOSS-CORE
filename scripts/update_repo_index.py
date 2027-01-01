"""Generate a safe Markdown index of TRTT-VOYAGE-owned, non-fork repositories."""
import json
import os
import re
import socket
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

USERNAME = "TRTT-VOYAGE"
API_ROOT = "https://api.github.com"
OUTPUT_PATH = "MASTER-REPO-INDEX.md"
PER_PAGE = 100
REQUEST_TIMEOUT_SECONDS = 30
MAX_ATTEMPTS = 3
BACKOFF_BASE_SECONDS = 1
BACKOFF_MAX_SECONDS = 8
RETRYABLE_STATUS_CODES = {408, 429, 500, 502, 503, 504}
MARKDOWN_SPECIAL_CHARS = re.compile(r"([*_{}\[\]()#+.!|>~-])")


class GitHubAPIError(RuntimeError):
    """Raised when an API response cannot safely be used."""


def _retry_delay(attempt, headers=None):
    """Return a bounded Retry-After or exponential-backoff delay."""
    headers = headers or {}
    retry_after = headers.get("Retry-After")
    if retry_after:
        try:
            requested = float(retry_after)
        except (TypeError, ValueError):
            try:
                retry_at = parsedate_to_datetime(retry_after)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)
                requested = (retry_at - datetime.now(timezone.utc)).total_seconds()
            except (TypeError, ValueError, OverflowError):
                requested = None
        if requested is not None:
            return min(max(requested, 0), BACKOFF_MAX_SECONDS)

    reset = headers.get("X-RateLimit-Reset")
    if headers.get("X-RateLimit-Remaining") == "0" and reset:
        try:
            requested = float(reset) - time.time()
            return min(max(requested, 0), BACKOFF_MAX_SECONDS)
        except (TypeError, ValueError):
            pass
    return min(BACKOFF_BASE_SECONDS * (2 ** (attempt - 1)), BACKOFF_MAX_SECONDS)


def _is_retryable_http_error(error):
    if error.code in RETRYABLE_STATUS_CODES:
        return True
    if error.code == 403:
        headers = error.headers or {}
        return headers.get("X-RateLimit-Remaining") == "0" or bool(headers.get("Retry-After"))
    return False


def _fetch_json_page(request, page):
    """Fetch one JSON page with a bounded retry policy."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                raw_payload = response.read()
            try:
                payload = json.loads(raw_payload.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                raise GitHubAPIError(f"GitHub API page {page} returned invalid JSON.") from error
            if not isinstance(payload, list):
                raise GitHubAPIError(f"GitHub API page {page} did not return a list.")
            return payload
        except urllib.error.HTTPError as error:
            if not _is_retryable_http_error(error) or attempt == MAX_ATTEMPTS:
                raise GitHubAPIError(
                    f"GitHub API page {page} failed with HTTP {error.code} after {attempt} attempt(s)."
                ) from error
            delay = _retry_delay(attempt, error.headers)
        except (urllib.error.URLError, TimeoutError, socket.timeout) as error:
            if attempt == MAX_ATTEMPTS:
                raise GitHubAPIError(
                    f"GitHub API page {page} failed after {attempt} attempt(s): {error}"
                ) from error
            delay = _retry_delay(attempt)
        time.sleep(delay)
    raise GitHubAPIError(f"GitHub API page {page} exhausted retry attempts.")


def _validate_repository(repo, page, index, username):
    if not isinstance(repo, dict):
        raise GitHubAPIError(f"GitHub API page {page} item {index} is not an object.")
    name = repo.get("name")
    fork = repo.get("fork")
    html_url = repo.get("html_url")
    if not isinstance(name, str) or not name.strip():
        raise GitHubAPIError(f"GitHub API page {page} item {index} has no valid repository name.")
    if not isinstance(fork, bool):
        raise GitHubAPIError(f"GitHub API page {page} item {index} has no boolean fork flag.")
    if not isinstance(html_url, str):
        raise GitHubAPIError(f"GitHub API page {page} item {index} has no repository URL.")
    parsed = urllib.parse.urlsplit(html_url)
    expected_path = f"/{username}/{name}"
    if (
        parsed.scheme != "https"
        or parsed.netloc.lower() != "github.com"
        or parsed.path.rstrip("/").lower() != expected_path.lower()
        or parsed.query or parsed.fragment or parsed.username or parsed.password
    ):
        raise GitHubAPIError(f"GitHub API page {page} item {index} has an unexpected repository URL.")
    return repo


def fetch_owned_original_repositories(username=USERNAME):
    """Fetch every page and retain only validated non-fork repositories."""
    repositories = []
    page = 1
    while True:
        url = (
            f"{API_ROOT}/users/{urllib.parse.quote(username, safe='')}/repos"
            f"?type=owner&sort=updated&per_page={PER_PAGE}&page={page}"
        )
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "TRTT-Master-Original-Repository-Indexer",
            },
        )
        payload = _fetch_json_page(request, page)
        if not payload:
            break
        validated_page = [
            _validate_repository(repo, page, index, username)
            for index, repo in enumerate(payload, start=1)
        ]
        repositories.extend(repo for repo in validated_page if repo["fork"] is False)
        page += 1
    return repositories


def _markdown_text(value):
    """Escape Markdown syntax and HTML in untrusted repository metadata."""
    if value is None or value == "":
        value = "—"
    text = str(value).replace("\r", " ").replace("\n", " ")
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace(chr(92), chr(92) * 2)
    text = MARKDOWN_SPECIAL_CHARS.sub(lambda match: chr(92) + match.group(1), text)
    text = text.replace(chr(96), chr(92) + chr(96))
    return text.strip()


def _validated_repo_url(repository):
    """Return a canonical GitHub URL after validating the API-supplied URL."""
    name = repository.get("name")
    url = repository.get("html_url")
    if not isinstance(name, str) or not isinstance(url, str):
        raise ValueError("Repository name and URL must be strings.")
    parsed = urllib.parse.urlsplit(url)
    expected_path = f"/{USERNAME}/{name}"
    if (
        parsed.scheme != "https"
        or parsed.netloc.lower() != "github.com"
        or parsed.path.rstrip("/").lower() != expected_path.lower()
        or parsed.query or parsed.fragment or parsed.username or parsed.password
    ):
        raise ValueError(f"Refusing unsafe repository URL for {name!r}.")
    return (
        "https://github.com/" + urllib.parse.quote(USERNAME, safe="") + "/"
        + urllib.parse.quote(name, safe="-._~")
    )


def _table_cell(value):
    return _markdown_text(value)


def build_markdown(repositories, synced_at):
    """Render the complete inventory as a Markdown table."""
    tick = chr(96)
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
        url = _validated_repo_url(repository)
        language = _table_cell(repository.get("language") or "Docs/Config")
        stars = _table_cell(repository.get("stargazers_count", 0))
        updated_raw = (repository.get("updated_at") or "")[:10]
        updated = updated_raw if re.fullmatch(r"\d{4}-\d{2}-\d{2}", updated_raw) else "—"
        description = _table_cell(repository.get("description"))
        lines.append(
            f"| {number} | [{name}](<{url}>) | {language} | "
            f"{stars} | {tick}{updated}{tick} | {description} |"
        )
    lines.extend([
        "",
        "> Source: public GitHub REST API user-repositories endpoint; all pages",
        "> are fetched with per_page=100, and entries with fork=true are excluded.",
        "> This public API index is separate from the curated fleet target registry.",
        "",
    ])
    return "\n".join(lines)


def _without_sync_timestamp(markdown):
    return "\n".join(
        line for line in markdown.splitlines()
        if not line.startswith("**Last Auto-Synced (UTC):**")
    )


def write_index_if_changed(markdown, output_path=OUTPUT_PATH):
    """Atomically replace the index only when inventory content changes."""
    try:
        with open(output_path, "r", encoding="utf-8") as existing_file:
            previous = existing_file.read()
    except FileNotFoundError:
        previous = None
    if previous is not None and _without_sync_timestamp(previous) == _without_sync_timestamp(markdown):
        return False

    destination = os.path.abspath(output_path)
    directory = os.path.dirname(destination)
    prefix = f".{os.path.basename(destination)}."
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w+", encoding="utf-8", newline="\n", dir=directory,
            prefix=prefix, suffix=".tmp", delete=False,
        ) as temporary_file:
            temporary_path = temporary_file.name
            temporary_file.write(markdown)
            temporary_file.flush()
            os.fsync(temporary_file.fileno())
            temporary_file.seek(0)
            if temporary_file.read() != markdown:
                raise OSError("Temporary index validation failed.")
        os.replace(temporary_path, destination)
        temporary_path = None
    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.unlink(temporary_path)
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
