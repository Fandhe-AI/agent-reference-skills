---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/postpaid/spending-limits

Get the postpaid monthly spending limits. The API will stop functioning once the team has consumed all of the prepaid credits, and the postpaid usage amount has reached the user-set soft spending limit.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/postpaid/spending-limits
```

Response example:

```json
{
  "spendingLimits": {
    "hardSlAuto": {
      "val": "22500"
    },
    "effectiveHardSl": {
      "val": "22500"
    },
    "softSl": {
      "val": "20000"
    },
    "effectiveSl": {
      "val": "20000"
    }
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
| `spendingLimits` | object | — | Postpaid monthly spending limit. Override might not exist, hence optional (actually, this comes from &#x20;either default hard\_spending\_limit override or monthly &#x20;hard\_spending\_limit override). |
| `spendingLimits.hardSlOverride` | object | — | Representation of USD Cents: `val` (string). |
| `spendingLimits.hardSlAuto` | object | — | Representation of USD Cents: `val` (string). |
| `spendingLimits.effectiveHardSl` | object | — | Representation of USD Cents: `val` (string). |
| `spendingLimits.softSl` | object | — | Representation of USD Cents: `val` (string). |
| `spendingLimits.effectiveSl` | object | — | Representation of USD Cents: `val` (string). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-spending-limits-set.md](./billing-spending-limits-set.md)
- [billing-postpaid-invoice-preview.md](./billing-postpaid-invoice-preview.md)
