
# Quest 2: Agent Guardrails

## Project Overview

This project adds safety guardrails to the Business Research Agent developed in Quest 4.

The goal is to make agent execution more controlled by limiting its steps, restricting available tools, tracking estimated costs, and requiring human approval before external publishing actions.

## Four Guardrails

### 1. Step Limit

The agent has a maximum execution limit of 15 tool calls.

Every permitted tool execution is counted. When the limit is reached, further tool calls are blocked.

### 2. Allowed-Tool List

The agent can only use registered and approved tools.

Allowed tools:
- search_company
- extract_webpage

Unapproved tools are blocked before execution.

### 3. Cost Cap

The agent has a configured maximum estimated cost of $0.05.

Before running a tool, the guardrail checks whether its estimated cost would exceed the remaining budget.

The current research tools use free web requests, so their configured cost is $0.00.

The cost-cap demonstration uses a simulated operation with an estimated cost of $0.03. These are demonstration values, not actual charges.

### 4. Human Approval

The agent requires explicit human approval before protected actions:
- Posting
- Sending
- Publishing

If the human does not approve, the action is blocked.

The publishing demonstration is simulated. This project does not actually publish content or send messages.

## Project Structure

```text
Quest-05-Agent-Guardrails/
│
├── main.py
├── guardrails.py
├── guardrails_demo.py
├── researcher.py
├── report.py
├── requirements.txt
└── README.md
```

## Installation

Install the project dependencies from the repository root:

```powershell
.\venv\Scripts\python.exe -m pip install -r .\Quest-05-Agent-Guardrails\requirements.txt
```

## Run the Demonstrations

```powershell
.\venv\Scripts\python.exe .\Quest-05-Agent-Guardrails\guardrails_demo.py
```

The demonstrations test:

1. Blocking execution after the step limit.
2. Blocking an unapproved tool.
3. Blocking an operation that exceeds the cost cap.
4. Preventing publishing without human approval.

## Run the Guarded Research Agent

```powershell
.\venv\Scripts\python.exe .\Quest-05-Agent-Guardrails\main.py
```

Enter a company name and its official website.

The agent searches for company information, extracts useful sources, generates a research brief, and saves the report locally.

It also displays the number of tool calls and estimated cost.

## Testing Results

| Guardrail | Demonstration Result |
|---|---|
| Step limit | Passed |
| Allowed-tool list | Passed |
| Cost cap | Passed |
| Human approval | Passed |

The guarded research workflow was also tested using Canva.

The agent completed its research using 12 of 15 permitted steps and generated a research report successfully.

The publishing approval test was completed with a rejection, and the simulated action was blocked.

## Limitations

- Cost tracking uses configured estimates rather than actual billing information.
- Current research tools use free web requests.
- External posting, sending, and publishing are simulated only.
- The project does not connect to LinkedIn, email, or other publishing services.

## Technologies

- Python
- Requests
- BeautifulSoup
- Google News RSS
- Custom Python guardrail system

## Learning Outcome

This project demonstrates how basic safety controls can make an AI agent more predictable and controlled.

It introduces execution limits, tool permissions, cost monitoring, and human-in-the-loop approval.
