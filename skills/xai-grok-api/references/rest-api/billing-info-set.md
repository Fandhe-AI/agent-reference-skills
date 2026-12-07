---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# POST /v1/billing/teams/{team_id}/billing-info

Set billing information of a team.

## Signature / Usage

```
POST /v1/billing/teams/{team_id}/billing-info
```

Request example:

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

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | Team ID of the team. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `billingInfo` | object | — | Billing info. Fields are identical to the `billingInfo` object in the Response Body of [billing-info-get.md](./billing-info-get.md) (`name`, `address`, `email`, `taxIdType`, `taxNumber`). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-info-get.md](./billing-info-get.md)
