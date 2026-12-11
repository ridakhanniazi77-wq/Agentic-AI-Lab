
def review_content_pack(content_pack):
    print("\n[REVIEWER] Checking content and source references...")

    research_notes = content_pack.get("research_notes", [])

    # Create a list of URLs from retrieved webpages.
    verified_sources = [
        item["url"]
        for item in research_notes
        if item.get("evidence_type") == "Retrieved webpage"
        and item.get("url")
    ]

    # Create a list of URLs from search snippets.
    unverified_sources = [
        item["url"]
        for item in research_notes
        if item.get("evidence_type") != "Retrieved webpage"
        and item.get("url")
    ]

    content_sections = {
        "Blog": content_pack.get("blog", ""),
        "Social Post 1": content_pack.get("social_posts", ["", "", ""])[0],
        "Social Post 2": content_pack.get("social_posts", ["", "", ""])[1],
        "Social Post 3": content_pack.get("social_posts", ["", "", ""])[2],
        "Newsletter": content_pack.get("newsletter", "")
    }

    findings = []

    for section_name, content in content_sections.items():

        if not content.strip():
            findings.append({
                "section": section_name,
                "issue": "Content is empty."
            })
            continue

        # Check whether source links are included in the section.
        has_source_reference = any(
            url in content for url in verified_sources
        )

        # Blog and newsletter should contain research references.
        if section_name in ["Blog", "Newsletter"]:
            if verified_sources and not has_source_reference:
                findings.append({
                    "section": section_name,
                    "issue": "No retrieved webpage source link found."
                })

            if not verified_sources:
                findings.append({
                    "section": section_name,
                    "issue": "No retrieved webpage evidence is available."
                })

    # Check research quality.
    if not research_notes:
        findings.append({
            "section": "Research",
            "issue": "No research sources were collected."
        })

    if unverified_sources:
        findings.append({
            "section": "Research",
            "issue": (
                f"{len(unverified_sources)} sources rely on search "
                "snippets or other unverified evidence."
            )
        })

    review_report = {
        "total_sections": len(content_sections),
        "verified_source_count": len(verified_sources),
        "unverified_source_count": len(unverified_sources),
        "issues_found": len(findings),
        "findings": findings,
        "status": "Needs revision" if findings else "Passed"
    }

    print("[REVIEWER] Review completed.")
    print("Sections reviewed:", review_report["total_sections"])
    print("Retrieved webpage sources:", review_report["verified_source_count"])
    print("Unverified sources:", review_report["unverified_source_count"])
    print("Issues found:", review_report["issues_found"])
    print("Review status:", review_report["status"])

    return review_report


if __name__ == "__main__":

    sample_pack = {
        "blog": (
            "This is a research article. "
            "Source: https://example.com/article"
        ),
        "social_posts": [
            "Explore digital creativity.",
            "Check original sources.",
            "Learn about technology."
        ],
        "newsletter": (
            "Welcome to our newsletter. "
            "Source: https://example.com/article"
        ),
        "research_notes": [
            {
                "title": "Example Research",
                "url": "https://example.com/article",
                "evidence_type": "Retrieved webpage"
            },
            {
                "title": "Example Search Result",
                "url": "https://example.com/search",
                "evidence_type": "Search snippet only"
            }
        ]
    }

    result = review_content_pack(sample_pack)

    print("\nREVIEW FINDINGS")
    print("=" * 45)

    for finding in result["findings"]:
        print("\nSection:", finding["section"])
        print("Issue:", finding["issue"])
