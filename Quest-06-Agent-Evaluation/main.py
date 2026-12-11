
from researcher import search_company, extract_webpage
from report import generate_report
from guardrails import AgentGuardrails, GuardrailError
from bs4 import BeautifulSoup


# Only these two research tools are permitted.
TOOL_REGISTRY = {
    "search_company": search_company,
    "extract_webpage": extract_webpage
}

# These existing research tools use free web requests.
# No actual API charges are made.
guardrails = AgentGuardrails(
    allowed_tools=["search_company", "extract_webpage"],
    max_steps=15,
    max_cost_usd=0.05,
    tool_costs={
        "search_company": 0.0,
        "extract_webpage": 0.0
    }
)


def clean_text(text):
    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(" ", strip=True)


def run_guarded_tool(tool_name, *args):

    try:
        return guardrails.run_tool(
            tool_name,
            TOOL_REGISTRY,
            *args
        )

    except GuardrailError as error:
        print(f"\nGUARDRAIL BLOCKED: {error}")
        return None


def run_research_agent():

    print("=" * 55)
    print("       GUARDED BUSINESS RESEARCH AGENT")
    print("=" * 55)

    company_name = input("\nEnter a company name: ").strip()

    if not company_name:
        print("Please enter a valid company name.")
        return

    website_url = input(
        "Enter the official website URL: "
    ).strip()

    print(f"\nStarting research on {company_name}...")

    research_data = []
    execution_stopped = False

    # Read the official website.
    if website_url:

        print("\nReading official website...")

        website_text = run_guarded_tool(
            "extract_webpage",
            website_url
        )

        if website_text is None:
            execution_stopped = True

        elif (
            not website_text.startswith("Could not retrieve")
            and len(website_text) >= 100
        ):

            research_data.append({
                "title": f"{company_name} Official Website",
                "url": website_url,
                "content": website_text
            })

            print("Official website content extracted.")

        else:
            print("Official website could not be verified.")

    # Search for company-related sources.
    if not execution_stopped:

        sources = run_guarded_tool(
            "search_company",
            company_name
        )

        if sources is None:
            sources = []
            execution_stopped = True

    else:
        sources = []

    print(f"\nTotal search results found: {len(sources)}")

    # Read a maximum of 10 search results.
    for number, source in enumerate(sources[:10], start=1):

        print(f"\nReading source {number}: {source['title']}")

        webpage_text = run_guarded_tool(
            "extract_webpage",
            source["url"]
        )

        if webpage_text is None:
            execution_stopped = True
            break

        if (
            not webpage_text.startswith("Could not retrieve")
            and len(webpage_text) >= 300
        ):

            content = webpage_text
            print("Article content extracted.")

        else:

            content = clean_text(
                source.get("snippet", "")
            )

            if len(content) < 45:
                print("No usable content. Skipping source.")
                continue

            print("Using search-result snippet instead.")

        research_data.append({
            "title": source["title"],
            "url": source["url"],
            "content": content
        })

    print(f"\nUsable research sources: {len(research_data)}")

    # Generate the research brief.
    report = generate_report(company_name, research_data)

    print("\n" + report)

    # Save the report locally.
    filename = (
        f"{company_name.replace(' ', '_').lower()}"
        "_research_report.txt"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"\nReport saved as: {filename}")

    # Show execution information.
    print("\n===== GUARDRAIL SUMMARY =====")
    print(f"Steps used: {guardrails.steps_used}/{guardrails.max_steps}")
    print(f"Estimated cost: ${guardrails.total_cost:.3f}")
    print(f"Maximum allowed cost: ${guardrails.max_cost_usd:.2f}")

    if execution_stopped:
        print("Research stopped because a guardrail blocked an operation.")

    # Optional approval demonstration.
    print("\nWould you like to test the publishing approval gate?")
    choice = input("Enter yes or no: ").strip().lower()

    if choice in {"yes", "y"}:

        approved = guardrails.require_approval(
            "publish",
            f"Simulated publication of {filename}"
        )

        if approved:
            print(
                "Approval granted. This is only a simulation; "
                "nothing was published."
            )

    else:
        print("Publishing simulation skipped.")


if __name__ == "__main__":
    run_research_agent()
