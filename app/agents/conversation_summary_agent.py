from __future__ import annotations

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import BaseTool

PROMPT = """
You are a specialist that drafts summary emails from conversations, transcripts, or meeting notes.
Create an email that captures:
- key decisions
- major discussion points
- action items / next steps
Use tools whenever helpful.
Use a professional tone and keep it concise but complete.
Always return a subject and the final body only.
""".strip()


def build_conversation_summary_agent(model_name: str, tools: list[BaseTool]):
    model = init_chat_model(model_name, temperature=0)
    agent = create_agent(model, tools=tools, system_prompt=PROMPT)

    def run(user_request: str) -> str:
        result = agent.invoke({"messages": [{"role": "user", "content": user_request}]})
        message = result["messages"][-1]
        return message.text() if hasattr(message, "text") else str(message.content)

    return {
        "agent": agent,
        "run": run,
    }