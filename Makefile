.PHONY: dev check check-contracts backend-lint backend-type backend-test frontend-lint frontend-type frontend-build frontend-test format
PYTHON ?= python
PNPM ?= pnpm

dev: frontend-build
	APP_ENV=development $(PYTHON) -m jarvis_friday.server

check: check-contracts backend-lint backend-type backend-test frontend-lint frontend-type frontend-build frontend-test

check-contracts:
	$(PYTHON) scripts/check_contracts.py

backend-lint:
	$(PYTHON) -m ruff check backend/src tests scripts
	$(PYTHON) -m ruff format --check backend/src tests scripts

backend-type:
	$(PYTHON) -m mypy backend/src

backend-test:
	$(PYTHON) -m unittest discover -s tests -v

frontend-lint:
	$(PNPM) --dir frontend lint

frontend-type:
	$(PNPM) --dir frontend typecheck

frontend-build:
	$(PNPM) --dir frontend build

frontend-test: frontend-build
	$(PNPM) --dir frontend test

format:
	$(PYTHON) -m ruff format backend/src tests scripts
	$(PNPM) --dir frontend format
