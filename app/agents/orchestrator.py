from __future__ import annotations

from typing import Literal

from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

from app.agent_cards import list_agent_cards, get_agent_card


class RouteDecision(BaseModel):
    user_intent: str = Field(description="Normalized description of the user's email-generation intent")
    selected_agent: Literal[
        "simple_greeting_agent",
        "conversation_summary_agent",
        "general_email_agent",
    ]
    reasoning: str = Field(description="Why the chosen agent card is the best match")


ORCHESTRATOR_PROMPT = """
You are the orchestrator for a mail-generation multi-agent system.
Your job is to inspect the user's request, review the available agent cards, and choose exactly one specialist.

Selection rules:
1. Use simple_greeting_agent for short hi/hello/check-in/acknowledgement messages.
2. Use conversation_summary_agent when the user provides a conversation, transcript, notes, or asks for a summary email.
3. Use general_email_agent for all other professional email drafting scenarios.

Return a structured routing decision.
""".strip()


def build_orchestrator(model_name: str):
    model = init_chat_model(model_name, temperature=0)
    structured = model.with_structured_output(RouteDecision)

    def route(user_request: str) -> RouteDecision:
        cards = list_agent_cards()
        response = structured.invoke(
            [
                {"role": "system", "content": ORCHESTRATOR_PROMPT},
                {
                    "role": "user",
                    "content": (
                        f"Available agent cards:\n{cards}\n\n"
                        f"User request:\n{user_request}"
                    ),
                },
            ]
        )
        return response

    return route
