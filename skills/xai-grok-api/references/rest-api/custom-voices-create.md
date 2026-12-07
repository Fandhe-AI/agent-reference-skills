---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/custom-voices

Create a custom voice from a reference audio clip.

## Signature / Usage

```
POST /v1/custom-voices
```

```bash
curl -s https://api.x.ai/v1/custom-voices \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F "name=Friendly Narrator" \
  -F "language=en" \
  -F "gender=female" \
  -F "tone=warm" \
  -F "use_case=narration" \
  -F "file=@reference.wav;type=audio/wav"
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

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | string | required | Reference audio file. Maximum duration: 120 seconds. Supported formats: WAV, MP3, FLAC, OGG, Opus, M4A, AAC, MKV, MP4 (anything `ffmpeg` can decode). |
| `name` | string | — | Display name for the voice. Shown in the console and returned by `GET /v1/custom-voices`. |
| `description` | string | — | Free-text description of the voice. |
| `gender` | "male" \| "female" \| "neutral" | — | Voice gender label. |
| `accent` | string | — | Free-text accent label (e.g. `British`, `American`). |
| `age` | "young" \| "middle-aged" \| "old" | — | Voice age label. |
| `language` | string | — | ISO 639 language code (e.g. `en`) or BCP-47-style code (e.g. `en-US`, `zh-CN`). Region must be uppercase. |
| `use_case` | "conversational" \| "narration" \| "characters" \| "educational" \| "advertisement" \| "social_media" \| "entertainment" | — | Intended use case label. |
| `tone` | "warm" \| "casual" \| "professional" \| "friendly" \| "authoritative" \| "expressive" \| "calm" | — | Tonal label. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice_id` | string | required | 8-character lowercase alphanumeric voice identifier. Use this as `voice_id` in `POST /v1/tts`, as the `voice` query parameter on the streaming TTS WebSocket, or as `voice` in a Speech to Speech `session.update` message. |
| `name` | string \| null | — | Display name. |
| `description` | string \| null | — | Free-text description. |
| `gender` | "male" \| "female" \| "neutral" \| "null" | — | Voice gender label. |
| `accent` | string \| null | — | Free-text accent label. |
| `age` | "young" \| "middle-aged" \| "old" \| "null" | — | Voice age label. |
| `language` | string \| null | — | ISO 639 / BCP-47 language code. |
| `use_case` | string \| null | — | Intended use case label. |
| `tone` | string \| null | — | Tonal label. |
| `created_at` | string | required | RFC 3339 timestamp. |

## Notes

- Response Body: this is the custom voice object, shared by the get, update and list (as `voices[]`) responses.
- The request is a multipart form. The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)
- See also: tts-create.md (https://docs.grok.com/developers/rest-api-reference/inference/voice)

## Related

- [custom-voices-list.md](./custom-voices-list.md)
- [custom-voices-get.md](./custom-voices-get.md)
- [custom-voices-update.md](./custom-voices-update.md)
- [custom-voices-delete.md](./custom-voices-delete.md)
- [custom-voices-audio-get.md](./custom-voices-audio-get.md)
