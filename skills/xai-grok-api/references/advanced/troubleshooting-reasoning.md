---
source: https://docs.grok.com/developers/advanced-api-usage/troubleshooting-reasoning
---

# Troubleshooting reasoning

Reasoning models work best when each later request gives their reasoning back; losing it returns `200` but can degrade results.

## Signature / Usage

### Dropping the reasoning items

Keep every item of each response's `output` array exactly as it arrived and append all of them, in order, to the history, then add tool results. When streaming, take items from the final `response.completed` or `response.incomplete` event.

```json
[
  {"role": "user", "content": "What is the temperature in Paris?"},
  {"type": "reasoning", "summary": [], "encrypted_content": "Hfq+g7jQ...4QfQnY"},
  {"type": "function_call", "call_id": "call-5faadddf-0", "name": "get_temperature", "arguments": "{\"location\":\"Paris\"}"},
  {"type": "function_call_output", "call_id": "call-5faadddf-0", "output": "{\"temperature\":15}"}
]
```

### Not asking for encrypted reasoning

`grok-4.7` returns `encrypted_content` on every response; earlier models such as `grok-4.6` and `grok-4.5` return it only when asked. Add `include` to every request of a conversation whose history you keep yourself, starting with the first. In the xAI SDK, set `use_encrypted_content=True`.

```json
{
  "model": "grok-4.6",
  "store": false,
  "include": ["reasoning.encrypted_content"],
  "input": [{"role": "user", "content": "What is the temperature in Paris?"}]
}
```

### Using Chat Completions for multi-turn conversations

`/v1/chat/completions` has no field for encrypted reasoning. Send multi-turn / tool-calling conversations to `/v1/responses` and keep the history as above; the assistant turn changes from a `messages` entry to the response's output items.

```json
[
  {"role": "user", "content": "What is the temperature in Paris?"},
  {"type": "reasoning", "summary": [], "encrypted_content": "Hfq+g7jQ...4QfQnY"},
  {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "It is 15°C."}]},
  {"role": "user", "content": "And in Fahrenheit?"}
]
```

### Sending both the previous response ID and the history

Choose one way to continue a conversation. With `previous_response_id`, send only the new items. Without it, send the whole history.

```json
{
  "model": "grok-4.7",
  "previous_response_id": "9a1e6c0e-5c1f-4f0b-b5a5-1c2f6f6f0d11",
  "input": [
    {"type": "function_call_output", "call_id": "call-5faadddf-0", "output": "{\"temperature\":15}"}
  ]
}
```

### Tool results that do not match their calls

Copy the `call_id` of each `function_call` into the result that answers it, and send a result for every call.

```json
[
  {"type": "function_call", "call_id": "call-5faadddf-0", "name": "get_temperature", "arguments": "{\"location\":\"Paris\"}"},
  {"type": "function_call_output", "call_id": "call-5faadddf-0", "output": "{\"temperature\":15}"}
]
```

### Changing reasoning items

A follow-up fails with `400` and `Could not decrypt the provided encrypted_content` when something shortened or rewrote the item (e.g. storage that truncates long strings). Store and send every reasoning item unchanged.

```json
[
  {"type": "reasoning", "summary": [], "encrypted_content": "Hfq+g7jQ...4QfQnY"}
]
```

### Replaying reasoning across teams

A follow-up returns `200` with no warning but later turns look weaker: the `reasoning` items came from another team's API key, so the API may ignore them. Keep every request in a conversation on the same team's API keys.

### Fix it with a coding agent

The official page provides this prompt to paste into a coding agent, or to save as a skill (for example `.grok/skills/fix-grok-reasoning/SKILL.md` for Grok Build):

```text
---
name: fix-grok-reasoning
description: >-
  Find and fix code that loses a Grok model's reasoning between requests in
  multi-turn or tool-calling conversations on the xAI API. Use when results
  get worse over a conversation or agent loop, or when asked to check that
  reasoning is sent back to the model.
---

# Fix lost reasoning in xAI API conversations

Grok reasoning models return their reasoning as "reasoning" items in the
output array of a /v1/responses response. Each later request must give
them back, by exactly one of two routes:

- Stored: set previous_response_id and put only the new items in input.
  The previous response must have been created with store on (the
  default). Over HTTP, this route does not work for teams with Zero Data
  Retention.
- Stateless: no previous_response_id. Put the whole conversation in input,
  including every output item of every earlier response, unchanged and in
  order, and send include: ["reasoning.encrypted_content"] on every
  request.

A correct stateless follow-up after one tool call:

  {
    "model": "<same model>",
    "store": false,
    "include": ["reasoning.encrypted_content"],
    "tools": [<same tools>],
    "input": [
      {"role": "user", "content": "<the question>"},
      {"type": "reasoning", "id": "rs_...", "summary": [],
       "encrypted_content": "<as received>"},
      {"type": "function_call", "id": "fc_...", "call_id": "call-1",
       "name": "<tool>", "arguments": "<as received>"},
      {"type": "function_call_output", "call_id": "call-1",
       "output": "<your tool result>"}
    ]
  }

Real items carry more fields than shown here. Send all of them back.

Most of these mistakes return HTTP 200 and a plausible answer, so judge
from the request bodies, not from the responses.

1. Work only on calls to the xAI API; leave other providers alone. Find
   where a response's output is read and where the input of the next
   request is built. Search for /v1/responses, /v1/chat/completions,
   responses.create, chat.completions.create, previous_response_id, and
   function_call_output. Then follow the history between requests: where
   it is saved, loaded, converted, or logged. An SDK that runs the tool
   loop for you, a wrapper, or a storage layer can drop or change items
   after the code that builds them. Requests with no follow-up need no
   change.

2. Check each point. Fix every failure with the smallest change that works.
   a. Reasoning dropped. The code keeps only text or function calls,
      filters output by type, rebuilds items from its own types, or reads
      only the text deltas of a stream. Fix: keep each response's output
      items as raw JSON (from the response.completed or response.incomplete
      event when streaming) and append the whole array to the history,
      before the tool results.
   b. Encrypted reasoning not requested on the stateless route. Fix: send
      include: ["reasoning.encrypted_content"] on every request, including
      the first (use_encrypted_content=True in the xAI SDK; in the Vercel
      AI SDK, providerOptions.xai with store: false or include).
   c. Multi-turn or tool-calling requests sent to /v1/chat/completions,
      which cannot carry reasoning. Fix: move them to /v1/responses, then
      apply a and b. If the migration is too large to do safely, stop and
      report it.
   d. previous_response_id sent together with earlier turns. Fix: keep one
      route. If the id fails with 404, use the stateless route.
   e. A function_call_output with an empty call_id or one that matches no
      function_call, or a call left without a result. Fix: copy call_id
      from the function_call and answer every call.
   f. Reasoning items edited or truncated (error 400 "Could not decrypt
      the provided encrypted_content"). Look for length limits where the
      history is saved or logged. Fix: store and send the items unchanged.
      Keep a limit that other data relies on; exempt conversation items.
   g. Reasoning replayed under another team's API key. The API may ignore
      that ciphertext (HTTP 200, no error). Fix: keep every request in a
      conversation on the same team's API keys.

3. Verify with a test that sends two requests of one conversation (with a
   tool call if the code uses tools) and captures the body of the second.
   Stateless: it must hold every output item of the first response
   unchanged, each reasoning item with a non-empty encrypted_content.
   Stored: it must set previous_response_id and hold only new items.
   Either way, every function_call_output.call_id must match a
   function_call. If an API key is available, also run every multi-turn
   flow once against the API, including the ones you judged correct, and
   check the follow-up bodies it really sends. Some failures, such as the
   400 above, show up only then. Existing tests must still pass.

4. Report what was wrong, with file and line, what you changed, and what
   you could not check. Do not change models, prompts, or tools.
```

## Notes

- Most of these mistakes return HTTP 200, so judge from the request bodies, not the responses.
- To confirm the first fix, log the `input` of a follow-up request and check it holds every `reasoning` item of earlier responses in its original place.
- A `previous_response_id` that points at a response created with `store: false` returns `404`, so those conversations need the whole history. With Zero Data Retention (ZDR) enabled, `previous_response_id` does not work for HTTP requests either; send the whole history. Sending both the ID and the history sends turns twice and `usage.input_tokens` grows much faster than the conversation.
- The text block above is a prompt for a Grok Build skill (a Grok product); it is not a Claude Code Agent Skill, OpenAI Codex skill, or OpenCode skill (anthropic-claude-code-extend, openai-codex, opencode-usage are separate products).
- Source: https://docs.grok.com/developers/advanced-api-usage/troubleshooting-reasoning (retrieved 2026-12-07)

## Related

- [Troubleshooting tool call IDs](./troubleshooting-tool-call-ids.md)
- [What breaks prompt caching](./prompt-caching-what-breaks.md)
