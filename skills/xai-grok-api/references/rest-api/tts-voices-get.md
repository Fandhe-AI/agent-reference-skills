---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v1/tts/voices/{voice_id}

Get details for a specific voice.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/tts/voices/eve \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "voice_id": "eve",
  "name": "Eve",
  "language": "en"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | The unique identifier of the voice (e.g. `eve`, `ara`). |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | Unique identifier for the voice (lowercase). Pass this value as `voice_id` in TTS requests or as the `voice` parameter in Realtime API session configuration. |
| `name` | string | required | Human-readable display name for the voice. |
| `language` | string \| null | — | Language code for the voice (e.g. `en`). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [tts-voices-list.md](./tts-voices-list.md)
- [tts-create.md](./tts-create.md)
