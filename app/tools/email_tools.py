from __future__ import annotations

from langchain.tools import tool


@tool
def render_email(subject: str, body: str) -> str:
    """Render the final email in a clean plain-text structure."""
    return f"Subject: {subject}\n\n{body}"
