import importlib.util
import pathlib
import unittest


MODULE_PATH = pathlib.Path(__file__).parents[1] / "scripts" / "snapshot_generator.py"
SPEC = importlib.util.spec_from_file_location("snapshot_generator", MODULE_PATH)
snapshot_generator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(snapshot_generator)


class SnapshotGeneratorTests(unittest.TestCase):
    def test_snapshot_groups_open_work_by_owner(self):
        rows = [
            {
                "issue_number": "1",
                "title": "critical",
                "priority": "P0",
                "suggested_owner": "alice",
                "needs_review": "false",
                "url": "https://example.test/1",
            },
            {
                "issue_number": "2",
                "title": "bug",
                "priority": "P1",
                "suggested_owner": "alice",
                "needs_review": "true",
                "url": "https://example.test/2",
            },
            {
                "issue_number": "3",
                "title": "docs",
                "priority": "P2",
                "suggested_owner": "",
                "needs_review": "true",
                "url": "https://example.test/3",
            },
        ]
        snapshot = snapshot_generator.generate_snapshot(rows)
        self.assertEqual(snapshot[0]["owner"], "alice")
        self.assertEqual(snapshot[0]["open_score"], 140)
        self.assertEqual(snapshot[0]["badge"], "P0_ATTENTION")
        self.assertEqual(snapshot[0]["manual_review_count"], 1)
        self.assertEqual(snapshot[1]["owner"], "UNASSIGNED")
        self.assertEqual(snapshot[1]["badge"], "OWNER_REVIEW")

    def test_empty_input_produces_empty_snapshot(self):
        self.assertEqual(snapshot_generator.generate_snapshot([]), [])

    def test_duplicate_issue_is_rejected(self):
        row = {
            "issue_number": "1",
            "title": "duplicate",
            "priority": "P3",
            "suggested_owner": "alice",
            "url": "https://example.test/1",
        }
        with self.assertRaisesRegex(ValueError, "duplicate issue_number"):
            snapshot_generator.generate_snapshot([row, row])

    def test_unknown_priority_is_rejected(self):
        row = {
            "issue_number": "1",
            "title": "unknown",
            "priority": "URGENT",
            "suggested_owner": "alice",
            "url": "https://example.test/1",
        }
        with self.assertRaisesRegex(ValueError, "unsupported priority"):
            snapshot_generator.generate_snapshot([row])


if __name__ == "__main__":
    unittest.main()
