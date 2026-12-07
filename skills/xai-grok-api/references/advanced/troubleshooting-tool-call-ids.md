---
source: https://docs.grok.com/developers/advanced-api-usage/troubleshooting-tool-call-ids
---

# Troubleshooting tool call IDs

Each function call has a `call_id` that the next request must echo in its result; most mistakes still return `200` but the model can no longer match results to calls.

## Signature / Usage

### Leaving the call ID empty

The API rejects a missing `call_id` but accepts `""` (often an unset field serialized as `""`). Copy the `call_id` of the `function_call` into its result; check that no `call_id` is empty.

```json
[
  {
    "type": "function_call",
    "call_id": "call-5faadddf-0",
    "name": "get_temperature",
    "arguments": "{\"location\":\"Paris\"}"
  },
  {
    "type": "function_call_output",
    "call_id": "call-5faadddf-0",
    "output": "{\"temperature\":15}"
  }
]
```

### Using the item ID instead of the call ID

A `function_call` item has both `id` and `call_id`. Read `call_id`, not `id`; check that no `call_id` in your results starts with `fc_`.

```json
[
  {
    "type": "function_call",
    "id": "fc_9a1e6c0e_0",
    "call_id": "call-5faadddf-0",
    "name": "get_temperature",
    "arguments": "{\"location\":\"Paris\"}"
  },
  {
    "type": "function_call_output",
    "call_id": "call-5faadddf-0",
    "output": "{\"temperature\":15}"
  }
]
```

### Not answering every call exactly once

Send exactly one result for each call, all in the same request; if a tool fails, send the error as its `output`. The number of calls and results must match, and no `call_id` may repeat. To get one call at a time, set `parallel_tool_calls` to `false`.

```json
[
  {
    "type": "function_call_output",
    "call_id": "call-5faadddf-0",
    "output": "{\"temperature\":15}"
  },
  {
    "type": "function_call_output",
    "call_id": "call-5faadddf-1",
    "output": "{\"error\":\"timed out\"}"
  }
]
```

### Dropping a call or changing its ID

A result whose `call_id` matches no call happens when code leaves out the `function_call` item or storage shortens or rewrites the ID. Send every output item of a response back exactly as it arrived, then add results; check each result's `call_id` also appears on an earlier `function_call`.

```json
[
  {
    "type": "function_call",
    "call_id": "call-5faadddf-0",
    "name": "get_temperature",
    "arguments": "{\"location\":\"Paris\"}"
  },
  {
    "type": "function_call_output",
    "call_id": "call-5faadddf-0",
    "output": "{\"temperature\":15}"
  }
]
```

### Fix it with a coding agent

The official page provides this prompt to paste into a coding agent, or to save as a skill (for example `.grok/skills/fix-grok-tool-call-ids/SKILL.md` for Grok Build):

```text
---
name: fix-grok-tool-call-ids
description: >-
  Find and fix code that sends wrong tool call IDs to the Grok API
  (/v1/responses). Use when a model repeats tool calls or mixes up tool
  results.
---

# Fix tool call IDs in /v1/responses requests

Each function_call in a response has a call_id. The next request must hold
exactly one function_call_output for each call, with the same call_id.

A correct follow-up after two calls:

  "input": [
    {"role": "user", "content": "<the question>"},
    {"type": "function_call", "id": "fc_...", "call_id": "call-1",
     "name": "<tool_a>", "arguments": "<as received>"},
    {"type": "function_call", "id": "fc_...", "call_id": "call-2",
     "name": "<tool_b>", "arguments": "<as received>"},
    {"type": "function_call_output", "call_id": "call-1",
     "output": "<result a>"},
    {"type": "function_call_output", "call_id": "call-2",
     "output": "<result b>"}
  ]

Send back every other output item of the response unchanged too. With
previous_response_id, send only the function_call_output items.

Most of these mistakes return HTTP 200, so check the request bodies, not
the status codes.

1. Find where the code reads function_call items from a /v1/responses
   response and where it builds function_call_output items.

2. Check each point and fix it with the smallest change that works.
   a. call_id is empty. Fix: copy it from the function_call.
   b. call_id holds the item id ("fc_..."). Fix: use call_id.
   c. A call has no result, or has two. Fix: send exactly one result for
      each call in the same request. Send a tool error as the output.
   d. A function_call is left out, or an ID is shortened or rewritten.
      Fix: keep the items and their IDs unchanged.

3. Test it. Capture the request that follows a response with two calls.
   Each call must have exactly one result with the same, non-empty
   call_id.

4. Report what was wrong and what you changed. Do not change models,
   prompts, or tools.
```

## Notes

- Examples use the Responses API (`/v1/responses`), recommended for tool calling.
- The text block above is a prompt for a Grok Build skill (a Grok product); it is not a Claude Code Agent Skill, OpenAI Codex skill, or OpenCode skill (anthropic-claude-code-extend, openai-codex, opencode-usage are separate products).
- Source: https://docs.grok.com/developers/advanced-api-usage/troubleshooting-tool-call-ids (retrieved 2026-12-07)

## Related

- [Troubleshooting reasoning](./troubleshooting-reasoning.md)
