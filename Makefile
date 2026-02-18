.PHONY: install run test lint

install:
	python -m venv .venv && . .venv/bin/activate && pip install -e .[dev]

run:
	uvicorn rag_eval_observatory.api.main:app --reload --port 8800

test:
	pytest

lint:
	ruff check src tests
