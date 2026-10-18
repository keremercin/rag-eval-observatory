# rag-eval-observatory

[![CI](https://github.com/keremercin/rag-eval-observatory/actions/workflows/ci.yml/badge.svg)](https://github.com/keremercin/rag-eval-observatory/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688)

Small fixture evaluator for retrieval lists, answer text, and citations. It does not call a live RAG system or run retrieval/generation itself.

## Problem
This repository provides repeatable calculations over fixed built-in `legal` and `support` examples. It is a code-path demonstration, not evidence of general RAG quality.

## Architecture
- API: `src/rag_eval_observatory/api/main.py`
- Datasets: legal + support (`src/rag_eval_observatory/datasets.py`)
- Evaluation engine: `src/rag_eval_observatory/evaluate.py`
- Error taxonomy: `src/rag_eval_observatory/taxonomy.py`
- Persistence: SQLite run store (`src/rag_eval_observatory/db.py`)

See `docs/ARCHITECTURE.md`.

## Local Run
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
python scripts/init_db.py
uvicorn rag_eval_observatory.api.main:app --reload --port 8800
```

Optional DB path override:
```bash
export RAG_EVAL_DB_PATH=data/runs.db
```

## API Spec
- `GET /health`
- `GET /version`
- `POST /v1/eval/run`
- `GET /v1/eval/{run_id}`
- `GET /v1/eval/summary`

Each run stores `evaluation_kind`, `dataset_version`, and `evaluator_version` alongside its metrics. Response envelope:
```json
{
  "status": "ok",
  "data": {},
  "meta": {"app_version": "0.1.0", "latency_ms": null},
  "error": null
}
```

## Evaluation
```bash
pytest
```

Benchmark artifacts:
- `reports/benchmark.md`
- `reports/metrics.json`

## Results
The API evaluates retrieval IDs, reference-answer overlap, and citation IDs already present in the fixed fixtures. It returns `precision@k`, `recall@k`, `mrr`, heuristic answer overlap, and failure buckets. The endpoint does not send queries to a RAG system, and its scores do not measure that system's behavior.

## Limitations
- Fixed built-in fixture scenarios only (`legal` and `support`)
- Heuristic token-overlap answer scoring
- No live retrieval or generation, external-results input, baseline comparison, or threshold enforcement

## Roadmap
- Add persistence backend for run history
- Add LLM-judge optional evaluation mode
- Add external retrieval/answer/citation input with an explicit schema
- Add baseline comparison and threshold enforcement before using regression-gate language

## Docs
- `docs/ARCHITECTURE.md`
- `docs/CASE_STUDY.md`
- `docs/DEMO_SCRIPT_90S.md`
- `SECURITY.md`
