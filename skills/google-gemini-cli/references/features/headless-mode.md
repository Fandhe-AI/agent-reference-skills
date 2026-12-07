---
source: https://geminicli.com/docs/cli/headless
---

# Headless mode

Headless mode provides a programmatic interface to Gemini CLI, returning structured text or JSON output without an interactive terminal UI.

## Signature / Usage

Headless mode is triggered when the CLI is run in a non-TTY environment or when providing a query with the `-p` (or `--prompt`) flag. Specify the output format with the `--output-format` flag. Snippet taken from https://geminicli.com/docs/cli/tutorials/automation (the "Extract data" step of the structured JSON script):

```bash
gemini --output-format json "Return a raw JSON object with keys 'version' and 'deps' from @package.json" | jq -r '.response' > data.json
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `-p`, `--prompt` | string | Provides a query and triggers headless mode. |
| `--output-format` | string | Selects the output format (JSON or streaming JSON, see below). |

### JSON output

Returns a single JSON object containing the response and usage statistics.

| Field | Type | Description |
| --- | --- | --- |
| `response` | string | The model's final answer. |
| `stats` | object | Token usage and API latency metrics. |
| `error` | object (optional) | Error details if the request failed. |

### Streaming JSON output

Returns a stream of newline-delimited JSON (JSONL) events.

| Event type | Description |
| --- | --- |
| `init` | Session metadata (session ID, model). |
| `message` | User and assistant message chunks. |
| `tool_use` | Tool call requests with arguments. |
| `tool_result` | Output from executed tools. |
| `error` | Non-fatal warnings and system errors. |
| `result` | Final outcome with aggregated statistics and per-model token usage breakdowns. |

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Success. |
| `1` | General error or API failure. |
| `42` | Input error (invalid prompt or arguments). |
| `53` | Turn limit exceeded. |

## Notes

- The exact `--output-format` values are not listed on this page; see the CLI reference in the official docs.
- Gemini CLI headless mode is distinct from Claude Code headless (anthropic-claude-code-deploy), OpenAI Codex non-interactive mode (openai-codex) and OpenCode (opencode-usage) CLI modes.
- The example passes the prompt as a positional argument; the automation tutorial states that positional arguments without `-p` default to interactive mode unless the input or output is piped or redirected, as it is here (`| jq`).
- Source: https://geminicli.com/docs/cli/headless (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/tutorials/automation (v0.72.1, retrieved 2026-12-07)

## Related

- [ACP mode](./acp-mode.md)
- [Sandbox](./sandbox.md)
