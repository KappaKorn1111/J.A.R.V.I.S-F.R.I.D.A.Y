# Dependency and runtime baseline

Snapshot: `main` commit `3e46f4870df4ebd3d7d1b39ad13667950dd7ec13` on 2026-12-28. Repository findings are based on complete tracked tree [E1] in [SOURCES.md](SOURCES.md). This document records **observed state** rather than installing or recommending unverified versions.

| Dependency class | Status | Observation / consequence |
| --- | --- | --- |
| Python interpreter constraint | Missing | No `requires-python`, `.python-version`, Dockerfile or CI version matrix. Python 3.12.16 is present only in the audit executor [E4]. |
| Python package manager and packages | Missing | No `pyproject.toml`, requirements file, lockfile or installed project environment; direct/transitive versions unknown because none are declared. |
| Node/TypeScript runtime constraint | Missing | No `package.json` `engines`, `.nvmrc` or TS config. Node v24.24.0 and npm 11.21.3 are audit host tools only [E4]. |
| JS package manager and packages | Missing | No `package.json`, `pnpm-lock.yaml`, `package-lock.json`, `yarn.lock` or equivalent. No TS dependencies can be enumerated. |
| PostgreSQL | Existing but incomplete | Chosen in the charter as durable authority; no driver, version, schema, migrations, service manifest or live instance [E1, E3]. |
| Redis | Existing but incomplete | Chosen as optional transient coordinator; no client, version, service manifest or live instance [E1, E3]. |
| Home Assistant | Existing but incomplete | Optional adapter boundary described, no code, entity allowlist, token configuration or live connection [E1, E3]. |
| LLM and speech providers | Unknown and requiring investigation | Provider-neutral design described; no vendor selected, SDK installed, credentials inspected, or model live-tested [E1, E3]. |
| Calendar provider, local OS adapter | Unknown and requiring investigation | Explicit open decisions D-011 and D-013. No implementations or tested provider/OS claims [E1, E3]. |
| CI actions, container images, SBOM, vulnerability scanner | Missing | No workflow, pinned action SHA, image digest, SBOM, scanner config or scan report [E1]. |

**Declared direct dependencies: 0. Declared transitive dependencies: 0. Lockfiles: 0.** This means nothing is specified in the Git tree; it does not prove that a machine or a connected account has no installed software. No dependency security scan is meaningful before manifests/locks exist. Project Python/Node/PostgreSQL/Redis versions remain unselected; do not mistake audit-host tools for support commitments.

## Next dependency-control decision, before implementation

Choose supported runtimes and package managers; record them in manifests/lockfiles and CI; pin Docker images and CI actions as appropriate; document provider minimums from official integration docs at the time of implementation; record license and vulnerability review. The charter favors Python backend and TypeScript client; it does not prescribe a framework or version. A future [SOURCES.md](SOURCES.md) revision should cite the actual lockfiles and scan run IDs. No install, dependency upgrade or feature work is performed in this audit.
