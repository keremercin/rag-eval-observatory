from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from rag_eval_observatory.datasets import DATASET_VERSION, load_dataset
from rag_eval_observatory.db import get_run, init_db, insert_run, list_runs
from rag_eval_observatory.evaluate import EVALUATOR_VERSION, evaluate_samples
from rag_eval_observatory.response import APP_VERSION, api_response

app = FastAPI(title="RAG Eval Observatory", version=APP_VERSION)
init_db()


class EvalRunRequest(BaseModel):
    scenario: str = Field(default="legal", pattern="^(legal|support)$")
    top_k: int = Field(default=3, ge=1, le=10)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=api_response(
            status="error",
            error={
                "code": "VALIDATION_ERROR",
                "message": "Invalid request payload",
                "details": exc.errors(),
            },
        ),
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(_: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=api_response(
            status="error",
            error={"code": "HTTP_ERROR", "message": str(exc.detail)},
        ),
    )


@app.get("/health")
def health() -> dict:
    return api_response(data={"service": "rag-eval-observatory"})


@app.get("/version")
def version() -> dict:
    return api_response(data={"service": "rag-eval-observatory", "version": APP_VERSION})


@app.post("/v1/eval/run")
def run_eval(req: EvalRunRequest) -> dict:
    samples = load_dataset(req.scenario)
    out = evaluate_samples(samples, top_k=req.top_k)
    run_id = str(uuid4())
    record = {
        "run_id": run_id,
        "scenario": req.scenario,
        "top_k": req.top_k,
        "evaluation_kind": "built_in_fixture",
        "dataset_version": DATASET_VERSION,
        "evaluator_version": EVALUATOR_VERSION,
        "created_at": datetime.now(timezone.utc).isoformat(),
        **out,
    }
    insert_run(record)
    return api_response(data=record)


@app.get("/v1/eval/summary")
def get_eval_summary() -> dict:
    runs = list_runs()
    if not runs:
        return api_response(data={"total_runs": 0, "scenarios": {}, "avg_metrics": {}})

    scenario_counts: dict[str, int] = {}
    avg = {"precision_at_k": 0.0, "recall_at_k": 0.0, "mrr": 0.0, "answer_relevance": 0.0}

    for run in runs:
        scenario = run["scenario"]
        scenario_counts[scenario] = scenario_counts.get(scenario, 0) + 1
        for k in avg:
            avg[k] += run["metrics"][k]

    n = len(runs)
    avg = {k: round(v / n, 4) for k, v in avg.items()}
    return api_response(data={"total_runs": n, "scenarios": scenario_counts, "avg_metrics": avg})


@app.get("/v1/eval/{run_id}")
def get_eval_run(run_id: str) -> dict:
    run = get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    return api_response(data=run)
