---
source: https://docs.grok.com/developers/rest-api-reference/inference/batches
---

# GET /v1/batches/{batch_id}/requests

List metadata for all requests in a batch.

## Signature / Usage

```
GET /v1/batches/{batch_id}/requests
```

Response example:

```json
{
  "batch_request_metadata": [
    {
      "batch_request_id": "test_request_0",
      "endpoint": "xai_api.Chat/GetCompletion",
      "model": "grok-4",
      "state": "succeeded",
      "create_time": "2025-11-11",
      "finish_time": "2025-11-12"
    }
  ],
  "pagination_token": null
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `batch_id` | string | required | The unique identifier of the batch |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer \| null | — | Maximum number of items to return in a single page (max 1000) |
| `pagination_token` | string \| null | — | Token for retrieving the next page of results |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `batch_request_metadata` | array\<object> | required | The batch request metadata for the given batch. |
| `batch_request_metadata[].batch_request_id` | string | required | ID of the request. Unique within this batch. |
| `batch_request_metadata[].create_time` | string | required | Time when the request was recorded. |
| `batch_request_metadata[].endpoint` | string | required | API endpoint to query. |
| `batch_request_metadata[].finish_time` | string \| null | — | Time when the response was recorded. |
| `batch_request_metadata[].model` | string | required | Model name to query. |
| `batch_request_metadata[].state` | "unknown" \| "pending" \| "succeeded" \| "cancelled" \| "failed" | required | — |
| `pagination_token` | string \| null | — | The page token to retrieve results from the next page. Will be empty if this is the last page. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/batches (retrieved 2026-12-07)

## Related

- [batches-requests-add.md](./batches-requests-add.md)
- [batches-results-get.md](./batches-results-get.md)
