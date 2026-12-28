# Evidence-first repository audit

Audit date: 2026-12-28. Baseline: `main` commit `3e46f4870df4ebd3d7d1b39ad13667950dd7ec13`, Git tree `08f5be970d0c1e859244314fd493fb7b255dc823` (recursive listing complete, `truncated=false`). Scope: the linked repository, not other projects in the workspace. Evidence identifiers and reproducible references are in [SOURCES.md](SOURCES.md). Findings are observations unless marked inference.

## Executive result

**Existing and verified:** the repository has a 25-byte title-only README and six R1 charter/design documents. No application executable or usable product is present. The design documents set acceptance gates for future work; they are not evidence that those gates have passed. The repository's `main` branch is currently unprotected. See [IMPLEMENTATION_GAP_REGISTER.md](IMPLEMENTATION_GAP_REGISTER.md) for ranked delivery order.

## Inventory by requested area

| Area | Classification | Evidence and exact baseline |
| --- | --- | --- |
| Directory structure | Existing and verified | Root `README.md`; `docs/` with `PRODUCT_CHARTER.md`, `SYSTEM_SCOPE.md`, `DEFINITION_OF_DONE.md`, `SECURITY_PRINCIPLES.md`, `NON_GOALS.md`, `DECISIONS.md`. No other tracked paths in complete recursive Git tree [E1]. |
| Backend and orchestration | Missing | No Python source, application entrypoint, API, service package, policy engine, adapter or worker in [E1]. |
| Frontend/client | Missing | No TypeScript, UI source, static assets, `package.json`, or build output in [E1]. |
| Runtime versions | Unknown and requiring investigation | No `.python-version`, `.nvmrc`, `engines`, `requires-python`, container image or CI matrix in [E1]. Audit executor reports Python `3.12.16`, Node `v24.24.0`, npm `11.21.3`, Git `2.56.1` [E4]; these are **host tools, not project requirements or supported versions**. |
| Package managers | Missing | No `pyproject.toml`, `requirements*.txt`, `Pipfile`, `poetry.lock`, `uv.lock`, `package.json` or JS lockfile. No project-selected package manager [E1]. |
| Environment/configuration files | Missing | No `.env`, `.env.example`, deployment config, secret provider config, or `.gitignore` tracked in repository [E1]. The executor's `.codex/config.toml` is workspace metadata and is not a repository file [E4]. Do not create a `.env` containing real credentials. |
| Tests and fixtures | Missing | No `tests/`, `test_*.py`, `*.test.ts`, browser tests, contract fixtures or test configuration [E1]. |
| Build/test scripts | Missing | No Makefile, task runner config, `scripts/`, backend manifest, frontend manifest, container build or deploy scripts [E1]. Executable `pytest`, `npm test`, type-check and build commands **cannot be identified or run for this project**. |
| CI configuration | Missing | No `.github/workflows/` in full Git tree [E1]. GitHub Actions workflow API was not available through the connected fetch route; the complete tracked tree is sufficient to establish that no workflow is defined at this commit. |
| Existing dependencies | Missing | No declared or locked Python/JS packages, no installed project environment, no SBOM; Python, TypeScript, PostgreSQL, Redis, Home Assistant and LLM providers are design boundaries only [E1, E3]. See [DEPENDENCY_BASELINE.md](DEPENDENCY_BASELINE.md). |
| Security-sensitive code | Missing | No code to inspect for authentication, approval validation, egress, secret storage, sandbox isolation or audit logging [E1]. A pattern scan of the existing docs found no matching secret-like literals [E4]; this is not a full secrets audit and absence of code is not a security assurance. |
| Existing unfinished features | Existing but incomplete | Six documents contain intended capabilities and 16 prospective R1 product release gates; none of those features is implemented. README contains only a heading [E2, E3]. |
| Conflicting statements | Conflicting | [DECISIONS.md](DECISIONS.md) D-004 says agent B/C mutations require action-bound approval without qualification; [SYSTEM_SCOPE.md](SYSTEM_SCOPE.md) allows bounded local draft writes under an approved job manifest. Document the exact exception consistently before implementing policy. |
| Branch governance | Unsafe | `main` reports `protected=false` and no required checks [E5]. This is a release/integrity risk, **not evidence of an exploit or an unsafe running application**. |
| External credentials/connectivity | Unknown and requiring investigation | No evidence that a calendar provider, Home Assistant instance, LLM provider, voice engine, PostgreSQL or Redis is connected; no user environment or external accounts were probed. Decisions D-011 through D-013 remain open [E3]. |

## Checks actually run

| Check | Result | Limit |
| --- | --- | --- |
| GitHub recursive tree enumeration at pinned commit | PASS: 7 tracked files plus `docs/` tree, `truncated=false` [E1] | Only tracked files on the audited commit; says nothing about other branches or machines. |
| Local mirror hash comparison | PASS: all six charter document blob hashes match remote tree [E1, E4] | Local scratch is not a Git checkout; README was read through GitHub [E2]. |
| UTF-8, top-level heading, terminal newline, trailing whitespace, internal Markdown links | PASS for six existing docs [E4] | Structural check, not a full Markdown rendering/a11y audit. |
| Gate and decision inventory | PASS: 16 R1 gates and 13 decisions in existing docs [E3, E4] | Counts do not mean gates are implemented or satisfied. |
| Secret-like pattern scan of docs | No matches; `rg` exit 1 means zero matches [E4] | Regex is limited; no application files or runtime secrets were inspected. |
| Backend unit/integration tests, frontend tests, type checks, build and smoke checks | NOT RUN: no source, manifest, commands or running service [E1] | An empty project cannot yield a meaningful product PASS. |
| GitHub Actions | NOT RUN: no workflow tracked at audited commit [E1] | No CI evidence exists. |

## Scope judgment and immediate order

The documentation gate can be checked structurally. The R1 product definition of done is **not met**: there is no backend, frontend, test suite or live integration. First align the approval exception, choose explicit runtime/package boundaries, then build identity/policy/durable audit before allowing any adapter to perform an external action. Keep all integrations disabled until their own contract, negative tests and approval checks pass. This is an audit, not a product implementation.
