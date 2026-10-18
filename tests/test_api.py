import pytest
from fastapi.testclient import TestClient

from rag_eval_observatory.api.main import app
from rag_eval_observatory.db import clear_runs, init_db


@pytest.fixture(autouse=True)
def _db_isolation(tmp_path, monkeypatch):
    db_path = tmp_path / "runs.db"
    monkeypatch.setenv("RAG_EVAL_DB_PATH", str(db_path))
    init_db()
    clear_runs()
    yield
    clear_runs()


def _client() -> TestClient:
    return TestClient(app)


def test_health() -> None:
    c = _client()
    r = c.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_version() -> None:
    c = _client()
    r = c.get("/version")
    assert r.status_code == 200
    assert r.json()["data"]["version"] == "0.1.0"


def test_run_eval_legal() -> None:
    c = _client()
    r = c.post("/v1/eval/run", json={"scenario": "legal", "top_k": 3})
    assert r.status_code == 200
    body = r.json()["data"]
    assert body["scenario"] == "legal"
    assert "metrics" in body
    assert body["evaluation_kind"] == "built_in_fixture"
    assert body["dataset_version"] == "built-in-fixtures-v1"
    assert body["evaluator_version"] == "heuristic-evaluator-v1"


def test_response_marks_latency_unmeasured_and_version_as_application():
    from rag_eval_observatory.response import api_response

    metadata = api_response()["meta"]
    assert metadata["app_version"] == "0.1.0"
    assert metadata["latency_ms"] is None
    assert "model_version" not in metadata


def test_run_eval_support() -> None:
    c = _client()
    r = c.post("/v1/eval/run", json={"scenario": "support", "top_k": 2})
    assert r.status_code == 200
    assert r.json()["data"]["scenario"] == "support"


def test_get_run_by_id() -> None:
    c = _client()
    run = c.post("/v1/eval/run", json={"scenario": "legal", "top_k": 3}).json()["data"]
    r = c.get(f"/v1/eval/{run['run_id']}")
    assert r.status_code == 200
    assert r.json()["data"]["run_id"] == run["run_id"]


def test_get_run_not_found() -> None:
    c = _client()
    r = c.get("/v1/eval/not-found")
    assert r.status_code == 404
    assert r.json()["status"] == "error"


def test_summary_without_runs() -> None:
    c = _client()
    r = c.get("/v1/eval/summary")
    assert r.status_code == 200
    assert r.json()["data"]["total_runs"] == 0


def test_summary_with_runs() -> None:
    c = _client()
    c.post("/v1/eval/run", json={"scenario": "legal", "top_k": 3})
    c.post("/v1/eval/run", json={"scenario": "support", "top_k": 3})
    r = c.get("/v1/eval/summary")
    assert r.status_code == 200
    assert r.json()["data"]["total_runs"] == 2


def test_invalid_scenario_validation_error() -> None:
    c = _client()
    r = c.post("/v1/eval/run", json={"scenario": "finance", "top_k": 3})
    assert r.status_code == 422
    assert r.json()["error"]["code"] == "VALIDATION_ERROR"
