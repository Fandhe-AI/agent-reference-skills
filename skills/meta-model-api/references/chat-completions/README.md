# chat-completions

| Name | Description | Path |
| --- | --- | --- |
| Chat completion | `POST /v1/chat/completions` through the OpenAI SDK; stateless, so send the whole conversation on every request. | [create.md](./create.md) |
| Streaming | `stream=True` returns server-sent event chunks; text arrives in `chunk.choices[0].delta.content`. | [streaming.md](./streaming.md) |
| Tool calling | Describe functions as tools; run the calls the model returns and send the results back. | [tool-calling.md](./tool-calling.md) |
| Structured output | `response_format` with a JSON schema constrains the reply to that shape. | [structured-output.md](./structured-output.md) |
| Prompt caching | Caching of a repeated leading prefix is automatic; `prompt_cache_key` is optional. | [prompt-caching.md](./prompt-caching.md) |
| Reasoning effort (Chat Completions) | `reasoning_effort` sets how much the model reasons before answering. | [reasoning-effort.md](./reasoning-effort.md) |
| Vision input | Send images as `image_url` content parts inside a `user` message. | [vision-input.md](./vision-input.md) |
| Long context | Input and requested output share a 1,048,576-token window; there is no server-side truncation. | [long-context.md](./long-context.md) |
