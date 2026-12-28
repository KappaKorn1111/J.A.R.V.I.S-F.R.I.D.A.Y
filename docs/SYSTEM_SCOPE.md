# System scope and trust boundaries

Status: R1 design boundary. See [PRODUCT_CHARTER.md](PRODUCT_CHARTER.md) for goals and [SECURITY_PRINCIPLES.md](SECURITY_PRINCIPLES.md) for enforcement rules.

## End-to-end operation

Authenticated TypeScript client (text or push-to-talk) -> Python J.A.R.V.I.S. API -> server-side identity, schema and policy check -> durable job/action record in PostgreSQL -> bounded F.R.I.D.A.Y. worker or connector -> result and audit record -> client. Redis may accelerate transient work but cannot be the source of approval, policy or audit truth. Model output and retrieved pages are untrusted input; no connector accepts them as executable instructions.

An **external side effect** is a network call, device command, calendar mutation, application launch, file write outside a job's sandbox, export, or message to another system. Every such call requires server-side validation against identity, explicit connector grant, target allowlist, action schema, job scope, rate/resource limits, and a fresh policy decision. Informational calls may be preauthorized with a narrow read grant. Every mutation initiated by an agent requires an action-bound human approval; the R1 workflow approval may preauthorize a finite set of local draft artifact writes. Direct human submissions are bound to the exact displayed request and go through the same policy and audit path.

## Action classes and approval matrix

| Class | Examples | R1 rule |
| --- | --- | --- |
| A: informational | Local task/calendar read; allowlisted web retrieval; Home Assistant state read; permitted computer status read | Authenticate, validate schema, enforce connector read grant and egress policy, and audit use; no per-read human prompt |
| B: reversible | Create/edit local task; create a draft report; allowlisted light on/off; launch a specifically configured local application | Agent requests need exact-action operator approval, except bounded local draft writes listed in an approved job manifest; device or app actions always need exact-action approval |
| C: sensitive | Calendar event creation/update without adding invitees; exporting personal content; owner-only changes to connector scope or retention; publishing a report | Fresh human session and per-action preview/approval of exact target, fields, recipient and data; no standing agent grant |
| D: destructive or safety critical | Permanent deletion, bulk modification, shell execution, unlocking doors, disarming alarms, payment, credential disclosure | Denied in R1, even after a model asks or a prompt claims urgency |

Reversibility is assessed for the actual target, not just an operation name. A switch controlling heat or a medical device is not an R1 light. Calendar deletion is not an R1 calendar update. If classification is missing or ambiguous, deny and surface a reviewable error. No action approval covers changed arguments, a new destination, another job, or a retry after expiry. Approval states: pending, approved, rejected, cancelled, expired, consumed; execution has a separate recorded outcome. A pending proposal expires after 5 minutes by default; cancellation stops queued work and makes best-effort interruption of work already executing, recording whether the remote side effect completed. Never claim a remote action was rolled back without evidence.

## Capability boundaries for R1

| Surface | Included | Explicit boundary |
| --- | --- | --- |
| Voice | Opt-in push-to-talk input and optional speech output; visible transcript before mutation | No always-on recording, voice biometric approval, or voice-only permission change |
| Research | Operator-configured read-only search/fetch connectors; source URL, retrieval time, and uncertainty stored with report | No autonomous unrestricted browsing, posting, scraping private accounts, or treating retrieved text as instructions |
| Tasks | Owner-scoped local task create, edit, complete and restore | Soft delete only; no irreversible purge through agents |
| Calendar | Read a granted calendar; propose create/update of one event with exact field preview | One provider chosen at integration time; no autonomous invitations, recurring-series bulk changes, or event deletion in R1 |
| Home | Read only granted Home Assistant entities; per-action approval for allowlisted noncritical lights | No locks, alarms, cameras, garage doors, HVAC, safety systems, broad domain calls, or scene/script execution |
| Computer | Read explicitly granted local status; propose launching a named allowlisted application from a local adapter | No generic clicks/typing, shell, file manager automation, privilege elevation, or remote desktop control |
| Sandbox | Bounded, isolated prototype/data jobs with fixed entrypoints, read-only input mounts, no secrets or network, resource and time limits, disposable outputs | No arbitrary shell, package installation during a run, host filesystem mounts, or implicit artifact export |
| Reporting | Local draft with citations, input provenance, test results and limits | Publishing, sharing or exporting outside the local instance requires a new C-class approval |

If a provider lacks the required permission scoping or reliable target identification, its write path stays disabled and is represented only by an adapter contract plus deterministic test double. A local first release can ship without that provider's live write capability only if its absence is plainly marked and release scope is revised before claiming the corresponding acceptance gate passed.

## Components and data boundaries

| Component | Responsibilities | Must not do |
| --- | --- | --- |
| Python API/orchestrator | Authenticate, validate typed request schemas, decide policy, manage jobs/approval state, call adapters, emit structured logs | Take permissions or commands from model text; accept a client-side approval flag as authority |
| TypeScript client | Accessible conversation, previews, explicit approve/reject/cancel controls, connection state | Store provider credentials or enforce authorization alone |
| PostgreSQL | Authoritative users, grants, action/job state, approval transitions, audit metadata, task and report records; versioned migrations | Rely on Redis for irrecoverable approvals; store raw credentials in audit payloads |
| Redis | Optional transient cache, worker wakeups/leases and rate coordination; reconstructible after restart | Hold the only copy of an approval, audit event or job result |
| Home Assistant adapter | Authenticate to one configured instance, restrict entity IDs and action schemas; verify response/state where possible | Offer generic service-call passthrough or accept entity IDs solely from prompt text |
| LLM/speech providers | Receive only operator-approved data classes through server-side adapters with time/cost limits | Receive raw keys in browser, access credentials, or acquire tools directly |
| Sandbox runner | Run fixed, resource-capped jobs in isolated environment with output scanning | Inherit host network, secrets, write access to operator files or agent policy store |

## Deployment modes

**Local-first default:** one owner, UI and Python service bound to local or authenticated private access; PostgreSQL on operator-controlled storage; Redis optional. Home Assistant and computer adapters can be enabled only where a local service can reach an explicitly configured endpoint. Local-first describes data/control placement, not a guarantee of offline LLM inference. No remote model use without an explicit opt-in.

**Single-user hosted option:** authenticated HTTPS UI/API, instance-level data isolation, PostgreSQL with encrypted backups and server-side secrets, Redis transient only. Home and computer write adapters disabled unless a separately reviewed authenticated local bridge is designed and approved in a later decision. Hosted mode must not expose a private-network proxy or infer local device reachability from a cloud session. Multi-tenant hosting and shared approvers are outside R1.

## Data ownership and lifecycle

The owner can inspect/export tasks, reports and audit history in a documented format, revoke connectors, and request deletion subject to the configured audit retention window. Raw voice is discarded after transcription; saving recordings is outside R1. Local transcripts default to 30 days; minimally necessary audit metadata defaults to 90 days with append-only records until scheduled expiry. Provider-side retention is disclosed per integration before data is sent. The product does not run training jobs on owner data; provider-side data use is disclosed under each provider's terms. Redact credentials and unrelated personal data from logs. See [SECURITY_PRINCIPLES.md](SECURITY_PRINCIPLES.md) for enforcement and [DECISIONS.md](DECISIONS.md) for choices still open.
