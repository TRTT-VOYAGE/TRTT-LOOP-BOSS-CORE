"""Offline regression tests for worker entrypoint and canonical repository paths."""
from pathlib import Path
import unittest

from scripts.dispatch_owned_forks import REGISTRY_PATH as DISPATCH_REGISTRY_PATH
from scripts.rollout_worker_receivers import (
    REGISTRY_PATH as ROLLOUT_REGISTRY_PATH,
    TEMPLATE_PATH as RECEIVER_TEMPLATE_PATH,
)
from scripts.promote_godown_resource import DEFAULT_MANIFEST, PromotionError, validate_candidate
from scripts.record_godown_transfer import DEFAULT_MANIFEST as RECEIPT_MANIFEST


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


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


if __name__ == "__main__":
    unittest.main()
