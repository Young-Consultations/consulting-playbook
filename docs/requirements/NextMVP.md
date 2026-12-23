# Consulting Playbook next-MVP target-adapter profile

V5.0.0 is the adopted immutable target/receiver composition; future REAL execution remains held.

## Authority and scope

This profile is the normative repository-owned implementation baseline. It uses
payload contract `ai-sdlc-contract/v2` and fixture-set manifest
`TC-MVP-CI-001` from the reviewed issue #135 recovery candidate at immutable
`Young-Consultations/.github@e27b8a541afbd27b4be5606a19ffa43637ad312a`.
The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md).
V5.12b accepted one governed REAL implementation (#178; original draft #110), the sole trusted implementation capture. Human integration #112 is separate; #110 and #178 remain open, #109 closed unmerged, #167 retired not_planned, #176 open and retired (negative eligibility only), and #171 is V4 historical negative eligibility evidence only. Future REAL is held pending fresh prerequisites, exact source approval and separate protected approval/spending authorization. Estimated implementation cost $0.05018 is not invoice proof or a future spending cap.
Historical 2.4.5 #154 proved initial delivery; #156 and #159 drove the App and receiver repairs, and 3.0.3 repaired predecessor admission reuse. DEF-0125 was live-accepted in V4. The pinned fixture set remains 2.3.0; the checked-in report is pre-publication compatibility evidence. V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.
The immutable `codex-adapter-v2.4.6` tag is retained as unused pre-release evidence because the receiver secret-interface change was subsequently classified as MAJOR under the organization release policy; it must not be selected by the registry or a control-plane release. These interface facts are requirements; conformance is established by the
exact-file pin and executable report described below, while live acceptance is
preserved separately in the governed workflow and source issue evidence.

The current MVP contribution accepts **one already admitted task**, validates it,
and in implement mode produces or reuses **one validated managed draft pull
request** on success. Adapter outcomes use **one canonical execution-result/v2**;
reporting requires the output boundary below. Verify mode performs target-nonmutating
checks or exact owned-draft reuse after the shared safety gates. This slice preserves
the broader consulting-playbook vision but does
not implement the consulting content platform, publish consulting guidance, or
perform production work.

The immutable compatibility unit defines protocol and target-capability
semantics. Current target activation is separate mutable organization
control-plane state: the organization router owns and enforces it before
dispatch. This target neither consumes historical activation from the pinned
unit nor enables, disables, or otherwise administers routing. Merging or testing
the adapter does not enable live routing.

## Included and deferred requirement IDs

Included: `FR-EXE-01`, `FR-EXE-02`, `FR-SEC-01`, `FR-SEC-02`, `NFR-SEC-02`,
`NFR-SEC-03`, `NFR-REL-02`, `NFR-REC-02`, `NFR-OBS-01`, `NFR-OBS-02`,
`NFR-CFG-02`, `NFR-INT-01`, `NFR-TST-01`, `NFR-TST-02`, `NFR-AUTO-01`,
`NFR-AUTO-02`, and `NFR-AI-01`.

Deferred functional IDs: `FR-ENG-01`–`FR-ENG-03`, `FR-EVD-01`–`FR-EVD-04`,
`FR-ASMT-01`–`FR-ASMT-03`, `FR-ANL-01`–`FR-ANL-03`, `FR-REC-01`,
`FR-DEC-01`, `FR-ROAD-01`, `FR-RPT-01`, `FR-HO-01`, `FR-FU-01`, and
`FR-KM-01`–`FR-KM-02`. Nonfunctional IDs not listed as included are deferred
until their associated capability is implemented. Explicitly deferred are rich
v3 approval evidence, arbitrary cross-repository task modification, automatic merge,
automatic consulting-content publication, release, deployment, production
operations, and broader content-platform automation not needed by this adapter.
The narrowly scoped V5 source preflight and result-delivery effects below are
not cross-repository task implementation authority.

## Immutable compatibility unit

All organization file references use this complete SHA (never `main` or a
mutable reference):

`Young-Consultations/.github@e27b8a541afbd27b4be5606a19ffa43637ad312a`

The target evidence consumes the three schemas below and the exact executable
`TC-MVP-CI-001` manifest, scenarios, and expected results at that SHA.
`config/mvp-conformance-pin.json` binds their Git blob identities together
with this target's workflow, adapter, and harness. Its revision is calculated
non-recursively; the report and pin never predict their containing commit.
The published registry separately binds the adapter tag, resolved commit, and
report digest.

The adapter shall directly consume the immutable schema files:

* `contracts/task-contract.schema.json`
* `contracts/execution-input.schema.json`
* `contracts/execution-result.schema.json`

No published Python artifact has been independently confirmed. A package,
undocumented module/path, sibling checkout, or local contract fork is therefore
not an MVP dependency. A documented public validation API is a possible future
organization-owned improvement, not a current design decision.

The immutable target-capability values consumed by this target are:

| Property | Value |
| --- | --- |
| target | `Young-Consultations/consulting-playbook` |
| permitted task types | `automation`, `documentation`, `feature`, `testing` |
| contract | `ai-sdlc-contract/v2` |
| draft_pr_only | `true` |
| branch_identity | `delivery_id` |
| ownership_marker | `ai-sdlc-delivery-id` |
| terminal_reuse_status | `duplicate-reused` |

## Exact workflow interfaces

The target workflow is `.github/workflows/codex-execute.yml`, exposes only
`workflow_dispatch`, and has exactly these required routing inputs:

| Input | Meaning |
| --- | --- |
| `execution_input_json` | Complete canonical execution-input/v2 JSON string. |
| `concurrency_group` | Required routing transport concurrency value; it reduces races but is not authorization or idempotency. |

The obsolete `execution_input` name is not an interface. The target sends its
result separately; it does not return execution success directly to the router.

The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md).
Predecessor releases and their preflights remain immutable historical evidence, not V5 execution authority.

REAL #159 was reconciled after its failed 3.0.0-target attempt, preserving the
original trusted 3.0.1 admission. That exposed DEF-0086: the 3.0.2 router
could not reuse the predecessor admission on an unchanged authorized retry.
Published 3.0.3 subsequently repaired that boundary.

The candidate `codex-adapter-v5.1.2` target
uses only the versioned organization receiver. It shall invoke
`Young-Consultations/.github/.github/workflows/codex-result-receiver.yml@ai-sdlc-v5.1.2`
with inputs `execution_result` and `source_issue` and the
`RESULT_WRITER_PRIVATE_KEY` secret, supplied from target secret
`AI_SDLC_RESULT_WRITER_PRIVATE_KEY`. The matching receiver shall mint a
fresh short-lived installation token from GitHub App
`ai-sdlc-result-writer`, not consume a long-lived `CODEX_RESULT_TOKEN`.
The released target binds admitted input to V5 terminal-receipt preflight and rejects absent safety classification. V5.12b accepted one governed REAL implementation (#178; original draft #110), the sole trusted implementation capture. Human integration #112 is separate; #110 and #178 remain open, #109 closed unmerged, #167 retired not_planned, #176 open and retired (negative eligibility only), and #171 is V4 historical negative eligibility evidence only. Future REAL is held pending fresh prerequisites, exact source approval and separate protected approval/spending authorization. Estimated implementation cost $0.05018 is not invoice proof or a future spending cap.
Ordinary conformance remains zero-effect compatibility evidence. V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.
Receiver outputs are `accepted`, `delivery_id`, `correlation_id`,
`execution_status`, `failure_category`, and `diagnostic_summary`.

The receiver is the canonical organization-owned result transport. Consulting
Playbook shall invoke that interface and shall not build a competing receiver.
Transport acceptance and receiver outputs are acknowledgement evidence, never a
replacement for the target's canonical execution outcome or proof of execution
success. Receiver failure and result redelivery follow the pinned organization
contract and must not replay a completed target publication effect.

## Authorization and content boundaries

Router admission canonically means `approved`. A material task change requires
a new approved source revision and new `delivery_id`; the target does not
receive or reconstruct the router's source-task identifier. `queued` is only a
post-admission projection, not authorization. The target authenticates and authorizes the
admitted caller but does not re-read a mutable source-issue label and does not
require a second organization approval record. Rich approval provenance belongs
to v3 and must not be invented here.

These independent decisions must never substitute for one another:

1. organization task approval authorizes admission of the stated task;
2. repository policy and credentials authorize a bounded repository change;
3. consulting-content review determines whether guidance is professionally fit;
4. draft-PR review determines whether the proposed repository change may merge;
5. a final human publication decision determines whether consulting guidance is
   published or used.

Approval to change repository files is not approval to publish consulting
content, and content approval is not repository-change authorization. This
target is not an organization approval authority and receives no control-plane
credentials.

## Required adapter behavior

Before the adapter can receive the OpenAI credential or invoke Codex, the target
workflow shall reuse the adapter's `admit()` gate to authenticate the dispatch
caller and validate the canonical execution input, target, task type, mode,
branch policy, and transport concurrency value. Only an admitted request may
cross into result-credential probing. The workflow shall then require the
governed source to match `Young-Consultations/portfolio-tasks#<issue>`; mint
an installation token using `AI_SDLC_RESULT_WRITER_PRIVATE_KEY` for
GitHub App `ai-sdlc-result-writer` (App ID `5100679`) scoped only to
`portfolio-tasks` with Issues write and Contents write; require the token's
reported app slug to equal `ai-sdlc-result-writer`; and invoke the
organization-owned
`codex-result-credential-preflight@ai-sdlc-v5.0.0`. That preflight shall prove
the trusted result-author identity, issue-comment create/delete access, and the
dedicated no-op repository-dispatch capability. Any failure stops the delivery
before cost-bearing execution. The installation token shall not be supplied to
the Codex adapter.

**V5 terminal-receipt safety gate (originating in issue #111):**
The immutable control-plane preflight
shall receive the *exact admitted execution input* and query the authenticated,
trusted-author source journal before any cost-bearing execution. A trusted
terminal result that is not a managed-draft effect shall prevent further Codex
execution under the same delivery identity. Unreadable, malformed, or
conflicting trusted result evidence shall fail closed. A trusted single
managed-draft receipt without a forwarding marker may proceed **only** into
verified owned-draft reconciliation, enabling receiver forwarding recovery
without rerunning Codex; an unforwarded non-managed terminal receipt remains
blocked. A prior managed-draft receipt permits only verified owned-draft
reconciliation; if its matching
branch and open draft are missing or inconsistent, reject before Codex. The
target shall consume an explicit safe preflight classification and reject an
absent, unsupported, or legacy `not-checked` classification before target remote
operations. The released adapter/receiver and source consumer are version pinned. Immutable executor/policy and separately attested current default-branch content are distinct (ADR-013, DEF-0125 live-accepted in V4). Before model login/execution, verify current content provenance, sandbox readiness, publication permission and authenticated push dry-run, plus protected readiness policy binding, credential continuity and 30-day freshness. No current credential health or future readiness is asserted.
No second model call is permitted for a terminally failed delivery.
The preflight's App installation token remains outside the Codex adapter.

Before any executor or publisher effect, the adapter shall authenticate and
authorize the admitted caller; format-check and validate `execution_input_json`
against the exact immutable schema; require target
`Young-Consultations/consulting-playbook`, `ai-sdlc-contract/v2`, an allowed task
type (`automation`, `documentation`, `feature`, or `testing`), local repository
and consulting-content policy, and `draft_pr_only: true`; validate and use the
supplied `concurrency_group`; and fail closed when caller authentication,
authorization, or routing evidence is stale or improper. Before invoking Codex,
the publication identity shall both report repository push permission and
successfully exercise the authenticated Git push transport with a non-mutating
dry-run. Failure or indeterminate transport readiness shall stop the delivery
before the cost-bearing executor is invoked. It shall not read or enforce mutable
activation state: receipt from the authenticated organization router is downstream
of the router's current activation decision.

`delivery_id` is the sole idempotency identity and stays stable across permitted
reconciliation; `correlation_id` is the observability identity. At-least-once
transport and idempotent visible effects do not authorize automatic paid retries
or terminal replay. The adapter records a payload fingerprint and rejects
mutation beneath an existing delivery ID. It derives branch identity
deterministically from `delivery_id`, searches all relevant PR state for the
`ai-sdlc-delivery-id` ownership marker, and fails closed if ownership is missing,
conflicting, or ambiguous. Exactly one matching managed open draft is reused with
terminal status `duplicate-reused`. Creation races trigger an immediate requery;
at most one managed open draft PR may result for a delivery.

Adapter outcomes use the exact canonical execution-result/v2, including the
schema's required null fields. The workflow attempts the organization result
receiver only when both `execution_result` and admitted `source_issue` outputs
are nonempty. Admission, preflight or other workflow failure before those outputs
exist retains failed workflow evidence; it does not imply a receiver invocation,
receipt or source terminal transition. Reconcile missing results through the
source-owned boundary, without replaying execution or inventing a receipt.

The target never merges, publishes consulting guidance, releases, deploys,
performs production operations or undertakes arbitrary cross-repository task
changes. The admitted source-bound App preflight may read the trusted journal,
create/delete its capability-check comment and exercise the no-op dispatch;
the separately credentialed receiver journals and forwards canonical results,
and portfolio-tasks owns terminal projection. These are narrowly scoped source
operations, not permission for the Codex adapter to modify another repository.

### Verify mode

Verify shares authenticated admission, source credential/terminal preflight and
target ownership discovery with implement. Safe exact owned-draft reuse returns
`duplicate-reused`; a prior managed-draft classification without its verified
owned draft rejects. For a safe new verify delivery, validate request and
repository/content policy; success uses `execution_status: verified` and the
authoritative null-field requirements. Verify never invokes Codex or creates a
target branch, commit or PR. Source preflight and conditional receiver effects
are separately scoped as above; verify is not globally zero-effect.

### Implement mode

Implement invokes Codex only after admission and prerequisites, confines changes to the attested content worktree, runs repository and consulting-content validation, and creates or reuses only a draft PR before emitting the canonical result. Empty candidate output fails with `failed` / `codex-runtime` before validation, not successful no-change. Normal CI substitutes a fake executor and fake publisher. A draft never becomes automatically published consulting guidance.


## Approved issue #93: immutable trusted executor and current content baseline

**Architecture approved 2026-10-17; DEF-0125 live-accepted in V4, retained in V5.**
The adapter SHALL preserve immutable, independently verified trusted executor
code, policy, schema and validation at the release-bound target SHA, distinct
from a clean task-content worktree pinned to the target's authenticated current
default-branch commit SHA. Before any cost-bearing Codex invocation, bind
the target repository, approved delivery/scope, trusted executor SHA and exact
content base SHA to one provenance record. Missing, malformed, mutable,
inconsistent, inaccessible or unauthorized base evidence fails closed without
a model call. The trusted terminal-journal and managed-draft reuse rules
remain binding and may never be bypassed by fetching a new base.

Codex edits only task-content files in the bounded worktree. Never execute
mutable checkout hooks, package scripts, imports or policy with privileged
credentials. Validators and policy come from the trusted executor and treat
candidate files as untrusted data; any necessary execution of candidate code
requires an independently reviewed credential-free sandbox. Preserve existing
Defect Ledger IDs, content IDs and links and validate `git diff --check`,
path/secret policy and deterministic tests.

The publisher SHALL verify that the candidate parent is exactly the attested
content base and re-read default HEAD just before a non-force topic push.
If moved by then, reject with zero remote writes. After the topic push but
before creating a draft, re-read default HEAD; if moved, do not open a PR,
quarantine any exactly owned topic branch and report a safe partial effect.
After creating a draft, re-read HEAD and mark a stale draft blocked for human
reconciliation. GitHub does not atomically lock unrelated refs: do not claim
zero transient branch effects or guarantee permanent HEAD stability.
Human review SHALL independently revalidate the latest parent and mergeability.
No auto-rebase, force push, automated merge, or second paid Codex invocation
is permitted to repair a moved base.

Fake-effect regression tests SHALL simulate movement before push, after push,
after PR, missing base, conflicting identity, untrusted worktree execution,
owned branch/PR reconciliation and ledger/content conservation. Preserve
all 29 shared contract scenarios with zero real side effects. The executor
change SHALL be published only through a newly reviewed immutable target
release and separately approved organization compatibility/registry gates.
Design approval alone does not authorize REAL execution.

## Required no-Codex conformance coverage

Local tests shall consume the organization-owned executable `TC-MVP-CI-001`
fixture oracle and cover: valid verify; valid fake implement; wrong target;
invalid contract version;
invalid schema or format; unauthorized caller; unsupported task type; invalid
concurrency value; stale or improperly routed request; duplicate delivery;
conflicting payload under one delivery ID; existing matching managed draft PR;
ambiguous PR ownership; create-race requery; repository-policy rejection;
consulting-content validation failure; fake executor failure; validation failure;
test failure; publication failure; timeout; valid canonical result; receiver failure
response; identical result redelivery; conflicting result redelivery; no Codex
call; no real branch; and no real pull request.

The pinned fixture oracle supplies the organization contract inputs and expected
results. Conformance tests shall consume those exact semantics without copying,
rewriting, or supplementing organization-owned expectations. Separate local
tests may cover genuinely consulting-playbook-specific repository and content
policy, but they shall not redefine schema, status, activation, delivery,
ownership, or result behavior. Ordinary conformance uses fakes and makes zero
real Codex calls, branches, or pull requests.

The checked-in `.ai-sdlc/conformance/tc-mvp-ci-001.json` executes all 29
organization scenarios; 22 reach the real repository adapter seam. Every Codex,
branch, commit, push, pull-request, merge, release, deployment, production, and
secret-output counter is zero. The `ownership-conflict` case proves an orphaned
branch is rejected before Codex, and create-race cases re-observe both branch and
pull-request state.

## Implementation readiness and operational activation

The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md).
V5.12b accepted one governed REAL implementation (#178; original draft #110), the sole trusted implementation capture. Human integration #112 is separate; #110 and #178 remain open, #109 closed unmerged, #167 retired not_planned, #176 open and retired (negative eligibility only), and #171 is V4 historical negative eligibility evidence only. Future REAL is held pending fresh prerequisites, exact source approval and separate protected approval/spending authorization. Estimated implementation cost $0.05018 is not invoice proof or a future spending cap.
V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.
Operational activation is router-owned; only consulting is enabled, and this is not spending authority. The checked-in zero-effect report remains pre-publication compatibility evidence, not live acceptance.
