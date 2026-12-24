# consulting-playbook

`Young-Consultations/consulting-playbook` is the authoritative home for reusable
consulting knowledge and its product requirements. Its current next-MVP
contribution is one bounded organization-routed target adapter.

## Repository direction

The [Consulting Playbook Vision](docs/VISION.md) defines the intended direction for this repository as Young Consultations' reusable consulting operating system. The target-executor workflow described below is an enabling delivery mechanism for approved implementation work; it is not the full consulting-playbook product vision, and broader consulting-playbook product capabilities still require requirements development and implementation. Reusable consulting assets already exist in [consulting/](consulting/README.md), including intake, discovery, assessment, evidence, findings, report, roadmap, proposal/SOW, case-study, and knowledge templates. Their existence does not establish market demand, willingness-to-pay, or repeatable delivery.

## Consulting knowledge

- [AI-SDLC learning](ai-sdlc/README.md) captures organization-wide learning and consulting evidence without replacing product requirements or architecture.
- [Defect metrics](ai-sdlc/defects/metrics-definition.md) define the initial quantitative measures and their interpretation.
- [Engineering Journal](ai-sdlc/engineering-journal/README.md) preserves material discoveries and lessons that need narrative context.
- [Consulting content](ai-sdlc/content/README.md) separates ideas, drafts, and published posts.
- [Consulting operating system](consulting/README.md) contains engagement methods, assessments, reports, and client-facing templates.

## AI-SDLC control plane

The shared AI-SDLC execution control plane is owned by `Young-Consultations/.github`. That organization repository owns canonical schemas, task and execution validation, contract versioning, repository registry, routing policy, shared failure categories, and correlation behavior.

`Young-Consultations/portfolio-tasks` owns portfolio backlog issues, structured intake and governance metadata, explicit human approval, and initiating the organization router. It does not own shared execution schemas or target execution-result contracts.

The sole next-MVP target interface is
`.github/workflows/codex-execute.yml` using `workflow_dispatch` with exactly
the two required string inputs `execution_input_json` and
`concurrency_group`. No `workflow_call`, artifact/run-ID, field-by-field, or
fallback entry point is active.

The current published and attested V5.1.2 composition observed on December 23, 2026 is `ai-sdlc-v5.1.2` at `218229b9c330af45d4bfe27764d2fe8d624d8f0b` and the consulting target `codex-adapter-v5.1.2` at `2c3ba084056ae100aaa4bacda9bdf33139b41973`. See the [published runtime record](https://github.com/Young-Consultations/.github/blob/b848420957db62dc2721524f41197e11486a7a16/release/current-runtime.json) and [December owner program closeout](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8012446794). The organization router's mutable activation state remains authoritative; this README is a dated observation, not a runtime authority or new execution grant.

The accepted V5.0.0 composition remains immutable historical evidence: `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [historical accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md). It is not the current composition or an approved rollback.
The checked-in conformance pin binds pre-publication compatibility, not the live release acceptance.
Organization release 2.4.5 was attested, deployed Runtime Preflight and immutable
REAL preflight passed, and fresh REAL issue #154 then exercised the published
path end to end. Target run 36279165335 prepared the sandbox, executed Codex,
passed validation and target checks, published exactly one delivery-owned branch
and managed draft PR #66, delivered the canonical result through the 2.4.5
receiver, and projected that result back to the source issue. PR #66 passed
conformance and human review and merged at
`6d3d9694057e787eab74ae45999ad73c804c6067`. REAL redelivery issue #156
then reused the same managed draft without a second Codex execution but exposed
DEF-0064: the deployed result credential's comment author did not match the
immutable receiver result-author policy, so the receiver could not recognize
its own prior journal evidence. The later App-credential repair resolved DEF-0064; V5 uses the dedicated result writer as described below. Published 2.4.4 remains historical and unsafe for REAL rollback (REAL #151). V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.

The recovery evidence is bound to
`Young-Consultations/.github@e27b8a541afbd27b4be5606a19ffa43637ad312a`.
`config/mvp-conformance-pin.json` records the exact Git blob identities for the
three canonical schemas, complete 2.3.0 `TC-MVP-CI-001` fixture set, and this
repository's workflow, adapter, and harness. The checked-in organization files
are byte-exact evidence copies, not a locally redefined contract. No package,
undocumented module, mutable branch, or unavailable compatibility behavior is
supported.

The immutable compatibility unit contains protocol and target-capability
semantics, not current operational activation. Mutable activation is owned and
enforced by the organization router before dispatch. This target must not reject
an authenticated, otherwise valid routed request because historical compatibility
content predates activation, and it must not enable or disable itself. The
former issue #114 workflow_call adapter and repository-defined 26-case fixture
have been removed from the active path. The replacement runs the complete
29-scenario organization oracle through `scripts/codex_target_adapter.py`; 22
scenarios reach that real adapter seam and every prohibited effect counter is
zero. The 2026-08-13
[activation-readiness review](ai-sdlc/engineering-journal/2026-08-13-immutable-baseline-activation-blocker.md)
records historical blockers in the 2.3.1-era recovery path. Those blockers were
subsequently resolved through later immutable releases. V5.12b accepted one governed REAL implementation (#178; original draft #110), the sole trusted implementation capture. Human integration #112 is separate; #110 and #178 remain open, #109 closed unmerged, #167 retired not_planned, #176 open and retired (negative eligibility only), and #171 is V4 historical negative eligibility evidence only. Future REAL is held pending fresh prerequisites, exact source approval and separate protected approval/spending authorization. Estimated implementation cost $0.05018 is not invoice proof or a future spending cap.
At the observed December 23, 2026 published runtime snapshot, exactly consulting-playbook and Slugger are enabled. [Organization activation state at the attested revision](https://github.com/Young-Consultations/.github/blob/b848420957db62dc2721524f41197e11486a7a16/config/codex-activation.json) is distinct from immutable adapter compatibility and from permission to implement. The V5.1.2 paired publication-readiness checks and consumed-grant cleanup are recorded [here](https://github.com/Young-Consultations/.github/issues/129#issuecomment-8010638217); subsequent separate Slugger verify-only #185 and REAL-to-draft #186 evidence did not add any new consulting implementation authority or expand the existing #178 V5 trust domain. No current credential health, ongoing publication readiness, new REAL approval, or automatic activation is asserted. This repository must not create a second activation switch.

Upgrades to the organization control-plane release require an explicit reviewed repository change. V5 has no reviewed safe rollback candidate; rollback recovery denies REAL resume, and any future recovery composition requires independent verification and separate owner authorization per the organization rollback guidance (https://github.com/Young-Consultations/.github/blob/a36acc1d31b354aa293f4ad9d9610169c0fcce14/docs/releases.md#rollback).

## Target execution responsibilities

The consulting-playbook target workflow owns only repository-specific behavior:

- validating that the canonical input targets `Young-Consultations/consulting-playbook`;
- requiring the executor to be Codex;
- authenticating the admitted caller and enforcing the canonical admitted request plus repository-local policy without a mutable source-label approval recheck;
- enforcing draft-only publication, no automatic merge, and no direct push to `main`;
- deriving deterministic implementation branches from canonical delivery identity;
- running repository validation and tests before publication;
- producing canonical execution-result/v2 and separately invoking the organization-owned canonical result-receiver interface.

Verify mode is target-nonmutating: after authenticated admission, result credential/terminal preflight and ownership reconciliation, it validates the canonical contract, repository policy and safe repository checks (or reuses an exact owned draft). It does not invoke Codex, create a branch, commit, push, or create a pull request. Separately scoped source preflight and receiver effects are not zero-effect operations.

When an admitted request is dispatched by the organization router, implement
mode may run one bounded executor and create or reuse one deterministic draft
pull request. Target execution can never merge
automatically; human review and merge are always required.

After caller admission, the target mints a repository-scoped App 5100679 token from `AI_SDLC_RESULT_WRITER_PRIVATE_KEY` for portfolio-tasks Issues write and Contents write, verifies the `ai-sdlc-result-writer` App slug, trusted terminal classification, issue-comment create/delete and no-op dispatch capability. This is not a read-only probe. The report receiver separately mints a fresh token from `RESULT_WRITER_PRIVATE_KEY` mapped to that target secret, journals/forwards the receipt, and the source projects the outcome. No result credential enters Codex or the publication adapter; no `CODEX_RESULT_TOKEN` fallback.

Immutable executor/policy and separately attested current default-branch content are distinct (ADR-013, DEF-0125 live-accepted in V4). Before model login/execution, verify current content provenance, sandbox readiness, publication permission and authenticated push dry-run, plus protected readiness policy binding, credential continuity and 30-day freshness. No current credential health or future readiness is asserted.

Before implementation, the production adapter confirms that the separate
publication identity reports repository write access and proves the same authenticated
Git push transport used by publication with a non-mutating dry-run. It then mirrors the
controlled authentication preflight: the API key enters only `codex login
--with-api-key` over standard input, login state is stored in a fresh temporary
`CODEX_HOME`, and the runner shell is replaced before the adapter re-executes
with a secret-free process environment. Before execution, the adapter replaces
the login file with a FIFO for each of Codex's two startup auth reads, rotating
the pathname after each reader connects. Codex consumes the admitted prompt
from deadline-bounded stdin after the first auth read and before starting its second auth
manager. The adapter removes that manager's FIFO when it attaches, before
model tools can run. The raw key is therefore absent from
the executor environment, readable filesystem paths, and ancestor process
environments while model tools can run. The publication credential and trusted
caller allowlist cross the same anonymous handoff rather than remaining in the
process environment. Codex runs from the separately attested content worktree under the pinned client/model and `workspace-write` sandbox. The historical V5.8 no-model canary and V5.9 readiness handoff supply time-specific capability evidence, not an ongoing permission guarantee.

The target workflow enables unprivileged user namespaces and removes the
Ubuntu AppArmor restriction for them on its ephemeral GitHub runner before
secrets are supplied to the adapter. An implement task must produce candidate
repository changes before validation. Empty output is a failed Codex runtime
result; repository checks of an unchanged checkout do not satisfy the task.
The result is still sent to the receiver, while the execute job fails for an
unsuccessful canonical outcome.

The isolated Codex home is removed after execution. Cleanup first removes
`auth.json`, then requires a bounded quiet period with no home directory to
handle delayed plugin-cache writes. Persistent cleanup failure is reported
without printing local paths or credentials.

### Codex authentication preflight

The manual `.github/workflows/codex-auth-preflight.yml` workflow checks the
runtime credential separately from task delivery. It enters the protected
`consulting-playbook-codex` environment, installs the same pinned Codex CLI as
the target workflow, uses the same explicitly pinned model, authenticates from
`OPENAI_API_KEY` over standard input, and makes one fixed, read-only provider
probe. It has no repository checkout,
GitHub permissions, publication credential, result-delivery credential, or
automatic trigger.

A passing preflight is time-specific evidence that the environment credential,
pinned client, and current provider/model route can complete a request. It is
not contract-conformance, release, activation, production-readiness, or task
execution evidence. Provider output and the credential are not published.

Each attempted stage reports its name, original exit code, client and run ID. A successful
`login` means only `credential-stored`; only a successful `probe` reports
`authenticated`. The exact failure-category allowlist is:

`missing-credential`, `authentication`, `authorization-or-model-access`, `quota`,
`rate-limit`, `transport`, `codex-runtime`, `cli-arguments`,
`client-configuration`, `sandbox`, `local-filesystem`, `client-unavailable`,
`provider-service`.

The machine-style codes `permission_denied` and `permission-denied` are treated
as authorization hints. Plain `Permission denied` without provider context
remains a local-filesystem hint; explicit HTTP 403 or model context takes precedence.
Sandbox hints require failure context on the same line as a sandbox mechanism;
normal startup headers such as `sandbox: read-only` do not classify a failure.
These are text-pattern diagnostic hints, not proof of root cause. Unknown
failures retain `codex-runtime` with the failing stage and original exit code.
The raw log is private and deleted after classification; arbitrary provider
text, credential values, and request bodies never enter the summary.

After merging a diagnostic repair, start a **new** manual run on `main` in
Actions → Codex authentication preflight. Rerunning an old run uses its old
workflow revision. Do not retry a governed implementation delivery merely
because login succeeded; first require the provider probe to pass.

## Required idempotent publication protocol

The canonical `delivery_id` is the logical publication identity. It must be
stable across dispatch retries and must not be a workflow run ID. The active
target branch convention is:

```
codex/<lowercase-delivery-id>
```

A router-supplied `requested_branch` is accepted only when it is null or
exactly the branch derived from the schema-valid delivery identity.

Every managed pull request body contains exactly one machine-readable ownership
marker. The canonical marker is embedded as:

```
<!-- ai-sdlc-delivery-id: delivery-id; payload-sha256: canonical-payload-digest -->
```

Only after authenticated admission and V5 terminal-result preflight with an
explicit `none` or `managed-draft` classification does the adapter independently
query branch existence and all open, closed, and merged pull requests with that
head. A missing branch and no pull requests is a new-delivery candidate only
with `none` classification. A prior `managed-draft` classification requires
exactly one verified owned open draft; absence or mismatch fails closed. One
exactly matching valid managed draft may be reused without Codex, branch or PR
creation. Branch/PR disagreement, including an orphaned branch or a PR whose
branch is missing, fails `ambiguous-rejected` before paid execution. This is
reconciliation, not authorization to replay a terminal delivery.

Create conflicts are recovered without sleeps: the losing attempt immediately
re-queries and may reuse exactly one valid managed draft. Concurrency using the
router-provided group merely serializes overlapping attempts; it is not the
idempotency mechanism and does not establish exactly-once execution.

A branch without a PR, an invalid or conflicting marker, multiple matching
drafts, a non-draft managed PR, or a closed/merged prior managed PR fails closed.
Automation never overwrites the branch, replaces a prior PR, or closes an
ambiguous/user-owned PR. An operator must inspect branch ancestry and every PR
marker, preserve evidence, and either repair the existing managed draft or ask
the control plane to authorize a **new logical delivery identity**. Retrying the
same identity is not a recovery authorization.

The publication guarantee is: for one canonical delivery identity, this target
maps to one deterministic managed branch, permits at most one open managed draft
PR, and performs at most one completed publication effect. This is an
exactly-once **publication-effect** guarantee under GitHub's branch/PR atomicity
boundaries, not a claim that Codex itself executes exactly once. Hypothetical
overlapping admitted attempts before either publishes could execute Codex more
than once; only one valid publication can be accepted. This residual limitation
is not permission to retry paid work or replay a terminal delivery. Future REAL
requires separate approval under the current V5 hold.

The canonical result retains the delivery input (including delivery and
correlation identity), source issue, target repository, deterministic branch,
PR URL, workflow URL, terminal status, and a shared-contract failure category.
Locally generated messages are fixed, sanitized descriptions; prompts, tokens,
and secrets are never included.

### Rollout and rollback

Operational activation remains separate organization control-plane state and is
not changed by this repository. The exact target inputs are
`execution_input_json` and `concurrency_group`; see the
[next-MVP profile](docs/requirements/NextMVP.md) for the complete immutable
interface, approval/content boundaries, and fake conformance requirements.
Existing run-ID branches are legacy and are not adopted automatically. V5 recovery is deny-only: `no-reviewed-safe-rollback`, candidate null, `real_resume_authorized: false`, DEF-0105 accepted-risk. No predecessor is an approved execution-safe rollback; future recovery composition requires independent verification and separate owner authorization. Do not replay terminal deliveries.

The immutable `codex-adapter-v2.4.6` tag remains unused historical evidence because issue #85 reclassified the receiver-secret change as MAJOR; no corresponding control-plane release was authorized.

