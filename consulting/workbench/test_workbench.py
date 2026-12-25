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


    def _cli(self, content, summary=False, check=False):
        with tempfile.TemporaryDirectory() as scratch:
            inventory = Path(scratch) / "SENTINEL_PRIVATE_FILENAME.json"
            if content == "directory":
                inventory.mkdir()
            elif content is not None:
                inventory.write_bytes(content if isinstance(content, bytes) else json.dumps(content).encode("utf-8"))
            program = Path(__file__).with_name("workbench.py")
            cmd = [sys.executable, "-B", "-S", str(program)]
            if check:
                cmd.append("--check")
            elif summary:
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

    def _assert_check(self, content, code=None):
        result = self._cli(content, check=True)
        if code is None:
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, b"WORKBENCH_CHECK_READY_NOT_ACCEPTANCE\n")
            self.assertEqual(result.stderr, b"")
        else:
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertEqual(result.stderr, ("WORKBENCH_CHECK_HOLD " + code + "\n").encode("ascii"))
        self.assertNotIn(b"SENTINEL_PRIVATE", result.stdout + result.stderr)

    def test_cli_check_ready_does_not_emit_evidence(self):
        case = copy.deepcopy(self.inventory)
        case["decision"] = "SENTINEL_PRIVATE_DECISION"
        case["evidence"][0]["source"] = "SENTINEL_PRIVATE_SOURCE"
        self._assert_check(case)

    def test_cli_check_explicit_handling_eligibility(self):
        for level in ("report", "artifact"):
            for field, value in (("classification", "SENTINEL_PRIVATE_CLASSIFICATION"),
                                 ("purpose", "wrong-purpose"),
                                 ("review_decision", "pending"),
                                 ("destination", "wrong-destination"),
                                 ("unresolved_restrictions", "pending")):
                with self.subTest(level=level, field=field):
                    case = copy.deepcopy(self.inventory)
                    item = case if level == "report" else case["evidence"][0]
                    item["handling"][field] = value
                    self._assert_check(case, "HANDLING_HOLD")

    def test_cli_check_unavailable_and_format(self):
        for content in (None, "directory"):
            with self.subTest(content=content):
                self._assert_check(content, "INPUT_UNAVAILABLE")
        for name, content in (("malformed", b"{SENTINEL_PRIVATE"),
                              ("duplicate", b'{"a":1,"a":2}'),
                              ("encoding", b"\xff"),
                              ("over-limit", b" " * 65537)):
            with self.subTest(name=name):
                self._assert_check(content, "INPUT_FORMAT_OR_LIMIT")

    def test_cli_check_schema_and_handling_dates(self):
        for name, mutation in (
            ("extra-field", lambda c: c.update({"SENTINEL_PRIVATE_EXTRA": True})),
            ("missing-handling-key", lambda c: c["handling"].pop("purpose")),
            ("malformed-field", lambda c: c["handling"].update({"authorized_access": 7})),
            ("bad-date", lambda c: c["handling"].update({"review_date": "invalid-date"})),
            ("future-review", lambda c: c["handling"].update({"review_date": "2026-12-25"})),
            ("expired-disposal", lambda c: c["evidence"][0]["handling"].update({"disposal_due": "2026-12-23"})),
            ("review-before-collection", lambda c: c["evidence"][0]["handling"].update({"review_date": "2026-12-23"})),
        ):
            with self.subTest(name=name):
                case = copy.deepcopy(self.inventory)
                mutation(case)
                self._assert_check(case, "VALIDATION_HOLD")

    def test_cli_check_first_fault_order(self):
        for name, mutation, code in (
            ("shape-before-eligibility",
             lambda c: (c.update({"extra": True}), c["handling"].update({"review_decision": "pending"})),
             "VALIDATION_HOLD"),
            ("report-before-artifact",
             lambda c: (c["handling"].update({"review_decision": "pending"}),
                        c["evidence"][0]["handling"].update({"review_date": "bad-date"})),
             "HANDLING_HOLD"),
            ("eligibility-before-date",
             lambda c: c["handling"].update({"review_decision": "pending", "review_date": "bad-date"}),
             "HANDLING_HOLD"),
            ("field-type-before-eligibility",
             lambda c: c["handling"].update({"review_decision": "pending", "authorized_access": 7}),
             "VALIDATION_HOLD"),
        ):
            with self.subTest(name=name):
                case = copy.deepcopy(self.inventory)
                mutation(case)
                self._assert_check(case, code)

    def test_cli_legacy_failure_outputs_still_generic(self):
        pending = copy.deepcopy(self.inventory)
        pending["evidence"][0]["handling"]["review_decision"] = "pending"
        invalid_date = copy.deepcopy(self.inventory)
        invalid_date["handling"]["review_date"] = "bad-date"
        for name, content in (("missing", None), ("duplicate", b'{"a":1,"a":2}'),
                              ("pending", pending), ("invalid-date", invalid_date)):
            for summary in (False, True):
                with self.subTest(name=name, summary=summary):
                    result = self._cli(content, summary=summary)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b"")
                    self.assertEqual(result.stderr, b"HOLD: invalid or ineligible inventory; human review required\n")

    def test_cli_intake_template_stdout_and_shape(self):
        result = subprocess.run(
            [sys.executable, "-B", "-S", "workbench.py", "--intake-template"],
            check=False,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, b"")
        self.assertLess(len(result.stdout), 65536)
        self.assertTrue(result.stdout.endswith(b"\n"))
        self.assertEqual(result.stdout.decode("ascii").encode("ascii"), result.stdout)

        rendered = result.stdout.decode("ascii")
        parsed = json.loads(rendered)
        self.assertEqual(
            rendered,
            json.dumps(parsed, indent=2, sort_keys=True, ensure_ascii=True) + "\n",
        )

        self.assertEqual(parsed["catalog_version"], self.inventory["catalog_version"])
        self.assertEqual(parsed["catalog_baseline"], self.inventory["catalog_baseline"])
        for key in ("decision_type", "decision", "decision_owner_role", "intended_action", "as_of"):
            self.assertEqual(parsed[key], "")

        handling_keys = set(self.inventory["handling"])
        self.assertEqual(set(parsed["handling"]), handling_keys)
        self.assertEqual(set(parsed["evidence"][0]["handling"]), handling_keys)
        self.assertEqual(parsed["handling"]["classification"], "unknown")
        self.assertEqual(parsed["handling"]["review_decision"], "pending")
        self.assertEqual(parsed["handling"]["unresolved_restrictions"], "pending")
        for key in handling_keys - {"classification", "review_decision", "unresolved_restrictions"}:
            self.assertEqual(parsed["handling"][key], "")

        evidence = parsed["evidence"]
        self.assertIsInstance(evidence, list)
        self.assertEqual(len(evidence), 1)
        row = evidence[0]
        self.assertEqual(set(row), set(self.inventory["evidence"][0]))
        self.assertEqual(row["id"], "E-001")
        self.assertEqual(row["source"], "")
        self.assertEqual(row["collection_date"], "")
        self.assertEqual(row["owner_role"], "")
        self.assertEqual(row["reliability"], "low")
        self.assertEqual(row["validation"], "unreviewed")
        self.assertEqual(row["limitations"], "")
        self.assertEqual(row["observations"], [])

    def test_cli_intake_template_is_deterministic_and_ineligible(self):
        first = subprocess.run(
            [sys.executable, "-B", "-S", "workbench.py", "--intake-template"],
            check=False,
            capture_output=True,
        )
        second = subprocess.run(
            [sys.executable, "-B", "-S", "workbench.py", "--intake-template"],
            check=False,
            capture_output=True,
        )
        self.assertEqual(first.stdout, second.stdout)

        with tempfile.TemporaryDirectory() as tempdir:
            path = Path(tempdir) / "template.json"
            path.write_bytes(first.stdout)
            for args in ([path], ["--summary", path], ["--check", path]):
                result = subprocess.run(
                    [sys.executable, "-B", "-S", "workbench.py", *map(str, args)],
                    check=False,
                    capture_output=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")

    def test_cli_intake_template_rejects_extra_arg_and_does_not_touch_file(self):
        with tempfile.TemporaryDirectory() as tempdir:
            path = Path(tempdir) / "keep.json"
            original = b'{"unchanged":true}\n'
            path.write_bytes(original)
            result = subprocess.run(
                [sys.executable, "-B", "-S", "workbench.py", "--intake-template", str(path)],
                check=False,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertEqual(result.stderr, b"")
            self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
