---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# PATCH /v1/custom-voices/{voice_id}

Update custom voice metadata.

## Signature / Usage

```bash
curl -s -X PATCH https://api.x.ai/v1/custom-voices/nlbqfwie \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Updated after a tuning pass.",
    "tone": "calm"
  }'
```

Response example:

```json
{
  "voice_id": "nlbqfwie",
  "name": "Friendly Narrator",
  "description": "Updated after a tuning pass.",
  "gender": "female",
  "accent": "American",
  "age": "young",
  "language": "en",
  "use_case": "narration",
  "tone": "calm",
  "created_at": "2026-04-26T18:56:34.872993+00:00"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | — |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string \| null | — | — |
| `description` | string \| null | — | — |
| `gender` | "male" \| "female" \| "neutral" \| "null" | — | — |
| `accent` | string \| null | — | — |
| `age` | "young" \| "middle-aged" \| "old" \| "null" | — | — |
| `language` | string \| null | — | — |
| `use_case` | "conversational" \| "narration" \| "characters" \| "educational" \| "advertisement" \| "social_media" \| "entertainment" \| "null" | — | — |
| `tone` | "warm" \| "casual" \| "professional" \| "friendly" \| "authoritative" \| "expressive" \| "calm" \| "null" | — | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the Response Body of [custom-voices-create.md](./custom-voices-create.md). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [custom-voices-get.md](./custom-voices-get.md)
- [custom-voices-delete.md](./custom-voices-delete.md)
