
class GuardrailError(Exception):
    """Raised when an agent action violates a guardrail."""
    pass


class AgentGuardrails:

    def __init__(
        self,
        allowed_tools,
        max_steps=5,
        max_cost_usd=0.05,
        tool_costs=None
    ):
        self.allowed_tools = set(allowed_tools)
        self.max_steps = max_steps
        self.max_cost_usd = max_cost_usd
        self.tool_costs = tool_costs or {}

        self.steps_used = 0
        self.total_cost = 0.0

    def run_tool(self, tool_name, tool_registry, *args, **kwargs):

        # Guardrail 1: Allowed tools
        if tool_name not in self.allowed_tools:
            raise GuardrailError(
                f"Tool '{tool_name}' is not allowed."
            )

        if tool_name not in tool_registry:
            raise GuardrailError(
                f"Tool '{tool_name}' is not registered."
            )

        # Guardrail 2: Step limit
        if self.steps_used >= self.max_steps:
            raise GuardrailError(
                "Step limit reached. Agent execution stopped."
            )

        # Guardrail 3: Cost cap
        estimated_cost = self.tool_costs.get(tool_name, 0.0)
        projected_cost = self.total_cost + estimated_cost

        if projected_cost > self.max_cost_usd:
            raise GuardrailError(
                f"Cost cap exceeded. Estimated total: "
                f"${projected_cost:.3f}"
            )

        # Record the approved operation
        self.steps_used += 1
        self.total_cost = projected_cost

        print(f"Running tool: {tool_name}")
        print(f"Steps used: {self.steps_used}/{self.max_steps}")
        print(f"Estimated cost: ${self.total_cost:.3f}")

        return tool_registry[tool_name](*args, **kwargs)

    # Guardrail 4: Human approval
    def require_approval(self, action, details):

        protected_actions = {"post", "send", "publish"}

        if action.lower() not in protected_actions:
            raise GuardrailError(
                f"Approval check is not configured for '{action}'."
            )

        print("\nHUMAN APPROVAL REQUIRED")
        print(f"Action: {action}")
        print(f"Details: {details}")

        answer = input("Approve this action? (yes/no): ").strip().lower()

        if answer not in {"yes", "y"}:
            print("Action blocked. Human approval was not given.")
            return False

        print("Approval granted.")
        return True
