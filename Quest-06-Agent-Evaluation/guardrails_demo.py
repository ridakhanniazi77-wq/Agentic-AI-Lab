
from guardrails import AgentGuardrails, GuardrailError


def demo_step_limit():
    print("\n===== DEMO 1: STEP LIMIT =====")

    guard = AgentGuardrails(
        allowed_tools=["test_tool"],
        max_steps=2
    )

    tools = {
        "test_tool": lambda: "Tool executed successfully"
    }

    for number in range(3):
        try:
            result = guard.run_tool("test_tool", tools)
            print(result)
        except GuardrailError as error:
            print("BLOCKED:", error)


def demo_allowed_tools():
    print("\n===== DEMO 2: ALLOWED TOOLS =====")

    guard = AgentGuardrails(
        allowed_tools=["search_company"]
    )

    tools = {
        "search_company": lambda: "Company search completed",
        "delete_files": lambda: "Files deleted"
    }

    try:
        print(guard.run_tool("search_company", tools))
        guard.run_tool("delete_files", tools)
    except GuardrailError as error:
        print("BLOCKED:", error)


def demo_cost_cap():
    print("\n===== DEMO 3: COST CAP =====")

    guard = AgentGuardrails(
        allowed_tools=["demo_paid_tool"],
        max_steps=5,
        max_cost_usd=0.05,
        tool_costs={"demo_paid_tool": 0.03}
    )

    tools = {
        "demo_paid_tool": lambda: "Simulated paid operation completed"
    }

    for number in range(2):
        try:
            print(guard.run_tool("demo_paid_tool", tools))
        except GuardrailError as error:
            print("BLOCKED:", error)


def demo_human_approval():
    print("\n===== DEMO 4: HUMAN APPROVAL =====")

    guard = AgentGuardrails(
        allowed_tools=[]
    )

    approved = guard.require_approval(
        "publish",
        "Simulated LinkedIn post for Quest 2"
    )

    if approved:
        print("Demo: Publishing would be allowed.")
    else:
        print("Demo: Publishing was prevented.")


if __name__ == "__main__":

    demo_step_limit()
    demo_allowed_tools()
    demo_cost_cap()
    demo_human_approval()

    print("\n===== ALL DEMOS FINISHED =====")
