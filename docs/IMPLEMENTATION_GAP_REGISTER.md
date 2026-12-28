# Implementation gap register

Baseline: audited `main` commit `3e46f4870df4ebd3d7d1b39ad13667950dd7ec13`. Evidence [E1-E5] is defined in [SOURCES.md](SOURCES.md). The status terms are exactly: **Existing and verified**, **Existing but incomplete**, **Missing**, **Conflicting**, **Unsafe**, **Unknown and requiring investigation**. A missing control is a release blocker if its related action is enabled; it is not proof of a vulnerability in running code, since no application runs yet.

Severity is prioritized for the intended product: **Critical** = unsafe to enable any action or claim product release; **High** = blocks a core R1 capability or verification gate; **Medium** = affects release governance, coverage or a scoped integration; **Low** = documentation hygiene. Order is a proposed dependency sequence, not a claim that implementation has begun.

| ID / order | Severity | Capability or risk | Status | Evidence / next verifiable milestone |
| --- | --- | --- | --- | --- |
| G-01 / 1 | Critical | Owner identity, server-side authorization and default-deny policy | Missing | No backend [E1]. Establish typed principal, grant, target and action class; negative policy tests before connecting any action adapter (R1-02/03). |
| G-02 / 2 | Critical | Approval lifecycle, one-time action consumption, cancellation and durable audit | Missing | No implementation [E1]. PostgreSQL-backed states, recheck at dispatch, race/restart/idempotency tests (R1-04/05). |
| G-03 / 3 | Critical | Network/OS/sandbox effect isolation | Missing | No code or runner [E1]. Deny-all default, scoped egress, fixed sandbox entrypoints, resource limits and failure tests before enabling research fetch, computer or prototype execution (R1-03/11/12). |
| G-04 / 4 | High | Runtime, package selection, typed schemas and data migrations | Missing | No manifests or pinned versions [E1]. Choose supported Python/Node/PG versions; define schema revisions, migration apply/recovery checks (R1-01/02). |
| G-05 / 5 | High | PostgreSQL durable state; Redis transient coordination | Missing | No config/DB/worker [E1]. Build grants/jobs/tasks/audit state and Redis-loss recovery (R1-01/13). |
| G-06 / 6 | High | Secret/config management and privacy lifecycle | Missing | No environment template or service [E1]. Define server-side config, redaction, retention defaults, export/delete and test traces (R1-14). |
| G-07 / 7 | High | Typed Python API/orchestrator and F.R.I.D.A.Y. job roles | Missing | No API/worker [E1]. Build six bounded roles, job manifests, cancellation, traceable handoffs with deterministic provider doubles (R1-08). |
| G-08 / 8 | High | TypeScript operator UI and local task management | Missing | No frontend or task code [E1]. Accessible request/approval UI and persisted task lifecycle; browser checks (R1-05/09). |
| G-09 / 9 | High | Research retrieval, sources and reporting | Missing | No connector/reporting code [E1]. Allowlisted read path, cited report, prompt-injection negative test, explicit export approval (R1-07). |
| G-10 / 10 | High | LLM provider boundary and one usable live provider | Missing | No packages/config [E1]. Server-held credentials or local model config, deterministic double and opt-in live smoke check; failure state visible (R1-16). |
| G-11 / 11 | High | Automated tests, type checks, builds and smoke checks in CI | Missing | No workflows or scripts [E1]. Add reproducible local commands and CI; record run evidence before any release (R1-15). |
| G-12 / 12 | Medium | Voice push-to-talk, optional speech output | Missing | No UI, audio or adapter [E1]. Transcript review, microphone denial path, raw-audio nonretention test (R1-06). |
| G-13 / 13 | Medium | Calendar read/write | Unknown and requiring investigation | No configured provider [E1, E3]. D-011 must choose provider and target/permission model; until then write disabled, double only, live read/write gate withheld (R1-09). |
| G-14 / 14 | Medium | Home Assistant read and noncritical light control | Missing | No adapter [E1]. Origin/entity allowlist, disconnected UI, denied lock/script tests, owner-approved live smoke check (R1-10). Actual instance availability is unknown. |
| G-15 / 15 | Medium | Local computer status and allowlisted app launch | Unknown and requiring investigation | No local adapter and supported OS undecided (D-013) [E1, E3]. Choose OS, add typed allowlist and smoke check (R1-11). |
| G-16 / 16 | Medium | Hosted single-user mode, backup/restore and deployment | Missing | No deploy config or backups [E1]. Authenticated HTTPS, no LAN write control, restore test (R1-01/13/15); no live host claimed. |
| G-17 / 17 | Medium | `main` release protection and required checks | Unsafe | GitHub reports `protected=false`, no checks [E5]. Require review and passing CI before release; keep repository ownership in operator control. |
| G-18 / 18 | Medium | Approval exception for local draft artifacts | Conflicting | D-004 requires agent B/C approval unconditionally; SYSTEM_SCOPE grants bounded local draft writes in a preapproved manifest [E3]. Resolve in a new decision before policy schema implementation. |
| G-19 / 19 | Medium | Public source license and third-party rights | Unknown and requiring investigation | No `LICENSE`; D-012 open [E1, E3]. Choose/review license before publicly distributing source as open source; do not infer permission from public repository visibility. |
| G-20 / 20 | Low | Documentation readiness evidence | Existing but incomplete | Six charter docs are present, static checks pass, product acceptance checkboxes remain unchecked [E3, E4]. Record gate evidence once actual release work exists. |
| G-21 / 21 | Low | README project entry point | Existing but incomplete | Only title heading [E2]. After architecture is implemented, add tested install/deploy/run/check instructions. |

## Coverage summary

Major product surfaces covered: J.A.R.V.I.S. governance and approvals (G-01/02), agent roles and orchestration (G-07), voice (G-12), research (G-09), tasks (G-08), calendar (G-13), home (G-14), computer (G-15), sandbox (G-03), reporting (G-09), storage (G-05), client (G-08), hosted/local operation (G-16), provider boundary (G-10), quality and CI (G-11). No feature is marked Existing and verified because there is no application implementation. Existing and verified applies to the six design documents and README inventory in [REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md).

The suggested order makes governance, authorization and persistence prerequisites for any side effect. G-13, G-15 and G-19 are decisions/investigations; none authorizes a fabricated live adapter. A release must satisfy the precise R1 gates in [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md).
