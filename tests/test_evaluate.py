from rag_eval_observatory.evaluate import (
    answer_relevance,
    evaluate_samples,
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
)
from rag_eval_observatory.taxonomy import classify_failure


def test_precision_at_k() -> None:
    assert precision_at_k(["a", "b", "c"], ["a"], 3) == 1 / 3


def test_precision_empty_top() -> None:
    assert precision_at_k([], ["a"], 3) == 0.0


def test_recall_at_k() -> None:
    assert recall_at_k(["x", "y", "z"], ["y"], 3) == 1.0


def test_reciprocal_rank_first_hit() -> None:
    assert reciprocal_rank(["a", "b"], ["a"]) == 1.0


def test_reciprocal_rank_second_hit() -> None:
    assert reciprocal_rank(["a", "b"], ["b"]) == 0.5


def test_reciprocal_rank_no_hit() -> None:
    assert reciprocal_rank(["a", "b"], ["c"]) == 0.0


def test_answer_relevance_overlap() -> None:
    score = answer_relevance("payment within 15 days", "payment within 15 days")
    assert score == 1.0


def test_answer_relevance_partial() -> None:
    score = answer_relevance("payment soon", "payment within 15 days")
    assert 0 < score < 1


def test_taxonomy_hallucination() -> None:
    out = classify_failure(has_citation=False, cites_relevant=False, answer_overlap=0.9)
    assert out == "hallucination"


def test_taxonomy_missed_citation() -> None:
    out = classify_failure(has_citation=True, cites_relevant=False, answer_overlap=0.9)
    assert out == "missed_citation"


def test_taxonomy_stale_context() -> None:
    out = classify_failure(has_citation=True, cites_relevant=True, answer_overlap=0.1)
    assert out == "stale_context"


def test_taxonomy_ok() -> None:
    out = classify_failure(has_citation=True, cites_relevant=True, answer_overlap=0.9)
    assert out == "ok"


def test_evaluate_samples_empty() -> None:
    out = evaluate_samples([], top_k=3)
    assert out["total_samples"] == 0


def test_evaluate_samples_counts() -> None:
    samples = [
        {
            "retrieved_ids": ["a", "b", "c"],
            "relevant_ids": ["a"],
            "answer": "payment in 15 days",
            "reference_answer": "payment 15 days",
            "citations": ["a"],
        },
        {
            "retrieved_ids": ["x", "y", "z"],
            "relevant_ids": ["y"],
            "answer": "unknown text",
            "reference_answer": "high severity",
            "citations": [],
        },
    ]
    out = evaluate_samples(samples, top_k=3)
    assert out["total_samples"] == 2
    assert "metrics" in out
    assert "failure_buckets" in out
