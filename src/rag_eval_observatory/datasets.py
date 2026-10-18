DATASET_VERSION = "built-in-fixtures-v1"

LEGAL_DATASET = [
    {
        "query": "What is the payment deadline?",
        "relevant_ids": ["doc_legal_1"],
        "retrieved_ids": ["doc_legal_1", "doc_legal_2", "doc_legal_3"],
        "answer": "Payment is due within 15 days.",
        "reference_answer": "Payment within 15 days",
        "citations": ["doc_legal_1"],
    },
    {
        "query": "Can either party terminate early?",
        "relevant_ids": ["doc_legal_2"],
        "retrieved_ids": ["doc_legal_4", "doc_legal_2", "doc_legal_6"],
        "answer": "Either party may terminate with 30 days written notice.",
        "reference_answer": "30 days written notice",
        "citations": ["doc_legal_2"],
    },
    {
        "query": "Is confidentiality required?",
        "relevant_ids": ["doc_legal_3"],
        "retrieved_ids": ["doc_legal_3", "doc_legal_8", "doc_legal_9"],
        "answer": "Yes, confidentiality obligations apply.",
        "reference_answer": "Confidentiality obligations apply",
        "citations": ["doc_legal_3"],
    },
]

SUPPORT_DATASET = [
    {
        "query": "What issue is customer reporting?",
        "relevant_ids": ["doc_support_1"],
        "retrieved_ids": ["doc_support_1", "doc_support_2", "doc_support_3"],
        "answer": "Checkout fails on mobile payment.",
        "reference_answer": "Checkout fails on mobile",
        "citations": ["doc_support_1"],
    },
    {
        "query": "How severe is the incident?",
        "relevant_ids": ["doc_support_2"],
        "retrieved_ids": ["doc_support_6", "doc_support_2", "doc_support_8"],
        "answer": "Severity is high due to revenue impact.",
        "reference_answer": "High severity",
        "citations": ["doc_support_2"],
    },
    {
        "query": "What is the requested resolution?",
        "relevant_ids": ["doc_support_3"],
        "retrieved_ids": ["doc_support_3", "doc_support_4", "doc_support_5"],
        "answer": "Customer requests immediate rollback.",
        "reference_answer": "Immediate rollback",
        "citations": ["doc_support_3"],
    },
]


def load_dataset(scenario: str) -> list[dict]:
    if scenario == "legal":
        return LEGAL_DATASET
    if scenario == "support":
        return SUPPORT_DATASET
    raise ValueError(f"Unsupported scenario: {scenario}")
