---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# POST /v1/billing/teams/{team_id}/prepaid/top-up

Top up prepaid credit using the default payment method.

## Signature / Usage

```
POST /v1/billing/teams/{team_id}/prepaid/top-up
```

Request example:

```json
{
  "amount": {
    "val": "500"
  }
}
```

Response example:

```json
{
  "change": {
    "teamId": "65c1e471-205f-4566-9c5a-07198bcdf4ce",
    "changeOrigin": "PURCHASE",
    "topupStatus": "TO_CHARGE",
    "amount": {
      "val": "-500"
    },
    "createTime": "2025-11-13T14:02:21.309537Z",
    "createTs": "2025-11-13T14:02:21.309537Z",
    "paymentProcessor": {
      "kind": "STRIPE"
    }
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | Team ID of the team to top up for. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `amount` | object | — | Representation of USD Cents: `val` (string). |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `change` | object | — | Change item on the prepaid credit balance. |
| `change.teamId` | string | — | The team ID. |
| `change.changeOrigin` | "INVALID\_ORIGIN" \| "PURCHASE" \| "SPEND" \| "REFUND" \| "MANUAL" \| "AUTO\_PURCHASE" | — | The reason for the change. &#x20;\- PURCHASE: Purchase by user. \`amount\` field will be negative. &#x20;\- SPEND: Spending by user. \`amount\` field will be positive. &#x20;\- REFUND: A refund issued to user. \`amount\` field will be negative. &#x20;\- MANUAL: Can be either positive or negative, performed by xAI staff. &#x20;\- AUTO\_PURCHASE: Can only be negative. |
| `change.topupStatus` | "INVALID\_STATUS" \| "TO\_GENERATE\_INVOICE" \| "FAILED\_TO\_GEMNERATE\_INVOICE" \| "TO\_CHARGE" \| "FAILED\_TO\_CHARGE" \| "SUCCEEDED" | — | Status of the top up. |
| `change.amount` | object | — | Representation of USD Cents: `val` (string). |
| `change.invoiceId` | string | — | Invoice ID. |
| `change.invoiceNumber` | string | — | Invoice number. |
| `change.createTime` | string | — | Creation time of the invoice. |
| `change.spendBpKeyYear` | integer | — | Calendar year the purchase is made in. |
| `change.spendBpKeyMonth` | integer | — | Calendar month the purchase is made in. |
| `change.createTs` | string | — | Creation timestamp. |
| `change.paymentProcessor` | object | — | `kind` ("UNKNOWN" \| "STRIPE" \| "CHECKOUT" \| "EXTERNAL" \| "MANUAL"), `externalParty` (string), `externalInvoiceId` (string). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. Uses the default payment method.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-prepaid-balance-list.md](./billing-prepaid-balance-list.md)
- [billing-payment-method-default-set.md](./billing-payment-method-default-set.md)
