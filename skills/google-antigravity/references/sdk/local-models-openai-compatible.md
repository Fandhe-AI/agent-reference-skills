---
source: https://antigravity.google/docs/sdk/local-models
---

# External OpenAI-compatible servers with LocalOpenAIAgentConfig

`LocalOpenAIAgentConfig` connects an agent to a local server exposing an OpenAI-compatible Chat Completions API (`/chat/completions`), such as Ollama, LM Studio, or vLLM.

## Signature / Usage

```python
import asyncio
from google.antigravity import Agent, LocalOpenAIAgentConfig


async def main() -> None:
    config = LocalOpenAIAgentConfig(
        model="gemma4:26b",
        base_url="http://localhost:11434/v1",
    ).lightweight()

    async with Agent(config) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")
        async for token in response:
            print(token, end="", flush=True)
        print()

        if response.usage_metadata:
            print(f"Total tokens: {response.usage_metadata.total_token_count}")


if __name__ == "__main__":
    asyncio.run(main())
```

## Options / Props

| Option | Type | Description |
| --- | --- | --- |
| `base_url` | `str` or `None` | Required at session start. Base URL of the server's OpenAI-compatible endpoint, such as `"http://localhost:11434/v1"` for Ollama, `"http://localhost:1234/v1"` for LM Studio, or `"http://localhost:8000/v1"` for vLLM. If omitted (and not supplied on `model.endpoint.base_url`), starting the session raises `types.AntigravityValidationError`. |
| `model` | `str`, `ModelTarget`, or `None` | Required at session start. Model identifier registered on the local server, such as `"gemma4:26b"` or `"gemma-4-26B-A4B-it"`. Defaults to `None`, but a non-empty name must be set before starting a session (omitting it fails conversation initialization with `RuntimeError`). With a `ModelTarget`, only `name` and `endpoint.base_url` are forwarded (`api_key`, `http_headers`, `options` on `model.endpoint` are ignored). |

## Notes

- Unlike `LiteRTAgentConfig`, `LocalOpenAIAgentConfig` does not apply `.lightweight()` automatically; chain `.lightweight()` to prune system instructions, limit built-in tools to `BuiltinTools.minimal()`, disable subagents, and set a `65,536`-token compaction threshold.
- Do not point `LocalOpenAIAgentConfig` at `litert-lm serve`; use `LiteRTAgentConfig`, which manages the LiteRT-LM engine lifecycle, vision translation, thought streaming, and KV prefix caching.
- Supports all standard `LocalAgentConfig` runtime fields. Since `v0.1.24`, usage metadata is populated from streaming Chat Completions SSE chunks (`response.usage_metadata`, `agent.conversation.total_usage`); transient HTTP `429` and `5xx` responses are retried automatically (respecting `Retry-After` and `retry_config`); non-retryable HTTP `400`, `401`, `403` raise `types.AntigravityConnectionError`, and other terminal failures such as `404` or exhausted retries raise `types.AntigravityExecutionError`.
- Ollama, LM Studio, and vLLM are third-party servers; this config is only the Antigravity SDK's client to them.
- Sample: `local_models.py` in the SDK repository covers both local configs with a `--dry_run` flag.
- Source: https://antigravity.google/docs/sdk/local-models (retrieved 2026-12-07)

## Related

- [local-models-litert.md](./local-models-litert.md)
- [config-presets.md](./config-presets.md)
- [error-handling.md](./error-handling.md)
