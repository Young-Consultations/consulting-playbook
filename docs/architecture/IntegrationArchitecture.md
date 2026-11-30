# Integration Architecture

## Integration posture

External systems are authoritative only for their owned state. Anti-corruption adapters translate their contracts into the playbook's ports. No other repository's implementation, availability, schema or eventing model is assumed.

## Integration register

| Collaborator | Known | Assumed (must validate) | Unknown / decision required |
|---|---|---|---|
| Organization `.github` control plane | Adopted V5 uses v2 schemas, exact two-input dispatch, receiver trust, 29-scenario fixture 2.3.0 and non-recursive evidence. Router owns current admission/activation. | Exact compatible identity; no terminal replay. | Protected credentials and live prerequisites are separately governed. |
| `portfolio-tasks` | Owns intake, governance, priority, human approval, initiation and terminal projection; target consumes admitted request. | Material edits require new task ID and approval. | Source projection is separate from receiver acknowledgement. |
| `slugger` | Owns AI Software Factory product. | None; direct interaction is not confirmed. | Whether integration exists and every contract detail. |
| Client evidence systems | Own source evidence. | Can provide authorized access-safe references. | Systems, formats, jurisdictions, authentication, retention and availability. |
| Identity/authority provider | Needed only for an application runtime. | Can assert principal and scoped roles. | Provider, tenancy, federation, freshness and break-glass model. |
| AI provider | Optional bounded assistance. | Can return labeled suggestions without direct state access. | Approved providers/models, residency, training/retention, quotas and incident controls. |
| Git hosting/CI | Current executor uses GitHub concepts. | Draft PR/repository controls support required safeguards. | Whether consulting core depends on hosting at all (it should not). |

## Patterns

- **Admission validation:** authenticate the admitted caller and validate canonical
  input/local policy; never query a mutable label for authorization.
- **Asynchronous command with acknowledgement:** handoff and execution result where external processing may outlive request.
- **Domain event:** local audit/projection fact. External delivery is not assumed unless a contract says so.
- **File/artifact exchange:** portable knowledge, reports and contract payloads, with schema/version/checksum/classification.
- **Manual exchange:** valid baseline for consulting artifacts; requires the same recorded authority and acknowledgement.

## Synchronization expectations

Local records store external references and last observed version/status, clearly labeled non-authoritative. Before an irreversible or privileged transition, validate canonical stable evidence and perform any contract-required revocation/freshness check. Reconciliation compares idempotency identity, external ID, revision, status and payload digest. Divergence produces an explicit conflict for an owner; last-write-wins is prohibited for governed state.

```mermaid
sequenceDiagram
  participant CP as Consulting Playbook
  participant AD as Anti-corruption Adapter
  participant EX as External Owner
  CP->>AD: submit canonical proposal + idempotency/correlation
  AD->>AD: validate mapping, version, classification
  AD->>EX: owner-defined contract
  alt accepted
    EX-->>AD: external ID + revision + status
    AD-->>CP: acknowledged mapping
  else rejected
    EX-->>AD: safe business reason
    AD-->>CP: rejected; no blind retry
  else timeout/unknown
    AD-->>CP: indeterminate
    CP->>AD: reconcile same identity
    AD->>EX: query by identity/reference
    EX-->>AD: authoritative outcome
    AD-->>CP: reconciled result
  end
```

## Messaging and event envelope expectations

Where messaging is selected, an envelope carries message ID, type, semantic version, producer, occurred/recorded times, correlation and causation IDs, tenant/engagement reference where permitted, classification, payload digest and payload. Consumers validate before acknowledgement, deduplicate by message ID/effect identity, quarantine poison/unknown-version messages, and expose backlog/dead-letter health. Event ordering is guaranteed only per documented aggregate key; consumers tolerate replay and gaps.

## Workflow boundaries

The consulting workflow ends at a validated handoff proposal and acknowledgement;
portfolio governance begins at intake. Target execution begins only after
control-plane admission and independent local policy, without a mutable source-approval recheck. It ends at a validated draft/reuse or canonical rejection/failure, never merge. Empty implement output is failed/codex-runtime before validation. The receiver owns result transport; the source owns terminal projection. A Slugger workflow remains externally owned.

## Failure policy

Authentication, authorization, classification or schema failures do not retry automatically. Generic transient backoff does not authorize V5 paid retry or terminal replay. Reconcile possible effects without another model invocation; new REAL requires separate authorization. Circuit breakers isolate unhealthy adapters; retain safe metadata and quarantine only in approved protected facilities.

## Integration acceptance gates

Before enabling an adapter: confirm owner and decision rights; confirm the immutable
release's documented public API, schema, workflow, registry and shared fixtures as
one release unit; threat-model the trust boundary; establish least privilege;
define classification/retention; pass consumer-driven contract, idempotency,
recovery and load tests; document SLO/incident contacts; test upgrade and rollback;
and obtain external owner sign-off. Internal package paths are never an interface.
