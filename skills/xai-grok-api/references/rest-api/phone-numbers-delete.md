---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# DELETE /v2/phone-numbers/{phone_number_id}

Remove a Direct SIP or Twilio-imported phone number.

## Signature / Usage

```
DELETE /v2/phone-numbers/{phone_number_id}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `phone_number_id` | string | required | ID of the phone number to remove. Returned as `phone_number.phone_number_id` on create, and as `phone_numbers[].phone_number_id` from `GET /v2/phone-numbers`. |

## Notes

- The official page documents no request body, response body, curl example or response example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [phone-numbers-create.md](./phone-numbers-create.md)
- [phone-numbers-list.md](./phone-numbers-list.md)
