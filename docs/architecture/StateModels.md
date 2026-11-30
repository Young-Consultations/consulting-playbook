# State Models

## State-model rules

Transitions require actor, time, rationale, prior state, expected revision and applicable authority. Invalid transitions fail without partial mutation. Supersession preserves history. “Unknown,” “disputed,” “not applicable” and blank are not lifecycle shortcuts.

## Engagement

```mermaid
stateDiagram-v2
  [*] --> Proposed
  Proposed --> Active: sponsor validates frame
  Proposed --> Cancelled: owner cancels
  Active --> Paused: authorized pause
  Paused --> Active: resume/revalidate context
  Active --> Closed: outcomes/records disposition reviewed
  Active --> Cancelled: authorized cancellation
  Closed --> [*]
  Cancelled --> [*]
```

Entry to Active requires owner/sponsor, scope, purpose and visible gaps. Closure requires final status, unresolved items and retention/handoff disposition; it does not imply recommendations completed.

## Finding

```mermaid
stateDiagram-v2
  [*] --> Proposed
  Proposed --> Validated: sufficient evidence or accepted limitation
  Proposed --> Disputed: reviewer disagreement
  Disputed --> Proposed: revised/reconsidered
  Validated --> Disputed: material contrary evidence
  Proposed --> Withdrawn: proponent withdraws
  Validated --> Superseded: replacement finding validated
  Disputed --> Superseded: replacement finding validated
  Superseded --> [*]
  Withdrawn --> [*]
```

Validated is prohibited when material support is insufficient and no proper limitation acceptance exists. Dispute preserves both positions and evidence.

## Recommendation and decision

```mermaid
stateDiagram-v2
  [*] --> Proposed
  Proposed --> Approved: scoped authority approves
  Proposed --> Rejected: scoped authority rejects
  Proposed --> Deferred: scoped authority defers
  Proposed --> Conditional: scoped authority sets conditions
  Deferred --> Proposed: reconsider with new revision
  Conditional --> Approved: conditions satisfied/decision updated
  Approved --> Completed: outcome closure criteria met
  Conditional --> Completed: defined conditional work closed
  Approved --> Superseded: new decision
  Conditional --> Superseded: new decision
  Rejected --> Superseded: new decision
  Completed --> [*]
  Superseded --> [*]
```

Recommendation content revisions and authority decisions are separate records. Entry to roadmap is allowed only from Approved or Conditional, with all conditions attached. Completion is not proof of benefit; follow-up evaluates outcome.

## Knowledge asset

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> InReview: completeness/security checks pass
  InReview --> Draft: changes requested
  InReview --> Published: authorized content approval
  Published --> Deprecated: successor or end-of-support announced
  Published --> Withdrawn: safety/integrity issue
  Deprecated --> Withdrawn: support ends
  Deprecated --> Published: exceptional reviewed reinstatement
```

Published versions are immutable; updates produce a new version. Client-derived lessons require confidentiality/generalization review before InReview.

## Handoff

```mermaid
stateDiagram-v2
  [*] --> Prepared
  Prepared --> Validated: decision/conditions/contract/transfer valid
  Validated --> Submitted: outbound attempt recorded
  Submitted --> Acknowledged: owner accepts and returns identity
  Submitted --> Rejected: owner business rejection
  Submitted --> Indeterminate: timeout/lost response
  Indeterminate --> Acknowledged: reconciliation finds accepted record
  Indeterminate --> Rejected: reconciliation confirms rejection
  Indeterminate --> Validated: confirmed absent and authority still current
  Prepared --> Cancelled: owner cancels
  Validated --> Cancelled: authority revoked before submission
```

Retry from Indeterminate is reconciliation-first and uses the same idempotency identity. Revoked authority cannot be restored by retry.

## Target delivery/publication

```mermaid
stateDiagram-v2
  [*] --> Received
  Received --> WorkflowStopped: caller/contract/source binding invalid
  Received --> Preflight: admitted input and source bound
  Preflight --> WorkflowStopped: unsafe or non-managed terminal receipt
  Preflight --> AdapterGate: safe none or managed-draft classification
  AdapterGate --> Rejected: invalid admission or safety proof
  AdapterGate --> Discovery: admission and proof valid
  Discovery --> Reused: exact valid owned draft
  Discovery --> Blocked: conflict or managed-draft proof without owned draft
  Discovery --> Verifying: absent with none classification and verify mode
  Verifying --> Verified: checks pass
  Verifying --> ValidationFailed: checks fail
  Discovery --> Ready: absent with none classification and implement mode
  Ready --> Blocked: prerequisite failure
  Ready --> Executing: prerequisites safe
  Executing --> RuntimeFailed: empty output before validation
  Executing --> ValidationFailed: validation or tests fail
  Executing --> Publishing: candidate validates
  Publishing --> Published: exact managed draft confirmed and HEAD guards pass
  Publishing --> Blocked: stale base or conflict cannot reconcile safely
  WorkflowStopped --> [*]
  Verified --> ReportGate
  RuntimeFailed --> ReportGate
  Reused --> ReportGate
  Published --> ReportGate
  Rejected --> ReportGate
  ValidationFailed --> ReportGate
  Blocked --> ReportGate
  ReportGate --> WorkflowStopped: result or admitted source output absent
  ReportGate --> ReceiverAttempt: both outputs nonempty
  ReceiverAttempt --> SourceProjection: accepted forwarding
  ReceiverAttempt --> Reconciliation: failure or ambiguity
  SourceProjection --> [*]
  Reconciliation --> [*]
```

Blocked recovery is manual evidence-preserving reconciliation. A replacement requires a newly authorized logical delivery identity; the same identity cannot overwrite or reopen history.

Adapter outcomes map to the organization-owned canonical result vocabulary;
pre-execute workflow failures may have no adapter output or source result. The
local states are not external status strings. Both verify and implement require
caller authentication/authorization, canonical router admission, source binding,
credential/terminal preflight and adapter safety proof before discovery. Verify
and reuse do not mutate the target repository. Receiver invocation requires both
nonempty result and admitted source outputs; source-owned terminal projection
is separate from receiver acknowledgement. Missing or ambiguous evidence is
reconciled without replay. A material change requires a new task ID and approval;
the target never uses a mutable portfolio label as an authorization check.
Interrupted or unknown publication remains blocked/ambiguous until reconciliation
proves the visible effect.

## Evidence reference

Requested → Available → Validated or Disputed; Available/Validated may become Inaccessible or Retired. Inaccessible records retain provenance and limitation. Retired means no longer usable under policy, not that history is erased contrary to retention obligations.
