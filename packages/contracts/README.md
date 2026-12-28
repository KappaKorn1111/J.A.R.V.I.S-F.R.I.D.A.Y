# Shared API contract

`status.schema.json` defines `GET /api/status`. `src/status.ts` is the TypeScript type/guard; the Python response is checked against the schema in `scripts/check_contracts.py`. Change schema and both implementations together. No agent actions are defined.
