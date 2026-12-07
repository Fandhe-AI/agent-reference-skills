---
source: https://docs.grok.com/developers/model-capabilities/text/streaming
---

# Streaming

Server-Sent Events (SSE) streaming of model output. Set `"stream": true` in the request.

## Signature / Usage

```python
stream = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "You are Grok, a helpful and useful AI built by SpaceXSI."},
        {"role": "user", "content": "Explain how neural networks learn in two sentences."},
    ],
    stream=True
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

xAI SDK:

```python
for response, chunk in chat.stream():
    print(chunk.content, end="", flush=True)
```

Event stream frame shape:

```json
event: response.output_text.delta
data: {"sequence_number":21,"type":"response.output_text.delta","delta":"Neural","item_id":"msg_<response_id>","output_index":1,"content_index":0,"logprobs":[]}
```

## Options / Props

### Responses API events

| Event | Meaning |
|---|---|
| `response.created`, `response.in_progress` | The response object, before any output |
| `response.output_item.added` / `.done` | One output item (reasoning, message, tool call) starts or finishes |
| `response.reasoning_summary_part.added` / `.done` | A reasoning summary part starts or finishes |
| `response.reasoning_summary_text.delta` / `.done` | Reasoning summary text |
| `response.content_part.added` / `.done` | A content part of the message starts or finishes |
| `response.output_text.delta` / `.done` | Answer text |
| `response.completed` | The final response, including `usage` |

## Notes

- Streaming is supported by all models with text output capability; it is not supported by models with image output capability (Image Generation).
- When streaming with reasoning models, manually override the request timeout to avoid prematurely closing the connection.
- Each event arrives as an SSE frame with an `event:` line naming the type and a `data:` line whose `type` repeats it. A reasoning model streams its reasoning summary first, then the answer.
- There is no `[DONE]` sentinel on the Responses API; `response.completed` ends the stream and carries the complete response, so deltas need not be reassembled. Using a client SDK to parse the stream is recommended.
- Legacy Chat Completions streams `chat.completion.chunk` frames whose `choices[0].delta` carries `reasoning_content` while thinking and `content` when answering, and ends with a literal `data: [DONE]` line (see Chat Completions legacy page).
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/streaming (retrieved 2026-12-07)

## Related

- [Generate text](./generate-text.md)
- [Chat Completions (legacy)](./chat-completions-legacy.md)
- [Reasoning](./reasoning.md)
