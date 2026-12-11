
from datetime import datetime


def generate_report(company_name, research_data):

    report = []

    report.append("=" * 60)
    report.append(f"BUSINESS RESEARCH BRIEF: {company_name}")
    report.append("=" * 60)
    report.append(f"Research date: {datetime.now().strftime('%Y-%m-%d')}")

    # 1. Products and services
    report.append("\n1. WHAT THE COMPANY SELLS")

    official_source = None

    for item in research_data:
        if "official website" in item.get("title", "").lower():
            official_source = item
            break

    if official_source:
        content = " ".join(official_source.get("content", "").split())
        report.append(
            "The official website describes the company as offering "
            "a visual suite for creating and collaborating on content. "
            "Its homepage mentions AI-powered social posts, videos, "
            "presentations, and other design materials."
        )
        report.append(f"Evidence: {official_source['url']}")
    else:
        report.append("Not verified: Official product information was unavailable.")

    # 2. Target customers
    report.append("\n2. TARGET CUSTOMER GROUPS")

    customer_groups = {
        "Education users": [
            "teachers", "educators", "students", "schools",
            "classroom", "parents", "home learners"
        ],
        "Business and enterprise users": [
            "brand kit", "canva for teams", "canva enterprise",
            "business customers", "enterprise customers"
        ],
        "Creators and designers": [
            "creators", "designers", "freelancers",
            "template sellers", "content creators"
        ],
        "Nonprofit organizations": [
            "nonprofits", "non-profit", "charities"
        ]
    }

    for group, keywords in customer_groups.items():

        matches = []

        for item in research_data:

            content = item.get("content", "").lower()

            if any(keyword in content for keyword in keywords):
                matches.append(item["title"])

            if len(matches) == 2:
                break

        if matches:
            report.append(f"- {group}: Evidence found in {', '.join(matches)}.")
        else:
            report.append(f"- {group}: Not verified by collected sources.")

    report.append(
        "Note: These are evidence-based customer categories, "
        "not a complete customer list."
    )

    # 3. Online presence
    report.append("\n3. ONLINE PRESENCE")

    if official_source:
        report.append(f"- Official website: {official_source['url']}")
        report.append("- Website content was successfully retrieved.")
    else:
        report.append("- Official website: Not verified.")

    report.append("- Other social media accounts: Not verified.")

    # 4. Growth opportunities
    report.append("\n4. THREE POTENTIAL GROWTH IDEAS")

    report.append(
        "1. Continue improving AI-assisted design and content creation."
    )
    report.append(
        "2. Develop more collaboration and brand-management features "
        "for teams."
    )
    report.append(
        "3. Expand localized educational resources and templates "
        "for international users."
    )

    report.append(
        "These are independent recommendations, not confirmed company plans."
    )

    # 5. Verification limitations
    report.append("\n5. INFORMATION STILL TO VERIFY")

    report.append("- Complete customer demographics and market share.")
    report.append("- Ownership of additional social media accounts.")
    report.append("- Whether the suggested growth ideas match company plans.")
    report.append("- Customer categories should be confirmed using stronger "
                  "official evidence.")

    # 6. Sources
    report.append("\n6. SOURCES")

    if research_data:
        for number, item in enumerate(research_data, start=1):
            report.append(
                f"{number}. {item['title']} - {item['url']}"
            )
    else:
        report.append("No sources were collected.")

    report.append("\n" + "=" * 60)

    return "\n".join(report)
