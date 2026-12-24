"""Representative source-only tests; no external effects."""
import copy
import json
import subprocess
import sys
import tempfile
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


    def _cli(self, content, summary=False):
        with tempfile.TemporaryDirectory() as scratch:
            inventory = Path(scratch) / "inventory.json"
            inventory.write_bytes(content if isinstance(content, bytes) else json.dumps(content).encode("utf-8"))
            program = Path(__file__).with_name("workbench.py")
            cmd = [sys.executable, "-B", "-S", str(program)]
            if summary:
                cmd.append("--summary")
            return subprocess.run(cmd + [str(inventory)], capture_output=True, timeout=10)

    def test_cli_summary_compact_deterministic_and_complete(self):
        default = self._cli(self.inventory)
        summary = self._cli(self.inventory, summary=True)
        self.assertEqual(default.returncode, 0, default.stderr)
        self.assertEqual(summary.returncode, 0, summary.stderr)
        self.assertEqual(default.stdout, (json.dumps(assess(self.inventory), indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("utf-8"))
        self.assertEqual(summary.stdout, self._cli(self.inventory, summary=True).stdout)
        self.assertLess(len(summary.stdout), len(default.stdout))
        body = summary.stdout.decode("utf-8")
        report = assess(self.inventory)
        for expected in ("DRAFT_FOR_HUMAN_REVIEW", self.inventory["as_of"], self.inventory["decision"],
                         "F-001", "E-001", "E-002", "E-003",
                         "handoff_owner", "result_diagnostic", "not established",
                         "effectiveness not established", "Pending owner review",
                         "No client or release acceptance"):
            self.assertIn(expected, body)
        for key in ("observation", "confidence", "uncertainty", "decision_impact"):
            self.assertIn(report["findings"][0][key], body)
        for key in ("finding_id", "action", "proposed_owner_role", "timing", "dependency", "verification"):
            self.assertIn(report["two_week_action_plan"][0][key], body)

    def test_cli_summary_conflict_and_unknown_remain_limitations(self):
        case = copy.deepcopy(self.inventory)
        present = copy.deepcopy(case["evidence"][0])
        present["id"] = "E-004"
        present["observations"][0]["state"] = "present"
        case["evidence"].append(present)
        case["evidence"][2]["observations"][0]["state"] = "unknown"
        summary = self._cli(case, summary=True)
        self.assertEqual(summary.returncode, 0, summary.stderr)
        body = summary.stdout.decode("utf-8")
        self.assertIn("conflicting evidence; resolve before drawing a finding", body)
        self.assertIn("insufficient reviewed evidence; no finding", body)
        self.assertIn("None supported within supplied evidence.", body)
        self.assertIn("None proposed within supplied evidence.", body)
        self.assertNotIn("F-001", body)

    def test_cli_summary_omits_metadata_and_escapes_controls(self):
        case = copy.deepcopy(self.inventory)
        case["handling"]["authorized_access"] = "SENTINEL_PRIVATE_HANDLING"
        case["evidence"][0]["source"] = "SENTINEL_PRIVATE_SOURCE_PATH"
        case["evidence"][0]["observations"][0]["locator"] = "SENTINEL_PRIVATE_ELIGIBLE_LOCATOR"
        case["evidence"][2]["observations"][0]["locator"] = "SENTINEL_PRIVATE_INELIGIBLE_LOCATOR"
        case["evidence"][0]["handling"]["authorized_access"] = "SENTINEL_PRIVATE_EVIDENCE_HANDLING"
        case["decision"] = "Review candidate\u202e\u2028end"
        summary = self._cli(case, summary=True)
        self.assertEqual(summary.returncode, 0, summary.stderr)
        body = summary.stdout.decode("utf-8")
        self.assertNotIn("SENTINEL_PRIVATE", body)
        self.assertNotIn("\u202e", body)
        self.assertNotIn("\u2028", body)
        self.assertIn(r"Review candidate\u202e\u2028end", body)
        self.assertIn("E-001", body)

    def test_cli_both_modes_fail_closed(self):
        ineligible = copy.deepcopy(self.inventory)
        ineligible["handling"]["review_decision"] = "pending"
        for content in (b"not JSON", b"{" + b" " * 65536, ineligible):
            for summary_mode in (False, True):
                with self.subTest(case=type(content).__name__, summary=summary_mode):
                    result = self._cli(content, summary=summary_mode)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b"")
                    self.assertEqual(result.stderr, b"HOLD: invalid or ineligible inventory; human review required\n")


if __name__ == "__main__":
    unittest.main()
