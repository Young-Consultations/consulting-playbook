"""Representative source-only tests; no external effects."""
import copy
import json
from pathlib import Path
import unittest

from workbench import assess, _pairs


class WorkbenchTests(unittest.TestCase):
    def setUp(self):
        self.inventory = json.loads(Path(__file__).with_name("synthetic-inventory.json").read_text())

    def test_representative_decision(self):
        report = assess(self.inventory)
        self.assertEqual(report["status"], "DRAFT_FOR_HUMAN_REVIEW")
        self.assertEqual(len(report["findings"]), 1)
        f = report["findings"][0]
        self.assertEqual(f["criterion"], "acceptance_trace")
        self.assertEqual(f["root_cause"], "not established")
        self.assertEqual(f["evidence"][0]["artifact_id"], "E-001")
        self.assertEqual(report["strengths"][0]["criterion"], "handoff_owner")
        self.assertEqual(report["limitations"][0]["criterion"], "result_diagnostic")
        self.assertEqual(report["two_week_action_plan"][0]["finding_id"], f["id"])
        self.assertIn("Verification", report["delivery_map"][0]["step"])

    def test_gap_does_not_assert_absence(self):
        evidence = self.inventory["evidence"][0]
        evidence["observations"] = [
            {"criterion": criterion, "state": "gap", "locator": "Existing but deficient"}
            for criterion in ("acceptance_trace", "handoff_owner", "result_diagnostic")
        ]
        self.inventory["evidence"] = [evidence]
        report = assess(self.inventory)
        self.assertEqual(len(report["findings"]), 3)
        for finding in report["findings"]:
            self.assertIn("records a gap", finding["observation"])
            self.assertNotIn("missing", finding["observation"])
        self.assertIn("Create or correct", report["two_week_action_plan"][0]["action"])
        self.assertIn("Identify or clarify", report["two_week_action_plan"][1]["action"])

    def test_conflict_suppresses_finding(self):
        e = copy.deepcopy(self.inventory["evidence"][0])
        e["id"] = "E-004"
        e["observations"][0]["state"] = "present"
        self.inventory["evidence"].append(e)
        report = assess(self.inventory)
        self.assertEqual(report["findings"], [])
        self.assertTrue(report["limitations"][0]["reason"].startswith("conflicting"))

    def test_repeated_source_does_not_claim_corroboration_and_priority(self):
        e = copy.deepcopy(self.inventory["evidence"][0])
        e["id"] = "E-004"
        self.inventory["evidence"].append(e)
        self.inventory["evidence"][1]["observations"][0]["state"] = "gap"
        report = assess(self.inventory)
        self.assertEqual(report["findings"][0]["confidence"],
                         "multiple supplied records; independence not established")
        self.assertEqual(e["source"], self.inventory["evidence"][0]["source"])
        self.assertEqual(e["observations"][0]["locator"],
                         self.inventory["evidence"][0]["observations"][0]["locator"])
        self.assertEqual([a["priority"] for a in report["two_week_action_plan"]], [1, 2])

    def test_no_evidence_no_findings(self):
        self.inventory["evidence"] = []
        report = assess(self.inventory)
        self.assertEqual(report["findings"], [])
        self.assertEqual(len(report["limitations"]), 3)

    def test_caps_and_duplicate_identity(self):
        self.inventory["evidence"].append(copy.deepcopy(self.inventory["evidence"][0]))
        with self.assertRaises(ValueError):
            assess(self.inventory)
        self.inventory["evidence"] = [copy.deepcopy(self.inventory["evidence"][0]) for _ in range(6)]
        with self.assertRaises(ValueError):
            assess(self.inventory)

    def test_handling_unknown_or_expired_rejected(self):
        for key, bad in [("classification", "unknown"), ("review_decision", "pending"),
                         ("disposal_due", "2026-12-23"),
                         ("unresolved_restrictions", "pending")]:
            case = copy.deepcopy(self.inventory)
            case["evidence"][0]["handling"][key] = bad
            with self.subTest(key=key), self.assertRaises(ValueError):
                assess(case)

    def test_report_classification_not_downgraded(self):
        self.inventory["evidence"][0]["handling"]["classification"] = "sanitized"
        with self.assertRaises(ValueError):
            assess(self.inventory)

    def test_reordered_artifacts_same_findings(self):
        a = assess(self.inventory)
        self.inventory["evidence"].reverse()
        b = assess(self.inventory)
        self.assertEqual(a, b)

    def test_duplicate_json_fields_rejected(self):
        with self.assertRaises(ValueError):
            _pairs([("id", "E-001"), ("id", "E-002")])

    def test_wrong_catalog_rejected(self):
        self.inventory["catalog_version"] = "9.9.9"
        with self.assertRaises(ValueError):
            assess(self.inventory)


if __name__ == "__main__":
    unittest.main()
