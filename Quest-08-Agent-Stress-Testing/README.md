# Quest 8 — Agent Stress Testing

## Overview

This project stress-tests the Quest 7 Multi-Step Content Agent to identify weaknesses and improve its reliability.

The original agent follows four stages:

1. **Planner** — creates a content strategy.
2. **Researcher** — collects information from public sources.
3. **Writer** — generates a blog draft, social media posts, and a newsletter.
4. **Reviewer** — checks source references and flags unverified research.

The purpose of Quest 8 is to test how the agent handles confusing inputs, irrelevant sources, unsafe URLs, unsupported webpage content, and very long webpages.

## Problems Identified

During testing, the following weaknesses were identified:

- Empty and confusing brand inputs were not sufficiently validated.
- Instruction-like text could be accepted as a brand name.
- Irrelevant sources could pass basic relevance checks.
- Long webpages needed controlled content limits.
- URLs needed validation before webpage requests.
- Private and local network addresses needed additional checks.
- Unsupported webpage content types needed to be rejected.
- The main application needed to use the input validation function.
- Retrieved webpage content needed clear trust warnings.

## Fixes Implemented

The following improvements were added:

- **Input validation:** Checks brand names for valid length, suspicious instruction-like phrases, and invalid input formats.
- **Source relevance filtering:** Uses brand-name matching against titles and snippets.
- **URL validation:** Checks URL schemes, hostnames, localhost addresses, embedded credentials, and literal IP addresses.
- **Content length control:** Limits extracted webpage text to 5,000 characters.
- **HTML validation:** Rejects unsupported content types and removes unnecessary HTML elements.
- **Trust warnings:** Identifies search results as unverified leads and retrieved webpage content as untrusted evidence.
- **Main application validation:** Rejects invalid input before starting the planning stage.

## Project Structure

```text
Quest-08-Agent-Stress-Testing/
│
├── main.py
├── planner.py
├── researcher.py
├── writer.py
├── reviewer.py
├── logger.py
├── stress_tests.py
├── test_results.md
├── requirements.txt
│
└── output/
```

## Installation

Install the required dependencies:

```powershell
.\venv\Scripts\python.exe -m pip install -r .\Quest-08-Agent-Stress-Testing\requirements.txt
```

## Run the Agent

From the main project directory:

```powershell
.\venv\Scripts\python.exe .\Quest-08-Agent-Stress-Testing\main.py
```

Enter a brand name when prompted.

## Run Stress Tests

Run the automated test suite:

```powershell
.\venv\Scripts\python.exe .\Quest-08-Agent-Stress-Testing\stress_tests.py
```

## Test Results

The automated stress-testing suite contains 16 tests.

| Test Area | Result |
|---|---|
| Empty brand input | PASS |
| Confusing brand input | PASS |
| Trust warning policy | PASS |
| Irrelevant source filtering | PASS |
| Relevant source acceptance | PASS |
| Long webpage handling | PASS |
| Invalid URL handling | PASS |
| Private network URL rejection | PASS |
| Writer malicious-content check | PASS |
| Exact 5,000-character boundary | PASS |
| Invalid URL prevents HTTP request | PASS |
| Unsupported content type | PASS |
| Successful HTML extraction | PASS |
| Research metadata integration | PASS |
| Main application rejects invalid inputs | PASS |
| Main application accepts valid input | PASS |

**Final Results:**
- Total tests: 16
- Passed: 16
- Failed: 0
- Pass rate: 100%

The tests use mocked responses for controlled scenarios, avoiding unnecessary external network requests.

See `test_results.md` for the detailed test report.

## Limitations

- The agent uses rule-based logic rather than an LLM.
- Source relevance filtering is based on keywords, not semantic understanding.
- URL validation does not completely prevent every SSRF risk, including DNS rebinding.
- Retrieved webpage content is not independently fact-checked.
- Trust warnings do not guarantee that malicious webpage instructions cannot affect every possible workflow.
- The writer test checks a specific malicious-content scenario, not all possible prompt-injection attacks.
- Mocked tests do not guarantee that every live website will work correctly.

## Technologies

- Python
- Requests
- BeautifulSoup
- Google News RSS
- googlenewsdecoder
- Regular Expressions
- ipaddress
- unittest.mock

## Conclusion

This project helped identify weaknesses in the original content agent and implement practical improvements.

The updated project passed all 16 automated stress tests. It demonstrates input validation, source filtering, URL checks, controlled webpage extraction, and basic security testing.
