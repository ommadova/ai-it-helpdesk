from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.append(str(PROJECT_ROOT))

from rag.search import search_knowledge_base


TEST_CASES = [
    {
        "query": "My laptop cannot connect to the office Wi-Fi.",
        "relevant_sources": ["wifi_troubleshooting.md"],
    },
    {
        "query": "I forgot my password and cannot log in.",
        "relevant_sources": ["password_reset.md"],
    },
    {
        "query": "I cannot connect to the company VPN from home.",
        "relevant_sources": ["vpn_troubleshooting.md"],
    },
    {
        "query": "The office printer is offline and will not print.",
        "relevant_sources": ["printer_troubleshooting.md"],
    },
    {
        "query": "I received a suspicious email attachment.",
        "relevant_sources": ["security_incident.md"],
    },
]


def get_unique_sources(query, k):
    """
    Retrieve extra chunks because multiple chunks may come
    from the same knowledge-base file.

    Then keep only unique source filenames.
    """

    results = search_knowledge_base(
        query,
        top_k=max(k * 5, 10),
    )

    unique_sources = []

    for result in results:
        source = result["source"]

        if source not in unique_sources:
            unique_sources.append(source)

        if len(unique_sources) == k:
            break

    return unique_sources


def precision_at_k(retrieved, relevant, k):
    relevant_retrieved = len(
        set(retrieved[:k]) & set(relevant)
    )

    return relevant_retrieved / k


def recall_at_k(retrieved, relevant, k):
    relevant_retrieved = len(
        set(retrieved[:k]) & set(relevant)
    )

    return relevant_retrieved / len(set(relevant))


def evaluate(k=1):
    total_precision = 0
    total_recall = 0

    print("==============================")
    print(f"RAG EVALUATION @ K={k}")
    print("==============================")

    for index, test_case in enumerate(
        TEST_CASES,
        start=1,
    ):
        query = test_case["query"]
        relevant_sources = test_case["relevant_sources"]

        retrieved_sources = get_unique_sources(
            query,
            k,
        )

        precision = precision_at_k(
            retrieved_sources,
            relevant_sources,
            k,
        )

        recall = recall_at_k(
            retrieved_sources,
            relevant_sources,
            k,
        )

        total_precision += precision
        total_recall += recall

        print(f"\nTest {index}")
        print(f"Query: {query}")
        print(f"Expected: {relevant_sources}")
        print(f"Retrieved: {retrieved_sources}")
        print(f"Precision@{k}: {precision:.2f}")
        print(f"Recall@{k}: {recall:.2f}")

    average_precision = (
        total_precision / len(TEST_CASES)
    )

    average_recall = (
        total_recall / len(TEST_CASES)
    )

    print("\n==============================")
    print("FINAL RESULTS")
    print("==============================")

    print(
        f"Average Precision@{k}: "
        f"{average_precision:.4f}"
    )

    print(
        f"Average Recall@{k}: "
        f"{average_recall:.4f}"
    )


if __name__ == "__main__":
    evaluate(k=1)

    print("\n\n")

    evaluate(k=2)