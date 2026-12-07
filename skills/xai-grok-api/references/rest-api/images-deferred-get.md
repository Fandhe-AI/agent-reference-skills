---
source: https://docs.grok.com/developers/rest-api-reference/inference/images
---

# GET /v1/images/{request_id}

`GET /v1/images/{request_id}`: 202 while pending, 200 with `data` when done or with `error` when failed (a failed generation is a body, not an HTTP error, so pollers do not retry-storm).

## Signature / Usage

```
GET /v1/images/{request_id}
```

```bash
curl -s "https://api.x.ai/v1/images/$IMAGE_REQUEST_ID" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "request_id": "e5b1b4d4-7b6a-4a0e-9c0d-7f3c7d8a1b2c",
  "status": "done",
  "data": [
    {
      "url": "..."
    }
  ],
  "usage": {
    "total_tokens": 0,
    "image_cost": 2000000
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | string | required | The deferred request id returned by a previous image request. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `data` | array \| null | — | The generated images. Present when done. |
| `error` | object | — | — |
| `error.code` | string | required | Machine-readable error code: `invalid_argument`, `permission_denied`, `failed_precondition`, `service_unavailable` or `internal_error`. |
| `error.message` | string | required | Human-readable error message describing the failure. |
| `request_id` | string | required | The polled request id. |
| `status` | string | required | `"pending"`, `"done"` or `"failed"`. |
| `usage` | object | — | Identical to the `usage` object of [images-generations-create.md](./images-generations-create.md). |

## Notes

- The `usage` fields (`cost_in_usd_ticks`, `input_tokens`, `input_tokens_details`, `output_tokens`, `output_tokens_details`, `total_tokens`) are identical to those on the generations page; they are not repeated here.
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/images (retrieved 2026-12-07)

## Related

- [images-generations-create.md](./images-generations-create.md)
- [images-edits-create.md](./images-edits-create.md)
