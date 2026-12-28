.PHONY: dev api check check-contracts backend-lint backend-type backend-test frontend-lint frontend-type frontend-build frontend-test format
PYTHON ?= python
PNPM ?= pnpm

dev: frontend-build
	APP_ENV=development $(PYTHON) -m jarvis_friday.server

api:
	APP_ENV=development APP_PORT=8001 $(PYTHON) -m app

check: check-contracts backend-lint backend-type backend-test frontend-lint frontend-type frontend-build frontend-test

check-contracts:
	$(PYTHON) scripts/check_contracts.py

backend-lint:
	$(PYTHON) -m ruff check backend/src backend/app backend/tests tests scripts
	$(PYTHON) -m ruff format --check backend/src backend/app backend/tests tests scripts

backend-type:
	$(PYTHON) -m mypy backend/src backend/app

backend-test:
	$(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) -m unittest discover -s backend/tests -v

frontend-lint:
	$(PNPM) --dir frontend lint

frontend-type:
	$(PNPM) --dir frontend typecheck

frontend-build:
	$(PNPM) --dir frontend build

frontend-test: frontend-build
	$(PNPM) --dir frontend test

format:
	$(PYTHON) -m ruff format backend/src backend/app backend/tests tests scripts
	$(PNPM) --dir frontend format
