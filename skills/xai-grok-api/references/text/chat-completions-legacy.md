---
source: https://docs.grok.com/developers/model-capabilities/legacy/chat-completions
---

# Chat Completions (legacy)

Deprecated text-in, text-out endpoint `POST /v1/chat/completions`; the Responses API is preferred.

## Signature / Usage

```python
completion = client.chat.completions.create(
    model="grok-4.7",
    messages=[
        {"role": "system", "content": "You are a PhD-level mathematician."},
        {"role": "user", "content": "What is 2 + 2?"},
    ],
)

print(completion.choices[0].message)
```

```bash
curl https://api.x.ai/v1/chat/completions \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $XAI_API_KEY" \
-m 3600 \
-d '{
    "messages": [
        {
            "role": "system",
            "content": "You are Grok, a helpful and useful AI built by SpaceXSI."
        },
        {
            "role": "user",
            "content": "Explain how neural networks learn in two sentences."
        }
    ],
    "model": "grok-4.7",
    "stream": false
}'
```

Conversation history is sent by resending previous messages with roles:

```json
{
  "role": "user",
  "content": [{ "type": "text", "text": "Why don't eggs tell jokes?" }]
},
{
  "role": "assistant",
  "content": [{ "type": "text", "text": "They'd crack up!" }]
},
```

## Notes

- Chat Completions is deprecated and delivers strictly worse performance than the Responses API.
- It is stateless: to give the model context, include previous prompts and results in each request. The `system` role defines, in an instructive tone, how the model should respond; `user` carries requests or data; `assistant` is the model's response or, when sent in the prompt, earlier model responses in the history.
- Note that `@ai-sdk/xai` calls the Responses API, not Chat Completions.
- Chat Completions streaming and `max_tokens` differences are covered in the Streaming and Migrating pages.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself (including its own Chat Completions) is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/legacy/chat-completions (retrieved 2026-12-07)

## Related

- [Migrating to the Responses API](./comparison.md)
- [Image understanding (Chat Completions)](./image-understanding-legacy.md)
- [Streaming](./streaming.md)
