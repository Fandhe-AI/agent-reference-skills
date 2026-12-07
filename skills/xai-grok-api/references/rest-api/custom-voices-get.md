---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# GET /v1/custom-voices/{voice_id}

Get a single custom voice.

## Signature / Usage

```bash
curl -s https://api.x.ai/v1/custom-voices/nlbqfwie \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Response example:

```json
{
  "voice_id": "nlbqfwie",
  "name": "Friendly Narrator",
  "description": "Warm, conversational tone for narration.",
  "gender": "female",
  "accent": "American",
  "age": "young",
  "language": "en",
  "use_case": "narration",
  "tone": "warm",
  "created_at": "2026-04-26T18:56:34.872993+00:00"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | The 8-character lowercase alphanumeric custom voice ID returned by `POST /v1/custom-voices`. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the Response Body of [custom-voices-create.md](./custom-voices-create.md). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [custom-voices-list.md](./custom-voices-list.md)
- [custom-voices-update.md](./custom-voices-update.md)
