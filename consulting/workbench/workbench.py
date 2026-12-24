"""Source-only experimental bounded assessment; human-reviewed input, not AI inference."""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from typing import Any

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


def handling(obj, as_of):
    exact(obj, HANDLING)
    for key in HANDLING:
        phrase(obj[key])
    # Scope is a local prototype; explicit human review is necessary but not proof
    # that content is truly sanitized or approved. No transfers are performed.
    if obj["classification"] not in ("synthetic", "sanitized"):
        raise ValueError("classification not eligible")
    if obj["purpose"] != "bounded-assessment" or obj["review_decision"] != "approved":
        raise ValueError("handling review not approved")
    if obj["destination"] != "authorized-workspace" or obj["unresolved_restrictions"] != "none":
        raise ValueError("handling restriction unresolved")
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


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _escape_text(value: Any) -> str:
    text = "" if value is None else str(value)
    return text.encode("unicode_escape").decode("ascii")


def _summary(report):
    lines = [
        "DRAFT_FOR_HUMAN_REVIEW",
        f"As of: {_escape_text(report['as_of'])}",
        f"Reviewed decision: {_escape_text(report['reviewed_decision'])}",
        "",
        "Supported findings:",
    ]
    if report["findings"]:
        for finding in report["findings"]:
            artifact_ids = ", ".join(finding["artifact_ids"])
            lines.extend([
                f"- {finding['id']}: {_escape_text(finding['name'])}",
                f"  Artifact IDs: {_escape_text(artifact_ids)}",
                f"  Uncertainty: {_escape_text(finding['confidence'])}",
            ])
    else:
        lines.append("- none")

    lines.extend(["", "Strengths:"])
    if report["strengths"]:
        for strength in report["strengths"]:
            lines.append(f"- {strength['id']}: {_escape_text(strength['reason'])}")
    else:
        lines.append("- none")

    lines.extend(["", "Limitations:"])
    if report["limitations"]:
        for limitation in report["limitations"]:
            lines.append(f"- {limitation['id']}: {_escape_text(limitation['reason'])}")
    else:
        lines.append("- none")

    lines.extend(["", "Prioritized actions:"])
    if report["two_week_action_plan"]:
        for action in report["two_week_action_plan"]:
            lines.extend([
                f"- {action['id']} (finding {action['finding_id']}, priority {action['priority']}): {_escape_text(action['name'])}",
                f"  Owner: {_escape_text(action['owner'])}",
                f"  Timing: {_escape_text(action['timing'])}",
                f"  Dependency: {_escape_text(action['depends_on'])}",
                f"  Verification: {_escape_text(action['verification'])}",
            ])
    else:
        lines.append("- none")

    return "\n".join(lines)


def main(argv):
    if len(argv) != 2:
        print("usage: python3 workbench.py INVENTORY.json", file=sys.stderr)
        return 2
    try:
        with open(argv[1], "rb") as handle:
            data = handle.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("inventory limit exceeded")
        outcome = assess(json.loads(data.decode("utf-8"), object_pairs_hook=_pairs))
    except (OSError, ValueError, TypeError, UnicodeError, RecursionError):
        # Do not echo potentially sensitive input or paths.
        print("HOLD: invalid or ineligible inventory; human review required", file=sys.stderr)
        return 2
    if summary_mode:
        print(_summary(outcome))
    else:
        print(json.dumps(outcome, indent=2, sort_keys=True, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
