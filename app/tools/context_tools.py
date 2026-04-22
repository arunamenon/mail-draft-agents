from __future__ import annotations

from typing import List

from langchain.tools import tool


@tool
def detect_tone(user_request: str) -> str:
    """Infer an appropriate email tone from the user's request."""
    text = user_request.lower()
    if any(word in text for word in ["urgent", "escalate", "critical"]):
        return "firm and professional"
    if any(word in text for word in ["thank", "appreciate", "grateful"]):
        return "warm and appreciative"
    if any(word in text for word in ["summary", "minutes", "recap"]):
        return "clear and professional"
    return "professional and concise"


@tool
def extract_key_points(conversation: str) -> List[str]:
    """Extract simple key points from a conversation or notes block."""
    lines = [line.strip(" -\t") for line in conversation.splitlines() if line.strip()]
    if not lines:
        return []
    return lines[:10]


@tool
def format_bullets(items: List[str]) -> str:
    """Format a list of points into email-ready bullet text."""
    return "\n".join([f"- {item}" for item in items])
