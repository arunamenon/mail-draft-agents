# Mail Generation Multi-Agent System with LangGraph

This starter codebase implements a mail-generation pipeline using:

- an **orchestrator agent** that understands user intent
- **agent cards** that describe available specialists
- **specialized email agents** for different drafting scenarios
- **tools** for tone detection, key-point extraction, bullet formatting, and final email rendering
- a **LangGraph parent graph** that routes to the selected specialist and returns the final draft

## Why this architecture

This follows the supervisor/sub-agent pattern described in the latest LangChain docs, where a central orchestrator routes work to specialized workers wrapped behind higher-level interfaces. It also uses LangGraph's stateful graph model, where nodes operate over shared graph state and conditional edges route execution to the right node.

## Specialists included

1. `simple_greeting_agent`
   - For short hi / hello / light check-in emails

2. `conversation_summary_agent`
   - For summary emails generated from meetings, chats, or transcripts

3. `general_email_agent`
   - For other professional drafting scenarios like follow-ups, updates, reminders, and requests

## Repo structure

```text
mail_agent_codebase/
├── .env.example
├── requirements.txt
├── README.md
├── main.py
└── app/
    ├── __init__.py
    ├── agent_cards.py
    ├── graph.py
    ├── state.py
    ├── agents/
    │   ├── orchestrator.py
    │   ├── simple_greeting_agent.py
    │   ├── conversation_summary_agent.py
    │   └── general_email_agent.py
    └── tools/
        ├── context_tools.py
        └── email_tools.py
```

## Flow

1. User sends an email-generation request
2. `orchestrator_node` reads the request
3. The orchestrator reviews the available **agent cards**
4. It selects one of:
   - `simple_greeting_agent`
   - `conversation_summary_agent`
   - `general_email_agent`
5. LangGraph uses a conditional edge to dispatch to the selected specialist
6. The specialist drafts the mail using its tools
7. `finalize_node` returns the chosen agent card and draft

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your API key to `.env`:

```bash
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4.1-mini
```

## Run

```bash
python main.py
```

## Design notes

### 1. Why agent cards

The orchestrator should not hardcode everything into its prompt. Agent cards make the routing contract explicit and extensible. When you add a new specialist later, you update the card registry and the dispatch map.

### 2. Why tools inside specialists

Each specialist should own only the tools relevant to its domain:

- Greeting agent: tone + render tools
- Summary agent: extraction + formatting + render tools
- General agent: tone + extraction + render tools

This keeps tools partitioned and avoids overloading a single agent with too many capabilities.

### 3. Why LangGraph instead of a single chain

LangGraph is useful here because you want:

- explicit orchestration
- inspectable state
- conditional routing
- easy extension into human review, persistence, retries, and streaming

## Recommended next improvements

### Add a reviewer agent
Add a final reviewer node that checks:
- clarity
- subject/body alignment
- tone consistency
- recipient appropriateness

### Add structured output for the final draft
Right now each specialist returns plain text. In production, return:

```json
{
  "subject": "...",
  "body": "...",
  "tone": "...",
  "confidence": 0.93
}
```

### Add a send-email tool
Once drafting is stable, connect to an actual email provider.

### Add memory
Store prior user preferences such as:
- preferred tone
- common recipients
- signature block
- preferred summary style

### Add human-in-the-loop approval
Pause before send and allow:
- approve
- edit
- reject

## Example requests

- `Send a quick hi email to Sarah and ask how her week is going.`
- `Prepare an email summarizing this conversation: ...`
- `Draft a professional follow-up asking for comments by Wednesday.`

## Mapping to LangChain/LangGraph concepts

- **Tools** are plain Python functions exposed via `@tool`
- **Orchestrator** is the supervisor/routing agent
- **Specialists** are sub-agents with narrower prompts and toolsets
- **Graph** uses LangGraph nodes + conditional edges for dispatch

## Production extensions

For enterprise use, I would evolve this into:

- `intent_classifier_agent`
- `recipient_resolution_agent`
- `email_policy_agent`
- `mail_reviewer_agent`
- `send_mail_agent`
- `memory_store`
- `human_approval_interrupt`

That turns this into a robust drafting-and-delivery pipeline rather than just a drafting demo.
