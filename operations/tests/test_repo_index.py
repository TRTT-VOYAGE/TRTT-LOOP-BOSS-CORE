"""Regression tests for the Master Original Repository Indexer."""
import json
import os
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

from scripts import update_repo_index


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self):
        return self.payload


def repository(name="sample-repo", fork=False, **overrides):
    item = {
        "id": 1,
        "name": name,
        "fork": fork,
        "html_url": f"https://github.com/TRTT-VOYAGE/{name}",
        "language": "Python",
        "stargazers_count": 7,
        "updated_at": "2027-01-01T10:00:00Z",
        "description": "A sample repository",
    }
    item.update(overrides)
    return item


def http_error(status, headers=None):
    return urllib.error.HTTPError(
        "https://api.github.com/test", status, "test error", headers or {}, None
    )


class RepositoryIndexerTests(unittest.TestCase):
    def test_paginates_and_excludes_forks(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=[
                FakeResponse([repository("original-one"), repository("fork-one", True)]),
                FakeResponse([repository("original-two")]),
                FakeResponse([]),
            ],
        ) as mocked_open:
            result = update_repo_index.fetch_owned_original_repositories()
        self.assertEqual([item["name"] for item in result], ["original-one", "original-two"])
        urls = [call.args[0].full_url for call in mocked_open.call_args_list]
        self.assertIn("per_page=100&page=1", urls[0])
        self.assertIn("per_page=100&page=2", urls[1])
        self.assertIn("per_page=100&page=3", urls[2])

    def test_retries_transient_server_error_then_succeeds(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=[http_error(503), FakeResponse([repository()])],
        ) as mocked_open, patch("scripts.update_repo_index.time.sleep") as sleep:
            result = update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(len(result), 1)
        self.assertEqual(mocked_open.call_count, 2)
        sleep.assert_called_once_with(1)

    def test_retries_rate_limited_403_with_bounded_retry_after(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=[
                http_error(403, {"X-RateLimit-Remaining": "0", "Retry-After": "99"}),
                FakeResponse([]),
            ],
        ), patch("scripts.update_repo_index.time.sleep") as sleep:
            result = update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(result, [])
        sleep.assert_called_once_with(update_repo_index.BACKOFF_MAX_SECONDS)

    def test_does_not_retry_permanent_http_404(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=http_error(404),
        ) as mocked_open, patch("scripts.update_repo_index.time.sleep") as sleep:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(mocked_open.call_count, 1)
        sleep.assert_not_called()

    def test_timeout_retries_only_up_to_max_attempts(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=TimeoutError("timed out"),
        ) as mocked_open, patch("scripts.update_repo_index.time.sleep") as sleep:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(mocked_open.call_count, update_repo_index.MAX_ATTEMPTS)
        self.assertEqual(sleep.call_count, update_repo_index.MAX_ATTEMPTS - 1)

    def test_url_error_retries_with_bounded_exponential_backoff(self):
        failure = urllib.error.URLError("temporary network issue")
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=failure,
        ), patch("scripts.update_repo_index.time.sleep") as sleep:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index._fetch_json_page(None, 1)
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [1, 2])

    def test_malformed_json_fails_without_retry(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            return_value=FakeResponse(b"{not-json"),
        ) as mocked_open, patch("scripts.update_repo_index.time.sleep") as sleep:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(mocked_open.call_count, 1)
        sleep.assert_not_called()

    def test_non_list_payload_fails_without_retry(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            return_value=FakeResponse({"message": "rate limit"}),
        ) as mocked_open:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index._fetch_json_page(None, 1)
        self.assertEqual(mocked_open.call_count, 1)

    def test_malformed_record_fails_closed(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            return_value=FakeResponse([{"name": "missing-fields"}]),
        ):
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index.fetch_owned_original_repositories()

    def test_failed_later_page_never_calls_writer(self):
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=[
                FakeResponse([repository("page-one")]),
                http_error(503),
                http_error(503),
                http_error(503),
            ],
        ), patch("scripts.update_repo_index.time.sleep"), patch(
            "scripts.update_repo_index.write_index_if_changed"
        ) as writer:
            with self.assertRaises(update_repo_index.GitHubAPIError):
                update_repo_index.main()
        writer.assert_not_called()

    def test_markdown_escapes_html_and_markdown_in_untrusted_fields(self):
        malicious = repository(
            name="repo[one]",
            description="<script>alert(1)</script> | [click](javascript:bad) " + chr(96) + "code" + chr(96) + " **bold**",
        )
        malicious["html_url"] = "https://github.com/TRTT-VOYAGE/repo[one]"
        markdown = update_repo_index.build_markdown(
            [malicious], "2027-01-01 10:00:00 UTC"
        )
        self.assertNotIn("<script>", markdown)
        self.assertNotIn("[click](javascript:bad)", markdown)
        self.assertIn("&lt;script&gt;", markdown)
        self.assertIn(r"\|", markdown)
        self.assertIn(r"\[click\]", markdown)
        self.assertIn(chr(92) + chr(96) + "code" + chr(92) + chr(96), markdown)
        self.assertIn(r"\*\*bold\*\*", markdown)

    def test_rejects_non_github_or_mismatched_repository_url(self):
        malicious = repository()
        malicious["html_url"] = "https://evil.example/TRTT-VOYAGE/sample-repo"
        with self.assertRaises(ValueError):
            update_repo_index.build_markdown([malicious], "now")

    def test_unchanged_inventory_does_not_refresh_timestamp(self):
        original = (
            "# Index\n\n**Last Auto-Synced (UTC):** 2027-01-01 00:00:00 UTC\n"
            "| repo |\n| one |\n"
        )
        refreshed = (
            "# Index\n\n**Last Auto-Synced (UTC):** 2027-01-02 00:00:00 UTC\n"
            "| repo |\n| one |\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            output_path = os.path.join(directory, "MASTER-REPO-INDEX.md")
            with open(output_path, "w", encoding="utf-8") as output_file:
                output_file.write(original)
            changed = update_repo_index.write_index_if_changed(refreshed, output_path)
            self.assertFalse(changed)
            with open(output_path, "r", encoding="utf-8") as output_file:
                self.assertEqual(output_file.read(), original)

    def test_temporary_output_is_validated_before_replace(self):
        with tempfile.TemporaryDirectory() as directory:
            output_path = os.path.join(directory, "MASTER-REPO-INDEX.md")
            with open(output_path, "w", encoding="utf-8") as output_file:
                output_file.write("old complete contents")
            real_named_temp = update_repo_index.tempfile.NamedTemporaryFile

            class CorruptingTemporaryFile:
                def __init__(self, **kwargs):
                    self.handle = real_named_temp(**kwargs)
                    self.name = self.handle.name

                def __enter__(self):
                    self.handle.__enter__()
                    return self

                def __exit__(self, exc_type, exc_value, traceback):
                    return self.handle.__exit__(exc_type, exc_value, traceback)

                def __getattr__(self, name):
                    return getattr(self.handle, name)

                def read(self, *args, **kwargs):
                    return "corrupted temporary output"

            with patch(
                "scripts.update_repo_index.tempfile.NamedTemporaryFile",
                side_effect=lambda **kwargs: CorruptingTemporaryFile(**kwargs),
            ), patch("scripts.update_repo_index.os.replace") as replace:
                with self.assertRaisesRegex(OSError, "validation failed"):
                    update_repo_index.write_index_if_changed("new contents", output_path)
            replace.assert_not_called()
            with open(output_path, "r", encoding="utf-8") as output_file:
                self.assertEqual(output_file.read(), "old complete contents")
            self.assertEqual(os.listdir(directory), ["MASTER-REPO-INDEX.md"])

    def test_atomic_write_replaces_complete_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output_path = os.path.join(directory, "MASTER-REPO-INDEX.md")
            with open(output_path, "w", encoding="utf-8") as output_file:
                output_file.write("old complete contents")
            changed = update_repo_index.write_index_if_changed("new complete contents", output_path)
            self.assertTrue(changed)
            with open(output_path, "r", encoding="utf-8") as output_file:
                self.assertEqual(output_file.read(), "new complete contents")
            self.assertEqual(os.listdir(directory), ["MASTER-REPO-INDEX.md"])

    def test_atomic_replace_failure_preserves_old_file_and_cleans_temp(self):
        with tempfile.TemporaryDirectory() as directory:
            output_path = os.path.join(directory, "MASTER-REPO-INDEX.md")
            with open(output_path, "w", encoding="utf-8") as output_file:
                output_file.write("old complete contents")
            with patch("scripts.update_repo_index.os.replace", side_effect=OSError("disk error")):
                with self.assertRaises(OSError):
                    update_repo_index.write_index_if_changed("new contents", output_path)
            with open(output_path, "r", encoding="utf-8") as output_file:
                self.assertEqual(output_file.read(), "old complete contents")
            self.assertEqual(os.listdir(directory), ["MASTER-REPO-INDEX.md"])


if __name__ == "__main__":
    unittest.main()
