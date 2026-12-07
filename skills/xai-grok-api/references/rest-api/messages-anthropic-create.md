---
source: https://docs.grok.com/developers/rest-api-reference/inference/legacy
---

# POST /v1/messages

Create a messages response. This endpoint is compatible with the Anthropic API.

## Signature / Usage

```
POST /v1/messages
```

Request example:

```json
{
  "model": "latest",
  "max_tokens": 32,
  "messages": [
    {
      "role": "user",
      "content": "Hello, world"
    }
  ]
}
```

Response example:

```json
{
  "id": "4f224bfb-9d53-4c82-b40a-b7cd80831ec2",
  "type": "message",
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "Hello there! \"Hello, world\" is a classic, isn't it? Whether you're just saying hi or channeling your inner coder, I'm happy to greet you back"
    }
  ],
  "model": "latest",
  "stop_reason": "max_tokens",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 9,
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "output_tokens": 32
  }
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `max_tokens` | integer | — | The maximum number of tokens to generate before stopping. The model may stop before the max_tokens when it reaches the stop sequence. |
| `messages` | array\<object> | — | Input messages. |
| `messages[].content` | string \| array\<object \| object \| object \| object \| object \| object> | required | — |
| `messages[].role` | string | required | The role that the message belongs to, `"system"` for system prompt, `"user"` for user prompt, and `"assistant"` for response from the model. |
| `metadata` | object | — | — |
| `metadata.user_id` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |
| `model` | string | — | Model name for the model to use. |
| `stop_sequences` | array \| null | — | (Not supported by reasoning models) Up to 4 sequences where the API will stop generating further tokens. |
| `stream` | boolean \| null | — | If set, partial message deltas will be sent. Tokens will be sent as data-only server-sent events as they become available, with the stream terminated by a `data: [DONE]` message. |
| `system` | string \| array\<object> | — | — |
| `temperature` | number \| null | — | What sampling temperature to use, between 0 and 2. Values above 1 are sampled at 1. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. It may not work well with reasoning models. |
| `tool_choice` | object \| object \| object | — | — |
| `tools` | array \| null | — | A list of tools the model may call in JSON-schema. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 1000 functions are supported. |
| `top_k` | integer \| null | — | (Unsupported) When generating next tokens, randomly selecting the next token from the k most likely options. |
| `top_p` | number \| null | — | An alternative to sampling with `temperature`, called nucleus sampling, where the model considers the results of the tokens with `top_p` probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered. It is generally recommended to alter this or `temperature` but not both. Values above the model's default top_p, 0.95 for Grok models, are sampled at that default. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `content` | array\<object \| object \| object \| object> | required | Response message content. |
| `id` | string | required | Unique object identifier. |
| `model` | string | required | Model name that handled the request. |
| `role` | string | required | Role of the generated message. Always `"assistant"` |
| `stop_reason` | string \| null | — | Reason to stop. `"stop_sequence"` means the inference has reached a model-defined or user-supplied stop sequence in `stop`. `"max_tokens"` means the inference result has reached models' maximum allowed token length or user defined value in `max_tokens`. `"end_turn"` or `null` in streaming mode when the chunk is not the last. `"tool_use"` means the model has called a tool and is waiting for the tool response. |
| `stop_sequence` | string \| null | — | Custom stop sequence used to stop the generation. |
| `type` | string | required | Object type. This is always `"message"` for message types. |
| `usage` | object | required | — |
| `usage.cache_creation_input_tokens` | integer | required | (Unsupported) Number of tokens written to the cache when creating a new entry. |
| `usage.cache_read_input_tokens` | integer | required | Number of tokens retrieved from the cache for this request. |
| `usage.input_tokens` | integer | required | Number of input tokens not served from cache (Anthropic semantics). |
| `usage.output_tokens` | integer | required | Number of output tokens used |

## Notes

- **Deprecated**: The Anthropic SDK compatibility is fully deprecated. Please migrate to the Responses API (see [responses-create.md](./responses-create.md)) or the gRPC API.
- This is xAI's endpoint that mimics the Anthropic Messages API shape; it is not the Claude API (covered by the anthropic-api-core skill).
- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/legacy (retrieved 2026-12-07)

## Related

- [complete-anthropic-create.md](./complete-anthropic-create.md)
- [responses-create.md](./responses-create.md)
