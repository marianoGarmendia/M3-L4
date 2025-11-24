import os
from typing import Literal

from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

load_dotenv()

# Simple wrapper around a ChatOpenAI model.
_llm = ChatOpenAI(
    model_name=os.getenv("OPENAI_MODEL_NAME", "gpt-3.5-turbo"),
    temperature=0.2,
)

AgentName = Literal["billing", "technical", "general"]


def billing_agent(query: str) -> str:
    """Handle billing-related questions."""
    prompt = (
        "You are a billing support assistant. Answer clearly and concisely.\n\n"
        f"User question: {query}"
    )
    message = HumanMessage(content=prompt)
    response = _llm([message])
    return response.content


def technical_support_agent(query: str) -> str:
    """Handle technical support questions."""
    prompt = (
        "You are a technical support assistant. Focus on errors, bugs, crashes and app issues.\n\n"
        f"User question: {query}"
    )
    message = HumanMessage(content=prompt)
    response = _llm([message])
    return response.content


def general_inquiry_agent(query: str) -> str:
    """Handle generic questions that are not clearly billing or technical."""
    prompt = (
        "You are a general customer support assistant. Answer questions that are not clearly billing "
        "or technical support.\n\n"
        f"User question: {query}"
    )
    message = HumanMessage(content=prompt)
    response = _llm([message])
    return response.content


def run_agent(agent: AgentName, query: str) -> str:
    """Dispatch to the appropriate agent function."""
    if agent == "billing":
        return billing_agent(query)
    if agent == "technical":
        return technical_support_agent(query)
    if agent == "general":
        return general_inquiry_agent(query)
    raise ValueError(f"Unknown agent: {agent}")


