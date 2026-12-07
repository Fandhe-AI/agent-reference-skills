---
source: https://docs.grok.com/developers/model-capabilities/text/generate-text#chaining-the-conversation
---

# Conversation state

Chain, retrieve, delete, or opt out of server-side storage of Responses API conversations.

## Signature / Usage

Chain a conversation by sending `previous_response_id` with only the new messages:

```python
second_response = client.responses.create(
    model="grok-4.7",
    previous_response_id=response.id,
    input=[
        {"role": "user", "content": "How do stars form?"},
    ],
)
```

Disable server-side storage with `store`:

```python
response = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "You are Grok, an AI agent built to answer helpful questions."},
        {"role": "user", "content": "How big is the universe?"},
    ],
    store=False
)
```

Retrieve and delete a stored response:

```bash
curl https://api.x.ai/v1/responses/{response_id} \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -m 3600
```

```bash
curl -X DELETE https://api.x.ai/v1/responses/{response_id} \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -m 3600
```

xAI SDK equivalents:

```python
chat = client.chat.create(
    model="grok-4.7",
    previous_response_id=response.id,
    store_messages=True,
)
```

```python
response = client.chat.get_stored_completion("<The previous response's id>")
```

```python
response = client.chat.delete_stored_completion("<The previous response's id>")
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `previous_response_id` | — | ID of the previous response; append only the new messages |
| `store` | — | Control server-side storage (default: `true`); `store: false` stores nothing on the server |
| `store_messages` | — | xAI SDK equivalent of `store` (`client.chat.create(..., store_messages=False)`) |
| `previous_response_id` (AI SDK) | — | `providerOptions: { xai: { previousResponseId: responseId } }` in the Vercel AI SDK |

## Notes

- With Chat Completions you typically send a stateless new request with all previous messages; with the Responses API you send the previous response `id` plus the new messages.
- Responses are stored for 30 days.
- The Vercel AI SDK does not provide methods to retrieve or delete previous responses; use the OpenAI SDK (`client.responses.retrieve(...)` / `client.responses.delete(...)`) pointed at `https://api.x.ai/v1`.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/generate-text (retrieved 2026-12-07)

## Related

- [Generate text](./generate-text.md)
- [Encrypted reasoning content](./encrypted-reasoning.md)
- [Migrating from Chat Completions](./comparison.md)
