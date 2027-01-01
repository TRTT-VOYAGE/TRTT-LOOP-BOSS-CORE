"""Regression tests for the permanent Mother Task Pool validator."""

import json
import tempfile
import unittest
from pathlib import Path

from validate_task_pool import EVENTS_PATH, OVERLAY_PATH, POOL_PATH, canonical_hash, validate


class MotherTaskPoolValidatorTests(unittest.TestCase):
    def setUp(self):
        self.pool = json.loads(POOL_PATH.read_text(encoding="utf-8"))
        self.events = EVENTS_PATH.read_text(encoding="utf-8")

    def run_with(self, pool, events=None, overlay=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pool_path = root / "task-pool.json"
            events_path = root / "events.jsonl"
            overlay_path = root / "event-integrity-overlay.json"
            pool_path.write_text(json.dumps(pool), encoding="utf-8")
            events_path.write_text(self.events if events is None else events, encoding="utf-8")
            overlay_value = json.loads(OVERLAY_PATH.read_text(encoding="utf-8")) if overlay is None else overlay
            overlay_path.write_text(json.dumps(overlay_value), encoding="utf-8")
            return validate(pool_path, events_path, overlay_path)

    def effective_head(self):
        overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
        previous_effective = None
        for line in self.events.splitlines():
            event = json.loads(line)
            sequence = str(event["sequence"])
            if sequence in overlay.get("privacy_redactions", {}):
                effective = event["event_hash"]
            elif sequence in overlay.get("records", {}):
                effective_event = dict(event)
                effective_event["previous_event_hash"] = previous_effective
                effective = canonical_hash(effective_event)
            else:
                effective = canonical_hash(event)
            previous_effective = effective
        return previous_effective

    def test_current_registry_and_event_chain_pass(self):
        self.assertEqual(validate(), [])

    def test_schema_rejects_unknown_root_property(self):
        pool = json.loads(json.dumps(self.pool))
        pool["unexpected"] = True
        self.assertTrue(any("additional property is not allowed" in item for item in self.run_with(pool)))

    def test_schema_rejects_duplicate_target_repository(self):
        pool = json.loads(json.dumps(self.pool))
        pool["target_repositories"].append(pool["target_repositories"][0])
        self.assertTrue(any("uniqueItems" in item for item in self.run_with(pool)))

    def test_schema_rejects_unknown_task_property(self):
        pool = json.loads(json.dumps(self.pool))
        pool["tasks"][0]["unexpected"] = True
        self.assertTrue(any("additional property is not allowed" in item for item in self.run_with(pool)))

    def test_snapshot_task_status_counts_must_match_registry(self):
        pool = json.loads(json.dumps(self.pool))
        pool["execution_control"]["current_snapshot"]["task_status_counts"]["DONE"] = 35
        self.assertTrue(any("task_status_counts does not match" in item for item in self.run_with(pool)))

    def test_snapshot_event_count_must_match_log(self):
        pool = json.loads(json.dumps(self.pool))
        pool["execution_control"]["current_snapshot"]["event_records"] = 102
        self.assertTrue(any("event_records does not match" in item for item in self.run_with(pool)))

    def test_spider_web_execution_mode_is_draft_only(self):
        pool = json.loads(json.dumps(self.pool))
        pool["execution_control"]["assistant_pr_mode"] = "READY"
        self.assertTrue(any("assistant_pr_mode" in item for item in self.run_with(pool)))
        pool = json.loads(json.dumps(self.pool))
        pool["execution_control"]["assistant_may_merge"] = True
        self.assertTrue(any("assistant_may_merge" in item for item in self.run_with(pool)))

    def test_duplicate_task_id_is_rejected(self):
        pool = json.loads(json.dumps(self.pool))
        pool["tasks"].append(json.loads(json.dumps(pool["tasks"][0])))
        self.assertTrue(any("duplicate task_id" in item for item in self.run_with(pool)))

    def test_missing_dependency_is_rejected(self):
        pool = json.loads(json.dumps(self.pool))
        pool["tasks"][1]["depends_on"] = ["DKLP-9999"]
        self.assertTrue(any("missing dependency" in item for item in self.run_with(pool)))

    def test_dependency_cycle_is_rejected(self):
        pool = json.loads(json.dumps(self.pool))
        pool["tasks"][0]["depends_on"] = ["DKLP-0002"]
        self.assertTrue(any("dependency cycle" in item for item in self.run_with(pool)))

    def test_mother_merge_policy_cannot_be_disabled(self):
        pool = json.loads(json.dumps(self.pool))
        pool["mother_pr_policy"]["never_merge"] = False
        self.assertTrue(any("never_merge=true" in item for item in self.run_with(pool)))

    def test_overlay_rejects_changed_source_payload(self):
        lines = self.events.splitlines()
        event = json.loads(lines[96])
        event["status"] = "ALTERED"
        lines[96] = json.dumps(event, separators=(",", ":"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pool_path = root / "task-pool.json"
            events_path = root / "events.jsonl"
            pool_path.write_text(json.dumps(self.pool), encoding="utf-8")
            events_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            self.assertTrue(any("immutable source payload differs" in item for item in validate(pool_path, events_path)))


    def test_append_only_event_uses_effective_chain_head(self):
        event = {
            "sequence": 104,
            "event_id": "DKLP-EVT-000104",
            "chain_id": "DKLP-20261224-001",
            "task_id": None,
            "event_type": "TEST_APPENDABILITY",
            "status": "RECORDED",
            "recorded_at": "2026-12-27",
            "previous_event_hash": self.effective_head(),
            "repository": "TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE",
            "pr_url": "https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682",
            "truth_boundary": "Regression test only; no production event is appended."
        }
        event["event_hash"] = canonical_hash(event)
        events = self.events + json.dumps(event, separators=(",", ":"), ensure_ascii=False) + "\n"
        pool = json.loads(json.dumps(self.pool))
        pool["execution_control"]["current_snapshot"]["event_records"] += 1
        self.assertEqual(self.run_with(pool, events), [])

    def test_overlay_manifest_tampering_is_rejected(self):
        overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
        overlay["records"]["97"]["source_payload"]["status"] = "ALTERED"
        self.assertTrue(any("immutable source payload differs" in item for item in self.run_with(self.pool, overlay=overlay)))

    def test_missing_overlay_record_is_rejected(self):
        overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
        del overlay["records"]["97"]
        self.assertTrue(any("event hash mismatch" in item for item in self.run_with(self.pool, overlay=overlay)))

    def test_malformed_dependency_does_not_crash_validator(self):
        pool = json.loads(json.dumps(self.pool))
        pool["tasks"][1]["depends_on"] = None
        self.assertTrue(any("depends_on must be an array" in item for item in self.run_with(pool)))


    def test_broken_effective_previous_hash_link_is_rejected(self):
        lines = self.events.splitlines()
        event = json.loads(lines[97])
        event["previous_event_hash"] = "BROKEN_PREVIOUS_HASH"
        lines[97] = json.dumps(event, separators=(",", ":"), ensure_ascii=False)
        overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8"))
        overlay["records"]["98"]["source_payload"]["previous_event_hash"] = "BROKEN_PREVIOUS_HASH"
        errors = self.run_with(self.pool, "\n".join(lines) + "\n", overlay)
        self.assertTrue(any("source previous hash mismatch" in item for item in errors))

    def test_tampered_event_is_rejected(self):
        event = json.loads(self.events.splitlines()[0])
        event["status"] = "DONE"
        tampered = json.dumps(event) + "\n" + self.events.splitlines()[1] + "\n"
        self.assertTrue(any("event hash mismatch" in item for item in self.run_with(self.pool, tampered)))

    def test_privacy_redaction_tombstone_rejects_restored_private_values(self):
        lines = self.events.splitlines()
        event = json.loads(lines[26])
        event["private_repositories"][0] = "UNREDACTED_VALUE"
        lines[26] = json.dumps(event, separators=(",", ":"))
        errors = self.run_with(self.pool, "\n".join(lines) + "\n")
        self.assertTrue(any("privacy redaction payload mismatch" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
