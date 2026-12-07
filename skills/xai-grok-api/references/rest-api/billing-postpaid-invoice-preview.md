---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/postpaid/invoice/preview

Preview the amount to pay for postpaid usage in the current billing period.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/postpaid/invoice/preview
```

Response example:

```json
{
  "coreInvoice": {
    "lines": [],
    "amountBeforeVat": "0",
    "vatCost": "0",
    "amountAfterVat": "0",
    "autoCreditsIssued": "0",
    "defaultCreditsIssued": "0",
    "totalWithCorr": {
      "val": "0"
    },
    "prepaidCredits": {
      "val": "-4500"
    },
    "prepaidCreditsUsed": {
      "val": "0"
    }
  },
  "effectiveSpendingLimit": "20000",
  "defaultCredits": "0",
  "billingCycle": {
    "year": 2025,
    "month": 11
  }
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | Team ID of the team. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `coreInvoice` | object | — | The invoice object. |
| `coreInvoice.lines` | array\<object> | — | Line items on the invoice: `clusterName` (The cluster on which the resource is consumed), `description` (The description of the line item), `unitType` (The unit in which the price is measured), `unitPrice` (The price per unit in ticks of 1e-10 USD (1/100\_000\_000 USD cents)), `numUnits` (The number of units), `amount` (Total amount of the line item (USD cents)). |
| `coreInvoice.amountBeforeVatLimited` | object | — | Representation of USD Cents: `val` (string). |
| `coreInvoice.amountBeforeVatUnlimited` | object | — | Representation of USD Cents: `val` (string). |
| `coreInvoice.amountBeforeVatLimitedAndUnlimited` | object | — | Representation of USD Cents: `val` (string). |
| `coreInvoice.amountBeforeVat` | string | — | — |
| `coreInvoice.vatCost` | string | — | VAT (USD cents). |
| `coreInvoice.amountAfterVat` | string | — | Total amount after VAT (USD cents). |
| `coreInvoice.autoCreditsIssued` | string | — | Automatically issued credits (USD cents). |
| `coreInvoice.defaultCreditsIssued` | string | — | Default credit issued (USD cents). |
| `coreInvoice.totalWithCorr` | object | — | Representation of USD Cents: `val` (string). |
| `coreInvoice.prepaidCredits` | object | — | Representation of USD Cents: `val` (string). |
| `coreInvoice.prepaidCreditsUsed` | object | — | Representation of USD Cents: `val` (string). |
| `effectiveSpendingLimit` | string | — | The effective current spending limit in USD cents. |
| `defaultCredits` | string | — | The current default credits in USD cents. |
| `billingCycle` | object | — | `year` (integer), `month` (integer). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-spending-limits-get.md](./billing-spending-limits-get.md)
- [billing-invoices-list.md](./billing-invoices-list.md)
