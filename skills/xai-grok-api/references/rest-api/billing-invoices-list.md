---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/invoices

List invoices that belong to a team.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/invoices
```

Response example:

```json
{
  "invoices": [
    {
      "teamId": "65c1e471-205f-4566-9c5a-07198bcdf4ce",
      "invoiceId": "aUa1nsnCQfxOFnWjqdimZczKKNJJ5xuwlkb-k0XiUOQ=",
      "invoiceNumber": "742-250-927-721",
      "createTime": "2025-04-01T21:19:48.569466Z",
      "invoiceStatus": "PAID",
      "firstDesiredNextCycleTs": "2025-04-11T02:46:58Z",
      "chargerAttempts": [
        {
          "ticket": 0,
          "successful": false,
          "paymentMethodId": ""
        },
        {
          "ticket": 1,
          "successful": true,
          "paymentMethodId": ""
        }
      ],
      "lines": [
        {
          "clusterName": "us-east-1",
          "description": "Chat grok-2-1212-1.0.0",
          "unitType": "Prompt text tokens",
          "unitPrice": "20000",
          "numUnits": "908",
          "amount": "0"
        },
        {
          "clusterName": "us-east-1",
          "description": "Chat grok-2-1212-1.0.0",
          "unitType": "Completion text tokens",
          "unitPrice": "100000",
          "numUnits": "534",
          "amount": "0"
        }
      ],
      "subtotal": "0",
      "tax": "0",
      "total": "0",
      "invoicePdfAssetKeySuffix": "teams/65c1e471-205f-4566-9c5a-07198bcdf4ce/billing/2025-2-aUa1nsnCQfxOFnWjqdimZczKKNJJ5xuwlkb-k0XiUOQ=.pdf",
      "monthly": {
        "billingCycle": {
          "year": 2025,
          "month": 2
        },
        "defaultCreditsIssued": {
          "val": "0"
        },
        "autoCreditsIssued": {
          "val": "0"
        },
        "prepaidTokensToSpend": {
          "val": "0"
        },
        "billingItemsCsvAssetKeySuffix": "teams/65c1e471-205f-4566-9c5a-07198bcdf4ce/billing/2025-2-aUa1nsnCQfxOFnWjqdimZczKKNJJ5xuwlkb-k0XiUOQ=-billing_items.csv.zstd",
        "correctionsCsvAssetKeySuffix": "teams/65c1e471-205f-4566-9c5a-07198bcdf4ce/billing/2025-2-aUa1nsnCQfxOFnWjqdimZczKKNJJ5xuwlkb-k0XiUOQ=-corrections.csv.zstd"
      }
    }
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | Team ID of the team. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `billingCycle.year` | integer | — | — |
| `billingCycle.month` | integer | — | — |
| `since.year` | integer | — | — |
| `since.month` | integer | — | — |
| `invoiceIds.invoiceIds` | array\<string> | — | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `invoices` | array\<object> | — | Invoices. |
| `invoices[].teamId` | string | — | The Team ID. |
| `invoices[].invoiceId` | string | — | The Invoice ID. |
| `invoices[].invoiceNumber` | string | — | The Invoice number. |
| `invoices[].createTime` | string | — | The creation time of the invoice. |
| `invoices[].invoiceStatus` | "INVALID" \| "PENDING" \| "PAID" \| "WILL\_NEVER\_BE\_CHARGED" \| "FAILED" | — | Charging status of the invoice. |
| `invoices[].firstDesiredNextCycleTs` | string | — | When customer is expected to be charged. |
| `invoices[].chargerAttempts` | array\<object> | — | Fields: `ticket` (integer), `successful` (boolean), `paymentMethodId` (string, The payment method that was tried in this attempt). |
| `invoices[].lines` | array\<object> | — | List of items composing the invoice. |
| `invoices[].lines[].clusterName` | string | — | The cluster on which the resource is consumed. |
| `invoices[].lines[].description` | string | — | The description of the line item. |
| `invoices[].lines[].unitType` | string | — | The unit in which the price is measured. |
| `invoices[].lines[].unitPrice` | string | — | The price per unit in ticks of 1e-10 USD (1/100\_000\_000 USD cents). |
| `invoices[].lines[].numUnits` | string | — | The number of units. |
| `invoices[].lines[].amount` | string | — | Total amount of the line item (USD cents). |
| `invoices[].subtotal` | string | — | — |
| `invoices[].tax` | string | — | without taxes in USD cents. |
| `invoices[].total` | string | — | Total due for the invoice taxes included in USD cents. |
| `invoices[].invoicePdfAssetKeySuffix` | string | — | The invoice pdf suffix. |
| `invoices[].monthly` | object | — | Fields: `billingCycle` (`year`, `month`), `defaultCreditsIssued` / `autoCreditsIssued` / `prepaidTokensToSpend` (objects with `val` string, Representation of USD Cents), `billingItemsCsvAssetKeySuffix` (string, The billing items csv file suffix, used by xAI processes), `correctionsCsvAssetKeySuffix` (string, The billing items corrections csv file suffix, used by xAI processes). |
| `invoices[].prepaid` | object | — | — |
| `invoices[].subscriptions` | object | — | — |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-postpaid-invoice-preview.md](./billing-postpaid-invoice-preview.md)
- [billing-usage.md](./billing-usage.md)
