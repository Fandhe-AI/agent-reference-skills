---
source: https://antigravity.google/docs/cli/headless
---

# Headless mode (print mode) and output formats

Run Antigravity CLI non-interactively to script agent tasks, integrate with CI, and capture machine-readable output. A run sends a single prompt, streams or returns the response, and exits.

## Signature / Usage

Pass a prompt with `-p` (aliases `--print` and `--prompt`):

```bash
agy -p "In one sentence, what is a git rebase?"
```

The response goes to `stdout`; diagnostics (errors, authentication prompts, progress, permission notices) go to `stderr`:

```bash
# Capture only the model response; diagnostics still print to the terminal.
answer=$(agy -p "Name three popular version control systems, comma-separated.")
```

JSON envelope:

```bash
agy -p "In one sentence, what is a git rebase?" --output-format json | jq
```

Structured output:

```bash
agy -p "Parse the semantic version string v2.14.3 into an object with integer fields major, minor, and patch." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"major":{"type":"integer"},"minor":{"type":"integer"},"patch":{"type":"integer"}},"required":["major","minor","patch"]}' | jq
```

Streaming NDJSON:

```bash
agy -p "In one sentence, what is a git rebase?" --output-format stream-json
```

jq helpers:

```bash
agy -p "Name three popular version control systems, comma-separated." --output-format json | jq -r '.response'
```

```bash
agy -p "Explain what a merge conflict is in two sentences." --output-format stream-json \
  | jq -j 'select(.event=="step_update") | .step_update.text_delta // empty'
```

```bash
agy -p "In one sentence, what is a git rebase?" --output-format stream-json \
  | jq 'select(.event=="result") | .result.usage'
```

Continue a conversation (each starts a new process):

```bash
# Continue the most recent conversation.
agy -p "Now explain your previous answer in more detail" --continue

# Resume a specific conversation by ID.
agy -p "Summarize what we discussed" --conversation 055a398f-db14-4c5f-abbb-1bf03f8120a7
```

## Options / Props

`--output-format` values:

| Format | `stdout` shape | Use it for |
| --- | --- | --- |
| `text` | The response text (default) | Human-readable output, quick scripts |
| `json` | One JSON object printed on completion | Capturing a result plus metadata |
| `stream-json` | Newline-delimited JSON (NDJSON) events | Monitoring progress, tools, and token usage |

JSON envelope fields:

| Field | Type | Description |
| --- | --- | --- |
| `conversation_id` | string | ID of the conversation, for resuming later |
| `status` | string | Terminal status (refer to [Status values](#status-values)) |
| `response` | string | The agent’s free-text response |
| `error` | string | Error message; present only on failure |
| `duration_seconds` | number | Wall-clock duration of the run |
| `num_turns` | number | Number of user turns in the conversation |
| `structured_output` | object | Parsed schema output; present only with `--json-schema` |
| `json_schema` | object | The schema that was enforced; present only with `--json-schema` |
| `usage` | object | Token counts: `input_tokens`, `output_tokens`, `thinking_tokens`, `cache_read_tokens`, `total_tokens` |

Stream events (`event` field):

| `event` | Payload key | Emitted |
| --- | --- | --- |
| `init` | `init` | Once, at stream start |
| `step_update` | `step_update` | For each step transition or text delta |
| `result` | `result` | Once, at the end (same shape as `json`) |

`init` payload:

| Field | Type | Description |
| --- | --- | --- |
| `cwd` | string | Working directory |
| `tools` | string\[\] | Names of all available tools |
| `permission_mode` | string | Effective permission mode |
| `model` | string | Model in use, when overridden |
| `agent` | string | Active agent, when overridden |
| `json_schema` | object | Enforced schema, when set with `--json-schema` |

`step_update` payload:

| Field | Type | Description |
| --- | --- | --- |
| `conversation_id` | string | ID of the conversation |
| `step_index` | number | Zero-based index of the step |
| `state` | string | `ACTIVE` or `DONE` |
| `step_type` | string | Step category, for example `agent_response` or `tool` |
| `tool_name` | string | Canonical tool name, on tool steps |
| `text_delta` | string | Incremental response text |
| `duration_seconds` | number | Step duration, when known |
| `usage` | object | Per-step token usage, when known |
| `tool_info` | object | Tool invocation details |
| `subagent_info` | object | Subagent invocation details |

### Status values

| Status | Meaning |
| --- | --- |
| `SUCCESS` | The run completed and produced a response |
| `ERROR` | The run ended with an error |
| `CANCELED` | The run was canceled |
| `INTERRUPTED` | The run was interrupted (for example, `SIGINT`) |
| `INVALID` | The run reached an invalid state |
| `WAITING` | The run ended while waiting on input |
| `RUNNING` | The run did not reach a terminal state |

## Notes

- Headless mode uses cached credentials: authenticate once with an interactive `agy` session. With no terminal (for example, CI), an unauthenticated run exits with an `authentication required` error instead of hanging.
- `--json-schema` accepts a schema string, a path to a `.json` schema file, or a primitive type name (`string`, `number`, `integer`, `boolean`). The parsed value is in `structured_output`; `response` holds the same payload serialized as a string. In the stream, the schema applies to the terminal `result` event. The JSON envelope is emitted on one line.
- The stream begins with one `init` event, then any number of `step_update` events, and ends with one `result` event. Observed `step_type` values include `user_input`, `agent_response`, `tool`, and `checkpoint`. `agent_response` may emit `ACTIVE` events with partial `text_delta` before its final `DONE`. `model` and `agent` appear in `init` only when set with `--model` or `--agent`; `permission_mode` is `request-review` by default (`always-proceed` under `--dangerously-skip-permissions`).
- On tool steps `tool_info` holds `name`, `parameters`, `output`, and, when the tool fails, an `error` object with `type` and `message`. Steps that spawn subagents carry `subagent_info` with `subagents` (each with `type_name`, `role`, `conversation_id`, `log_uri`, `workspace_uris`).
- Use `jq -j` when concatenating `text_delta` fragments so `jq` doesn't insert newlines.
- Headless runs are stateless by default; resume with `--continue` (`-c`) or `--conversation <id>`.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/headless (retrieved 2026-12-07)

## Related

- [headless-stdin-streaming.md](./headless-stdin-streaming.md)
- [headless-options.md](./headless-options.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
