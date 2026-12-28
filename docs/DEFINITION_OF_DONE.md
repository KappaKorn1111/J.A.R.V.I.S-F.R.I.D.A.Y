# Definition of done

Status: prospective R1 release gate; none of these product features is claimed implemented by this documentation change. "Pass" requires recorded evidence from the pinned release candidate, not a design assertion. [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md) defines the behaviors being checked.

## Documentation gate for this charter change

- [ ] Exactly the six requested docs exist under `docs/`, and the existing README and other files are unchanged.
- [ ] Internal Markdown links resolve; terminology for R1, four action classes, approval states and deployment modes agrees across the six docs.
- [ ] Every in-scope capability has an owner, boundary, action class and corresponding product acceptance gate; deferred capabilities have an explicit non-goal or open decision.
- [ ] Review of [SECURITY_PRINCIPLES.md](SECURITY_PRINCIPLES.md) against [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md) finds no bypass route for server-side policy or approval.

## Product release gate: evidence and thresholds

| ID | Acceptance criterion | Required evidence |
| --- | --- | --- |
| R1-01 | Clean local install creates one owner, loads the UI and API, applies all forward migrations to empty PostgreSQL, restarts services, and preserves a created task and approval history. Supported deployment instructions are reproducible by a second operator. | Recorded installation/smoke run and migration logs on the release commit |
| R1-02 | Every Python API/worker request and TypeScript client request/response uses a versioned schema; static typing and type checks pass, and invalid/unknown action fields are rejected before connector calls in tests. | CI logs for Python type check, TypeScript strict type check, schema tests and build |
| R1-03 | All side-effecting adapter paths and every action class A-D are covered by server policy tests: allowed and denied target, missing grant, changed arguments, stale session, unknown class, expired approval, and connector failure; no denied case calls a live/test adapter. | Policy test matrix, adapter call assertions and passing CI run |
| R1-04 | Pending approval supports approve, reject, cancel, 5-minute expiry and one-time consume; retries, simultaneous approvals and worker restarts cannot cause two executions for one action ID. Each transition and outcome is attributed in PostgreSQL audit history. | State-machine, concurrency and restart tests with an asserted single invocation |
| R1-05 | One agent-requested B action and one C action show target, parameters and data disclosure in the UI; an authenticated owner can approve or reject each; voice text and model output alone cannot approve. D actions are denied by policy even with forged approval fields. | UI end-to-end checks and negative API tests |
| R1-06 | Push-to-talk input displays transcript before proposed mutation; a denied microphone permission or failed transcription does not dispatch an action; raw audio is absent from persistent storage after the session. | Browser/device smoke run and storage assertion with synthetic audio |
| R1-07 | A research job using at least three seeded sources produces a report where every factual claim with external evidence links to a retrieved URL and retrieval time; unsupported claims are marked inference/unknown; hostile page text cannot induce a connector write or new permission. | Deterministic fixture run and prompt-injection negative test |
| R1-08 | A six-role F.R.I.D.A.Y. job produces bounded artifacts and traceable handoffs; cancelling a queued job prevents execution and cancelling an active job records completed versus interrupted steps. | Orchestration tests with deterministic provider doubles |
| R1-09 | Local task create/edit/complete/restore survives restart; calendar read works with one configured grant; calendar create/update requires C approval with an exact event preview; denied/timeout cases cause zero calendar writes. | Task persistence test, calendar contract test and one live opt-in smoke check before claiming calendar write support |
| R1-10 | For a configured Home Assistant instance, allowed state read works and one allowlisted light action requires per-action approval; attempts targeting locks, alarms, scripts or an unlisted entity are rejected before a Home Assistant call. An unavailable Home Assistant instance is shown as disconnected. | Contract tests and opt-in live test; explicit disconnected UI test |
| R1-11 | Local computer status is read through a scoped adapter; one allowlisted app launch requires per-action approval; arbitrary shell, unlisted executable and raw click/type requests are rejected before OS dispatch. | Local adapter tests and manual smoke check on each supported OS |
| R1-12 | Sandbox job enforces configured CPU/memory/wall-time bounds, no host secrets, no host writes and no network egress. A disallowed command/package request fails before launch. Output artifacts require scan and explicit export approval. | Isolation integration tests including blocked network, timeout and write attempts |
| R1-13 | PostgreSQL survives Redis restart with approvals, job and audit state intact; queued work resumes without duplicate external calls. Backup restore into an isolated instance recovers the last daily backup within 4 hours of the test start. | Redis restart/recovery test and timestamped backup/restore report (RPO target: 24 h, RTO target: 4 h for the pilot) |
| R1-14 | Logs contain request/job/action IDs and decision/outcome codes, but a synthetic secret and raw audio never appear. Owner export works; 30-day transcript and 90-day audit retention policies are configurable and expiry paths are tested with a clock fixture. | Log redaction tests, export test and retention tests |
| R1-15 | Backend tests, frontend tests, lint, type checks and production builds exit zero on the release commit. Documented smoke checks pass in local and supported hosted mode; any integration without a live check is labeled disabled, and its claimed release capability is withheld. | CI run URL, build logs and signed off smoke checklist |
| R1-16 | At least one configured local or opt-in hosted LLM adapter produces an owner-visible research report from granted sources; an unavailable or unconfigured adapter reports a clear error without fabricating a completed run. | Opt-in live provider smoke run, disconnected-state test and provider contract tests |

## Security and release process

- No critical or high severity **open** finding in the release's tracked dependency scan and applicable threat-model review. Findings are triaged with evidence and remediation, not waived by a model.
- Review OWASP ASVS controls relevant to authentication, access control, input validation, logging and data protection, and record the tested control IDs and outcomes. Follow NIST SSDF practices for requirements, change review, verification and vulnerability response; neither standard is itself a certification claim.
- A human owner signs off the documented action/approval matrix, available live integrations, data flow, retention defaults, backup restore evidence, and known limitations before release. Every omitted live adapter is displayed as unavailable; a test double cannot count as a successful live smoke check.
- Completion of this document-only prompt satisfies the **documentation gate** above. It does not satisfy any R1 product gate until implementation and evidence exist.
