# Security, privacy and approval principles

Status: policy requirements for implementation and review. The concrete class table lives in [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md); measurable checks live in [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md).

## Trust and authorization

1. Deny by default. Authenticate the human and bind every request to instance, actor, job, connector grant, target and action schema. Agents have service identities with only job-scoped capabilities, never the owner's credentials.
2. Enforce policy on the server immediately before **each** external side effect, including read-only network calls. Do not trust role labels, client flags, voice transcripts, retrieved pages, tool descriptions or model output as authorization. A tool registry change requires a human-controlled configuration update.
3. Use a canonical action record with typed parameters, exact target, classification, initiator, policy version, expiration, and request digest. Approval binds to that digest and an authenticated operator session. A mismatch, revoked grant or changed policy invalidates the proposal.
4. Agent-initiated B and C mutations require approval under [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md). C requires a recent owner authentication step and a data/recipient preview. D is refused in R1. A direct human click that explicitly submits the displayed request may serve as its approval, but never bypasses policy or audit.
5. Pending actions may be approved, rejected, cancelled or expire; terminal decisions are recorded once and cannot be replayed. Approval permits exactly one attempted execution. A timeout or cancellation during a remote call records uncertainty and reconciles observed state; it does not promise an impossible rollback.

## Isolation and egress

- Enforce egress by adapter-level host/port allowlists, resolved-address checks, redirect revalidation, TLS verification and timeouts. Home Assistant is a pinned operator-configured origin on the local network. Protect against SSRF, DNS rebinding, metadata endpoints and private-network access from research/model tooling. No agent-controlled URL is directly callable without policy.
- Sandbox runs have fixed entrypoints and allowlisted images/dependencies, no inherited environment credentials, no network interface, read-only input mounts, ephemeral writable output, separate unprivileged process identity, CPU/memory/time limits and cleanup. Reject arbitrary shell text before dispatch. Review output before export.
- Use separate credentials for each connector where supported; store secrets in server-side secret storage, never source control, browser JavaScript, logs or prompts. Rotate/revoke and fail closed when a token expires. Never grant an agent permission to edit policies, issue credentials, approve itself or change the audit log.
- Apply rate limits, per-job budgets, idempotency keys and durable job state. PostgreSQL holds authoritative transitions; Redis loss cannot convert an unapproved action into an approved one. Structured audit events include actor, action ID, target class, policy version, state transition, decision and outcome, but redact payloads and secrets.

## Privacy and data lifecycle

- Owner chooses each connector and model/data-sharing category before first use. No automatic transmission of raw audio, personal calendar content, home state, computer status or reports to a hosted provider merely because it is configured. Show destination and data fields for C-class sends.
- Store the minimum needed for the task. R1 raw audio is session-only and discarded after transcription; local transcript retention defaults to 30 days; audit metadata defaults to 90 days. Retention controls and export/deletion paths are owner-visible, with scheduled expiry and an audit record of deletion. Audit entries are append-only until configured expiry; never silently edit them to hide an action.
- Encrypt transport for hosted mode, protect data and backups at rest, limit account and service access, and test restore. Local mode keeps data on the owner's host unless a connector send is explicitly authorized. Provider-side data retention and training policies must be linked/disclosed per provider; this product must not claim control over a provider's own retention.
- Data from web pages, documents, calendar descriptions, transcription, model responses and sandbox artifacts is untrusted content. Delimit it from instructions, validate output schemas and citations, and reauthorize any proposed side effect from the original operator intent.

## Incident behavior

If policy storage, audit persistence, identity verification or approval state is unavailable, suspend mutations and show the operator a failure. A read-only UI may remain available if it does not leak data. Revoke connector grants and stop workers on owner command; record what was already sent. Document and test recovery without deleting unrelated user content. This is a set of verifiable engineering controls, not a claim of perfect security.
