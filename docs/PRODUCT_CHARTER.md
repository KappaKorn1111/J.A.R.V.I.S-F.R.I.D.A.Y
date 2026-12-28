# J.A.R.V.I.S. 2.0 + F.R.I.D.A.Y. product charter

Status: approved scope for design; not a claim that software exists. Version: 1.0 (2026-12-28).

## Mission and product contract

J.A.R.V.I.S. is the operator's central conversation, command, identity, policy, approval, and audit system. F.R.I.D.A.Y. is a research and project laboratory whose agents act only through J.A.R.V.I.S. Every agent proposal is data until a server-side policy decision permits a specific operation. The platform helps a person research, plan, manage personal information, and perform bounded actions without giving an LLM ambient authority.

This charter applies the Global Build Contract supplied with the implementation request: inspect and preserve the repository; use Python and TypeScript; use typed schemas, migrations, tests, and structured logs; guard every external side effect; support approval, rejection, cancellation, timeout, and audit for risky actions; use adapters when integrations are unavailable. [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md) defines the first release (R1); [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md) sets its release gate. These are design commitments, not implemented features.

## Target users and operator model

- **Primary user:** one technically capable individual using a browser or phone to run personal research and manage their own connected accounts and home devices.
- **Operator:** that same authenticated human owns the instance, configures each connector's scope and retention, views proposed actions, approves or rejects them, and can cancel running work. R1 has one human owner and no delegated human approvers.
- **Agents:** service identities tied to a job and a fixed role. They cannot authenticate as the operator, approve themselves, register tools, expand grants, change policy, or access another job's resources.
- **Deployment operator:** the owner runs the local service or a single-user hosted instance. Hosting and maintenance access do not silently confer access to personal content. Multi-tenant administration is outside R1.

## Core J.A.R.V.I.S. responsibilities

1. Accept typed text and optional push-to-talk voice requests; show the transcript and intended action before an approved mutation.
2. Plan tasks and route them to named capabilities through a Python orchestration API, with a TypeScript user interface for status, approvals, history, and controls.
3. Manage local tasks, show authorized calendar data, and propose scoped calendar changes through a connector.
4. Perform bounded information retrieval and synthesize answers with source links, dates, uncertainty, and clear separation between retrieved evidence and model inference.
5. Show allowlisted Home Assistant entity state and propose permitted device actions; show bounded local computer state and propose permitted application launches.
6. Persist job state, ownership, policy decisions, approvals, results, and audit events; recover safely after worker restarts and reject duplicate executions.
7. Expose cancel, stop, connector revoke, export, and deletion controls to the owner. All transitions pass through server-side validation and appear in audit history.

## F.R.I.D.A.Y. laboratory roles

| Role | Allowed output | Tool boundary |
| --- | --- | --- |
| Research | Source list, summaries, evidence table | Approved read-only search and retrieval only |
| Software engineering | Design and prototype proposal; files in a scoped sandbox workspace | Fixed sandbox job types, no arbitrary shell or network |
| Data analysis | Reproducible transformations, tables and charts from granted inputs | Read-only inputs and bounded sandbox outputs |
| Documentation | Draft report, methods, citations, known limitations | Local draft artifacts only; publication requires new approval |
| Quality assurance | Evidence checks, test cases and results | Cannot elevate permissions or suppress failures |
| Project management | Job plan, dependencies, progress and handoff | Proposes work; no autonomous scheduling with external effects |

A single job may use several roles, but a role name never becomes an authorization grant. J.A.R.V.I.S. evaluates each operation against the human's current policy, the job's manifest, and the specific target and parameters. A reviewer agent may report a failure, but cannot approve an action.

## Release success

R1 succeeds when a single owner can request a cited research brief, receive a reviewed F.R.I.D.A.Y. report, manage a local task, inspect an authorized calendar and Home Assistant state, use a push-to-talk interface, and approve or reject an allowlisted external action with an attributable audit trail. The measurable gates and required negative tests are in [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md). An adapter without a live connection must say so in the UI and use a deterministic test double in tests, not imply a working integration.

## Principles of ownership and change

The owner controls stored personal data and explicit connector grants. Local operation is the default; remote models, speech processors, and hosted deployment are opt-in per connector and data category. Exports and retention are defined in [SECURITY_PRINCIPLES.md](SECURITY_PRINCIPLES.md). A new capability, provider, permission class, or release scope needs a recorded decision and a corresponding testable gate. Open source is the intended distribution model; license selection is recorded as an unresolved product decision, so no license is asserted here.
