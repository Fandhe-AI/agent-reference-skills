---
source: https://antigravity.google/docs/sdk/overview
---

# Antigravity SDK overview

The Google Antigravity SDK (`google-antigravity`) is an open-source Python library for embedding the Antigravity agent loop in applications, developer tools, and evaluation pipelines, with an async Python API over a stateful runtime harness.

## Signature / Usage

```bash
pip install google-antigravity
export GEMINI_API_KEY="your_api_key_here"
```

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    async with Agent(LocalAgentConfig()) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")
        print(await response.text())


asyncio.run(main())
```

## Options / Props

### Package

| Package | Runtime | License | Release status |
| --- | --- | --- | --- |
| `google-antigravity` on PyPI (`v0.1.24`) | Python 3.10+ (macOS, Linux, Windows wheels) | Apache-2.0 | Alpha (`0.1.x`) |

### Three-layer architecture

| Layer | Role | Key classes |
| --- | --- | --- |
| **Layer 1: Simplified** | High-level entry point that validates safety policies, wires custom tools, hooks, and triggers, and owns the async session lifecycle. | `Agent` |
| **Layer 2: Session** | Stateful conversation interface that tracks `Step` trajectories, token usage, compaction events, and independent streaming cursors. | `Conversation`, `ChatResponse`, `Step`, `ToolCall`, `ToolResult`, `AgentConfig`, `HookRunner`, `ToolRunner`, `TriggerRunner` |
| **Layer 3: Adapter** | Transport and backend abstraction that launches the bundled Go `localharness` binary, exchanges JSON-serialized protobuf events over a local WebSocket, and routes model inference to Gemini, on-device LiteRT, or local OpenAI-compatible servers. | `Connection`, `ConnectionStrategy`, `LocalConnection`, `LocalConnectionStrategy` |

## Notes

- This is the Google Antigravity SDK (`google-antigravity`, Python), distinct from the Claude Agent SDK (anthropic-agent-sdk skill) and the OpenAI Agents SDK (openai-agents skill).
- Install the wheel from PyPI: it bundles the compiled `localharness` runtime. The Python SDK runs the Antigravity agent harness as a local process under your application's control. For a managed cloud REST or gRPC endpoint, see the Gemini API Antigravity Agent documentation (https://ai.google.dev/gemini-api/docs/antigravity-agent).
- All configuration subclasses (`LocalAgentConfig`, `LiteRTAgentConfig`, and `LocalOpenAIAgentConfig`) work with the same `Agent` class and automatically select the matching `ConnectionStrategy` when the session starts.
- The SDK repository ships an official `google-antigravity-sdk` skill (Agent Skills format) with API references and runnable patterns for AI coding agents. Install commands are in [examples-getting-started.md](./examples-getting-started.md).
- Additional resources: GitHub repository https://github.com/google-antigravity/antigravity-sdk-python, PyPI package https://pypi.org/project/google-antigravity/, changelog https://antigravity.google/docs/changelog.
- Source: https://antigravity.google/docs/sdk/overview (retrieved 2026-12-07)

## Related

- [quickstart.md](./quickstart.md)
- [authentication.md](./authentication.md)
- [reference-modules.md](./reference-modules.md)
