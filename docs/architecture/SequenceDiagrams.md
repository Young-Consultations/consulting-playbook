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
  participant W as Target Workflow
  participant T as Target Adapter
  participant V as Repository Validator
  participant R as Organization Receiver
  participant S as Portfolio Source
  C->>W: Canonical versioned execution input
  W->>W: Authenticate caller, admit input, bind source
  alt admission or source binding fails
    W->>W: Stop, retain workflow evidence
  else admitted
    W->>W: Source credential and trusted terminal preflight
    alt unsafe or non-managed terminal receipt
      W->>W: Stop before adapter, retain workflow evidence
    else safe none or managed-draft classification
      W->>T: Execute with admitted input and safety proof
      T->>T: Revalidate admission and proof before remote discovery
      alt invalid proof or admission
        T-->>W: Canonical adapter rejection if available
      else safe proof
        T->>T: Inspect deterministic branch and all PRs
        alt conflicting state or managed-draft proof without owned draft
          T-->>W: Canonical rejection
        else exact valid owned draft
          T-->>W: duplicate-reused result
        else absent with none classification
          T->>V: Target-nonmutating checks
          V-->>T: Check outcome
          T-->>W: Canonical verify success or failure
        end
      end
    end
  end
  alt both execution_result and admitted source_issue outputs nonempty
    W->>R: Attempt canonical result delivery
    R->>R: Authenticate, journal and forward
    opt accepted forwarding
      R->>S: Source-owned terminal projection
    end
  else required output absent
    W->>W: Retain workflow evidence, no receiver invocation
  end
```

Verify does not mutate the target repository or invoke Codex; source preflight
and receiver effects are separately scoped. Receiver failure or missing evidence
requires source-owned reconciliation, never execution replay.

## 7. Implement-mode publication, race and ambiguity

```mermaid
sequenceDiagram
  participant W as Target Workflow
  participant T as Target Adapter
  participant H as Git Host
  participant X as Bounded Executor
  participant R as Organization Receiver
  participant S as Portfolio Source
  W->>W: Authenticate caller, admit input and bind source
  alt admission or source binding fails
    W->>W: Stop, retain workflow evidence
  else admitted
    W->>W: Source credential and trusted terminal preflight
    alt unsafe or non-managed terminal receipt
      W->>W: Stop before adapter, no remote discovery or model call
    else safe none or managed-draft classification
      W->>T: Execute with admitted input and safety proof
      T->>T: Revalidate admission and proof before remote discovery
      alt invalid proof or admission
        T-->>W: Canonical adapter rejection if available
      else safe proof
        T->>H: Inspect deterministic branch and all PRs
        alt conflicting state or managed-draft proof without owned draft
          T-->>W: Canonical rejection, no model retry
        else exact valid owned draft
          T-->>W: duplicate-reused result
        else absent with none classification
          T->>T: Attest current content, sandbox and publisher readiness
          alt prerequisite failure
            T-->>W: Canonical failure before model
          else prerequisites safe
            T->>X: Authorized bounded task
            X-->>T: Candidate changes
            alt empty output
              T-->>W: Failed codex-runtime before validation
            else nonempty candidate
              T->>T: Validate and test, commit locally only on success
              alt validation or tests fail
                T-->>W: Canonical failure before publication
              else candidate passes
                T->>T: Recheck current default HEAD
                alt stale or unavailable base
                  T-->>W: Reject before remote publication
                else attested base current
                  T->>H: Create-only deterministic remote branch
                  T->>T: Recheck default HEAD after push / before PR
                  alt stale or ambiguous partial effect
                    T-->>W: Reject and preserve partial-effect evidence
                  else safe to publish
                    T->>H: Create/reconcile one managed draft only if safe
                    H-->>T: Draft or partial/ambiguous effect
                    T->>T: If draft created, recheck default HEAD, block stale draft
                    T-->>W: Canonical outcome, no automatic model retry
                  end
                end
              end
            end
          end
        end
      end
    end
  end
  alt both execution_result and admitted source_issue outputs nonempty
    W->>R: Attempt canonical result delivery
    R->>R: Authenticate, journal and forward
    opt accepted forwarding
      R->>S: Source-owned terminal projection
    end
  else required output absent
    W->>W: Retain workflow evidence, no receiver invocation
  end
```

Empty executor output fails with `failed` / `codex-runtime` before validation or
publication. A lost result acknowledgement permits only evidence-preserving
receiver reconciliation, not execution replay. The organization receiver
journals/forwards the result; the source owns terminal projection. Missing
outputs or receiver failures do not imply a source receipt or terminal result.
