---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v2/phone-numbers

Create a phone number for API-controlled SIP calls.

## Signature / Usage

```
POST /v2/phone-numbers
```

Response example:

```json
{
  "phone_number": {
    "phone_number_id": "phone_abc123",
    "team_id": "00000000-0000-0000-0000-000000000000",
    "phone_number": "+18005550199",
    "name": "Support SIP trunk",
    "webhook_id": "webhook_abc123",
    "origin": "byo_trunk",
    "sip_host": "sip.voice.x.ai",
    "sip_auth": {
      "allowed_addresses": [
        "203.0.113.0/24"
      ]
    },
    "created_at": "2026-06-19T00:00:00Z",
    "updated_at": "2026-06-19T00:00:00Z"
  },
  "webhook": {
    "webhook_id": "webhook_abc123",
    "dispatch_signing_secret": "whsec_..."
  }
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `origin` | "xai_provisioned" \| "byo_trunk" | required | Use `byo_trunk` for customer-owned Direct SIP numbers. |
| `name` | string | required | — |
| `agent_id` | string | — | Route calls to this agent. Mutually exclusive with `webhook`. |
| `area_code` | string | — | xAI-provisioned only: optional 3-digit US area code filter. |
| `phone_number` | string | — | BYO trunk only: customer-owned phone number in E.164 format. |
| `sip_auth` | object | — | — |
| `sip_auth.auth_username` | string | — | SIP digest username. Must be provided together with `auth_password`. |
| `sip_auth.auth_password` | string | — | SIP digest password. Stored encrypted and never returned by read endpoints. |
| `sip_auth.allowed_addresses` | array\<string> | — | Source CIDR ranges permitted to send INVITEs. |
| `webhook` | object | — | — |
| `webhook.name` | string | — | Optional display name. Defaults to the phone number's name when omitted. |
| `webhook.url` | string | required | URL xAI POSTs signed `realtime.call.incoming` events to. |
| `webhook.auth_url` | string | — | Optional OAuth token-exchange URL paired with `auth_token`. |
| `webhook.auth_token` | string | — | Optional bearer credential, or OAuth client credential when paired with `auth_url`. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `phone_number` | object | — | — |
| `phone_number.phone_number_id` | string | — | — |
| `phone_number.team_id` | string | — | — |
| `phone_number.phone_number` | string | — | Phone number in E.164 format. |
| `phone_number.name` | string | — | — |
| `phone_number.agent_id` | string | — | Agent this number routes to. |
| `phone_number.webhook_id` | string | — | Webhook endpoint this number dispatches `realtime.call.incoming` events to. |
| `phone_number.origin` | "xai_provisioned" \| "byo_trunk" | — | — |
| `phone_number.sip_host` | string | — | SIP host your carrier or PBX should route calls to. |
| `phone_number.inbound_trunk_id` | string | — | Read-only SIP trunk identifier. |
| `phone_number.sip_auth` | object | — | — |
| `phone_number.sip_auth.auth_username` | string | — | SIP digest username. Present only when digest auth is configured. |
| `phone_number.sip_auth.allowed_addresses` | array\<string> | — | Source CIDR ranges permitted to send INVITEs. |
| `phone_number.created_at` | string | — | — |
| `phone_number.updated_at` | string | — | — |
| `phone_number.agent_name` | string | — | — |
| `webhook` | object | — | — |
| `webhook.webhook_id` | string | — | — |
| `webhook.dispatch_signing_secret` | string | — | Standard Webhooks v1 HMAC-SHA256 signing secret. Returned only once and cannot be recovered. |

## Notes

- The `dispatch_signing_secret` is returned only once and cannot be recovered; the `whsec_...` value in the example is a placeholder.
- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [phone-numbers-list.md](./phone-numbers-list.md)
- [phone-numbers-delete.md](./phone-numbers-delete.md)
- [realtime-websocket.md](./realtime-websocket.md)
