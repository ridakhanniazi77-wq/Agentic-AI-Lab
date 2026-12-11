
# Quest 7 — Multi-Step Content Agent

## Overview
This project builds a multi-step content agent that creates a weekly content pack for a selected brand.

The agent follows four stages:

1. Planner — creates a weekly content strategy.
2. Researcher — collects information from public sources.
3. Writer — generates a blog draft, three social media posts, and a newsletter.
4. Reviewer — checks source references and flags unverified research.

## Features
- Automated weekly content planning.
- Brand research using Google News RSS.
- Webpage content extraction.
- Blog draft generation.
- Three social media posts.
- Newsletter generation.
- Source-reference review.
- Tool-call logging.
- Markdown output.

## Project Structure

```text
Quest-07-Multi-Step-Content-Agent/
│
├── main.py
├── planner.py
├── researcher.py
├── writer.py
├── reviewer.py
├── logger.py
├── requirements.txt
│
└── output/
    ├── weekly_content_pack.md
    └── tool_calls.log
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Agent

From the main project directory:

```bash
python Quest-07-Multi-Step-Content-Agent/main.py
```

Enter a brand name when prompted.

## Output

The agent generates:

- One blog draft.
- Three social media posts.
- One newsletter.
- A review report.
- A tool-call log.

## Testing

The agent was tested using Canva as the example brand.

The test collected 12 research sources:
- 4 successfully retrieved webpages.
- 8 search-snippet sources requiring verification.

The reviewer correctly flagged the unverified sources.

## Limitations

- The project uses rule-based content generation, not an LLM.
- Search snippets are not treated as verified evidence.
- Retrieved webpage content is not independently fact-checked.
- The reviewer checks source references but does not prove that every factual statement is supported.
- Research availability depends on external websites.

## Technologies

- Python
- Requests
- BeautifulSoup
- Google News RSS
- googlenewsdecoder
- Markdown
