---
source: https://docs.grok.com/developers/rest-api-reference/inference/batches
---

# GET /v1/batches

List all batches for the current team.

## Signature / Usage

```
GET /v1/batches
```

Response example:

```json
{
  "batches": [
    {
      "batch_id": "batch_1934e8b5-f3dc-45f1-8329-9841b0aee9d8",
      "name": "My New Batch",
      "create_time": "2025-11-11",
      "expire_time": "2025-11-12",
      "create_api_key_id": "********-****-****-****-************",
      "cancel_time": null,
      "cancel_by_xai_message": null,
      "state": {
        "num_requests": 0,
        "num_pending": 0,
        "num_success": 0,
        "num_error": 0,
        "num_cancelled": 0
      }
    },
    {
      "batch_id": "batch_bac0e657-6bbf-46ba-a671-1d73a67c132a",
      "name": "MyNewBatch",
      "create_time": "2025-11-09",
      "expire_time": "2025-11-10",
      "create_api_key_id": "********-****-****-****-************",
      "cancel_time": "2025-11-09",
      "cancel_by_xai_message": null,
      "state": {
        "num_requests": 1,
        "num_pending": 0,
        "num_success": 1,
        "num_error": 0,
        "num_cancelled": 0
      }
    }
  ]
}
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer \| null | — | Number of elements to return. |
| `pagination_token` | string \| null | — | Optional page token to retrieve a specific page. Provided by \`pagination\_token\` in \`ListBatchesResponse\`. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `batches` | array\<object> | required | The information about the batches. |
| `batches[].*` | — | — | Each element has the same fields as the response of [batches-create.md](./batches-create.md) (`batch_id`, `cancel_by_xai_message`, `cancel_time`, `create_api_key_id`, `create_time`, `expire_time`, `name`, `state`). |
| `pagination_token` | string \| null | — | The page token to retrieve batches from the next page. Will be empty if this is the last page. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/batches (retrieved 2026-12-07)

## Related

- [batches-create.md](./batches-create.md)
- [batches-get.md](./batches-get.md)
