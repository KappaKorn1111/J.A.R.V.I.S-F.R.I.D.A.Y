# J.A.R.V.I.S-F.R.I.D.A.Y

Development foundation for the J.A.R.V.I.S. 2.0 command center and F.R.I.D.A.Y. laboratory. **Only a read-only status endpoint and a static status page exist.** No agents, authentication, approvals or integrations are implemented. Read the [charter](docs/PRODUCT_CHARTER.md), [scope](docs/SYSTEM_SCOPE.md) and [contributor guide](docs/CONTRIBUTING.md).

## Install and run

Requirements: Python 3.12, Node.js 24, pnpm 11.25.0, and make. From the repository root:

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -e './backend[dev]'
pnpm install --frozen-lockfile
make check
make dev
```

Open http://127.0.0.1:8000/. The backend serves the compiled frontend and responds to GET `/healthz` and `/api/status`; it rejects mutations. Rebuild TypeScript after edits with `make frontend-build`, then reload. Ctrl+C stops the development server. There is no production server.

## Checks, identical in CI

`make check` runs contract checks, backend lint/type/tests, and frontend lint/type/build/tests in order, stopping on failure. Individual targets are `make check-contracts`, `make backend-lint`, `make backend-type`, `make backend-test`, `make frontend-lint`, `make frontend-type`, `make frontend-build`, and `make frontend-test`. Backend uses Ruff, mypy and unittest; frontend uses Biome, TypeScript and Node's test runner. CI installs the same dependencies and runs `make check`.

## Structure and configuration

`backend/` holds Python; `frontend/` holds TypeScript; `packages/contracts/` holds the shared status schema and client type guard; `infra/config/` holds separate development, test and production examples; `scripts/` and `tests/` hold checks; `docs/` holds decisions; `.github/workflows/` holds CI. The root, backend and frontend `.env.example` files contain no secrets and are not loaded implicitly. Export `APP_ENV`, `APP_HOST`, or `APP_PORT` to override the defaults (`development`, `127.0.0.1`, `8000`). Production mode fails closed until a reviewed server with authentication and deployment controls exists. See [decisions](docs/MONOREPO_DECISIONS.md).
