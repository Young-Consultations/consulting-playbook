# Software Delivery Assessment Workbench — experimental v0.1
Status: **prior native synthetic baseline technically verified; summary and proposed check features require separate exact-head verification and human integration review. Commercial use remains subject to owner review.**

This standalone deterministic workbench reuses the existing $750 pilot hypothesis, catalog v0.1.0 / baseline software-delivery-pilot-2026-10. One bounded release, handoff or delayed-feature decision; at most five sanitized artifacts and three supported findings; five-hour consultant cap. No model, network, raw repository reads, credentials or automatic client conclusions. Existing templates and commercial terms govern.

The operator supplies a structured, explicitly reviewed evidence inventory. Three narrow criteria (acceptance trace, handoff ownership, terminal diagnostic) generate findings, strengths, limitations, and a two-week action plan. Conflicting and insufficient evidence do not imply findings. Multiple supplied records do not prove independent corroboration. Source independence, actual sanitization, recency and risk require human judgment; synthetic metadata is not client evidence.

The Dec 23, 2026 Arizona bounded Pi demonstration exercised the prior Workbench baseline and synthetic inventory, before the optional summary feature. Ten focused tests passed at that scope; representative CLI output was deterministic and invalid path held. The fixture has one supported gap, one narrow strength and one limitation, and one action linking the agreed outcome to observable verification in business days 1–3. No inference of root cause, commercial success or client acceptance.

Usage only within separately approved execution scope:
```sh
cd consulting/workbench
python3 -B -S -m unittest -v test_workbench
python3 -B -S workbench.py --intake-template
python3 -B -S workbench.py synthetic-inventory.json
python3 -B -S workbench.py --summary synthetic-inventory.json
python3 -B -S workbench.py --check synthetic-inventory.json
```
Use `--intake-template` to print a blank draft inventory template to stdout only (no file writes). The draft intentionally sets pending/unreviewed handling placeholders and empty decision/evidence source fields, so it cannot pass default, summary or check unchanged. Human operators must fill sanitized, approved values and complete handling review before any readiness check.

The prototype reads one bounded JSON file and prints an analyst-reviewable JSON report by default. The explicit `--summary INVENTORY.json` mode uses the same validated assessment, projecting draft status, as-of date, decision, supported findings with confidence and uncertainty, strengths, limitations, and the two-week actions with owners, timing, dependencies and verification. Evidence is referenced by artifact ID only; source paths, locators, inventory and handling metadata are not copied. Control characters in projected decision text are escaped. The summary is deterministic and remains a draft for human review, not a substitute for the separately retained full JSON report or a client or release acceptance. The operator still must sanitize decision text and all evidence; do not transfer customer data or treat output as release authority. The next useful test is an operator's review of an actual sanitized representative decision before client use. No adapter, workflow or catalog change is proposed.

The optional `--check INVENTORY.json` mode uses the same bounded input and assessor as the other modes. It emits no assessment report or input metadata. Eligible input returns exit 0 and exactly `WORKBENCH_CHECK_READY_NOT_ACCEPTANCE` on stdout. Ineligible input returns exit 2, no stdout, and exactly one line on stderr: `WORKBENCH_CHECK_HOLD CODE`.

| Code | Operator action |
| --- | --- |
| INPUT_UNAVAILABLE | Check that the intended local inventory exists and is readable. |
| INPUT_FORMAT_OR_LIMIT | Check UTF-8 JSON syntax, duplicate keys and the 65,536-byte cap. |
| VALIDATION_HOLD | Review the exact schema, field types, dates, bounds and evidence identities. |
| HANDLING_HOLD | Obtain or resolve actual authorized handling review and explicit eligibility restrictions; never bypass or fabricate review. |

Only the first failure in the existing validation order is classified. Invalid handling shapes/fields or dates are validation failures; explicit ineligible handling classification, purpose, review, destination or unresolved restrictions are handling failures. The mode does not echo filenames, supplied values or exception messages. Default JSON and summary reports and their generic invalid-input HOLD remain unchanged. Readiness is input eligibility under supplied data, not proof of actual authorization, sanitization, decision acceptance or integration; retain human review. No new dependencies, customer material or changes to commercial terms.
