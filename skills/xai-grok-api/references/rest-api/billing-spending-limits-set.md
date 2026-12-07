---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# POST /v1/billing/teams/{team_id}/postpaid/spending-limits

Set the postpaid monthly spending limit of a team. This can be used to restrict the maximum amount of postpaid API usage. Note this will not limit the amount of prepaid credit usage, and prepaid credits will always be consumed before accruing postpaid usage. To use only prepaid credits, you can set this limit to 0.

## Signature / Usage

```
POST /v1/billing/teams/{team_id}/postpaid/spending-limits
```

Request example:

```json
{
  "desiredSoftSpendingLimit": {
    "val": "20000"
  }
}
```

Response example:

```json
{
  "thisBpSoftSpendingLimit": {
    "val": "20000"
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | Team ID. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `desiredSoftSpendingLimit` | object | — | Representation of USD Cents: `val` (string). |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `thisBpSoftSpendingLimit` | object | — | Representation of USD Cents: `val` (string). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-spending-limits-get.md](./billing-spending-limits-get.md)
