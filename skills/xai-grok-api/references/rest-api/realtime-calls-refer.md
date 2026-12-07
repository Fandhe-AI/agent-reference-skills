---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/realtime/calls/{call_id}/refer

Transfer an active SIP call to a PSTN or SIP destination.

## Signature / Usage

```
POST /v1/realtime/calls/{call_id}/refer
```

Request example:

```json
{
  "target_uri": "sip:agent@example.com"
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
| `call_id` | string | required | SIP call identifier from the `realtime.call.incoming` webhook. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `target_uri` | string | required | Destination for the SIP REFER. Use `tel:+E.164` for PSTN destinations or `sip:user@host` for direct SIP routing. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [realtime-calls-hangup.md](./realtime-calls-hangup.md)
- [realtime-websocket.md](./realtime-websocket.md)
