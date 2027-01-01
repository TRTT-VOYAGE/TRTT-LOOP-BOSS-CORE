"""Regression tests for the Master Original Repository Indexer."""

import json
import os
import tempfile
import unittest
from unittest.mock import call, patch

from scripts import update_repo_index


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self):
        return self.payload


class RepositoryIndexerTests(unittest.TestCase):
    def test_paginates_and_excludes_forks(self):
        page_one = [
            {
                "id": 1,
                "name": "original-one",
                "fork": False,
                "html_url": "https://github.com/TRTT-VOYAGE/original-one",
            },
            {
                "id": 2,
                "name": "fork-one",
                "fork": True,
                "html_url": "https://github.com/TRTT-VOYAGE/fork-one",
            },
        ]
        page_two = [
            {
                "id": 3,
                "name": "original-two",
                "fork": False,
                "html_url": "https://github.com/TRTT-VOYAGE/original-two",
            }
        ]
        with patch(
            "scripts.update_repo_index.urllib.request.urlopen",
            side_effect=[FakeResponse(page_one), FakeResponse(page_two), FakeResponse([])],
        ) as mocked_open:
            repositories = update_repo_index.fetch_owned_original_repositories()

        self.assertEqual([repo["name"] for repo in repositories], ["original-one", "original-two"])
        requested_urls = [str(item.args[0].full_url) for item in mocked_open.call_args_list]
        self.assertIn("per_page=100&page=1", requested_urls[0])
        self.assertIn("per_page=100&page=2", requested_urls[1])
        self.assertIn("per_page=100&page=3", requested_urls[2])

    def test_markdown_table_sanitizes_pipes_and_newlines(self):
        markdown = update_repo_index.build_markdown(
            [
                {
                    "name": "sample-repo",
                    "html_url": "https://github.com/TRTT-VOYAGE/sample-repo",
                    "language": "Python",
                    "stargazers_count": 7,
                    "updated_at": "2027-01-01T10:00:00Z",
                    "description": "First | second\nthird",
                }
            ],
            "2027-01-01 10:00:00 UTC",
        )

        self.assertIn("**Total Original Repositories:** 1", markdown)
        self.assertIn("First \\| second third", markdown)
        self.assertIn("[sample-repo](https://github.com/TRTT-VOYAGE/sample-repo)", markdown)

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


if __name__ == "__main__":
    unittest.main()
