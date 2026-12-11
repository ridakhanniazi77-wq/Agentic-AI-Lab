
def create_content_pack(plan, research_results):
    print("\n[WRITER] Creating evidence-based content pack...")

    brand = plan["brand"]
    audience = plan["target_audience"]

    research_notes = []

    for item in research_results:
        research_notes.append({
            "title": item["title"],
            "publisher": item["source"],
            "url": item["url"],
            "evidence_type": item["evidence_type"],
            "content": item.get("content", item.get("snippet", ""))
        })

    # Separate retrieved webpages from snippet-only sources.
    webpage_sources = [
        item for item in research_notes
        if item["evidence_type"] == "Retrieved webpage"
    ]

    snippet_sources = [
        item for item in research_notes
        if item["evidence_type"] != "Retrieved webpage"
    ]

    # Prepare source-backed research highlights.
    research_highlights = []

    for source in webpage_sources:
        research_highlights.append(
            f"- {source['title']} — {source['publisher']}\n"
            f"  Source: {source['url']}"
        )

    if not research_highlights:
        research_highlights.append(
            "No complete webpage evidence was available."
        )

    # Prepare leads that still need verification.
    research_leads = []

    for source in snippet_sources:
        research_leads.append(
            f"- {source['title']} — {source['publisher']}\n"
            f"  Verification needed: {source['url']}"
        )

    # Blog draft
    blog = f"""# {brand}: A Weekly Research and Technology Brief

## Introduction

This week's content explores {brand} through publicly available
research and reporting.

The purpose of this article is to help {audience.lower()}
understand the topics currently appearing in coverage of the brand.

## Research Highlights

The following items were collected from webpages that the
researcher successfully retrieved:

{chr(10).join(research_highlights)}

These are research leads and reported topics. Each linked source
should be checked before making more detailed claims.

## Additional Research Leads

The researcher also found these search results:

{chr(10).join(research_leads) if research_leads else "No additional snippet-only sources were collected."}

These results are not treated as independently verified facts.

## Conclusion

Researching a brand requires more than collecting headlines.
Readers should review the original publications and distinguish
confirmed information from claims that still need verification.

Explore the linked sources to learn more about {brand}.
"""

    # Social media posts
    social_posts = [
        f"""POST 1 — Research Spotlight

This week, we're exploring {brand} through published research
and technology coverage.

Our research includes articles from publishers such as
{', '.join(sorted(set(item['publisher'] for item in webpage_sources))[:3]) or 'technology publishers'}.

Read the original sources and explore the developments yourself.

#Research #Technology #DigitalCreativity""",

        f"""POST 2 — Think Beyond the Headline

A search result is a starting point, not proof.

Our research on {brand} separates retrieved webpages from
search snippets that still need verification.

Good research means checking the original source before
sharing a claim.

#MediaLiteracy #ResearchSkills #AI""",

        f"""POST 3 — This Week's Learning

What can we learn by researching a technology brand?

Our weekly research on {brand} explores published coverage,
source quality, and the importance of evidence-based content.

Always check the source before sharing information.

#Technology #Learning #ContentCreation"""
    ]

    # Newsletter
    newsletter = f"""# Weekly Research Update: {brand}

Hello Readers,

Welcome to this week's research update!

Our featured brand is {brand}. We collected public articles
and separated successfully retrieved webpages from search
results that still require verification.

## Retrieved Research

{chr(10).join(research_highlights)}

## More Topics to Investigate

{chr(10).join(research_leads) if research_leads else "No additional search-result leads this week."}

## Research Quality Reminder

A headline or search snippet does not independently confirm
every claim it contains. Always open the original publication,
check its context, and verify important details.

Thank you for reading!

The Weekly Technology Research Team
"""

    content_pack = {
        "brand": brand,
        "blog": blog,
        "social_posts": social_posts,
        "newsletter": newsletter,
        "research_notes": research_notes
    }

    print("[WRITER] Evidence-based blog draft created.")
    print("[WRITER] Three social media posts created.")
    print("[WRITER] Newsletter created.")
    print("[WRITER] Research sources included in content.")

    return content_pack


if __name__ == "__main__":
    sample_plan = {
        "brand": "Canva",
        "target_audience": "Students, professionals, and digital creators"
    }

    sample_research = [
        {
            "title": "Example technology research article",
            "source": "Example Publisher",
            "url": "https://example.com/article",
            "evidence_type": "Retrieved webpage",
            "content": "Example research content."
        }
    ]

    pack = create_content_pack(sample_plan, sample_research)

    print("\nCONTENT PACK PREVIEW")
    print("=" * 50)
    print(pack["blog"])
    print("\nSocial posts:", len(pack["social_posts"]))
    print("\nNewsletter")
    print(pack["newsletter"])
