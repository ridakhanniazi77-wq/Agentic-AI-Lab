
# Quest 04 — Business Research Agent

## Overview

This project is an automated business research tool built with Python.

It accepts a company name and its official website URL, searches public sources, extracts available website and article content, and generates a structured business research brief.

## Features

- Accepts a company name and official website URL.
- Searches Google News RSS for company-related information.
- Decodes news article links.
- Extracts text from official websites and public articles.
- Identifies products and services.
- Collects evidence about potential customer groups.
- Reports the company's official website.
- Suggests three potential growth opportunities.
- Includes source URLs for verification.
- Flags information that could not be verified.
- Saves the generated report as a text file.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Google News RSS
- googlenewsdecoder
- Selectolax
- Regular expressions

## Project Structure

```text
Quest-04-Business-Research-Agent/
│
├── main.py
├── researcher.py
├── report.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ridakhanniazi77-wq/Agentic-AI-Lab.git
```

2. Open the project folder:

```bash
cd Agentic-AI-Lab
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Install dependencies:

```bash
pip install -r Quest-04-Business-Research-Agent/requirements.txt
```

## How to Run

Run the following command from the repository's root directory:

```bash
python Quest-04-Business-Research-Agent/main.py
```

Enter the requested information:

- Company name
- Official website URL

The program will collect research sources and generate a business research brief.

## Output

The report contains:

1. What the company sells
2. Target customer groups
3. Online presence
4. Three potential growth ideas
5. Information still to verify
6. Sources and URLs

The report is saved as a `.txt` file in the current working directory.

## Example Test

Company: Canva

Official website: https://www.canva.com/

The program successfully collected the official website content, searched public sources, and generated a report containing source links and verification notes.

## Limitations

- Research depends on publicly accessible websites and search results.
- Some websites may block automated requests.
- Search-result snippets may be used when full article extraction fails.
- Customer categories are based on collected evidence and may require further verification.
- Growth ideas are independent recommendations, not confirmed company plans.
- The current version uses automated search and rule-based analysis; it does not use an LLM to generate or verify findings.

## Future Improvements

- Improve source relevance and evidence filtering.
- Add stronger verification of customer groups.
- Support more search engines and source types.
- Generate more concise reports.
- Add optional LLM-based analysis in a future version.

## Author

Rida Khan

GitHub: https://github.com/ridakhanniazi77-wq

## Quest

NEXLEVR Agentic AI Developer Internship — Intermediate Level, Quest 1.
