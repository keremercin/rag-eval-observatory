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
"This project demonstrates measurable RAG quality gates and regression-ready evaluation APIs under low budget constraints."
