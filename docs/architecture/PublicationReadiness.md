# Publication readiness gate (adopted V5)

The published and attested V5 composition is `ai-sdlc-v5.0.0` at `3cce887fc393fa80ed8f79308ca9b9c7241ce622` and `codex-adapter-v5.0.0` at `e4328a6ddde2da6e691b8127b01863b659a5537b`. See the [accepted release record](https://github.com/Young-Consultations/.github/blob/37c84d0dbba03effc67ee5ee1819e77b5bc9e0c5/docs/releases/5.0.0.md). The gate runs after Git push metadata, dry-run and sandbox checks and before provider login/model execution. Verify-only and verified owned-draft reuse remain unchanged.

The protected environment is `consulting-playbook-codex`. `PUBLICATION_POLICY_REVISION` is an owner-maintained protected variable and `PUBLICATION_READINESS_EVIDENCE` a protected secret; no repository fallback or task input. Evidence is independently reviewed after a separately authorized bounded no-model publication test with the exact publisher. Never print the record or fingerprint. Rotation, release/policy mismatch and evidence older than 30 days fail closed. Permission drift requires separate review.

The adapter isolates the readiness secret alongside existing credentials. V5.8 canary run 46076305721 created #109 (now closed unmerged); V5.9 helper run 46085603255 produced encrypted evidence artifact 15239791856, followed by owner-attested continuity and revocation of the one-time grant. See [V5 acceptance](https://github.com/Young-Consultations/.github/issues/77#issuecomment-7241903278). This is historical proof, not present secret health or new authorization. Existing dry-run/result preflight remain mandatory; fixture and payload contracts are unchanged.

Offline canary fakes cannot produce valid readiness evidence. The following historical procedure describes the reviewed V5.8 transport, not a new authorization.


## Historical protected live transport (V5.8)

The reviewed manual workflow is restricted to the exact adapter tag, first attempt, protected environment, configured owner, immutable registry and published runtime attestation. Any future dispatch needs separate approval and fresh policy/trigger review. No provider, router or result-writer credential is passed.

Historical owner-managed variables: PUBLICATION_CANARY_APPROVER (owner login), PUBLICATION_CANARY_PUBLISHER (publisher login), PUBLICATION_CANARY_AUTHORIZATION (exact colon-separated automation-safe:canary_id:adapter_sha:control_plane_sha:base_sha:policy_revision:publisher_login). The grant was revoked; do not recreate it without separate approval. CODEX_AUTHORIZED_CONTROL_PLANE_SHA and PUBLICATION_POLICY_REVISION must match; no permission expansion is implied.

The API transport uses a single harmless JSON marker added to docs/ai-sdlc-canary, one Git tree and commit, one atomic create-only ref and at most one draft-PR create attempt. This deliberately substitutes the Git Data create-ref API for a normal Git push, eliminating overwrite races; it does not prove actual Git transport. Existing production per-execution Git push dry-run remains required. Permission metadata, exact approved main, tag, immutable registry, publisher identity, branch parent and marker diff, PR author, draft status, head/base, body and URL are checked. HTTP requests are bounded, redirects prohibited, errors sanitized. API ambiguity stops; only a readback may reconcile a PR. An existing branch without a verified owned draft permanently blocks further creation for that identity, including reruns; the owner must reconcile, not delete and reuse an identity. A newly created branch can remain after a failure, as can unattached Git objects; no automatic cleanup. The earlier offline model's owned-branch resume is intentionally not permitted by the live transport.

Readback of an existing draft does not establish current PR-write capability. Fresh proof requires independent credential/policy review and separate protected readiness provisioning. The transport never outputs token/fingerprint or a readiness-eligible record. No new canary, model call, tag or credential change is authorized.

Offline tests call the real orchestration with fake API state and trap real HTTP, socket and subprocess effects. The test suite is included in the exact conformance pin and CI. The workflow is manual-only; CI does not dispatch it.
