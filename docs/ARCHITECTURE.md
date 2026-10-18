# Architecture

## Components
- FastAPI service: `src/rag_eval_observatory/api/main.py`
- Dataset loaders: `src/rag_eval_observatory/datasets.py`
- Evaluation engine: `src/rag_eval_observatory/evaluate.py`
- Failure taxonomy: `src/rag_eval_observatory/taxonomy.py`
- SQLite persistence: `src/rag_eval_observatory/db.py`

## Data flow
1. Client calls `POST /v1/eval/run` with `scenario` and `top_k`.
2. The API loads fixed built-in legal/support fixture rows containing prefilled retrieval IDs, answers, references, and citations.
3. Deterministic retrieval metrics and heuristic answer overlap are computed from those rows; no RAG system is called.
4. Failures are bucketed (`hallucination`, `missed_citation`, `stale_context`).
5. The fixture dataset and evaluator version are stored in SQLite with each run.

Run history is not a regression gate: there is no baseline comparison or threshold check.
