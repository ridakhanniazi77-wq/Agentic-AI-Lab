
# Quest 06 - Agent Evaluation

## Project Overview

This project evaluates the Business Research Agent developed in Quest 04 and protected with guardrails in Quest 05.

The evaluation uses a 10-question test set based on Canva's business research report.

It measures:
- Keyword coverage against expected answers.
- Research generation time.
- Evaluation time per question.
- Estimated external API cost.

## Project Files

- `main.py` - Original guarded research agent.
- `researcher.py` - Collects information from public sources.
- `report.py` - Generates the business research report.
- `guardrails.py` - Implements agent guardrails.
- `guardrails_demo.py` - Demonstrates the guardrails.
- `test_questions.py` - Contains 10 evaluation questions and expected answers.
- `evaluate.py` - Runs the evaluation.
- `evaluation_results.csv` - Spreadsheet containing measured results.
- `README.md` - Project documentation.

## How to Run

From the project root directory:

```powershell
.\venv\Scripts\python.exe .\Quest-06-Agent-Evaluation\evaluate.py
```

The program researches Canva, generates a report, evaluates all 10 questions, and saves the results in `evaluation_results.csv`.

Open the CSV file using Microsoft Excel or another spreadsheet application.

## Evaluation Results

| Metric | Result |
|---|---:|
| Test questions | 10 |
| Average keyword coverage | 96.67% |
| Estimated external API cost | $0.00 |
| Research generation time | 93.67 seconds |
| Average evaluation time per question | 0.000416 seconds |

### Individual Results

| Question | Keyword Coverage | Status |
|---|---:|---|
| 1 | 100% | Correct |
| 2 | 100% | Correct |
| 3 | 66.67% | Partially Correct |
| 4 | 100% | Correct |
| 5 | 100% | Correct |
| 6 | 100% | Correct |
| 7 | 100% | Correct |
| 8 | 100% | Correct |
| 9 | 100% | Correct |
| 10 | 100% | Correct |

## Evaluation Method

The evaluator checks whether expected keywords appear in the generated research report.

Keyword coverage is calculated as:

Accuracy = (Matched Keywords / Total Expected Keywords) x 100

The status is assigned as follows:

- 100%: Correct
- Between 0% and 100%: Partially Correct
- 0%: Incorrect

## Cost and Time Measurement

- The project does not use a paid AI API.
- Estimated external API cost is recorded as $0.00.
- Research generation time measures the complete research and report-generation process.
- Evaluation time measures keyword matching for each question.

## Limitations

This is a basic automated keyword-based evaluation.

Keyword coverage does not guarantee factual correctness or semantic understanding. The same generated report is checked against all 10 questions, rather than generating an independent answer for each question.

The cost figure represents estimated external API charges, not all possible internet, electricity, or infrastructure costs.

Future improvements could include semantic evaluation, independent answer extraction, and repeated tests across different companies.

## Conclusion

The Business Research Agent completed all 10 evaluation checks, achieving 96.67% average keyword coverage.

The evaluation also recorded research execution time, per-question evaluation time, and estimated external API cost.
