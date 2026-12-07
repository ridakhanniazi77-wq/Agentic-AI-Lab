
from feeds import fetch_news
import calendar
from datetime import date


def select_top_articles(articles):

    # Sort articles by publication date
    articles.sort(
        key=lambda article: (
            calendar.timegm(article["published_parsed"])
            if article["published_parsed"]
            else 0
        ),
        reverse=True
    )

    selected = []
    used_sources = set()

    # Select one article from each source
    for article in articles:

        if article["source"] not in used_sources:
            selected.append(article)
            used_sources.add(article["source"])

        if len(selected) == 5:
            break

    return selected



def generate_post_idea(title):

    title = title.lower()

    if any(word in title for word in [
        "artificial intelligence", "ai", "openai",
        "anthropic", "machine learning", "ai-powered"
    ]):
        return "Create a LinkedIn carousel explaining this AI development and its practical business applications."

    elif any(word in title for word in [
        "cryptography", "cybersecurity", "security",
        "privacy", "vulnerability"
    ]):
        return "Create a cybersecurity awareness post explaining the issue and sharing useful safety lessons."

    elif any(word in title for word in [
        "satellite", "spaceflight", "space weapon",
        "space technology"
    ]):
        return "Create an educational post exploring new developments in satellite and space technology."

    elif any(word in title for word in [
        "youtube", "creator", "social media"
    ]):
        return "Create a discussion post about how digital platform policies affect creators and businesses."

    elif any(word in title for word in [
        "heater", "device", "projector", "product"
    ]):
        return "Create a product-focused post explaining useful features and how technology improves everyday life."

    elif any(word in title for word in [
        "robot", "automation"
    ]):
        return "Create an infographic explaining how automation could change business operations."

    else:
        return "Create an industry insight post explaining the main development and its possible business impact."



def create_digest(articles):

    selected_articles = select_top_articles(articles)

    today = date.today().isoformat()

    report = []

    report.append("# Daily Technology News Digest")
    report.append(f"\n**Date:** {today}")
    report.append("\n## Top 5 Technology Stories\n")

    print("\n" + "=" * 60)
    print("       DAILY TECHNOLOGY NEWS DIGEST")
    print("=" * 60)

    for number, article in enumerate(selected_articles, start=1):

        idea = generate_post_idea(article["title"])

        print(f"\n{number}. {article['title']}")
        print(f"   Source: {article['source']}")
        print(f"   Published: {article['published']}")
        print(f"   Link: {article['link']}")
        print(f"   Brand Post Idea: {idea}")

        report.append(
            f"### {number}. {article['title']}\n"
        )

        report.append(f"- **Source:** {article['source']}")
        report.append(f"- **Published:** {article['published']}")
        report.append(f"- **Link:** {article['link']}")
        report.append(f"- **Brand Post Idea:** {idea}\n")

    # Save the digest as a Markdown file
    filename = f"daily_digest_{today}.md"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("\n" + "=" * 60)
    print(f"Digest saved successfully: {filename}")
    print("=" * 60)


if __name__ == "__main__":

    news = fetch_news()

    if news:
        create_digest(news)
    else:
        print("No news articles were collected.")
