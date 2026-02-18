import json
import os
import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = "data/runs.db"


def get_db_path() -> str:
    return os.getenv("RAG_EVAL_DB_PATH", DEFAULT_DB_PATH)


def _connect() -> sqlite3.Connection:
    path = get_db_path()
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS eval_runs (
              run_id TEXT PRIMARY KEY,
              scenario TEXT NOT NULL,
              top_k INTEGER NOT NULL,
              created_at TEXT NOT NULL,
              metrics_json TEXT NOT NULL,
              failure_buckets_json TEXT NOT NULL,
              total_samples INTEGER NOT NULL
            )
            """
        )
        conn.commit()


def insert_run(record: dict) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO eval_runs (
              run_id, scenario, top_k, created_at, metrics_json, failure_buckets_json, total_samples
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record["run_id"],
                record["scenario"],
                int(record["top_k"]),
                record["created_at"],
                json.dumps(record["metrics"]),
                json.dumps(record["failure_buckets"]),
                int(record["total_samples"]),
            ),
        )
        conn.commit()


def get_run(run_id: str) -> dict | None:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM eval_runs WHERE run_id = ?", (run_id,)).fetchone()
    if not row:
        return None
    return {
        "run_id": row["run_id"],
        "scenario": row["scenario"],
        "top_k": row["top_k"],
        "created_at": row["created_at"],
        "metrics": json.loads(row["metrics_json"]),
        "failure_buckets": json.loads(row["failure_buckets_json"]),
        "total_samples": row["total_samples"],
    }


def list_runs() -> list[dict]:
    with _connect() as conn:
        rows = conn.execute("SELECT * FROM eval_runs ORDER BY created_at DESC").fetchall()
    out = []
    for row in rows:
        out.append(
            {
                "run_id": row["run_id"],
                "scenario": row["scenario"],
                "top_k": row["top_k"],
                "created_at": row["created_at"],
                "metrics": json.loads(row["metrics_json"]),
                "failure_buckets": json.loads(row["failure_buckets_json"]),
                "total_samples": row["total_samples"],
            }
        )
    return out


def clear_runs() -> None:
    with _connect() as conn:
        conn.execute("DELETE FROM eval_runs")
        conn.commit()
