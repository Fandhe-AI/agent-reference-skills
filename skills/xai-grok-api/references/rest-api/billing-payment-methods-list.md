---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# GET /v1/billing/teams/{team_id}/payment-method

List payment methods of a team. You can add or delete the payment methods on https://console.x.ai.

## Signature / Usage

```
GET /v1/billing/teams/{team_id}/payment-method
```

Response example:

```json
{
  "paymentMethods": [
    {
      "paymentMethodId": "pm_xxxxxxxxxxxxxxxxxxxxxxxx",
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
        "taxIdType": "us-ein",
        "taxNumber": "123-3456789"
      },
      "cardDetails": {
        "brand": "mastercard",
        "expMonth": "12",
        "expYear": "2030",
        "last4": "4444"
      },
      "usBankAccountDetails": null,
      "linkDetails": null,
      "paymentType": "card"
    }
  ],
  "pendingPaymentMethod": null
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
| `paymentMethods` | array\<object> | — | Payment methods on file. |
| `paymentMethods[].paymentMethodId` | string | — | — |
| `paymentMethods[].billingInfo` | object | — | Billing info. Same fields as the `billingInfo` object in [billing-info-get.md](./billing-info-get.md). |
| `paymentMethods[].cardDetails` | object | — | A redacted version of card details. The actual card details are handled by third-party payment providers. |
| `paymentMethods[].cardDetails.brand` | string | — | Card brand. Can be \`amex\`, \`diners\`, \`discover\`, \`eftpos\_au\`, \`jcb\`, \`mastercard\`, \`unionpay\`, \`visa\`, or \`unknown\`. |
| `paymentMethods[].cardDetails.expMonth` | string | — | Two-digit number representing the card's expiration month. |
| `paymentMethods[].cardDetails.expYear` | string | — | Four-digit number representing the card's expiration year. |
| `paymentMethods[].cardDetails.last4` | string | — | The last four digits of the card. |
| `paymentMethods[].usBankAccountDetails` | object | — | ACH details: `bankName`, `last4`, `routingNumber` (string) and `blocked` (object, ACH blocked reason: `networkCode`, `blockReason`). |
| `paymentMethods[].linkDetails` | object | — | Link payment details: `email` (string). |
| `paymentMethods[].paymentType` | string | — | — |
| `paymentMethods[].addedTs` | string | — | — |
| `pendingPaymentMethod` | object | — | Represents an incomplete attempt to add a payment method. Might resolve into a payment method. |
| `pendingPaymentMethod.achMicrodepositHostedVerificationUrl` | string | — | Verification URL for ACH micro deposits that verifies the account. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

## Related

- [billing-payment-method-default-set.md](./billing-payment-method-default-set.md)
- [billing-info-get.md](./billing-info-get.md)
