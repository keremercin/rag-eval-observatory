# Fixture Evaluator Example

This is a code demonstration, not a customer case study or a live RAG-system evaluation.

The API loads fixed `legal` or `support` rows with prefilled retrieval IDs, answers, references, and citation IDs. It calculates retrieval metrics, token-overlap answer relevance, and failure buckets from those fixtures. It does not call a retriever or answer generator.

Each saved run records the fixture dataset version and evaluator version. No baseline comparison, regression gate, or quality threshold is implemented.
