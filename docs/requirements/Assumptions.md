# Assumptions and Open Questions

## Confirmed assumptions (repository-local)

These are confirmed by the controlling vision, repository implementation, and
the reviewed issue #135 cross-repository compatibility artifacts.

| ID | Confirmed statement |
| --- | --- |
| CA-01 | Consulting-playbook owns reusable consulting knowledge and recommendation-to-action patterns, not portfolio governance or Slugger. |
| CA-02 | Human judgment and designated authority remain final for recommendations, approvals, architecture, review, merge, and production. |
| CA-03 | Current implementation includes the bounded organization-routed target executor and reusable consulting assets across consulting/01-service-offer through consulting/11-knowledge-base; availability does not validate demand or repeatability. |
| CA-04 | The exact shared oracle passes through the real adapter seam with zero prohibited effects; this is reviewable target evidence, not tag, receiver, credential, release, or activation evidence. |
| CA-05 | Cross-repository implementation claims are limited to the exact reviewed issue #135 artifacts and immutable identities cited by the target pin. |

## Working assumptions requiring validation

| ID | Assumption | Impact if false | Validation and owner |
| --- | --- | --- | --- |
| WA-01 | A shared lifecycle can support multiple engagement types. | Separate cores or a looser model may be needed. | Walk at least three materially different engagements; consulting lead. |
| WA-02 | Executive and technical views can derive from one reasoning chain. | Additional reconciliation semantics may be required. | Map audience decisions and prototype content views; UX/product owner. |
| WA-03 | Evidence-led repeatability creates value without suppressing judgment. | Product value proposition/tailoring must change. | Practitioner pilots and sponsor review; product manager. |
| WA-04 | Contextual backlog health is an important delivery signal. | Domain priority and causal language must change. | Authorized comparative case review; delivery specialist. |
| WA-05 | System improvement produces more durable leverage than recurring individual intervention. | Operating-model emphasis may be overstated. | Lead/sponsor interviews and outcome evidence; consulting lead. |
| WA-06 | Clients value governed recommendation-to-task handoff. | Handoff scope may be reduced or altered. | Trace representative decisions to intake; portfolio/client owners. |
| WA-07 | GitHub can be a suitable traceability surface for approved action. | Alternative systems/contracts are required. | Access, retention, lifecycle, reporting, and capability review; governance owner. |
| WA-08 | Core content can remain usable offline and implementation-neutral. | A runtime product may become a separately required scope. | Offline scenario tests; maintainer/users. |

## Selected current commercial experiment

The [canonical Software Delivery Assessment pilot](../../consulting/01-service-offer/active-software-delivery-assessment-pilot.md)
selects a $750 fixed-fee hypothesis, $375 booking / $375 delivery hypothesis,
one delayed feature, integration handoff, or release decision, five-business-day
turnaround, and five-hour delivery-effort cap. Buyer and secondary consultant
channel are hypotheses. AI is contextual. The
[scoreboard](../../consulting/01-service-offer/commercial-validation-scoreboard.md)
records the current experimental weekly targets authorized by
[consulting issue #86](https://github.com/Young-Consultations/consulting-playbook/issues/86),
the original discovery record referenced by portfolio task #166 and the accepted
source for this experiment: 25 qualified people shortlisted, up to 20 personalized
initial messages, up to 8 follow-ups, 4 useful conversations held/booked,
2 qualified paid proposals, 1 paid pilot stretch goal, and maximum 2 public posts.
These are experimental targets, not forecasts, validated conversion rates, or
evidence of market demand.
Selection is not validated willingness-to-pay or repeatability. Existing broader
assets remain reusable capability; ProjectRequirements.md and functional
requirements continue to define long-term product scope.

## Unknowns

| ID | Unknown | Requirement impact |
| --- | --- | --- |
| U-01 | Willingness-to-pay, buyer/channel fit, repeatable delivery within the effort cap, scale, and cadence remain unvalidated despite selection of a current pilot/commercial-model hypothesis. | Validate commercial and delivery assumptions without narrowing long-term product scope. |
| U-02 | Required client evidence systems, jurisdictions, retention, deletion, accessibility, and records obligations. | FR-SEC and NFR-CMP baselines. |
| U-03 | Preferred maturity vocabulary, rating policy, and specialist sign-off thresholds. | FR-ASMT-03 templates and verification. |
| U-04 | Required export/presentation formats, localization, branding, and collaboration modes. | Portability, accessibility, and reporting acceptance. |
| U-05 | Whether engagement-instance records will ever be stored here. | Data model, permissions, backup, and privacy architecture. |
| U-06 | Product analytics authorization and useful metrics beyond pilot success. | Telemetry scope and consent/retention. |
| U-07 | Formal content approvers, review cadence by risk, and version taxonomy. | FR-KM governance workflow. |

## Questions requiring clarification

1. Which two or three engagement types form the first coherent release, and
   what real decisions must each support?
2. Which fields are mandatory in every engagement versus selected by risk,
   domain, or contract?
3. Who may accept evidence limitations and approve each class of reusable asset?
4. What classification taxonomy and retention/disposal rules govern client
   information, links, reports, AI use, and reusable lessons?
5. What defines a “material” finding/risk for review and specialist escalation?
6. Which measurable outcomes demonstrate consulting value without reducing
   consultant/client performance to unsafe proxy metrics?
7. What exchange formats, if any, are required beyond human-readable artifacts?
8. When should the current target executor be retained, changed, or retired as
   the consulting product grows?

Safety, authority, and data-handling questions must be resolved before relevant
capabilities are operationally accepted. Other questions may remain explicit
pilot hypotheses.

## External repository dependencies

### `Young-Consultations/.github`

Confirm canonical field schema and versions, transports, authentication,
permissions, repository registration, concurrency semantics, failure taxonomy,
result consumption, retention, SLA, test fixtures, incident response, recovery,
upgrade, and rollback. See
[Interface-Organization-Control-Plane.md](Interface-Organization-Control-Plane.md).

The target evidence pins exact schema and fixture blobs at recovery candidate
`e27b8a541afbd27b4be5606a19ffa43637ad312a`; no package API is assumed. The
V5 target and receiver releases are published and attested separately from pinned fixture evidence. Protected credentials are target/receiver-specific, not router activation state. Only the router owns mutable current activation; consulting alone is enabled, and future REAL is held.

### `Young-Consultations/portfolio-tasks`

Confirm intake schema/transport, issue/state model, authority, classifications,
deduplication, acknowledgements, synchronization, cancellation, permissions,
retention, result handling, and recovery. See
[Interface-Portfolio-Tasks.md](Interface-Portfolio-Tasks.md).
For this adapter, router admission is canonical approval, `queued` is only a
projection, and every material edit requires a new task ID and approval.

### `Young-Consultations/slugger`

First confirm whether any direct interaction is desired. If so, validate product
inputs/results, supported outcomes, identity, authorization/routing, validation,
data handling, artifacts, retry/recovery, review points, and versioning. See
[Interface-Slugger.md](Interface-Slugger.md).

## Assumption governance

Each working assumption/unknown SHALL have an owner before it blocks delivery.
Validation results SHALL update the relevant requirement and trace links in a
reviewed change. Failure to validate an assumption is information, not permission
to silently treat it as confirmed.
