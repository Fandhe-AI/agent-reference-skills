---
source: https://docs.grok.com/developers/rest-api-reference/inference/batches
---

# POST /v1/batches

Create a new batch for processing requests.

## Signature / Usage

```
POST /v1/batches
```

Request example:

```json
{
  "name": "My New Batch"
}
```

Response example:

```json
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
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | required | The name of the batch created. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `batch_id` | string | required | The ID of the batch. |
| `cancel_by_xai_message` | string \| null | — | If the batch was cancelled by xAI, an error message explaining why. |
| `cancel_time` | string \| null | — | Time when the batch was cancelled. |
| `create_api_key_id` | string | required | ID of the API key that was used to create the batch. |
| `create_time` | string | required | The time when the batch was created. |
| `expire_time` | string \| null | — | The time when the batch expires. |
| `name` | string | required | The human-readable name of the batch. |
| `state` | object | required | Holds aggregate information about the current state of a batch process. |
| `state.num_cancelled` | integer | required | Total number of requests that have been cancelled. |
| `state.num_error` | integer | required | Total number of requests that finished with an error. |
| `state.num_pending` | integer | required | Total number of pending requests. |
| `state.num_requests` | integer | required | Total number of requests in the batch. |
| `state.num_success` | integer | required | Total number of requests that have finished successfully. |

## Notes

- The batch object schema above is shared by get, list (as `batches[]`) and cancel responses.
- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/batches (retrieved 2026-12-07)

## Related

- [batches-list.md](./batches-list.md)
- [batches-get.md](./batches-get.md)
- [batches-requests-add.md](./batches-requests-add.md)
- [batches-cancel.md](./batches-cancel.md)
