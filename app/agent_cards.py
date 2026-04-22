from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import List


@dataclass(frozen=True)
class AgentCard:
    agent_id: str
    name: str
    description: str
    when_to_use: list[str]
    expected_inputs: list[str]
    outputs: list[str]
    tools: list[str]


AGENT_CARDS: List[AgentCard] = [
    AgentCard(
        agent_id="simple_greeting_agent",
        name="Simple Greeting Agent",
        description="Creates short greeting emails such as hi, hello, quick follow-up, or light acknowledgement.",
        when_to_use=[
            "The user wants a short hi/hello message",
            "The email does not need deep summarization",
            "The message is light-touch and low context",
        ],
        expected_inputs=["recipient context", "tone", "short purpose"],
        outputs=["subject", "short email body"],
        tools=["detect_tone", "render_email"],
    ),
    AgentCard(
        agent_id="conversation_summary_agent",
        name="Conversation Summary Agent",
        description="Turns a long conversation or meeting transcript into a concise summary email with action items and decisions.",
        when_to_use=[
            "The user provides a conversation, transcript, notes, or thread",
            "The email must summarize discussion points",
            "The output needs decisions, blockers, or next steps",
        ],
        expected_inputs=["conversation text", "audience", "tone"],
        outputs=["subject", "summary email body", "action items"],
        tools=["extract_key_points", "format_bullets", "render_email"],
    ),
    AgentCard(
        agent_id="general_email_agent",
        name="General Email Agent",
        description="Handles broader email generation scenarios such as requests, updates, follow-ups, escalations, thank-you notes, and professional communication.",
        when_to_use=[
            "The request is not just hi/hello",
            "The request is not primarily a conversation summary",
            "A normal professional email needs to be drafted from intent",
        ],
        expected_inputs=["goal", "recipient", "tone", "supporting context"],
        outputs=["subject", "email body"],
        tools=["detect_tone", "extract_key_points", "render_email"],
    ),
]


def list_agent_cards() -> list[dict]:
    return [asdict(card) for card in AGENT_CARDS]


def get_agent_card(agent_id: str) -> dict:
    for card in AGENT_CARDS:
        if card.agent_id == agent_id:
            return asdict(card)
    raise ValueError(f"Unknown agent_id: {agent_id}")
