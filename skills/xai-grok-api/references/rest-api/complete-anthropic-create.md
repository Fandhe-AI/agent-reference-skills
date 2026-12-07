---
source: https://docs.grok.com/developers/rest-api-reference/inference/legacy
---

# POST /v1/complete

(Legacy - Not supported by reasoning models) Create a text completion response. This endpoint is compatible with the Anthropic API.

## Signature / Usage

```
POST /v1/complete
```

Request example:

```json
{
  "model": "grok-3",
  "max_tokens_to_sample": 8,
  "temperature": 0.1,
  "prompt": "\n\nHuman: Hello, how are you?\n\nAssistant:"
}
```

Response example:

```json
{
  "type": "completion",
  "id": "982044c5-760c-4c8d-8936-f906b5cedc26",
  "completion": " Hey there! I'm doing great, thanks",
  "stop_reason": "max_tokens",
  "model": "grok-3"
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `max_tokens_to_sample` | integer | — | The maximum number of tokens to generate before stopping. |
| `metadata` | object | — | — |
| `metadata.user_id` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |
| `model` | string | — | Model to use for completion. |
| `prompt` | string | — | Prompt for the model to perform completion on. |
| `stop_sequences` | array \| null | — | (Not supported by reasoning models) Up to 4 sequences where the API will stop generating further tokens. |
| `stream` | boolean \| null | — | (Unsupported) If set, partial message deltas will be sent. Tokens will be sent as data-only server-sent events as they become available, with the stream terminated by a `data: [DONE]` message. |
| `temperature` | number \| null | — | What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. |
| `top_k` | integer \| null | — | (Unsupported) When generating next tokens, randomly selecting the next token from the k most likely options. |
| `top_p` | number \| null | — | An alternative to sampling with `temperature`, called nucleus sampling, where the model considers the results of the tokens with `top_p` probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered. It is generally recommended to alter this or `temperature` but not both. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `completion` | string | required | The completion content up to and excluding stop sequences. |
| `id` | string | required | ID of the completion response. |
| `model` | string | required | The model that handled the request. |
| `stop_reason` | string \| null | — | The reason to stop completion. `"stop_sequence"` means the inference has reached a model-defined or user-supplied stop sequence in `stop`. `"length"` means the inference result has reached models' maximum allowed token length or user defined value in `max_tokens`. `"end_turn"` or `null` in streaming mode when the chunk is not the last. |
| `type` | string | required | Completion response object type. This is always `"completion"`. |

## Notes

- **Deprecated**: The Anthropic SDK compatibility is fully deprecated. Please migrate to the Responses API (see [responses-create.md](./responses-create.md)) or the gRPC API.
- This is xAI's endpoint that mimics the Anthropic text completions API shape; it is not the Claude API (covered by the anthropic-api-core skill).
- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/legacy (retrieved 2026-12-07)

## Related

- [messages-anthropic-create.md](./messages-anthropic-create.md)
- [responses-create.md](./responses-create.md)
