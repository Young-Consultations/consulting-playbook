# Sequence Diagrams

## 1. Frame and tailor an engagement

```mermaid
sequenceDiagram
  actor C as Consultant
  actor S as Sponsor
  participant P as Playbook
  participant K as Knowledge Catalog
  C->>P: Draft concern, outcomes, scope, constraints
  P-->>C: Missing fields and authority gaps
  C->>S: Request frame validation
  alt sponsor disputes
    S-->>C: Corrections/disagreement
    C->>P: Revise with rationale
  else sponsor confirms
    S-->>P: Confirm frame within authority
  end
  C->>K: Query applicable engagement types/methods
  K-->>C: Versioned options, applicability, limitations
  C->>P: Select depth, evidence burden, participants, outputs
  P-->>C: Tailored plan with deviations and rationale
```

## 2. Evidence to validated finding, including insufficiency

```mermaid
sequenceDiagram
  actor C as Consultant
  participant G as Information Governance
  participant E as Evidence Registry
  participant A as Assessment
  actor R as Reviewer/Authority
  C->>G: Proposed request + purpose + destination
  alt unknown/prohibited classification
    G-->>C: Deny/restrict; minimize or resolve
  else authorized
    G-->>C: Purpose-bound authorization
    C->>E: Register reference, provenance, kind, limitations
    E-->>C: Validated/access-limited entry
    C->>A: Assess sufficiency and contrary evidence
    alt insufficient
      A-->>C: Collect more / narrow / stop
    else sufficient
      C->>A: Propose finding and implication
      A->>R: Review reasoning chain
      alt disputed
        R-->>A: Disputed + rationale; retain prior state
      else accepted
        R-->>A: Validate
      end
    end
  end
```

## 3. Recommendation, decision and reports

```mermaid
sequenceDiagram
  actor C as Consultant
  participant P as Playbook
  actor D as Decision Authority
  participant R as Reporting
  C->>P: Options, recommendation, criteria, uncertainty
  P-->>C: Priority suggestion + disclosed inputs
  C->>D: Recommendation and evidence chain
  P->>P: Revalidate D's scoped authority
  alt authority unresolved
    P-->>D: Block final disposition
  else reject/defer
    D->>P: Disposition + rationale
  else approve/conditional
    D->>P: Disposition + conditions + rationale
  end
  P->>R: Canonical state revision
  par executive view
    R-->>D: Outcome/impact/decision view
  and technical view
    R-->>C: Evidence/risk/dependency view
  end
  R->>R: Reconcile material facts, state, priority, uncertainty, decision
```

## 4. Portfolio handoff and lost acknowledgement

```mermaid
sequenceDiagram
  participant P as Playbook
  participant G as Governance
  participant A as Portfolio Adapter
  participant T as Portfolio Tasks
  P->>P: Select approved/conditional decision; propagate conditions
  P->>G: Validate minimum transfer + destination authorization
  G-->>P: Permit
  P->>A: Submit versioned proposal + idempotency key
  A->>T: Owner-defined intake contract
  alt acknowledgement received
    T-->>A: Accepted external ID/revision
    A-->>P: Acknowledged
  else business rejection
    T-->>A: Rejected + safe reason
    A-->>P: Rejected; human correction required
  else response lost
    Note over P,T: outcome is indeterminate; do not create a new identity
    P->>A: Reconcile same identity
    A->>T: Query/deduplicate by identity
    T-->>A: Existing result or confirmed absence
    A-->>P: Reconciled outcome
  end
```

## 5. Follow-up and lesson governance

```mermaid
sequenceDiagram
  actor C as Consultant
  participant F as Follow-up
  participant E as Evidence Registry
  participant K as Knowledge Catalog
  actor M as Content/Confidentiality Reviewers
  C->>E: Register later observations and changed context
  C->>F: Compare to dated baseline and expected outcomes
  F-->>C: Outcome assessment + attribution limits
  C->>K: Propose generalized lesson (not client content)
  K->>M: Confidentiality, applicability and content review
  alt rejected or needs generalization
    M-->>K: Quarantine/revise with rationale
  else approved
    M-->>K: Publish new immutable asset version
  end
```

## 6. Verify-mode target execution

```mermaid
sequenceDiagram
  participant C as Control Plane
  participant T as Target Adapter
  participant V as Repository Validator
  C->>T: Canonical versioned execution input
  T->>T: Validate public contract API/version/target/mode
  T->>T: Authenticate admitted caller + validate local policy
  alt invalid or unavailable
    T-->>C: Canonical correlated rejection result
  else admitted
    T->>T: Result credential + trusted terminal receipt preflight
    T->>T: Inspect deterministic branch and all PRs if preflight safe
    alt unsafe preflight or conflicting publication state
      T-->>C: Blocked; preserve evidence
    else verified prior managed draft
      T-->>C: Reused success/result
    else new verify
      T->>V: Safe non-mutating checks
      V-->>T: Check result
      T-->>C: Canonical verify result (no Codex/branch/commit/PR)
    end
  end
```

Verify does not mutate the target repository; source preflight and receiver effects are separately scoped.

## 7. Implement-mode publication, race and ambiguity

```mermaid
sequenceDiagram
  participant C as Control Plane
  participant T as Target Adapter
  participant H as Git Host
  participant X as Bounded Executor
  T->>T: Authenticate admitted caller + validate target policy
  T->>T: Trusted terminal receipt and result credential preflight
  T->>H: Inspect deterministic branch + all PRs for delivery identity
  alt one valid open managed draft
    H-->>T: Existing draft
    T-->>C: Reused success/result
  else terminal failure or branch/marker/closed-PR ambiguity
    H-->>T: Blocked or conflicting state
    T-->>C: Blocked; manual reconciliation, no model retry
  else new delivery
    T->>T: Attest current content + sandbox + publisher readiness
    T->>X: Authorized bounded task
    X-->>T: Candidate changes
    alt empty output
      T-->>C: Failed codex-runtime before validation
    else nonempty candidate
      T->>T: Validate and test; commit locally; recheck current default HEAD
      alt stale or unavailable base
        T-->>C: Reject before remote publication
      else attested base current
        T->>H: Create-only deterministic remote branch
        T->>T: Recheck default HEAD after push / before PR
        T->>H: Create/reconcile one managed draft only if safe
        H-->>T: Exact draft or partial/ambiguous effect
        T->>T: Recheck default HEAD after creation; block stale draft
        T-->>C: Deliver canonical result
      end
    end
  end
```

Empty executor output fails with `failed` / `codex-runtime` before validation or publication. A lost result acknowledgement permits only evidence-preserving receiver reconciliation, not execution replay. The organization receiver journals/forwards the result; the source owns terminal projection.
