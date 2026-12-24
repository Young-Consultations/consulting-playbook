# Case Study: A bounded read-only engineering observation

## Problem
A single-engineer delivery environment needed a useful observation capability that would not turn monitoring into unauthorized production execution.

## Context
Internal self-directed engineering experiment, not a client engagement. Scope was explicitly revised to headless read-only Core; dashboard and original legacy export deferred.

## Original assumption and discovery
A working collector alone does not demonstrate a full operational envelope. Acceptance needed a representative observation with measured host/resource behavior, clean retirement, evidence and owner disposition. Individual earlier held attempts were not silently treated as successes.

## Evidence
- [Core scope and acceptance](https://github.com/Young-Consultations/.github/issues/129#issuecomment-7999293152).
- [Final program acceptance](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8012446794).

## Root cause and decision
This is a governance and reliability lesson, not a claim that one defect explained all prior holds. Owner accepted only the revised bounded scope and agreed historical substitution from an independently verified pilot observation. Prior evidence and trust restrictions remain preserved.

## Resolution and outcome
One 24-hour read-only Pi pilot completed; evidence and operator runbook retained in the private laboratory. No new pilot or production activation authorized by acceptance.

## Metrics (December 22–23, 2026)
| Metric | Observed |
| --- | --- |
| Completed cycles | 24 |
| Read-only GET attempts | 384 |
| Observed upper peak memory bound | ~54.9 MiB |
| Swap | 0 |
| Factory-controlled retained storage | ~474 MiB |
| Retirement | Clean |
No customer delivery throughput, savings, uptime SLA, client satisfaction, commercial validation, or general scalability is inferred from these observations.

## Reusable consulting insight
Before recommending operational expansion, establish scope, resource and request ceilings, evidence freshness, interruption/retirement proof, and distinct owner acceptance. A modest representative sample is preferable to infrastructure qualification without a user outcome.

## Related records
- [Engineering journal](../engineering-journal/2026-12-23-delivery-evidence-and-intent.md)
