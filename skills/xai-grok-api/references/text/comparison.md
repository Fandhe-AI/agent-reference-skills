---
source: https://docs.grok.com/developers/model-capabilities/text/comparison
---

# Migrating to the Responses API

Comparison of the Responses API with the legacy (deprecated) Chat Completions API, with parameter mapping and per-SDK migration steps.

## Signature / Usage

Continue a conversation without resending history:

```python
# First request
response = client.responses.create(
    model="grok-4.7",
    input=[{"role": "user", "content": "What is 2+2?"}],
)

# Continue the conversation - no need to resend history
second_response = client.responses.create(
    model="grok-4.7",
    previous_response_id=response.id,
    input=[{"role": "user", "content": "Now multiply that by 10"}],
)
print(second_response.output_text)
```

Migration diff (Python OpenAI SDK):

Adapted (not in the official docs): the source's removed and added lines are marked with `-` / `+` in a `diff` fence.

```diff
-response = client.chat.completions.create(
+response = client.responses.create(
     model="grok-4.7",
-    messages=[
+    input=[
         {"role": "user", "content": "Hello!"}
     ],
 )
```

## Options / Props

### Feature comparison

| Feature | Responses API | Chat Completions API (Deprecated) |
|---------|---------------|-----------------------------------|
| **Stateful Conversations** | Built-in support via `previous_response_id` | Stateless — must resend full history |
| **Server-side Storage** | Responses stored for 30 days | No storage — manage history yourself |
| **Reasoning Models** | Full support with encrypted reasoning content | Reasoning summary in `reasoning_content`; no encrypted reasoning to carry across turns |
| **Agentic Tools** | Native support for tools (search, code execution, MCP) | Function calling only |
| **Billing for History** | Earlier turns are billed as input tokens on each request, usually at the cached rate | Resent history is billed as input tokens; repeated prefixes are cached automatically |
| **Future Features** | All new capabilities delivered here first | Legacy endpoint, limited updates |

### Parameter mapping

| Chat Completions | Responses API | Notes |
|-----------------|---------------|-------|
| `messages` | `input` | Array of message objects |
| `max_tokens` | `max_output_tokens` | Maximum tokens to generate |
| — | `previous_response_id` | Continue a stored conversation |
| — | `store` | Control server-side storage (default: `true`) |
| — | `include` | Request additional data like `reasoning.encrypted_content` |

## Notes

- Response shape: Chat Completions returns content in `choices[0].message.content`; the Responses API returns an `output` array of typed items (for example `type: "message"` with `content` items of `type: "output_text"`).
- Vercel AI SDK: `@ai-sdk/xai` 4.0 and later use the Responses API by default (`xai('grok-4.7')` equals `xai.responses('grok-4.7')`); version 5.0 removed `xai.chat()`; on 3.x `xai()` uses Chat Completions, so upgrade or use `xai.responses()`.
- OpenAI SDK (JavaScript / Python): switch `client.chat.completions.create` to `client.responses.create` and rename `messages` to `input`. cURL: change the endpoint from `/v1/chat/completions` to `/v1/responses` and rename `messages` to `input`.
- Adapted from the official docs: the source lists both lines of each before/after pair in one Python fence and marks them only with `deletedLines="1,4"` / `addedLines="2,5"` metadata, which is not valid Python once the metadata is dropped; the fence above shows the same lines as a `diff` with `-` / `+` markers.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/comparison (retrieved 2026-12-07)

## Related

- [Generate text](./generate-text.md)
- [Chat Completions (legacy)](./chat-completions-legacy.md)
- [Best practices guide](./best-practices.md)
