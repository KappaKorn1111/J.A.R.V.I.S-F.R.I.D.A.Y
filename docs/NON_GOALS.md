# R1 non-goals and deferred work

These exclusions constrain the first release defined in [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md). Adding one requires a new decision, threat review and acceptance tests; a model cannot waive an exclusion.

| Excluded from R1 | Reason / possible later gate |
| --- | --- |
| General autonomous digital-life operating system, indefinite unattended delegation or self-modifying agents | No bounded approval or recovery model for open-ended work |
| Arbitrary shell execution, unrestricted URLs, package installs during runs, or agent-authored tool registration | Violates fixed policy and sandbox boundaries |
| Destructive actions: permanent deletion, mass edits, payments, purchases, credential exposure | Requires separate risk/restore and human authorization design |
| Safety and security critical home actions: locks, alarms, garage, cameras, heating/cooling and medical devices | Physical consequence cannot be treated as a routine reversible light action |
| Generic desktop UI automation, keystrokes/clicks, unrestricted file access or remote desktop | Targets and effects cannot be safely described by R1 action schemas |
| Always-on microphones, passive recording, facial/voice identity proof or voice-only approvals | Consent, reliability and privacy controls require separate design |
| Autonomous email/text/social posting or calendar invitations to new recipients | Sharing data with others needs a later communications model |
| Bulk calendar changes, recurring-series mutation or event deletion | Need provider-specific conflict and recovery tests |
| Multi-tenant SaaS, shared household roles, delegated approvers or organization-wide policy | R1 operator is one authenticated owner |
| Direct cloud-to-LAN access, arbitrary tunnels or a generic private-network bridge | Hosted mode does not have ambient local authority |
| Mandatory use of one paid LLM, speech provider, calendar provider or home service | Adapters remain replaceable; live integrations are declared individually |
| Guarantees of correctness, safety, zero provider data retention or perfect offline operation | Require evidence beyond this charter; local-first can still use an opt-in provider |

R1 may include a bounded prototype artifact inside a sandbox; that does not mean the resulting software is production-ready. A missing live integration is visible as unavailable and cannot be counted as meeting its live acceptance criterion. See [DECISIONS.md](DECISIONS.md) for unresolved provider and license choices.
