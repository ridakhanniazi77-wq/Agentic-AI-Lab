
import feedparser
import time


RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "WIRED": "https://www.wired.com/feed/rss",
    "MIT Technology Review": "https://www.technologyreview.com/feed/"
}


def fetch_news():
    articles = []

    for source, url in RSS_FEEDS.items():

        print(f"Reading news from {source}...")

        feed = None

        # Retry if a connection fails
        for attempt in range(1, 4):

            try:
                feed = feedparser.parse(
                    url,
                    request_headers={
                        "User-Agent": "DailyTechDigest/1.0"
                    }
                )

                if feed.entries:
                    break

                print(f"Attempt {attempt}: No articles received.")

            except Exception as error:
                print(f"Attempt {attempt} failed: {error}")

            time.sleep(2)

        # Skip this source if all attempts fail
        if feed is None or not feed.entries:
            print(f"Skipping {source}. Could not read its feed.")
            continue

        # Extract the latest 10 articles
        for entry in feed.entries[:10]:

            article = {
                "source": source,
                "title": entry.get("title", "No title"),
                "link": entry.get("link", ""),
                "summary": entry.get(
                    "summary",
                    "No summary available"
                ),
                "published": entry.get(
                    "published",
                    "Unknown date"
                ),
                "published_parsed": entry.get(
                    "published_parsed"
                )
            }

            articles.append(article)

    return articles


if __name__ == "__main__":

    news = fetch_news()

    print("\n" + "=" * 50)
    print("RSS NEWS COLLECTION RESULTS")
    print("=" * 50)

    print(f"\nTotal articles collected: {len(news)}")

    for number, article in enumerate(news[:5], start=1):

        print(f"\n{number}. {article['title']}")
        print(f"Source: {article['source']}")
        print(f"Published: {article['published']}")
        print(f"Link: {article['link']}")
