# Architecture

## Components
- FastAPI service: `src/rag_eval_observatory/api/main.py`
- Dataset loaders: `src/rag_eval_observatory/datasets.py`
- Evaluation engine: `src/rag_eval_observatory/evaluate.py`
- Failure taxonomy: `src/rag_eval_observatory/taxonomy.py`
- SQLite persistence: `src/rag_eval_observatory/db.py`

## Data flow
1. Client calls `POST /v1/eval/run` with `scenario` and `top_k`.
2. Scenario dataset is loaded (legal/support).
3. Retrieval and answer metrics are computed.
4. Failures are bucketed (`hallucination`, `missed_citation`, `stale_context`).
5. Run result is persisted in SQLite and can be queried by run id.
