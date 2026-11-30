# Interface Requirements: Organization AI-SDLC Control Plane

## Purpose and parties

This contract defines required interaction between `consulting-playbook` (target
consumer/result producer) and `Young-Consultations/.github` (organization
control-plane owner). The external repository was not inspected for these
requirements originally; issue #135 recovery artifacts now supply the exact
transport, schema, fixture, receiver, and evidence boundaries adopted here.

## Responsibilities

The control plane SHALL own canonical schemas, supported contract versions,
routing authorization, repository registration/compatibility, shared validation,
correlation semantics, concurrency authorization, and shared failure categories.
Consulting-playbook SHALL own only target validation, repository policy,
repository checks, bounded execution, draft publication, and result production.

## Required inbound event and inputs

The required event is an explicitly routed target-execution request. Its
versioned logical contract MUST provide:

- contract version plus stable correlation and delivery/idempotency identity;
- source issue repository and issue identity;
- target repository and, if supplied, requested branch;
- executor, execution mode (`verify` or `implement`), authorized concurrency group;
- explicit draft-only/no-auto-merge requirements;
- sufficient task component/context or an authorized source reference; and
- canonical router-admission status, task type, assignment, and sensitivity data.
  Material changes require a new approved source revision and delivery identity;
  the target does not reconstruct or recheck organization approval.

The active transport is `workflow_dispatch` with exactly
`execution_input_json` and `concurrency_group`. Artifact references,
field-by-field inputs, `workflow_call`, and fallback transports are not active.
No undocumented field may grant authority.

## Required outbound result

For every terminal path where platform operation permits, consulting-playbook
SHALL produce or durably expose the canonical, version-compatible organization
result; it SHALL NOT define a competing local result schema. Canonical outcomes
must distinguish verify success, implement success, existing draft reuse, no
changes, contract rejection, authorization rejection, repository-policy rejection,
validation failure, execution failure, publication failure, and interrupted or
ambiguous execution.

The result MUST contain correlation and delivery identity, result/delivery identity
needed for deduplication, source and target identity, mode, lifecycle timestamps,
terminal outcome, validation evidence, safe failure category/details, and
reconciliation/retry guidance. Branch and draft-PR identity, URL, state, and reuse
disposition are required when applicable. Prompts, tokens, secrets, and raw
sensitive evidence MUST NOT be returned. Re-consuming the same result MUST NOT
cause a second lifecycle transition.

## Behavioral contract

- The target MUST authenticate and authorize the admitted caller, validate contract
  compatibility, and apply repository-local policy. Canonical router admission is
  the organization approval decision; the target MUST NOT recheck a mutable issue
  label or demand a second organization approval. Local repository authorization
  and consulting-content approval remain separate decisions.
- `verify` MUST be non-mutating and non-publishing.
- `implement` MUST remain target-bound, draft-only, non-merging, and subject to
  repository validation/tests and human review.
- Delivery identity MUST remain stable across transport/workflow retries.
- Requested branch, when supplied, MUST exactly match the target's deterministic
  branch for that delivery identity.
- Unknown version, target, executor, mode, missing identity/authority, sensitive
  status, or incompatible safety flags MUST fail closed.

## Failure, retry, and idempotency

Transient transport reconciliation MAY preserve exact logical delivery identity, but V5 does not authorize automatic paid retry or terminal replay. Verified owned-draft reuse and receiver receipt reconciliation cannot invoke another model. Orphaned/conflicting/invalid ownership or multiple, non-draft, closed or merged PRs require manual reconciliation. A new identity requires separate external authorization. Serialization is not idempotency proof.

## Versioning and compatibility

The target MUST consume byte-exact copies of the three documented schemas and
complete shared-fixture oracle at recovery candidate
`e27b8a541afbd27b4be5606a19ffa43637ad312a`. Their blob identities and the
target workflow/adapter/harness are bound by the non-recursive conformance pin.
Internal paths, unverified modules/packages, locally redefined expectations, and
mutable references MUST NOT be used. The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md).
Current activation is router-owned and must not be inferred from the immutable compatibility pin. V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries. Upgrades require reviewed compatibility evidence.
Producers MUST NOT silently change field semantics within a version. Consumers
MUST reject unsupported versions. Results MUST use a version compatible with the
accepted input.

## Ownership and assurance

The control-plane owner approves shared contract changes. Consulting-playbook
maintainers approve target policy changes. Joint contract tests SHALL cover
valid input/result, unsupported versions, missing authority, sensitivity,
wrong target, retries, partial failure, and sanitized failures.

## Confirmed interface limitations

The exact target and receiver interfaces, schemas, immutable capability
semantics, and executable fixture oracle are recorded in
[NextMVP.md](NextMVP.md). The organization router owns current activation and
enforces it before dispatch. The canonical V5 receiver owns authenticated result journaling and forwarding; portfolio-tasks owns terminal projection. Transport acceptance is not execution success. This repository must not invent a competing receiver, contract extension, activation switch or source approval. Implementation does not enable live routing.
