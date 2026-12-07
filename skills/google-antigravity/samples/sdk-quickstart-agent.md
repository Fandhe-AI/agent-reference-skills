---
source: https://antigravity.google/docs/sdk/quickstart
---

# SDK Quickstart Agent

Install `google-antigravity`, run a first single-turn agent, then hold a multi-turn conversation.

## Signature / Usage

Install the package:

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install google-antigravity
```

Single-turn agent (`hello_agent.py`):

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    config = LocalAgentConfig(
        system_instructions="You are a concise codebase assistant.",
    )
    async with Agent(config) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

Multi-turn conversation (every `agent.chat()` inside the same `async with` shares one `Conversation`):

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    async with Agent(LocalAgentConfig()) as agent:
        first = await agent.chat("Read hello_agent.py and explain how it works.")
        print("Turn 1:", await first.text())

        second = await agent.chat("Suggest one error-handling improvement for it.")
        print("Turn 2:", await second.text())

        print(f"Completed {agent.conversation.turn_count} turns.")


if __name__ == "__main__":
    asyncio.run(main())
```

## Notes

- Requires Python 3.10 or later and one model backend (the quickstart uses a Gemini API key exported as `GEMINI_API_KEY`).
- `LocalAgentConfig` denies shell execution (`run_command`) by default; see the policies sample for approving commands.
- This is the Google Antigravity SDK (`google-antigravity` on PyPI), a different product from the Claude Agent SDK and the OpenAI Agents SDK (see the anthropic-agent-sdk and openai-agents skills).
- Source: https://antigravity.google/docs/sdk/quickstart (retrieved 2026-12-07)

## Related

- [SDK quickstart reference](../references/sdk/quickstart.md)
- [Install the SDK](../references/get-started/install-sdk.md)
- [Authenticate the SDK](../references/get-started/authenticate-sdk.md)
