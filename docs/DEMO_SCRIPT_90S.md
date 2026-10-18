# 90-Second Demo Script

## 0-20s: Problem framing
"RAG demos are easy; reproducible evaluation is the hard part."

## 20-55s: Run an evaluation
- Call `POST /v1/eval/run` with `scenario=legal`
- Show returned metrics and failure buckets

## 55-75s: Compare and inspect
- Call `GET /v1/eval/{run_id}`
- Call `GET /v1/eval/summary`

## 75-90s: Hiring close
"This demo runs deterministic metrics over built-in fixtures. It does not call a RAG system, compare a baseline, or enforce a quality gate."
