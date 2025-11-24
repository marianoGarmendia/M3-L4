import os
from typing import Dict, Any

from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI

from app.agents import run_agent, AgentName
from app.router import Router

load_dotenv()


def run_support_bot(query: str) -> Dict[str, Any]:
    """
    Entry point for the multi-agent support bot.

    Returns a dictionary that you can later enrich with trace IDs, metrics, etc.
    """
    llm = ChatOpenAI(
        model_name=os.getenv("OPENAI_MODEL_NAME", "gpt-3.5-turbo"),
        temperature=0.0,
    )
    router = Router(llm=llm)

    # 1) Decide which agent should handle the request
    selected_agent: AgentName = router.route(query)

    # 2) Run the chosen agent
    answer = run_agent(selected_agent, query)

    # This dict shape is intentionally simple so you can extend it later.
    return {
        "query": query,
        "selected_agent": selected_agent,
        "answer": answer,
        # "trace_id": None,  # You will add this once you integrate Langfuse/LangSmith
    }


if __name__ == "__main__":
    test_queries = [
        "I need a copy of last month's invoice.",
        "The app crashes when I click on the dashboard.",
        "Where can I change my language settings?",
    ]

    for q in test_queries:
        result = run_support_bot(q)
        print("===")
        print("Query:          ", result["query"])
        print("Selected agent: ", result["selected_agent"])
        print("Answer (truncated):", result["answer"][:200], "...")


