
import requests
from bs4 import BeautifulSoup
from googlenewsdecoder import gnewsdecoder


def decode_news_url(url):

    try:
        result = gnewsdecoder(url)

        if result and result.get("success"):
            return result["decoded_url"]

    except Exception as error:
        print(f"URL decoding failed: {error}")

    return url


def search_company(company_name):

    search_queries = [
        f'"{company_name}" official products services',
        f'"{company_name}" features updates',
        f'"{company_name}" customers business',
        f'"{company_name}" AI technology news'
    ]

    all_results = []
    seen_urls = set()

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    print(f"\nResearching: {company_name}")

    for query in search_queries:

        print(f"\nSearching: {query}")

        rss_url = "https://news.google.com/rss/search"

        params = {
            "q": query,
            "hl": "en-US",
            "gl": "US",
            "ceid": "US:en"
        }

        try:

            response = requests.get(
                rss_url,
                params=params,
                headers=headers,
                timeout=20
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.content,
                "xml"
            )

            articles = soup.find_all("item")

            query_count = 0

            for article in articles:

                title_tag = article.find("title")
                link_tag = article.find("link")
                date_tag = article.find("pubDate")
                source_tag = article.find("source")
                description_tag = article.find("description")

                if not title_tag or not link_tag:
                    continue

                title = title_tag.get_text(strip=True)
                original_url = link_tag.get_text(strip=True)

                if not original_url:
                    continue

                snippet = ""

                if description_tag:

                    snippet_html = description_tag.get_text()

                    snippet = BeautifulSoup(
                        snippet_html,
                        "html.parser"
                    ).get_text(" ", strip=True)

                searchable_text = (
                    title + " " + snippet
                ).lower()

                if company_name.lower() not in searchable_text:
                    continue

                decoded_url = decode_news_url(original_url)

                if decoded_url in seen_urls:
                    continue

                seen_urls.add(decoded_url)

                all_results.append({
                    "title": title,
                    "url": decoded_url,
                    "source": (
                        source_tag.get_text(strip=True)
                        if source_tag else "Unknown"
                    ),
                    "date": (
                        date_tag.get_text(strip=True)
                        if date_tag else "Unknown"
                    ),
                    "snippet": snippet,
                    "content": snippet,
                    "evidence_type": "Search snippet"
                })

                query_count += 1

                if query_count >= 3:
                    break

        except requests.RequestException as error:

            print(f"Search failed: {error}")

    return all_results


def extract_webpage(url):

    try:

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
            )
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header"
        ]):
            element.decompose()

        page_text = soup.get_text(
            separator=" ",
            strip=True
        )

        return page_text[:5000]

    except requests.RequestException as error:

        return f"Could not retrieve webpage: {error}"


def research_brand(brand_name, content_plan):

    print("\n[RESEARCHER] Starting brand research...")

    research_results = search_company(brand_name)

    print("\n[RESEARCHER] Extracting webpage evidence...")

    for item in research_results[:5]:

        webpage_content = extract_webpage(item["url"])

        if not webpage_content.startswith(
            "Could not retrieve webpage:"
        ):

            item["content"] = webpage_content
            item["evidence_type"] = "Retrieved webpage"

        else:

            item["evidence_type"] = "Search snippet only"

    print(
        f"\n[RESEARCHER] Research completed. "
        f"Sources collected: {len(research_results)}"
    )

    return research_results


if __name__ == "__main__":

    sample_plan = {
        "research_topics": [
            "Products and services",
            "Features and benefits"
        ]
    }

    results = research_brand("Canva", sample_plan)

    print("\nRESEARCH RESULTS")
    print("=" * 50)

    for number, item in enumerate(results, start=1):

        print(f"\nSource {number}: {item['title']}")
        print("Publisher:", item["source"])
        print("Evidence type:", item["evidence_type"])
        print("URL:", item["url"])
