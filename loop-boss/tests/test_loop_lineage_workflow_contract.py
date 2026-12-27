"""Static safety contract for the hosted Loop Lineage workflow.

These tests do not execute GitHub Actions or prove live synchronization.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "loop-lineage.yml"


class LoopLineageWorkflowContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKFLOW.read_text(encoding="utf-8")

    def test_workflow_follows_each_pr_parent_metadata(self):
        self.assertIn("function parentOf(item)", self.source)
        self.assertIn("const parentNumber = parentOf(cursor)", self.source)
        self.assertIn("const parent = byNumber.get(parentNumber)", self.source)

    def test_workflow_fails_closed_on_cycles_and_missing_parents(self):
        self.assertIn("Cycle detected in Parent-Loop ancestry", self.source)
        self.assertIn("Parent-Loop references missing PR", self.source)
        self.assertIn("Duplicate PR detected in ancestry", self.source)

    def test_workflow_writes_only_current_pr_comment(self):
        self.assertIn("issue_number: current.number", self.source)
        self.assertIn("Ancestor PR comments are never rewritten.", self.source)
        self.assertNotIn("for (const e of chain)", self.source)
        self.assertNotIn("issue_number: e.pr", self.source)
        self.assertNotIn("comment_id: old.commentId", self.source)

    def test_workflow_keeps_lifecycle_ledger_separate(self):
        self.assertIn("Mother #744", self.source)
        self.assertIn("append-only lifecycle snapshots", self.source)


if __name__ == "__main__":
    unittest.main()
