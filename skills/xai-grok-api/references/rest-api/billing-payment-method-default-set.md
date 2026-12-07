---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# POST /v1/billing/teams/{team_id}/payment-method/default

Set default payment method to an existing payment method on file.

## Signature / Usage

```
POST /v1/billing/teams/{team_id}/payment-method/default
```

Request example:

```json
{
  "paymentMethodId": "pm_xxxxxxxxxxxxxxxxxxxxxxxx"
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
| `paymentMethodId` | string | — | ID of the payment method that you want to set as default. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-payment-methods-list.md](./billing-payment-methods-list.md)
- [billing-prepaid-top-up.md](./billing-prepaid-top-up.md)
