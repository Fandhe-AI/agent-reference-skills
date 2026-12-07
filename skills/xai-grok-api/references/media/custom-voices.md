---
source: https://docs.grok.com/developers/model-capabilities/audio/custom-voices
---

# Custom voices

Clone a voice from a short reference clip (up to 120 seconds) and use it anywhere a built-in voice works in the TTS and Speech to Speech APIs.

## Signature / Usage

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
# 1. Create the voice from a reference clip (max 120s).
CREATE_RESPONSE=$(curl -s -X POST https://api.x.ai/v1/custom-voices \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F "name=Friendly Narrator" \
  -F "language=en" \
  -F "gender=female" \
  -F "tone=warm" \
  -F "use_case=narration" \
  -F "file=@reference.wav;type=audio/wav")

echo "$CREATE_RESPONSE"
# {"voice_id":"abc123xy","name":"Friendly Narrator",...}

# Extract the voice_id from the response (requires jq).
VOICE_ID=$(echo "$CREATE_RESPONSE" | jq -r '.voice_id')

# 2. Use the new voice for TTS.
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"text\": \"Hello! This audio was synthesized using my custom voice.\",
    \"voice_id\": \"$VOICE_ID\",
    \"language\": \"en\"
  }" \
  --output hello.mp3
```

Successful create returns `201`:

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

List (paginated):

```bash
curl -s "https://api.x.ai/v1/custom-voices?limit=50" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```json
{
  "voices": [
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
  ],
  "pagination_token": null
}
```

Update metadata:

```bash
curl -X PATCH "https://api.x.ai/v1/custom-voices/nlbqfwie" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"description": "Updated after a tuning pass.", "tone": "calm"}'
```

Delete:

```bash
curl -X DELETE "https://api.x.ai/v1/custom-voices/nlbqfwie" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

Using a custom voice (REST TTS):

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Welcome back. How can I help today?",
    "voice_id": "nlbqfwie",
    "language": "en"
  }' \
  --output welcome.mp3
```

Speech to Speech: set `voice` in `session.update`:

```python
import asyncio
import json
import os
import websockets

async def realtime_with_custom_voice(voice_id: str):
    async with websockets.connect(
        "wss://api.x.ai/v1/realtime",
        additional_headers={"Authorization": f"Bearer {os.environ['XAI_API_KEY']}"},
    ) as ws:
        await ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "voice": voice_id,
                "instructions": "You are a helpful assistant.",
                "turn_detection": {"type": "server_vad"},
            },
        }))
        # ... continue with the standard realtime event loop ...

asyncio.run(realtime_with_custom_voice("nlbqfwie"))
```

## Options / Props

### Endpoints (all under `https://api.x.ai/v1/custom-voices`, Bearer API key)

| Method and path | Description |
|-----------------|-------------|
| `POST /v1/custom-voices` | Create (`multipart/form-data`; only `file` required) |
| `GET /v1/custom-voices` | List voices owned by your team, paginated (`limit` default `100`, 1-1000; `pagination_token` from the previous response) |
| `GET /v1/custom-voices/{voice_id}` | Metadata for one voice; `404` for unknown ids or voices owned by another team |
| `PATCH /v1/custom-voices/{voice_id}` | Update metadata (JSON body; never changes the audio) |
| `GET /v1/custom-voices/{voice_id}/audio` | Streams the original reference file with the appropriate `Content-Type` |
| `DELETE /v1/custom-voices/{voice_id}` | Removes the voice and its audio; returns `{"deleted": true}` |

### Create fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `file` | binary | yes | Reference audio. Max 120 s. |
| `name` | string | | Display name. |
| `description` | string | | Free-text description. |
| `gender` | string | | `male`, `female`, or `neutral`. |
| `accent` | string | | Free text (e.g. `British`, `American`). |
| `age` | string | | `young`, `middle-aged`, or `old`. |
| `language` | string | | ISO 639 (`en`) or BCP-47-style (`en-US`, `zh-CN`). Region must be uppercase. |
| `use_case` | string | | `conversational`, `narration`, `characters`, `educational`, `advertisement`, `social_media`, `entertainment`. |
| `tone` | string | | `warm`, `casual`, `professional`, `friendly`, `authoritative`, `expressive`, `calm`. |

### Recommended reference file

| Setting | Recommendation |
|---------|----------------|
| **Codec** | `.wav` (uncompressed PCM) is recommended. MP3, FLAC, OGG, Opus, M4A, AAC, MKV, and MP4 are also accepted, but lossy formats may introduce compression artifacts that are reproduced in the resulting voice. |
| **Sample rate** | **24 kHz** recommended. Higher rates (44.1 kHz, 48 kHz) are downsampled server-side. Lower rates result in reduced fidelity. |
| **Bit depth** | **16-bit PCM** is sufficient. 24-bit is also supported. |
| **Channels** | **Mono** recommended. Stereo files are downmixed automatically, but recording in mono avoids potential phase artifacts. |

### Limits

| | Value |
|---|---:|
| Reference audio max duration | 120 seconds |
| Custom voices per team | **30** |
| Voice ID length | 8 characters, lowercase alphanumeric |

### Error handling

| Status | Meaning | Action |
|--------|---------|--------|
| `201` | Voice created | Save `voice_id` and start using it. |
| `200` | Successful read / update / delete | - |
| `400` | Bad request | Check: audio under 120 s; label values are within the allowed enums; PATCH does not contain empty strings. Also returned when the team's 30-voice limit is reached — delete an existing voice or request more. |
| `401` | Unauthorized | API key is missing or invalid. |
| `403` | Custom voices not enabled for this team, or `POST /v1/custom-voices` was called without an Enterprise contract | Create voices in the console playground, or contact sales to enable the create API. |
| `404` | Voice not found | The id does not exist or is owned by another team. |
| `500` | Server error | Retry with exponential backoff. |

## Notes

- Availability: Custom Voices is currently only available in the United States, with the exception of Illinois. The `POST /v1/custom-voices` endpoint is gated to teams on an Enterprise plan; in the console you can create up to 30 custom voices for free. After creating a voice in the console, click the three-dot menu on the voice card and select Copy Voice ID.
- A custom `voice_id` works with `POST /v1/tts`, `wss://api.x.ai/v1/tts` (as the `voice` query parameter), and `wss://api.x.ai/v1/realtime`. Built-in voices come from `GET /v1/tts/voices`; custom voices appear only in `GET /v1/custom-voices` and are scoped to your team.
- Recording tips: quiet room and high-quality microphone; read naturally; longer is better (under 30 s may lack detail; aim for 90-120 s); speak expressively. The model picks up delivery patterns, so match the recording to the intended use (customer support, audiobook narration, conversational assistant, news or documentary). Use a pop filter, a small soft-furnished room, a single speaker, no background music or noise.
- No minimum length, 120 s maximum; longer clips are rejected with `400`.
- PATCH rules: field omitted = no change; `null` = clears the value; non-empty string = updates; `""` = rejected with `400`. To re-record, delete and create a new voice.
- After deletion, requests for the same `voice_id` return `404` and TTS / Speech to Speech calls referencing it fail with an unknown-voice error.
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/model-capabilities/audio/custom-voices (retrieved 2026-12-07)

## Related

- [Text to speech](./text-to-speech.md)
- [Text to speech: streaming WebSocket](./text-to-speech-streaming.md)
- [Speech to speech](./speech-to-speech.md)
