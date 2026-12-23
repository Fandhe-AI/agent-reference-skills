---
source: https://antigravity.google/docs/getting-started
---

# Install Antigravity SDK

Install `google-antigravity` from PyPI in a Python 3.10+ virtual environment and configure authentication before starting an agent.

## Signature / Usage

Always install from PyPI rather than cloning the repository directly, because the platform wheels for macOS, Linux, and Windows bundle the compiled local runtime binary:

```bash
pip install google-antigravity
```

To use Poetry or uv, or to include optional OpenTelemetry tracing dependencies:

```bash
# Poetry
poetry add google-antigravity

# uv
uv add google-antigravity

# Optional OpenTelemetry extra
pip install "google-antigravity[otel]"
```

Configure authentication before starting an agent. For the Gemini Developer API, export `GEMINI_API_KEY` (or pass `LocalAgentConfig(api_key="...")`):

```bash
export GEMINI_API_KEY="your_api_key_here"
```

For the Gemini Platform API (called Gemini Enterprise Agent Platform, formerly Vertex AI, on the SDK authentication page), use Express Mode with `LocalAgentConfig(vertex=True, api_key=...)`, or configure Standard Mode with Application Default Credentials:

```bash
export GOOGLE_GENAI_USE_VERTEXAI=True  # Or: export GOOGLE_GENAI_USE_ENTERPRISE=True
export GOOGLE_CLOUD_PROJECT="your-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

Then sign in for local development:

```bash
gcloud auth application-default login
```

To run offline without an API key, use `LiteRTAgentConfig` (with `litert-lm`) or `LocalOpenAIAgentConfig` (Ollama, LM Studio, or vLLM).

### First agent

Create `hello_agent.py` to initialize `LocalAgentConfig` and run an `Agent` session:

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main():
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat(
            "Summarize README.md and highlight the main entry points."
        )
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

Run it:

```bash
python hello_agent.py
```

### Declarative tool policies

By default, `LocalAgentConfig` applies `policy.confirm_run_command()`, which allows built-in tools except `run_command` (denied unless you pass an approval handler). Use `from google.antigravity import policy` to tighten or customize access:

```python
from google.antigravity import LocalAgentConfig, policy

config = LocalAgentConfig(
    policies=[
        policy.deny_all(),
        policy.allow("view_file"),
    ]
)
```

## Options / Props

Common SDK methods and configuration:

| Method / Configuration | Description |
| --- | --- |
| `await agent.chat(prompt)` | Starts a turn and returns a streamable `ChatResponse` (`async for token in response` or `await response.text()`). |
| `LocalAgentConfig(model=..., workspaces=...)` | Configures the target model (`str` or `ModelTarget`) and workspace directories (defaults to the current directory). |
| `LocalAgentConfig(policies=...)` | Sets declarative tool policies with `google.antigravity.policy` (defaults to `policy.confirm_run_command()`). |
| `LocalAgentConfig(system_instructions=...)` | Sets a plain string, `TemplatedSystemInstructions`, or `CustomSystemInstructions` persona. |
| `LocalAgentConfig(vertex=True, ...)` | Connects to the Gemini Platform API using `api_key` (Express Mode) or `project` and `location` (Standard Mode with ADC). |
| `LiteRTAgentConfig` / `LocalOpenAIAgentConfig` | Runs agents offline with on-device `.litertlm` checkpoints or local OpenAI-compatible servers. |

## Notes

- `GEMINI_API_KEY` here is the Gemini Developer API key (see the google-gemini-api skill for that API); the SDK package is `google-antigravity`, distinct from `google-genai`.
- Continue with the SDK quickstart, authentication, models and configuration, and API reference pages (sdk category).
- Source: https://antigravity.google/docs/getting-started and, for the Standard Mode commands, https://antigravity.google/docs/sdk/authentication (retrieved 2026-12-23)

## Related

- [Authenticate the SDK](./authenticate-sdk.md)
- [Install the CLI](./install-cli.md)
