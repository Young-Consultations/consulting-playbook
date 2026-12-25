"""Source-only experimental bounded assessment; human-reviewed input, not AI inference."""
from __future__ import annotations

import json
import re
import sys
from datetime import date

VERSION = "0.1.0"
BASELINE = "software-delivery-pilot-2026-10"
MAX_BYTES = 65536
CRITERIA = {
    "acceptance_trace": {
        "name": "Acceptance criteria to evidence trace",
        "priority": 1, "step": "Verification → decision",
        "observation": "Reviewed evidence records a gap in the acceptance-to-result trace.",
        "impact": "Decision readiness may be overstated; actual impact not measured.",
        "action": "Create or correct a trace from intended outcome to observable verification.",
        "verification": "Decision owner reviews a trace linking each agreed criterion to a result.",
        "timing": "Business days 1–3", "owner": "Decision owner",
    },
    "handoff_owner": {
        "name": "Accountable integration handoff",
        "priority": 2, "step": "Work → integration handoff",
        "observation": "Reviewed evidence records a gap in accountable handoff ownership.",
        "impact": "Handoff ambiguity may delay the decision; actual delay not established.",
        "action": "Identify or clarify the accountable handoff owner and confirm handoff conditions.",
        "verification": "Both handoff parties acknowledge owner, input, output and completion condition.",
        "timing": "Business days 4–6", "owner": "Delivery lead",
    },
    "result_diagnostic": {
        "name": "Terminal result diagnostic",
        "priority": 3, "step": "Verification → terminal result",
        "observation": "Reviewed evidence records a gap in terminal-result diagnostics.",
        "impact": "Failure recovery may require extra manual investigation; effort not measured.",
        "action": "Document one sanitized result/failure example and a bounded recovery decision.",
        "verification": "Owner can distinguish terminal success, failure and unknown in the example without guessing.",
        "timing": "Business days 7–10", "owner": "Verification lead",
    },
}
HANDLING = {
    "classification", "purpose", "reviewer_role", "review_decision", "review_date",
    "destination", "authorized_access", "retention_owner_role", "disposal_due",
    "redaction", "attribution", "unresolved_restrictions",
}
TOP = {"catalog_version", "catalog_baseline", "decision_type", "decision", "decision_owner_role",
       "intended_action", "as_of", "handling", "evidence"}
EVIDENCE = {"id", "source", "collection_date", "owner_role", "handling", "reliability",
            "validation", "limitations", "observations"}
OBS = {"criterion", "state", "locator"}


def intake_template():
    evidence_handling = {
        "classification": "unknown",
        "purpose": "",
        "reviewer_role": "",
        "review_decision": "pending",
        "review_date": "",
        "destination": "",
        "authorized_access": "",
        "retention_owner_role": "",
        "disposal_due": "",
        "redaction": "",
        "attribution": "",
        "unresolved_restrictions": "pending",
    }
    return {
        "catalog_version": VERSION,
        "catalog_baseline": BASELINE,
        "decision_type": "",
        "decision": "",
        "decision_owner_role": "",
        "intended_action": "",
        "as_of": "",
        "handling": dict(evidence_handling),
        "evidence": [{
            "id": "E-001",
            "source": "",
            "collection_date": "",
            "owner_role": "",
            "handling": evidence_handling,
            "reliability": "low",
            "validation": "unreviewed",
            "limitations": "",
            "observations": [],
        }],
    }


def exact(obj, keys):
    if not isinstance(obj, dict) or set(obj) != keys:
        raise ValueError("unexpected or missing fields")


def phrase(value, max_len=200):
    if (not isinstance(value, str) or not value.strip() or len(value) > max_len
            or any(ord(c) < 32 for c in value)):
        raise ValueError("invalid bounded text")
    return value


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("invalid date")
    return date.fromisoformat(value)


class _HandlingHold(ValueError):
    """Explicit eligibility predicate failed; never expose its message in check mode."""


def handling(obj, as_of):
    exact(obj, HANDLING)
    for key in HANDLING:
        phrase(obj[key])
    # Scope is a local prototype; explicit human review is necessary but not proof
    # that content is truly sanitized or approved. No transfers are performed.
    if obj["classification"] not in ("synthetic", "sanitized"):
        raise _HandlingHold("classification not eligible")
    if obj["purpose"] != "bounded-assessment" or obj["review_decision"] != "approved":
        raise _HandlingHold("handling review not approved")
    if obj["destination"] != "authorized-workspace" or obj["unresolved_restrictions"] != "none":
        raise _HandlingHold("handling restriction unresolved")
    if day(obj["review_date"]) > as_of or day(obj["disposal_due"]) < as_of:
        raise ValueError("handling record outside valid dates")


def assess(inventory):
    exact(inventory, TOP)
    if inventory["catalog_version"] != VERSION or inventory["catalog_baseline"] != BASELINE:
        raise ValueError("unsupported pilot baseline")
    if inventory["decision_type"] not in ("delayed-feature", "integration-handoff", "release-decision"):
        raise ValueError("one supported decision type required")
    for key in ("decision", "decision_owner_role", "intended_action"):
        phrase(inventory[key])
    as_of = day(inventory["as_of"])
    handling(inventory["handling"], as_of)
    artifacts = inventory["evidence"]
    if not isinstance(artifacts, list) or len(artifacts) > 5:
        raise ValueError("pilot evidence limit exceeded")
    observed = {key: [] for key in CRITERIA}
    ids = set()
    for e in artifacts:
        exact(e, EVIDENCE)
        if not isinstance(e["id"], str) or not re.fullmatch(r"E-[0-9]{3}", e["id"]) or e["id"] in ids:
            raise ValueError("invalid or duplicate evidence identity")
        ids.add(e["id"])
        for key in ("source", "owner_role", "limitations"):
            phrase(e[key])
        if day(e["collection_date"]) > as_of:
            raise ValueError("future artifact collection date")
        handling(e["handling"], as_of)
        if day(e["handling"]["review_date"]) < day(e["collection_date"]):
            raise ValueError("artifact review predates collection")
        if inventory["handling"]["classification"] == "synthetic" and e["handling"]["classification"] != "synthetic":
            raise ValueError("report classification cannot be synthetic for sanitized evidence")
        if e["reliability"] not in ("high", "medium", "low") or e["validation"] not in ("reviewed", "unreviewed"):
            raise ValueError("invalid evidence validation")
        if not isinstance(e["observations"], list) or len(e["observations"]) > len(CRITERIA):
            raise ValueError("observation limit exceeded")
        seen = set()
        for obs in e["observations"]:
            exact(obs, OBS)
            criterion = obs["criterion"]
            if not isinstance(criterion, str) or criterion not in CRITERIA or criterion in seen:
                raise ValueError("unknown or duplicate criterion")
            seen.add(criterion)
            if obs["state"] not in ("gap", "present", "unknown"):
                raise ValueError("invalid observation")
            phrase(obs["locator"])
            observed[criterion].append({
                "id": e["id"], "locator": obs["locator"], "state": obs["state"],
                "eligible": e["reliability"] == "high" and e["validation"] == "reviewed",
            })
    findings, limitations, actions, strengths, delivery_map = [], [], [], [], []
    for criterion, rule in CRITERIA.items():
        records = sorted(observed[criterion], key=lambda row: row["id"])
        gap = [r for r in records if r["state"] == "gap" and r["eligible"]]
        present = [r for r in records if r["state"] == "present" and r["eligible"]]
        states = {r["state"] for r in records}
        ref = lambda r: {"artifact_id": r["id"], "locator": r["locator"]}
        if {"gap", "present"} <= states:
            disposition = "conflicting evidence; resolve before drawing a finding"
        elif gap:
            disposition = "supported gap within supplied evidence"
            finding_id = f"F-{len(findings) + 1:03d}"
            findings.append({
                "id": finding_id, "criterion": criterion, "title": rule["name"],
                "priority": rule["priority"], "observation": rule["observation"],
                "evidence": [ref(r) for r in gap],
                "confidence": ("multiple supplied records; independence not established"
                               if len(gap) > 1 else "single reviewed record"),
                "uncertainty": "Coverage and recency require human judgment; alternative explanations not resolved.",
                "root_cause": "not established",
                "decision_impact": rule["impact"],
            })
            actions.append({
                "finding_id": finding_id, "priority": rule["priority"],
                "action": rule["action"], "proposed_owner_role": rule["owner"],
                "timing": rule["timing"], "dependency": "Owner confirms finding and accepts action.",
                "verification": rule["verification"],
            })
        elif present:
            disposition = "reviewed evidence records capability present; effectiveness not established"
            strengths.append({"criterion": criterion, "evidence": [ref(r) for r in present]})
        else:
            disposition = "insufficient reviewed evidence; no finding"
        if disposition.startswith(("conflicting", "insufficient")):
            limitations.append({"criterion": criterion, "reason": disposition, "references": [ref(r) for r in records]})
        delivery_map.append({"step": rule["step"], "criterion": criterion,
                             "disposition": disposition, "references": [ref(r) for r in records]})
    return {
        "status": "DRAFT_FOR_HUMAN_REVIEW",
        "catalog_version": VERSION, "catalog_baseline": BASELINE, "as_of": inventory["as_of"],
        "handling": inventory["handling"],
        "decision": {key: inventory[key] for key in ("decision_type", "decision", "decision_owner_role", "intended_action")},
        "scope": "One bounded decision; at most five artifacts and three findings. No maturity scoring.",
        "evidence_inventory": sorted(artifacts, key=lambda e: e["id"]),
        "delivery_map": delivery_map, "strengths": strengths, "findings": findings,
        "limitations": limitations, "two_week_action_plan": actions,
        "readout": "Pending owner review; confirm scope, evidence, action owners, dates and decision.",
        "commercial_terms": "Existing $750 price hypothesis; five-hour consultant cap. No booking or market-validation claim.",
    }


def _single_line(value):
    # Escape controls (including bidi and Unicode line separators) so reviewed
    # user text cannot inject terminal formatting or additional summary lines.
    return "".join(
        "\\\\" if ch == "\\" else ch if ch.isprintable() else ascii(ch)[1:-1]
        for ch in value
    )


def _summary(report):
    """Project the already-validated report; never copy raw evidence metadata."""
    lines = []

    def field(label, value):
        lines.append(label + ": " + _single_line(value))

    def ids(refs):
        return ", ".join(ref["artifact_id"] for ref in refs) or "none"

    field("Status", report["status"])
    field("As of", report["as_of"])
    decision = report["decision"]
    field("Decision type", decision["decision_type"])
    field("Decision", decision["decision"])
    field("Decision owner role", decision["decision_owner_role"])
    field("Intended action", decision["intended_action"])

    lines.extend(("", "Findings"))
    if not report["findings"]:
        lines.append("None supported within supplied evidence.")
    for finding in report["findings"]:
        field("Finding", finding["id"] + " (priority " + str(finding["priority"]) + ") " + finding["title"])
        field("Criterion", finding["criterion"])
        field("Observation", finding["observation"])
        field("Evidence IDs", ids(finding["evidence"]))
        field("Confidence", finding["confidence"])
        field("Uncertainty", finding["uncertainty"])
        field("Root cause", finding["root_cause"])
        field("Decision impact", finding["decision_impact"])

    lines.extend(("", "Strengths"))
    if not report["strengths"]:
        lines.append("None supported within supplied evidence.")
    for strength in report["strengths"]:
        field("Criterion", strength["criterion"])
        field("Evidence IDs", ids(strength["evidence"]))
        lines.append("Reviewed evidence records capability present; effectiveness not established.")

    lines.extend(("", "Limitations"))
    if not report["limitations"]:
        lines.append("None recorded within supplied evidence.")
    for limitation in report["limitations"]:
        field("Criterion", limitation["criterion"])
        field("Reason", limitation["reason"])
        field("Evidence IDs", ids(limitation["references"]))

    lines.extend(("", "Two-week action plan"))
    if not report["two_week_action_plan"]:
        lines.append("None proposed within supplied evidence.")
    for action in report["two_week_action_plan"]:
        field("Finding", action["finding_id"] + " (priority " + str(action["priority"]) + ")")
        field("Action", action["action"])
        field("Proposed owner role", action["proposed_owner_role"])
        field("Timing", action["timing"])
        field("Dependency", action["dependency"])
        field("Verification", action["verification"])

    lines.append("")
    field("Readout", report["readout"])
    lines.append("Review only; preserve full JSON separately. No client or release acceptance.")
    return "\n".join(lines)


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _cli_hold(mode, code):
    if mode == "check":
        print("WORKBENCH_CHECK_HOLD " + code, file=sys.stderr)
    else:
        # Preserve the original public failure output; no input details.
        print("HOLD: invalid or ineligible inventory; human review required", file=sys.stderr)
    return 2


def main(argv):
    if len(argv) == 2 and argv[1] == "--intake-template":
        print(json.dumps(intake_template(), indent=2, sort_keys=True, ensure_ascii=True))
        return 0
    if len(argv) > 1 and argv[1] == "--intake-template":
        return 2
    if len(argv) == 2 and argv[1] not in ("--summary", "--check"):
        mode, inventory_path = "json", argv[1]
    elif len(argv) == 3 and argv[1] in ("--summary", "--check"):
        mode, inventory_path = argv[1][2:], argv[2]
    else:
        print("usage: python3 workbench.py [--summary|--check] INVENTORY.json", file=sys.stderr)
        return 2
    try:
        with open(inventory_path, "rb") as handle:
            data = handle.read(MAX_BYTES + 1)
    except (OSError, ValueError):
        return _cli_hold(mode, "INPUT_UNAVAILABLE")
    if len(data) > MAX_BYTES:
        return _cli_hold(mode, "INPUT_FORMAT_OR_LIMIT")
    try:
        inventory = json.loads(data.decode("utf-8"), object_pairs_hook=_pairs)
    except (ValueError, TypeError, UnicodeError, RecursionError):
        return _cli_hold(mode, "INPUT_FORMAT_OR_LIMIT")
    try:
        outcome = assess(inventory)
    except _HandlingHold:
        return _cli_hold(mode, "HANDLING_HOLD")
    except (OSError, ValueError, TypeError, UnicodeError, RecursionError):
        return _cli_hold(mode, "VALIDATION_HOLD")
    if mode == "check":
        print("WORKBENCH_CHECK_READY_NOT_ACCEPTANCE")
    else:
        print(_summary(outcome) if mode == "summary" else json.dumps(outcome, indent=2, sort_keys=True, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
