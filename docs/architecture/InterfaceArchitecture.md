# Interface Architecture

V5.0.0 is the adopted immutable receiver/preflight composition; future REAL remains held.

## Contract rules applying to every interface

All interfaces are versioned, schema-validatable, least-privilege and technology-neutral. Requests identify contract version, message/command ID, correlation ID, actor or system identity, timestamp, classification, purpose and payload where applicable. Responses identify outcome, safe error code, correlation, authoritative revision/status and retry guidance. Receivers validate structure, semantics, authority, freshness, classification, target ownership and compatibility at their trust boundary.

Breaking semantic changes require a new major version and coexistence/migration plan. Additive optional changes require consumer tolerance and a minor version. Documentation-only clarification is a patch. Unknown major versions fail closed.

## Human and presentation interfaces

| Interface | Input → output | Assumptions/validation | Failure handling / ownership |
|---|---|---|---|
| Engagement authoring | Concern, scope, roles, constraints → frame/plan revisions | Required fields, sponsor confirmation, authority conflicts | Preserve draft/gaps; engagement owner owns content. |
| Evidence registration | Reference/provenance/handling → register entry | Purpose, kind, locator uniqueness, classification, permitted use | Restrict unknown; do not copy inaccessible content. Custodian owns source. |
| Analysis/review | Evidence/baseline → findings/options/recommendations | Sufficiency, typed reasoning links, contrary evidence, specialist gates | Remain proposed/disputed; practitioner accountable. |
| Decision | Recommendation + authenticated authority → disposition | Fresh scoped authority, conditions, rationale | Conflict blocks; authority owns decision. No retry without reconfirmation. |
| Reporting/export | View request + access context → reconciled projection | Source revision, access filtering, semantic reconciliation, accessibility | Mark stale/fail rather than diverge. This repository owns transformation. |

Human interfaces must explain consequences, distinguish required/optional/not-applicable, support correction, and never use completion or scores as proof of quality.

## Internal application interfaces

| Interface | Responsibility | Idempotency/retry |
|---|---|---|
| Command API | Request one governed state transition with expected revision | Command ID deduplicates; conflicts require reload, not blind retry. |
| Query API | Return access-filtered canonical record or projection | Non-mutating; safe to retry; exposes data/source revision. |
| Knowledge Catalog API | Resolve/search exact asset versions and applicability | Immutable versions make reads repeatable. |
| Domain Event API | Publish committed facts for audit/projection/orchestration | Event ID deduplicates; consumers checkpoint and replay without external re-effects. |
| Audit API | Append/query access-controlled transition history | Append tied atomically to mutation; never drop silently. |

## Persistence ports

`EngagementRepository`, `KnowledgeRepository`, `AuditRepository` and `ProjectionRepository` expose load/query/save with expected revision, atomic state+event commit where required, access context and retention disposition. They do not expose storage-specific queries to domain policy. A retry after unknown save outcome must read/reconcile by command ID.

## External interface: Organization AI-SDLC control plane

- **Responsibility:** external owner supplies canonical execution input schemas, contract versions, routing, repository registration, shared validation/failure taxonomy and result consumption. This repository supplies only target policy and effect/result.
- **Inbound:** supported version, admitted caller, source and target, task type,
  executor/mode, canonical admission status, classification, delivery/correlation
  identities, concurrency, and publication constraints.
- **Outbound:** the canonical result only, covering every terminal outcome with
  identities, target, timestamps, validation evidence, safe failure/reconciliation
  detail, and branch/draft metadata when applicable.
- **Compatibility and activation:** The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md).
  Consulting alone is enabled by router policy; activation is not execution approval. V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.
- **Approved dual-baseline content interface (issue #93 / ADR-013):** Before
  a paid model call, the executor SHALL independently attest release-pinned
  code and exact target default-branch content SHA, bind identity/scope/base
  to the delivery, and use a separated untrusted content worktree for Codex.
  Trusted policy and validators never load executable modules/hooks from the
  mutable worktree outside a reviewed credential-free sandbox. Reject
  unavailable, malformed, dirty or inconsistent base evidence before Codex.
  Recheck default HEAD before branch push, after push/before PR creation and
  after draft creation. Reject early movement, quarantine an owned branch
  on post-push movement, and mark later stale drafts blocked for human review.
  GitHub unrelated refs cannot be atomically frozen; retain exact partial
  effect provenance, do not claim zero transient writes, and never auto-merge
  or spend more model calls to reconcile drift.
- **Exact receiver self-pin:** The V5.1.2 candidate target invokes
  `Young-Consultations/.github/.github/workflows/codex-result-receiver.yml@ai-sdlc-v5.1.2`
  as its immutable organization-owned result interface.
- **Terminal receipt boundary:** V5 trusted source journal blocks terminal replay; prior managed drafts permit only verified ownership reconciliation. The content-base guard cannot override this boundary.
- **Validation:** authenticate admitted caller and validate exact schema, target, type, mode, branch policy and transport concurrency without a live source-label recheck. After caller admission, the target mints a repository-scoped App 5100679 token from `AI_SDLC_RESULT_WRITER_PRIVATE_KEY` for portfolio-tasks Issues write and Contents write, verifies the `ai-sdlc-result-writer` App slug, trusted terminal classification, issue-comment create/delete and no-op dispatch capability. This is not a read-only probe. The report receiver separately mints a fresh token from `RESULT_WRITER_PRIVATE_KEY` mapped to that target secret, journals/forwards the receipt, and the source projects the outcome. No result credential enters Codex or the publication adapter; no `CODEX_RESULT_TOKEN` fallback.
- **Model prerequisites:** Immutable executor/policy and separately attested current default-branch content are distinct (ADR-013, DEF-0125 live-accepted in V4). Before model login/execution, verify current content provenance, sandbox readiness, publication permission and authenticated push dry-run, plus protected readiness policy binding, credential continuity and 30-day freshness. No current credential health or future readiness is asserted.
- **Retries/idempotency:** exact V5 delivery identity is stable; no automatic paid retry or terminal replay. Independently observe branch and PR state; disagreement fails closed. Result receipt reconciliation does not repeat execution.
- **Ownership:** portfolio-tasks owns human approval and terminal projection; `.github` owns current activation, admission and receiver; this target owns local policy and draft publication.

## External interface: Portfolio Tasks

- **Recommendation intake input:** source engagement/recommendation/decision references, disposition and conditions, outcome/scope/exclusions, independently understandable proposed tasks by owner, acceptance outcomes, dependencies, risks, readiness, priority rationale, classification, transfer authorization, correlation and idempotency.
- **Execution-source input:** canonical issue reference plus stable structured
  repository-change approval evidence, executor assignment and classification. The source owns this evidence; the target consumes router-admitted input.
- **Output expected:** proposal intake returns accepted/rejected acknowledgement, external identity/version, authoritative status and safe reason. Execution returns a canonical correlated result, transported by the receiver and projected by the source; transport acknowledgement is not execution success.
- **Proposal intake assumptions/unknowns:** exact schema, transport, labels/state model, deduplication, cancellation, permissions, retention and SLA remain unconfirmed.
- **Validation:** source and router validate authority, approved revision/scope, target and edit/revocation rules upstream. Target authenticates admitted caller and applies local policy without a fresh source-label or proof check. Consulting approval remains distinct.
- **Retries:** proposal intake may reconcile identical identities; V5 execution never automatically retries paid work or replays terminal deliveries.
- **Ownership:** Portfolio Tasks owns human approval and terminal projection; this repository owns proposals and traceability.

## External interface: Slugger

No direct integration is confirmed. If authorized, the contract must define intended product outcome, approved source decision/task, minimum requirements/context, target ownership, classification/transfer, correlation/idempotency, version, validation result, generated artifact reference, limitations and human review points. Slugger owns generation semantics; this repository owns consulting method and an authorized proposal. No implementation, transport or schema is assumed.

## External interface: client evidence systems

Input is a purpose-bound query or human-provided reference; output is authorized source content or locator metadata. This repository records provenance and limitations, not source authority. Access denial, deletion, change or unavailability is recorded, not bypassed. Automated retrieval is optional and requires separate authentication, data-processing and rate-limit contracts.

## External interface: AI assistance provider

Input is minimum authorized context plus declared task, prohibited actions and output form. Output is untrusted labeled analysis plus provider/model/request metadata permitted for audit. Secrets and unknown/restricted content are excluded unless a designated authority explicitly permits the exact transfer. No automatic retries where duplication increases cost/exposure; transient retry must be bounded. Provider output is never an authoritative command.

## External interface: identity and authority source

Input is principal, action, subject and required freshness; output is authenticated identity and scoped permit/deny/unresolved with policy revision. Timeout/unresolved fails closed for governed action. Credentials/tokens never enter domain records or logs. Provider and data model are unknown.

## Compatibility and conformance

Each adapter ships consumer/provider contract tests, valid/invalid fixtures, maximum-size and classification tests, retry/lost-acknowledgement scenarios, and a support matrix. Ordinary target conformance replaces Codex and Git publication with deterministic fakes and has no external write credentials. Drift from organization-owned fixtures blocks merge. A real-Codex boundary is separately controlled and excluded from ordinary CI. Contract owners approve production compatibility. Deprecation states announcement, overlap window, migration and rollback; historical records remain readable under their original semantics.
