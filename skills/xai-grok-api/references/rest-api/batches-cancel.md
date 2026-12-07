---
source: https://docs.grok.com/developers/rest-api-reference/inference/batches
---

# POST /v1/batches/{batch_id}:cancel

Cancel processing of all requests in a batch.

## Signature / Usage

```
POST /v1/batches/{batch_id}:cancel
```

Response example:

```json
{
  "batch_id": "batch_1934e8b5-f3dc-45f1-8329-9841b0aee9d8",
  "name": "My New Batch",
  "create_time": "2025-11-11",
  "expire_time": "2025-11-12",
  "create_api_key_id": "********-****-****-****-************",
  "cancel_time": "2025-11-11",
  "cancel_by_xai_message": null,
  "state": {
    "num_requests": 1,
    "num_pending": 0,
    "num_success": 1,
    "num_error": 0,
    "num_cancelled": 0
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `batch_id` | string | required | The unique identifier of the batch to cancel |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the Response Body of [batches-create.md](./batches-create.md). |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/batches (retrieved 2026-12-07)

## Related

- [batches-create.md](./batches-create.md)
- [batches-get.md](./batches-get.md)
