# Contributing

This is a development foundation, not a working assistant. Read [scope](SYSTEM_SCOPE.md), [security](SECURITY_PRINCIPLES.md), [gaps](IMPLEMENTATION_GAP_REGISTER.md), and [monorepo decisions](MONOREPO_DECISIONS.md) first.

1. Install as documented in the [README](../README.md). Keep legacy Python in `backend/src` and the versioned API in `backend/app`; keep TypeScript in `frontend/src`, shared artifacts in `packages/contracts`, and cross-component checks under `scripts` or `tests`.
2. Run `make check` before proposing a change. `make format` applies Python and TypeScript formatting; rerun checks afterwards. CI runs the same `make check`.
3. Update schema, Python payload, TypeScript guard and tests together. Add migrations when durable storage is introduced.
4. Test failure paths. Do not give agents arbitrary execution, bypass server-side policy, hide failed checks, commit credentials, or claim a test double is a live integration.
5. Describe what changed, why, checks executed and remaining limits. Resolve the documented approval wording conflict before adding agent actions.

There is no LICENSE yet (D-012). Public visibility alone does not grant an open-source license.
