# Software Delivery Assessment Workbench — experimental v0.1
Status: **native synthetic prototype technically verified; integration and commercial use subject to human review.**

This standalone deterministic workbench reuses the existing $750 pilot hypothesis, catalog v0.1.0 / baseline software-delivery-pilot-2026-10. One bounded release, handoff or delayed-feature decision; at most five sanitized artifacts and three supported findings; five-hour consultant cap. No model, network, raw repository reads, credentials or automatic client conclusions. Existing templates and commercial terms govern.

The operator supplies a structured, explicitly reviewed evidence inventory. Three narrow criteria (acceptance trace, handoff ownership, terminal diagnostic) generate findings, strengths, limitations, and a two-week action plan. Conflicting and insufficient evidence do not imply findings. Multiple supplied records do not prove independent corroboration. Source independence, actual sanitization, recency and risk require human judgment; synthetic metadata is not client evidence.

The Dec 23, 2026 Arizona bounded Pi demonstration exercised the exact program, test file and synthetic inventory bytes from this candidate. Ten focused tests passed; representative CLI output was deterministic and invalid path held. The fixture has one supported gap, one narrow strength and one limitation, and one action linking the agreed outcome to observable verification in business days 1–3. No inference of root cause, commercial success or client acceptance.

Usage only within separately approved execution scope:
```sh
cd consulting/workbench
python3 -B -S -m unittest -v test_workbench
python3 -B -S workbench.py synthetic-inventory.json
```
The prototype reads one bounded JSON file and prints an analyst-reviewable JSON report. Do not transfer customer data or treat output as release authority. The next useful test is an operator's review of an actual sanitized representative decision before client use. No adapter, workflow or catalog change is proposed.
