---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/billing-info

Get billing information of the team with given team ID.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/billing-info
```

Response example:

```json
{
  "billingInfo": {
    "name": "Acme Inc.",
    "address": {
      "line1": "123 Main St.",
      "line2": "",
      "city": "New York",
      "country": "US",
      "postalCode": "12345",
      "state": "New York"
    },
    "email": "foo@example.com",
    "taxIdType": "us_ein",
    "taxNumber": "12-3456789"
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
| `billingInfo` | object | — | Billing info. |
| `billingInfo.name` | string | — | The customer's full name or business name. |
| `billingInfo.address` | object | — | Billing address. |
| `billingInfo.address.line1` | string | — | Address line 1 (e.g., street, PO Box, or company name). |
| `billingInfo.address.line2` | string | — | Address line 2 (e.g., apartment, suite, unit, or building). |
| `billingInfo.address.city` | string | — | City, district, suburb, town, or village. |
| `billingInfo.address.country` | string | — | Two-letter country code (\[ISO 3166-1 alpha-2]\(https://en.wikipedia.org/wiki/ISO\_3166-1\_alpha-2)). |
| `billingInfo.address.postalCode` | string | — | ZIP or postal code. |
| `billingInfo.address.state` | string | — | State, county, province, or region. |
| `billingInfo.email` | string | — | The customer's email. |
| `billingInfo.taxIdType` | string | — | — |
| `billingInfo.taxNumber` | string | — | — |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-info-set.md](./billing-info-set.md)
- [billing-payment-methods-list.md](./billing-payment-methods-list.md)
