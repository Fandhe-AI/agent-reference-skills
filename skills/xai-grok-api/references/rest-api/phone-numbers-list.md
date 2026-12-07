---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v2/phone-numbers

List phone numbers for the authenticated team.

## Signature / Usage

```
GET /v2/phone-numbers
```

Response example:

```json
{
  "phone_numbers": [
    {
      "phone_number_id": "phone_abc123",
      "team_id": "00000000-0000-0000-0000-000000000000",
      "phone_number": "+18005550199",
      "name": "Support SIP trunk",
      "webhook_id": "webhook_abc123",
      "origin": "byo_trunk",
      "sip_host": "sip.voice.x.ai",
      "created_at": "2026-06-19T00:00:00Z",
      "updated_at": "2026-06-19T00:00:00Z"
    }
  ]
}
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | — | Page size. Defaults to 20. Values above 100 are clamped to 100. |
| `pagination_token` | string | — | `phone_number_id` of the last number on the previous page. Omit for the first page. |
| `agent_id` | string | — | When set, only numbers routed to this agent are returned. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `phone_numbers` | array\<object> | — | — |
| `phone_numbers[].phone_number_id` | string | — | — |
| `phone_numbers[].team_id` | string | — | — |
| `phone_numbers[].phone_number` | string | — | Phone number in E.164 format. |
| `phone_numbers[].name` | string | — | — |
| `phone_numbers[].agent_id` | string | — | Agent this number routes to. |
| `phone_numbers[].webhook_id` | string | — | Webhook endpoint this number dispatches `realtime.call.incoming` events to. |
| `phone_numbers[].origin` | "xai_provisioned" \| "byo_trunk" | — | — |
| `phone_numbers[].sip_host` | string | — | SIP host your carrier or PBX should route calls to. |
| `phone_numbers[].inbound_trunk_id` | string | — | Read-only SIP trunk identifier. |
| `phone_numbers[].sip_auth` | object | — | — |
| `phone_numbers[].sip_auth.auth_username` | string | — | SIP digest username. Present only when digest auth is configured. |
| `phone_numbers[].sip_auth.allowed_addresses` | array\<string> | — | Source CIDR ranges permitted to send INVITEs. |
| `phone_numbers[].created_at` | string | — | — |
| `phone_numbers[].updated_at` | string | — | — |
| `phone_numbers[].agent_name` | string | — | — |
| `pagination_token` | string | — | Present when another page exists. Pass it back as the pagination_token query parameter. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [phone-numbers-create.md](./phone-numbers-create.md)
- [phone-numbers-delete.md](./phone-numbers-delete.md)
