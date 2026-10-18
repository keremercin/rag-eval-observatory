from collections import Counter

from rag_eval_observatory.taxonomy import classify_failure

EVALUATOR_VERSION = "heuristic-evaluator-v1"


def precision_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    top = retrieved_ids[:k]
    if not top:
        return 0.0
    hits = len(set(top).intersection(set(relevant_ids)))
    return hits / k


def recall_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    if not relevant_ids:
        return 0.0
    hits = len(set(retrieved_ids[:k]).intersection(set(relevant_ids)))
    return hits / len(relevant_ids)


def reciprocal_rank(retrieved_ids: list[str], relevant_ids: list[str]) -> float:
    for idx, rid in enumerate(retrieved_ids, start=1):
        if rid in relevant_ids:
            return 1.0 / idx
    return 0.0


def answer_relevance(answer: str, reference: str) -> float:
    a_tokens = set(answer.lower().split())
    r_tokens = set(reference.lower().split())
    if not r_tokens:
        return 0.0
    return len(a_tokens.intersection(r_tokens)) / len(r_tokens)


def evaluate_samples(samples: list[dict], top_k: int = 3) -> dict:
    if not samples:
        return {
            "metrics": {
                "precision_at_k": 0.0,
                "recall_at_k": 0.0,
                "mrr": 0.0,
                "answer_relevance": 0.0,
            },
            "failure_buckets": {
                "ok": 0,
                "hallucination": 0,
                "missed_citation": 0,
                "stale_context": 0,
            },
            "total_samples": 0,
        }

    p_total = 0.0
    r_total = 0.0
    rr_total = 0.0
    ar_total = 0.0
    failure_counts: Counter[str] = Counter()

    for row in samples:
        retrieved = row["retrieved_ids"]
        relevant = row["relevant_ids"]
        citations = row.get("citations", [])

        p_total += precision_at_k(retrieved, relevant, top_k)
        r_total += recall_at_k(retrieved, relevant, top_k)
        rr_total += reciprocal_rank(retrieved, relevant)

        overlap = answer_relevance(row.get("answer", ""), row.get("reference_answer", ""))
        ar_total += overlap

        has_citation = len(citations) > 0
        cites_relevant = bool(set(citations).intersection(set(relevant)))
        bucket = classify_failure(
            has_citation=has_citation,
            cites_relevant=cites_relevant,
            answer_overlap=overlap,
        )
        failure_counts[bucket] += 1

    n = len(samples)
    return {
        "metrics": {
            "precision_at_k": round(p_total / n, 4),
            "recall_at_k": round(r_total / n, 4),
            "mrr": round(rr_total / n, 4),
            "answer_relevance": round(ar_total / n, 4),
        },
        "failure_buckets": {
            "ok": failure_counts.get("ok", 0),
            "hallucination": failure_counts.get("hallucination", 0),
            "missed_citation": failure_counts.get("missed_citation", 0),
            "stale_context": failure_counts.get("stale_context", 0),
        },
        "total_samples": n,
    }
