# Quest 2: Daily Technology News Digest

## Project Overview

This project is a Python-based news digest agent that collects technology news from five RSS feeds and generates a daily digest containing five articles with source links and brand post ideas.

## Technology Used

- Python
- Feedparser
- RSS Feeds
- Markdown

## News Sources

1. TechCrunch
2. The Verge
3. Ars Technica
4. WIRED
5. MIT Technology Review

## How It Works

1. **Collect News:** The program reads articles from five RSS feeds.
2. **Extract Information:** It collects article titles, publication dates, summaries, and source links.
3. **Sort Articles:** Articles are sorted by publication date.
4. **Select Top Stories:** It selects up to five recent articles, preferring different sources.
5. **Generate Post Ideas:** A keyword-based system assigns a relevant brand post idea to each article.
6. **Save Digest:** The final digest is displayed in the terminal and saved as a Markdown file.

## Project Structure

```text
Quest-02-Daily-Tech-Digest/
│
├── feeds.py
├── digest.py
├── requirements.txt
└── daily_digest_YYYY-MM-DD.md
```

## How to Run

Install the dependency:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python digest.py
```

The program generates a dated Markdown report in the project folder.

## Current Features

- Reads five technology RSS feeds.
- Includes retry handling for feed connection problems.
- Collects article titles, dates, and links.
- Selects recent stories from different sources.
- Generates brand content ideas using keyword rules.
- Saves the daily digest as a Markdown file.

## Note

The post-idea generator currently uses Python keyword-based rules rather than an external AI model. RSS availability and article counts may vary depending on the sources.

## Author

Rida Khan