def classify_failure(*, has_citation: bool, cites_relevant: bool, answer_overlap: float) -> str:
    if not has_citation:
        return "hallucination"
    if has_citation and not cites_relevant:
        return "missed_citation"
    if answer_overlap < 0.2:
        return "stale_context"
    return "ok"
