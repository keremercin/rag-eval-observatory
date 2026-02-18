.PHONY: install run init-db test lint

install:
	python -m venv .venv && . .venv/bin/activate && pip install -e .[dev]

run:
	uvicorn rag_eval_observatory.api.main:app --reload --port 8800

init-db:
	python scripts/init_db.py

test:
	pytest

lint:
	ruff check src tests
