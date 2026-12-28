# J.A.R.V.I.S-F.R.I.D.A.Y

Development foundation for the J.A.R.V.I.S. 2.0 command center and F.R.I.D.A.Y. laboratory. The legacy read-only status page and a separate versioned FastAPI health/readiness API exist. No agents, authentication, approvals or integrations are implemented. Read the [charter](docs/PRODUCT_CHARTER.md), [scope](docs/SYSTEM_SCOPE.md) and [contributor guide](docs/CONTRIBUTING.md).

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

In a separate terminal, run `make api` to start the FastAPI foundation on `127.0.0.1:8001`. GET `/api/v1/health` returns typed service status; GET `/api/v1/readiness` evaluates declared required dependencies. The OpenAPI schema is available at `/api/v1/openapi.json`. An empty required-dependency list means only the HTTP process is ready. If you declare PostgreSQL or Redis without injecting a working probe, readiness returns 503. Live database/cache probes and external integrations are not yet implemented. Production mode is refused.

## Checks, identical in CI

`make check` runs contract checks, backend lint/type/tests, and frontend lint/type/build/tests in order, stopping on failure. Individual targets are `make check-contracts`, `make backend-lint`, `make backend-type`, `make backend-test`, `make frontend-lint`, `make frontend-type`, `make frontend-build`, and `make frontend-test`. Backend uses Ruff, mypy and unittest; frontend uses Biome, TypeScript and Node's test runner. CI installs the same dependencies and runs `make check`.

## Structure and configuration

`backend/` holds Python; `frontend/` holds TypeScript; `packages/contracts/` holds the legacy shared status schema and client type guard; `infra/config/` holds separate development, test and production examples; `scripts/` and `tests/` hold checks; `docs/` holds decisions; `.github/workflows/` holds CI. The root, backend and frontend `.env.example` files contain no secrets and are not loaded implicitly. Export `APP_ENV`, `APP_HOST`, or `APP_PORT` to override the legacy server defaults (`development`, `127.0.0.1`, `8000`). `make api` uses port 8001 and loopback. The FastAPI process also accepts `APP_CORS_ORIGINS` and `APP_REQUIRED_DEPENDENCIES` as JSON arrays, and `APP_READINESS_TIMEOUT_SECONDS` (0–10 seconds, exclusive of zero). Development allows only the local frontend origins by default; test allows none. See [backend decisions](docs/BACKEND_FOUNDATION.md) and [monorepo decisions](docs/MONOREPO_DECISIONS.md).
