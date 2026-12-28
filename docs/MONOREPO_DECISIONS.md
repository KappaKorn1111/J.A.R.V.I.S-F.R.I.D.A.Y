# Monorepo foundation decisions

Date: 2026-12-28. These implementation choices do not change the R1 charter.

| ID | Decision | Reason and limit |
| --- | --- | --- |
| M-01 | Python 3.12 packaging with setuptools; Ruff 0.17.8, mypy 2.5.0, standard-library unittest. | Typed, installable backend without an agent framework. |
| M-02 | Node 24, pnpm 11.25.0, TypeScript 7.1.2 and Biome 2.6.12. | Plain typed UI with one lint/format tool and a frozen pnpm lockfile. |
| M-03 | Shared JSON Schema, TypeScript guard, and backend schema check. | One read-only endpoint with a reviewable cross-language contract. |
| M-04 | Loopback-only Python standard-library development server. Production mode refuses startup. | Python [warns](https://docs.python.org/3.12/library/http.server.html) that `http.server` is unsuitable for production; authentication and deployment are not implemented. |
| M-05 | Separate development, test and production examples. | Production is a fail-closed contract, not a deployed product. |

Sources: [pnpm workspace](https://pnpm.io/workspaces/), [Python packaging](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/), [TypeScript strict](https://www.typescriptlang.org/tsconfig/strict), [Biome](https://biomejs.dev/reference/cli/), [Ruff](https://docs.astral.sh/ruff/configuration/). [The repository audit](REPOSITORY_AUDIT.md) remains a pinned pre-implementation snapshot.
