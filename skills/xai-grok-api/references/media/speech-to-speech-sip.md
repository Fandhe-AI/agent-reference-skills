---
source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/sip
---

# Speech to Speech: SIP phone calls

SIP routes PSTN, contact-center, or PBX calls into a Speech to Speech API session: register a phone number, receive a signed incoming-call webhook, then join the call over WebSocket.

## Signature / Usage

Route calls from your carrier or PBX to:

`sip:{phone_number}@sip.voice.x.ai;transport=tls`

Incoming-call webhook (`realtime.call.incoming`):

```json
{
  "object": "event",
  "id": "evt_123",
  "type": "realtime.call.incoming",
  "created_at": 1750000000,
  "data": {
    "call_id": "00000000-0000-0000-0000-000000000000",
    "sip_headers": [
      { "name": "From", "value": "+14155550100" },
      { "name": "To", "value": "+18005550199" }
    ],
    "metadata": {}
  }
}
```

Join the call over WebSocket (`wss://api.x.ai/v1/realtime?call_id={call_id}`):

```python
import asyncio
import json
import os
import websockets

async def handle_sip_call(call_id: str):
    async with websockets.connect(
        f"wss://api.x.ai/v1/realtime?call_id={call_id}",
        additional_headers={"Authorization": f"Bearer {os.environ['XAI_API_KEY']}"},
    ) as ws:
        await ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "voice": "eve",
                "instructions": "You are a helpful phone support agent.",
                "turn_detection": {"type": "server_vad"},
            },
        }))
        await ws.send(json.dumps({"type": "response.create"}))

        async for msg in ws:
            event = json.loads(msg)
            print(event["type"])

asyncio.run(handle_sip_call("00000000-0000-0000-0000-000000000000"))
```

List and remove a phone number:

```bash
curl "https://api.x.ai/v2/phone-numbers" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```bash
curl -X DELETE "https://api.x.ai/v2/phone-numbers/phone_abc123" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Call control, transfer (`refer`) and `hangup`:

```bash
curl -X POST "https://api.x.ai/v1/realtime/calls/$CALL_ID/refer" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target_uri": "sip:agent@example.com"}'
```

```bash
curl -X POST "https://api.x.ai/v1/realtime/calls/$CALL_ID/hangup" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

DTMF audit event:

```json
{
  "type": "input_audio_buffer.dtmf_event_received",
  "event": "5",
  "received_at": 1730000000
}
```

Session resumption on a later SIP call:

```json
{
  "type": "session.update",
  "session": {
    "resumption": { "enabled": true }
  }
}
```

## Options / Props

### `refer` status codes

| Status | Meaning |
| --- | --- |
| `400` | `target_uri` is not a `tel:` or `sip:` URI |
| `404` | No SIP participant on this call |
| `502` | Transfer rejected by downstream; the body includes the SIP code and reason when available |
| `504` | Transfer timed out |
| `500` | Internal error |

## Notes

- Register the phone number: create a Direct SIP phone number (the official page names `CreatePhoneNumberV2`; the request body is not given in this page, see the xAI API reference) including the webhook details that receive incoming-call events. Use `origin: "byo_trunk"` for a customer-owned number; provisioning xAI phone numbers via API is not supported. Choose one SIP authentication method. The response includes a webhook signing secret that is returned only once; store it securely. If you provide `allowed_addresses`, include your provider's SIP signaling CIDR ranges. If you provide SIP digest credentials, configure your carrier with the same username and password; the password is never returned after creation.
- Use `;transport=tls` if your provider supports it, otherwise `;transport=tcp`. UDP is not recommended: a message larger than the network MTU may be fragmented or dropped and the call then fails to connect.
- Webhook: verify the `webhook-id`, `webhook-timestamp`, and `webhook-signature` headers using the signing secret, then read `data.call_id`.
- After connecting, the WebSocket behaves like any other Speech to Speech session; the SIP caller's audio is bridged in and assistant audio is played back.
- Deleting a number returns `204` with an empty body; the inbound SIP trunk and dispatch rule are deleted, the webhook record stays, and the number stays in your carrier account. An xAI-provisioned number is not deleted (`403`).
- Call control: `refer` transfers the caller to another PSTN or SIP destination and blocks until the transfer resolves; `hangup` ends the call. `200` with `{}` means the REFER succeeded and the destination answered. A downstream rejection returns `502` with the carrier SIP status in the body (e.g. `transfer rejected by downstream: SIP 403 Forbidden`). There is no separate WebSocket transfer event. While the REFER is pending the WebSocket stays open and the caller hears dialtone; after a `502` the session stays connected, the caller remains on the call, and no new session or failure prompt is injected automatically. A `sip:` `target_uri` is forwarded as the SIP `Refer-To` value, including URI parameters used to route into a Twilio Programmable Voice SIP Domain or conference; custom SIP headers are not sent on the REFER.
- DTMF (SIP sessions only, not emitted on direct WebSocket connections): keypresses are buffered and flushed to the model as text input when the user presses `#`, after 2.5 seconds idle, or when the user begins speaking. The client receives `input_audio_buffer.dtmf_event_received` events as an audit trail. To let the agent press keys itself, add `{"type": "function", "name": "send_dtmf"}` without `parameters` to `tools`; the API supplies the schema and sends the tones, so do not reply to `send_dtmf` function calls.
- Providers: Twilio (Voice, then Elastic SIP Trunking; add an origination URI of `sip:{number}@sip.voice.x.ai;transport=tls`; enable call transfer if transferring mid-session); Bandwidth (SIP trunk with UDP and no credentials; destination `sip:{number}@sip.voice.x.ai`); Telnyx (FQDN SIP Connection; primary FQDN `sip.voice.x.ai` on port `5061`, record type `A`, TLS; inbound destination number format E.164; enable only G.711 μ-law, G.711 A-law, and G.722); Plivo (inbound SIP trunk URI with FQDN `sip.voice.x.ai`); bring-your-own carrier or PBX (route to `sip:{number}@sip.voice.x.ai;transport=tls`).
- Session resumption across SIP calls: opt in on both sessions. On the first call send `session.update` with `resumption.enabled` true and save that `call_id`. On the later call open `wss://api.x.ai/v1/realtime?call_id={new_call_id}&conversation_id={saved_call_id}` and send the same `session.update`. There is no resumption-complete event; replayed turns arrive as `conversation.item.created`. History expires after 30 minutes of inactivity.
- This SIP integration is for the xAI voice API; Twilio/Telnyx steps are provider-side routing only.
- Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech/sip (retrieved 2026-12-07)

## Related

- [Speech to speech](./speech-to-speech.md)
- [Speech to speech: tools](./speech-to-speech-tools.md)
