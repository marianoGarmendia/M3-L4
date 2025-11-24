from typing import Literal

from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

AgentName = Literal["billing", "technical", "general"]

ROUTER_PROMPT_TEMPLATE = """
You are a router for a multi-agent customer support system.

Classify the following user request and route it to one of:
- billing: invoice, charges, payments, refunds, subscription price, promo codes, etc.
- technical: errors, bugs, crashes, app not working, feature not loading, performance issues.
- general: anything else (how-to questions, general information, account questions that are not billing).

Return ONLY one of these exact labels: "billing", "technical", "general".

Examples:
Q: I need a copy of last month's invoice. -> billing
Q: My app crashes after login. -> technical
Q: Where can I find my account settings? -> general

User request: {query}
Answer with only one word: billing, technical, or general.
""".strip()


class Router:
    """Prompt-based router. You will improve its prompt and behavior during the homework."""

    def __init__(self, llm: ChatOpenAI):
        self.llm = llm

    def route(self, query: str) -> AgentName:
        message = HumanMessage(content=ROUTER_PROMPT_TEMPLATE.format(query=query))
        response = self.llm([message])
        label = response.content.strip().lower()

        if label not in {"billing", "technical", "general"}:
            # Fallback: treat as general if classifier output is unexpected.
            return "general"

        return label  # type: ignore[return-value]


