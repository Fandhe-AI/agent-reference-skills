---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/prepaid/balance

List the prepaid credit balance and balance changes of a team.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/prepaid/balance
```

Response example:

```json
{
  "changes": [
    {
      "teamId": "65c1e471-205f-4566-9c5a-07198bcdf4ce",
      "changeOrigin": "PURCHASE",
      "topupStatus": "SUCCEEDED",
      "amount": {
        "val": "-1000"
      },
      "invoiceId": "7v7blf6c1G2g34OdI4N5tD1CKCdag4ZYLhn5vTBLIMM=",
      "invoiceNumber": "062-446-653-166",
      "createTime": "2025-02-24T15:28:02.308840Z",
      "paymentProcessor": {
        "kind": "STRIPE"
      }
    }
  ],
  "total": {
    "val": "-1000"
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | The team ID of the team. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `changes` | array\<object> | — | The changes of the prepaid credit balance. Each element is the change item described in [billing-prepaid-top-up.md](./billing-prepaid-top-up.md). |
| `total` | object | — | Representation of USD Cents: `val` (string). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-prepaid-top-up.md](./billing-prepaid-top-up.md)
- [billing-spending-limits-get.md](./billing-spending-limits-get.md)
