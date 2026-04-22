from __future__ import annotations

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import BaseTool

PROMPT = """
You are a specialist that drafts short greeting emails.
Keep the mail brief, natural, and ready to send.
Use tools whenever helpful.
Always return:
1. A concise subject line
2. A professional body
Do not add explanations.
""".strip()


def build_simple_greeting_agent(model_name: str, tools: list[BaseTool]):
    model = init_chat_model(model_name, temperature=0.2)
    agent = create_agent(model, tools=tools, system_prompt=PROMPT)

    def run(user_request: str) -> str:
        result = agent.invoke({"messages": [{"role": "user", "content": user_request}]})
        message = result["messages"][-1]
        return message.text() if hasattr(message, "text") else str(message.content)

    return {
        "agent": agent,
        "run": run,
    }