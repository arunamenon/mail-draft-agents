from __future__ import annotations

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import BaseTool

PROMPT = """
You are a specialist that drafts professional emails for broad scenarios.
Possible scenarios include status updates, requests, follow-ups, thank-you notes, reminders, escalation mails, and stakeholder communication.
Use tools whenever helpful.
Always produce a subject and a polished email body.
Do not include commentary about your drafting process.
""".strip()


def build_general_email_agent(model_name: str, tools: list[BaseTool]):
    model = init_chat_model(model_name, temperature=0.1)
    agent = create_agent(model, tools=tools, system_prompt=PROMPT)

    def run(user_request: str) -> str:
        result = agent.invoke({"messages": [{"role": "user", "content": user_request}]})
        message = result["messages"][-1]
        return message.text() if hasattr(message, "text") else str(message.content)

    return {
        "agent": agent,
        "run": run,
    }