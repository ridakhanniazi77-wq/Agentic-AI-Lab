
from researcher import search_company, extract_webpage
from report import generate_report
from bs4 import BeautifulSoup


def clean_text(text):

    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(" ", strip=True)


def run_research_agent():

    print("=" * 55)
    print("       BUSINESS RESEARCH AGENT")
    print("=" * 55)

    company_name = input("\nEnter a company name: ").strip()

    if not company_name:
        print("Please enter a valid company name.")
        return

    website_url = input(
        "Enter the official website URL (example: https://www.canva.com/): "
    ).strip()

    print(f"\nStarting research on {company_name}...")

    research_data = []

    # Collect information from the official website
    if website_url:

        print("\nReading official website...")

        website_text = extract_webpage(website_url)

        if not website_text.startswith("Could not retrieve") and len(website_text) >= 100:

            research_data.append({
                "title": f"{company_name} Official Website",
                "url": website_url,
                "content": website_text
            })

            print("Official website content extracted.")

        else:
            print("Official website could not be verified.")

    # Search for company-related sources
    sources = search_company(company_name)

    print(f"\nTotal search results found: {len(sources)}")

    # Collect article content or search snippets
    for number, source in enumerate(sources[:10], start=1):

        print(f"\nReading source {number}: {source['title']}")

        webpage_text = extract_webpage(source["url"])

        if not webpage_text.startswith("Could not retrieve") and len(webpage_text) >= 300:

            content = webpage_text
            print("Article content extracted.")

        else:

            content = clean_text(source.get("snippet", ""))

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

    # Generate the research brief
    report = generate_report(company_name, research_data)

    print("\n" + report)

    # Save the report
    filename = f"{company_name.replace(' ', '_').lower()}_research_report.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"\nReport saved as: {filename}")


if __name__ == "__main__":
    run_research_agent()
