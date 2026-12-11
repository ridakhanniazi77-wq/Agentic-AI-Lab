
import os

from planner import create_content_plan
from researcher import research_brand, validate_brand_input
from writer import create_content_pack
from reviewer import review_content_pack
from logger import log_tool_call


def save_content_pack(content_pack, review_report):
    output_folder = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_folder, exist_ok=True)

    output_file = os.path.join(output_folder, "weekly_content_pack.md")

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(f"# Weekly Content Pack: {content_pack['brand']}\n\n")

        file.write("## Blog Draft\n")
        file.write(content_pack["blog"] + "\n\n")

        file.write("## Three Social Media Posts\n")

        for number, post in enumerate(content_pack["social_posts"], start=1):
            file.write(f"### Social Post {number}\n")
            file.write(post + "\n\n")

        file.write("## Newsletter\n")
        file.write(content_pack["newsletter"] + "\n\n")

        file.write("## Review Report\n")
        file.write(f"Status: {review_report['status']}\n")
        file.write(f"Issues found: {review_report['issues_found']}\n\n")

        for finding in review_report["findings"]:
            file.write(f"- {finding['section']}: {finding['issue']}\n")

        file.write("\n## Research Sources\n")

        for source in content_pack["research_notes"]:
            file.write(f"- {source['title']}\n")
            file.write(f"  Publisher: {source['publisher']}\n")
            file.write(f"  Evidence: {source['evidence_type']}\n")
            file.write(f"  URL: {source['url']}\n\n")

    print(f"\n[MAIN] Content pack saved to: {output_file}")


def run_agent():
    print("=" * 55)
    print("       MULTI-STEP CONTENT AGENT")
    print("=" * 55)

    brand_name = input("\nEnter a brand name: ").strip()

    if not validate_brand_input(brand_name):
        print(
            "[MAIN] Invalid brand name. "
            "Enter a valid brand name between 2 and 60 characters."
        )
        return

    # STEP 1: PLANNER
    try:
        plan = create_content_plan(brand_name)
        log_tool_call("planner", "success", "Weekly content plan created.")
    except Exception as error:
        log_tool_call("planner", "failed", str(error))
        print("[MAIN] Planner failed:", error)
        return

    # STEP 2: RESEARCHER
    try:
        research_results = research_brand(brand_name, plan)

        if not research_results:
            raise ValueError("No research sources were collected.")

        log_tool_call(
            "researcher",
            "success",
            f"Collected {len(research_results)} research sources."
        )
    except Exception as error:
        log_tool_call("researcher", "failed", str(error))
        print("[MAIN] Researcher failed:", error)
        return

    # STEP 3: WRITER
    try:
        content_pack = create_content_pack(plan, research_results)
        log_tool_call("writer", "success", "Content pack generated.")
    except Exception as error:
        log_tool_call("writer", "failed", str(error))
        print("[MAIN] Writer failed:", error)
        return

    # STEP 4: REVIEWER
    try:
        review_report = review_content_pack(content_pack)
        log_tool_call(
            "reviewer",
            review_report["status"].lower().replace(" ", "_"),
            f"Found {review_report['issues_found']} issues."
        )
    except Exception as error:
        log_tool_call("reviewer", "failed", str(error))
        print("[MAIN] Reviewer failed:", error)
        return

    # SAVE FINAL OUTPUT
    save_content_pack(content_pack, review_report)

    print("\n" + "=" * 55)
    print("             AGENT EXECUTION SUMMARY")
    print("=" * 55)

    print("Brand:", brand_name)
    print("Research sources:", len(research_results))
    print("Social posts:", len(content_pack["social_posts"]))
    print("Review status:", review_report["status"])
    print("Issues found:", review_report["issues_found"])

    print("\n[MAIN] Agent workflow completed.")


if __name__ == "__main__":
    run_agent()
