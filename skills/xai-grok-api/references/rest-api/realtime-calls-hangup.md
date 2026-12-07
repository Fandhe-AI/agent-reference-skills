---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/realtime/calls/{call_id}/hangup

End an active SIP call.

## Signature / Usage

```
POST /v1/realtime/calls/{call_id}/hangup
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

## Notes

- The official page provides no curl example and no request body for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [realtime-calls-refer.md](./realtime-calls-refer.md)
- [realtime-websocket.md](./realtime-websocket.md)
