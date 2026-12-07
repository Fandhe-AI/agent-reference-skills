---
source: https://docs.grok.com/developers/model-capabilities/text/reasoning#encrypted-reasoning-content
---

# Encrypted reasoning content

The model's reasoning is encrypted by xAI and can be returned and sent back to give more context to a previous conversation.

## Signature / Usage

Return encrypted thinking content with `include: ["reasoning.encrypted_content"]`:

```python
response = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "You are Grok, an AI agent built to answer helpful questions."},
        {"role": "user", "content": "How big is the universe?"},
    ],
    include=["reasoning.encrypted_content"]
)

for item in response.output:
    if item.type == "reasoning":
        print(item.encrypted_content)
```

Send it back in a new request by passing `response.output` as input:

Adapted (not in the official docs): the original system and user messages are resent before `response.output`, so the second request keeps the first turn.

```python
second_response = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "You are Grok, an AI agent built to answer helpful questions."},
        {"role": "user", "content": "How big is the universe?"},
        *response.output,  # Use response.output instead of the stored response
        {"role": "user", "content": "How do stars form?"},
    ],
)
```

xAI SDK:

```python
chat = client.chat.create(
    model="grok-4.7",
    use_encrypted_content=True,
)
```

```python
chat.append(response)  ## Append the response and the SDK will automatically add the outputs from response to message history
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `include: ["reasoning.encrypted_content"]` | request body | Returns encrypted reasoning items in `output` |
| `use_encrypted_content=True` | xAI SDK / gRPC | Same, via the xAI SDK |

## Notes

- Use a reasoning model when working with encrypted thinking content.
- `grok-4.7` always returns `reasoning.encrypted_content` on the Responses API, whether or not `include` lists it, together with the encrypted outputs of any server-side tools. Reasoning items in the output carry an `encrypted_content` field; pass them back unchanged in the next request's `input`. This default does not stop SpaceXSI from storing the thinking trace server-side for rehydration; whether the response itself is stored for `previous_response_id` is governed by `store`. Chat Completions is unaffected; it has no field for the ciphertext.
- Vercel AI SDK: encrypted reasoning content is automatically included as long as `store: false` is not specified; read it from `part.providerMetadata?.xai?.reasoningEncryptedContent`.
- Encrypted reasoning is scoped to the team that created it. If a request sends back `encrypted_content` from another team, the API may ignore that reasoning; the request still returns `200`, with no response field listing what was ignored. Altered or truncated ciphertext fails with `400` (`Could not decrypt the provided encrypted_content`). Keep each conversation on one team's API keys.
- Adapted from the official docs: the source's follow-up request sends only `*response.output` and the new user message, without `previous_response_id`, so the first turn's system and user messages would be lost; the example resends them before `response.output`.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/reasoning and https://docs.grok.com/developers/model-capabilities/text/generate-text (retrieved 2026-12-07)

## Related

- [Reasoning](./reasoning.md)
- [Conversation state](./conversation-state.md)
- [Best practices](./best-practices.md)
