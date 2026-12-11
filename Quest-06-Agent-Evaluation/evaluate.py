
import csv
import os
import sys
import time

from test_questions import TEST_QUESTIONS
from researcher import search_company, extract_webpage
from report import generate_report


COMPANY_NAME = "Canva"
OFFICIAL_URL = "https://www.canva.com/"

OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__),
    "evaluation_results.csv"
)


def collect_research():

    print("\nStarting research for:", COMPANY_NAME)

    start_time = time.perf_counter()

    research_data = []

    print("\nReading official website...")

    website_content = extract_webpage(OFFICIAL_URL)

    if isinstance(website_content, str) and not website_content.startswith("Error"):
        research_data.append({
            "title": "Official website",
            "url": OFFICIAL_URL,
            "content": website_content
        })

    print("\nSearching for company information...")

    search_results = search_company(COMPANY_NAME)

    for item in search_results:
        if item not in research_data:
            research_data.append(item)

    report_text = generate_report(COMPANY_NAME, research_data)

    research_time = time.perf_counter() - start_time

    return report_text, research_time


def evaluate_question(question_data, report_text):

    start_time = time.perf_counter()

    report_lower = report_text.lower()

    matched_keywords = []
    missing_keywords = []

    for keyword in question_data["expected_keywords"]:

        if keyword.lower() in report_lower:
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    total_keywords = len(question_data["expected_keywords"])

    accuracy = (
        len(matched_keywords) / total_keywords
    ) * 100

    if accuracy == 100:
        status = "Correct"
    elif accuracy > 0:
        status = "Partially Correct"
    else:
        status = "Incorrect"

    evaluation_time = time.perf_counter() - start_time

    return {
        "question_id": question_data["id"],
        "question": question_data["question"],
        "expected_answer": question_data["expected_answer"],
        "actual_answer": report_text,
        "matched_keywords": ", ".join(matched_keywords),
        "missing_keywords": ", ".join(missing_keywords),
        "accuracy_percent": round(accuracy, 2),
        "estimated_cost_usd": 0.00,
        "time_seconds": round(evaluation_time, 6),
        "status": status
    }


def save_results(results):

    fieldnames = [
        "question_id",
        "question",
        "expected_answer",
        "actual_answer",
        "matched_keywords",
        "missing_keywords",
        "accuracy_percent",
        "estimated_cost_usd",
        "time_seconds",
        "status"
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)


def main():

    print("=" * 60)
    print("AGENT EVALUATION SYSTEM")
    print("=" * 60)

    report_text, research_time = collect_research()

    print("\nResearch report generated.")

    results = []

    for question in TEST_QUESTIONS:

        result = evaluate_question(question, report_text)

        results.append(result)

        print(
            f"Question {result['question_id']}: "
            f"{result['accuracy_percent']}% - "
            f"{result['status']}"
        )

    save_results(results)

    average_accuracy = sum(
        item["accuracy_percent"] for item in results
    ) / len(results)

    total_cost = sum(
        item["estimated_cost_usd"] for item in results
    )

    average_evaluation_time = sum(
        item["time_seconds"] for item in results
    ) / len(results)

    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print("=" * 60)

    print("Total questions:", len(results))
    print("Average keyword coverage:", round(average_accuracy, 2), "%")
    print("Estimated external API cost: $", round(total_cost, 4))
    print("Research generation time:", round(research_time, 2), "seconds")
    print(
        "Average evaluation time per question:",
        round(average_evaluation_time, 6),
        "seconds"
    )

    print("\nSpreadsheet saved at:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()
