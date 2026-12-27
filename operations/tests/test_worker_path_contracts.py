"""Offline regression tests for worker entrypoints, integrity and path containment."""
import base64
import tempfile
from pathlib import Path
import unittest

from scripts.dispatch_owned_forks import REGISTRY_PATH as DISPATCH_REGISTRY_PATH
from scripts.rollout_worker_receivers import (
    REGISTRY_PATH as ROLLOUT_REGISTRY_PATH,
    TEMPLATE_PATH as RECEIVER_TEMPLATE_PATH,
)
from scripts.promote_godown_resource import (
    DEFAULT_MANIFEST, PromotionError, decode_github_file, git_blob_sha,
    safe_destination, validate_candidate,
)
from scripts.record_godown_transfer import (
    DEFAULT_MANIFEST as RECEIPT_MANIFEST, ReceiptError, record_transfer,
)

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


def approved_manifest(raw: bytes) -> dict:
    return {
        "schema_version": "1.0.0",
        "policy": {
            "owner_approval_required": True,
            "per_resource_approval_required": True,
            "source_commit_pin_required": True,
            "source_blob_sha_pin_required": True,
            "explicit_file_allowlist_required": True,
            "preserve_license_and_notice": True,
            "text_files_only": True,
            "overwrite_existing_files": False,
        },
        "source_registry": {
            "repository": "TRTT-VOYAGE/DK-IDEAS-GODOWN",
            "main_commit": "a" * 40,
            "registry_blob_sha": "b" * 40,
        },
        "candidates": [{
            "repository_id": "123",
            "repository": "TRTT-VOYAGE/example",
            "decision": "APPROVED",
            "transfer_status": "NOT_TRANSFERRED",
            "owner_approval": {
                "approved": True,
                "approved_by": "ABU TAHER",
                "approval_reference": "https://github.com/TRTT-VOYAGE/example/pull/1",
                "approved_at": "2026-12-27T00:00:00Z",
            },
            "source_commit_sha": "c" * 40,
            "source_branch": "main",
            "reviews": {
                "license": "PASS",
                "provenance": "PASS",
                "dependencies": "PASS",
                "security_privacy": "PASS",
                "duplicate_destination": "PASS",
            },
            "files": [{
                "source_path": "LICENSE",
                "destination_path": "promoted/godown/example/LICENSE",
                "source_blob_sha": git_blob_sha(raw),
            }],
        }],
    }


class WorkerPathContractTests(unittest.TestCase):
    def test_fleet_workers_use_canonical_governance_registry(self):
        expected = REPOSITORY_ROOT / "governance" / "registry" / "repositories.json"
        self.assertEqual(DISPATCH_REGISTRY_PATH, expected)
        self.assertEqual(ROLLOUT_REGISTRY_PATH, expected)
        self.assertTrue(expected.is_file())

    def test_receiver_template_resolves_from_repository_root(self):
        expected = REPOSITORY_ROOT / ".github" / "templates" / "os-ai-worker-receiver.yml"
        self.assertEqual(RECEIVER_TEMPLATE_PATH, expected)
        self.assertTrue(expected.is_file())

    def test_godown_workers_share_canonical_approval_manifest(self):
        expected = REPOSITORY_ROOT / "governance" / "registry" / "godown-transfer-approvals.json"
        self.assertEqual(DEFAULT_MANIFEST, expected)
        self.assertEqual(RECEIPT_MANIFEST, expected)
        self.assertTrue(expected.is_file())

    def test_godown_resource_id_rejects_shell_metacharacters(self):
        with self.assertRaisesRegex(PromotionError, "decimal digits"):
            validate_candidate({}, "123; echo unsafe")

    def test_base64_decoder_accepts_wrapped_valid_content_and_checks_git_blob(self):
        raw = b"license text\\n"
        encoded = base64.b64encode(raw).decode("ascii")
        payload = {"type": "file", "encoding": "base64", "sha": git_blob_sha(raw),
                   "content": encoded[:4] + "\\n" + encoded[4:]}
        self.assertEqual(decode_github_file(payload, git_blob_sha(raw)), raw)

    def test_base64_decoder_rejects_malformed_input(self):
        raw = b"abc"
        payload = {"type": "file", "encoding": "base64", "sha": git_blob_sha(raw),
                   "content": "YWJj$"}
        with self.assertRaisesRegex(PromotionError, "invalid base64"):
            decode_github_file(payload, git_blob_sha(raw))

    def test_base64_decoder_rejects_content_not_matching_pinned_git_blob(self):
        raw = b"abc"
        payload = {"type": "file", "encoding": "base64", "sha": git_blob_sha(raw),
                   "content": base64.b64encode(b"tampered").decode("ascii")}
        with self.assertRaisesRegex(PromotionError, "decoded source bytes"):
            decode_github_file(payload, git_blob_sha(raw))

    def test_destination_rejects_symlinked_parent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "repo"
            outside = Path(temp) / "outside"
            root.mkdir()
            outside.mkdir()
            (root / "promoted").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(PromotionError, "symlinked"):
                safe_destination(root, "promoted/godown/example/LICENSE")

    def test_receipt_rechecks_approved_blob_and_records_sha256(self):
        import hashlib
        raw = b"approved license\\n"
        manifest = approved_manifest(raw)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "promoted/godown/example/LICENSE"
            target.parent.mkdir(parents=True)
            target.write_bytes(raw)
            candidate = record_transfer(manifest, "123", "d" * 40, root)
            self.assertEqual(candidate["transfer_status"], "TRANSFERRED")
            self.assertEqual(candidate["transfer_file_sha256"][str(target.relative_to(root))],
                             hashlib.sha256(raw).hexdigest())

    def test_receipt_rejects_destination_with_wrong_blob_digest(self):
        raw = b"approved license\\n"
        manifest = approved_manifest(raw)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "promoted/godown/example/LICENSE"
            target.parent.mkdir(parents=True)
            target.write_bytes(b"tampered")
            with self.assertRaisesRegex(ReceiptError, "digest does not match"):
                record_transfer(manifest, "123", "d" * 40, root)


if __name__ == "__main__":
    unittest.main()
