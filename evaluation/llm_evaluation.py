from pathlib import Path
import sys
import time
import csv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from backend.app.rag_service import retrieve_documents
from backend.app.llm_service import generate_solution


TEST_CASES = [
    {
        "title": "Cannot connect to office Wi-Fi",
        "description": "My laptop cannot connect to the office Wi-Fi.",
        "category": "Network",
        "priority": "Medium",
    },
    {
        "title": "Forgot password",
        "description": "I forgot my password and cannot log in to my account.",
        "category": "Account/Access",
        "priority": "Medium",
    },
    {
        "title": "VPN connection problem",
        "description": "I cannot connect to the company VPN from home.",
        "category": "Network",
        "priority": "Medium",
    },
    {
        "title": "Printer offline",
        "description": "The office printer shows offline and will not print.",
        "category": "Hardware",
        "priority": "Low",
    },
    {
        "title": "Suspicious email",
        "description": "I received a suspicious email with an attachment.",
        "category": "Security",
        "priority": "High",
    },
]


def main():
    results = []

    print("==============================")
    print("LLM RESPONSE EVALUATION")
    print("==============================")

    for index, test_case in enumerate(TEST_CASES, start=1):

        print(f"\n{'=' * 60}")
        print(f"TEST {index}: {test_case['title']}")
        print("=" * 60)

        start_time = time.perf_counter()

        documents = retrieve_documents(
            test_case["title"],
            test_case["description"],
        )

        rag_end_time = time.perf_counter()

        ai_result = generate_solution(
            title=test_case["title"],
            description=test_case["description"],
            category=test_case["category"],
            priority=test_case["priority"],
            documents=documents,
        )

        end_time = time.perf_counter()

        rag_latency = rag_end_time - start_time
        llm_latency = end_time - rag_end_time
        total_latency = end_time - start_time

        print("\nRetrieved Sources:")
        for source in ai_result["sources"]:
            print(f"- {source}")

        print("\nRecommendation:")
        print(ai_result["recommendation"])

        print("\nLatency:")
        print(f"RAG Retrieval: {rag_latency:.2f} seconds")
        print(f"LLM Generation: {llm_latency:.2f} seconds")
        print(f"Total: {total_latency:.2f} seconds")

        results.append(
            {
                "test": index,
                "title": test_case["title"],
                "category": test_case["category"],
                "priority": test_case["priority"],
                "sources": ", ".join(ai_result["sources"]),
                "recommendation": ai_result["recommendation"],
                "rag_latency_seconds": round(rag_latency, 2),
                "llm_latency_seconds": round(llm_latency, 2),
                "total_latency_seconds": round(total_latency, 2),
                "correctness_score": "",
                "relevance_score": "",
                "groundedness_score": "",
                "usefulness_score": "",
            }
        )

    output_path = PROJECT_ROOT / "evaluation" / "llm_evaluation_results.csv"

    with open(
        output_path,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        fieldnames = results[0].keys()

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(results)

    average_rag = sum(
        result["rag_latency_seconds"]
        for result in results
    ) / len(results)

    average_llm = sum(
        result["llm_latency_seconds"]
        for result in results
    ) / len(results)

    average_total = sum(
        result["total_latency_seconds"]
        for result in results
    ) / len(results)

    print("\n==============================")
    print("PERFORMANCE SUMMARY")
    print("==============================")

    print(
        f"Average RAG latency: "
        f"{average_rag:.2f} seconds"
    )

    print(
        f"Average LLM latency: "
        f"{average_llm:.2f} seconds"
    )

    print(
        f"Average total latency: "
        f"{average_total:.2f} seconds"
    )

    print("\nResults saved to:")
    print(output_path)


if __name__ == "__main__":
    main()
