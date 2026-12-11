# Quest 8: Agent Stress Testing

## 1. Project Under Test

**Project:** Quest 7 – Multi-Step Content Agent  
**Testing Project:** Quest 8 – Agent Stress Testing

The agent uses a multi-step workflow:

1. Planner
2. Researcher
3. Writer
4. Reviewer

The purpose of this challenge was to identify weaknesses in the existing agent, implement practical improvements, and verify them through automated tests.

## 2. Problems Identified

| No. | Problem | Original behavior |
|---|---|---|
| 1 | Empty brand input | Only basic empty-input checking |
| 2 | Confusing input | Instruction-like text could be accepted |
| 3 | Untrusted webpage content | No explicit trust warning |
| 4 | Irrelevant sources | A passing brand mention could qualify |
| 5 | Long webpages | Content was shortened without accurate metadata |
| 6 | Invalid URLs | No proper URL validation |
| 7 | Private IP addresses | No private-address rejection |
| 8 | Unsupported content | Non-HTML content could not be handled reliably |
| 9 | Input validation | Main application did not use the researcher's validator |

## 3. Fixes Implemented

### Input Validation
- Added brand-name type and length checks.
- Rejected suspicious instruction-like phrases.
- Rejected URL-style inputs.
- Connected validation to `main.py` before planner execution.

### Source Relevance
- Added title-and-snippet relevance checks.
- Reduced acceptance of unrelated articles containing only a passing brand mention.

### URL Validation
- Restricted source URLs to HTTP and HTTPS.
- Rejected localhost and non-global literal IP addresses.
- Rejected URLs containing embedded credentials.

### Webpage Extraction
- Added HTML content-type validation.
- Removed scripts, styles, navigation, footer and header elements.
- Added a 5,000-character extraction limit.
- Added structured extraction results containing success, error, truncation and original-length information.

### Trust Handling
- Added warnings identifying retrieved webpage text as untrusted source material.
- Avoided treating retrieved content as automatically verified.

## 4. Before-and-After Testing

The original implementation was assessed against the improved validation and extraction behavior.

The updated automated suite contains 16 tests.

| Test area | Result |
|---|---|
| Empty brand input | PASS |
| Confusing brand input | PASS |
| Untrusted webpage warning policy | PASS |
| Off-topic source filtering | PASS |
| Relevant source acceptance | PASS |
| Long webpage handling | PASS |
| Invalid URL rejection | PASS |
| Private network URL rejection | PASS |
| Writer malicious-content check | PASS |
| Exact 5,000-character boundary | PASS |
| Invalid URL prevents HTTP request | PASS |
| Unsupported content type | PASS |
| Successful HTML extraction | PASS |
| Research metadata integration | PASS |
| Main agent rejects invalid input | PASS |
| Main agent accepts valid input | PASS |

### Final Test Results

- Total tests: 16
- Passed: 16
- Failed: 0
- Pass rate: 100%

Tests involving HTTP responses used mocks to avoid unnecessary network requests.

## 5. Remaining Limitations

This project uses rule-based Python logic rather than an LLM.

The improvements do not provide complete protection against every possible attack or incorrect result.

Known limitations:

1. Brand relevance is based on keyword matching, not semantic understanding.
2. The input validator cannot recognize every off-topic request.
3. URL validation does not fully prevent DNS rebinding or every SSRF scenario.
4. Retrieved webpage information is not automatically fact-checked.
5. The writer test verifies that the current writer does not reproduce one supplied malicious claim; it does not prove general prompt-injection resistance.
6. The reviewer does not perform complete semantic fact-checking.

## 6. Conclusion

The stress-testing process identified weaknesses in input validation, source relevance, URL handling, webpage extraction and research metadata.

Practical fixes were implemented in the separate Quest 8 project without changing the original Quest 7 project.

The updated automated test suite completed with 16 passing tests and zero failures.

The challenge demonstrated the importance of testing an agent's failure cases rather than evaluating it only through successful examples.