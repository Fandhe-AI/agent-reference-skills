---
source: https://docs.grok.com/developers/rest-api-reference/inference/responses
---

# DELETE /v1/responses/{response_id}

Delete a previously generated response.

## Signature / Usage

```
DELETE /v1/responses/{response_id}
```

Response example:

```json
{
  "id": "ad5663da-63e6-86c6-e0be-ff15effa8357",
  "object": "response",
  "deleted": true
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `response_id` | string | required | The response id returned by a previous create response request. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `deleted` | boolean | required | Whether the response was successfully deleted. |
| `id` | string | required | The response_id to be deleted. |
| `object` | string | required | The deleted object type, which is always `response`. |

## Notes

- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/responses (retrieved 2026-12-07)

## Related

- [responses-create.md](./responses-create.md)
- [responses-get.md](./responses-get.md)
