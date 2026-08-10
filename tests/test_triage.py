import importlib.util
import pathlib
import unittest
from unittest import mock


MODULE_PATH = pathlib.Path(__file__).parents[1] / "scripts" / "triage.py"
SPEC = importlib.util.spec_from_file_location("triage", MODULE_PATH)
triage = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(triage)


class TriageTests(unittest.TestCase):
    def test_priority_uses_exact_normalized_labels(self):
        self.assertEqual(triage.determine_priority([{"name": "Security"}]), "P0")
        self.assertEqual(triage.determine_priority([{"name": "regression"}]), "P1")
        self.assertEqual(triage.determine_priority([{"name": "enhancement"}]), "P2")
        self.assertEqual(triage.determine_priority([{"name": "highlight"}]), "P3")

    def test_codeowners_uses_last_matching_rule(self):
        rules = triage.parse_codeowners("* @general\nscripts/*.py @backend\n")
        owner = triage.suggest_owner_from_codeowners(rules, "Affected file: scripts/triage.py")
        self.assertEqual(owner, "backend")

    def test_existing_assignee_has_priority_over_codeowners(self):
        issue = {
            "assignees": [{"login": "assigned-user"}],
            "body": "scripts/triage.py",
        }
        result = triage.owner_suggestion(issue, [("scripts/*.py", ["backend"])])
        self.assertEqual(result, ("assigned-user", "existing_assignee", "HIGH"))

    def test_csv_formula_prefix_is_neutralized(self):
        self.assertEqual(triage.safe_csv_text("=HYPERLINK(\"x\")"), "'=HYPERLINK(\"x\")")
        self.assertEqual(triage.safe_csv_text("@SUM(A1:A2)"), "'@SUM(A1:A2)")
        self.assertEqual(triage.safe_csv_text("ordinary title"), "ordinary title")

    def test_pull_request_does_not_end_issue_pagination(self):
        first_page = [
            {"number": 1, "pull_request": {"url": "x"}},
            {"number": 2, "title": "issue"},
        ]
        second_page = [{"number": 3, "title": "later issue"}]
        with mock.patch.object(
            triage,
            "github_get_json",
            side_effect=[(first_page, {}), (second_page, {})],
        ):
            issues = triage.fetch_issues("owner", "repo", per_page=2, max_pages=3)
        self.assertEqual([issue["number"] for issue in issues], [2, 3])

    def test_rows_are_sorted_by_priority_and_number(self):
        issues = [
            {
                "number": 9,
                "title": "normal",
                "labels": [],
                "assignees": [],
                "updated_at": "2026-01-01T00:00:00Z",
                "html_url": "https://example.test/9",
            },
            {
                "number": 4,
                "title": "critical",
                "labels": [{"name": "P0"}],
                "assignees": [],
                "updated_at": "2026-01-01T00:00:00Z",
                "html_url": "https://example.test/4",
            },
        ]
        rows = triage.build_rows(issues, [])
        self.assertEqual([row["issue_number"] for row in rows], ["4", "9"])
        self.assertEqual(rows[0]["needs_review"], "true")


if __name__ == "__main__":
    unittest.main()
