# Case Study: All tests green, intent still held

## Problem
How can leaders know whether an AI-generated change satisfies the original request instead of merely passing CI?

## Context
Internal two-target AI-SDLC proof, not a paying-client engagement or independent Slugger product completion. The V5.1.2 adapter delivered a one-file README correction as a fresh owner-approved REAL task. Previous verify-only attempts were not replayed.

## Original assumption
A narrow documentation change with green validation, authenticated receipt and CI is a useful technical delivery. That evidence does not prove semantic accuracy.

## Defect or discovery
The request required distinct claims for offline conformance, live verify-only evidence, release identities, publication readiness and REAL implementation. Review found the managed draft conflated those roles, replaced the compatibility source identifier and misattributed REAL evidence to the verify-only issue.

## Evidence
- [Fresh verify-only #185](https://github.com/Young-Consultations/portfolio-tasks/issues/185#issuecomment-8009047122), receiver-validated execution status `verified`, no branch or PR.
- [REAL task #186](https://github.com/Young-Consultations/portfolio-tasks/issues/186), [canonical source result](https://github.com/Young-Consultations/portfolio-tasks/issues/186#issuecomment-8011166009) and [managed draft #122](https://github.com/Young-Consultations/slugger/pull/122).
- [Technical success and content hold](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8011376986).
- [Independent correction #123](https://github.com/Young-Consultations/slugger/pull/123) and [five-check qualification](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8012300627).
- [Owner program acceptance, unmerged drafts](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8012446794).

## Root cause and decision
The content did not agree with the source evidence. Exact model reasoning is unknown. Technical verification did not assert every natural-language fact. Owner accepted program demonstration, not integration of the original draft. Preserve original delivery and separate correction.

## Resolution and outcome
Independent correction separated the evidence roles and retained the fixture-source identity; its separate draft passed existing CI. Neither draft merged. No second paid model invocation or replay.

## Metrics (December 23, 2026)
| Metric | Observed |
| --- | --- |
| Verify-only #185 | 6/6 approved jobs passed |
| REAL #186 | 11/11 approved jobs passed; one managed README-only draft |
| Material content mismatches at review | 3 |
| Independent correction | 5/5 approved jobs passed; no new model |
| Merges / deployments of these drafts | 0 |
Model log reported 22,315 tokens; actual billed cost and rework person-hours not verified. Counts describe this internal sample only, not generalized defect rates, commercial results or estimated savings.

## Lessons and reusable consulting insight
Review four distinct outcomes: execution, technical verification, intent satisfaction, integration acceptance. A claim-to-source review with explicit contradicted/unknown/confirmed dispositions can identify business-relevant rework not visible in CI. Keep human merge authority and meaningful failure evidence. Pilot a small advisory-only review before adding enforcement.

## Related records
- [Engineering journal](../engineering-journal/2026-12-23-delivery-evidence-and-intent.md)
