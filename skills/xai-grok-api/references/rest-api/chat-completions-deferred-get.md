---
source: https://docs.grok.com/developers/rest-api-reference/inference/chat-completions
---

# GET /v1/chat/deferred-completion/{request_id}

Tries to fetch a result for a previously-started deferred completion. Returns `200 Success` with the response body, if the request has been completed. Returns `202 Accepted` when the request is pending processing.

## Signature / Usage

```
GET /v1/chat/deferred-completion/{request_id}
```

Response example:

```json
{
  "id": "335b92e4-afa5-48e7-b99c-b9a4eabc1c8e",
  "object": "chat.completion",
  "created": 1743770624,
  "model": "latest",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "101 multiplied by 3 is 303.",
        "refusal": null
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 31,
    "completion_tokens": 11,
    "total_tokens": 42,
    "prompt_tokens_details": {
      "text_tokens": 31,
      "audio_tokens": 0,
      "image_tokens": 0,
      "cached_tokens": 0
    },
    "completion_tokens_details": {
      "reasoning_tokens": 0,
      "audio_tokens": 0,
      "accepted_prediction_tokens": 0,
      "rejected_prediction_tokens": 0
    }
  },
  "system_fingerprint": "fp_156d35dcaa"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | string | required | The deferred request id returned by a previous deferred chat request. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the Response Body of [chat-completions-create.md](./chat-completions-create.md) (`choices`, `citations`, `created`, `id`, `model`, `object`, `output_files`, `service_tier`, `system_fingerprint`, `usage` and their nested fields). |

## Notes

- A deferred request is started with `deferred: true` on `POST /v1/chat/completions`, which returns a `request_id`.
- The official page repeats the full response schema verbatim; this page points to the create page instead of duplicating it.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/chat-completions (retrieved 2026-12-07)

## Related

- [chat-completions-create.md](./chat-completions-create.md)
