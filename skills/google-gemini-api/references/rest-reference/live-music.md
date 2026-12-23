---
source: https://ai.google.dev/api/live_music
---

# Live Music API - WebSockets API reference

> Shut down: Lyria RealTime (`lyria-realtime-exp`) and the Live Music API (`BidiGenerateMusic`) were shut down on December 15, 2026. Sessions fail with WebSocket close errors, the GenAI SDK `live.music.connect` methods no longer work, and there is no automatic rerouting or drop-in real-time replacement. For non-real-time music generation use `lyria-4`, `lyria-3.5` or `lyria-3-clip-preview`. This page is kept to audit or remove existing integrations.

Archived reference for Lyria RealTime music generation, which used a persistent, bidirectional, low-latency WebSocket connection (`BidiGenerateMusic`).

## Signature / Usage

```text
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic
```

Each client message is one JSON object with exactly one of (type names are placeholders, as in the source):

```text
{
  "setup": BidiGenerateMusicSetup,
  "clientContent": BidiGenerateMusicClientContent,
  "musicGenerationConfig": BidiGenerateMusicGenerationConfig,
  "playbackControl": BidiGenerateMusicPlaybackControl
}
```

Python SDK:

Adapted (not in the official docs): adds the imports, the client, and a guard for messages without `server_content`.

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={'api_version': 'v1beta'})

async def receive_audio(session):
  """Example background task to process incoming audio."""
  while True:
    async for message in session.receive():
      if message.server_content and message.server_content.audio_chunks:
        audio_data = message.server_content.audio_chunks[0].data
        # Process audio...
      await asyncio.sleep(10**-12)

async with (
  client.aio.live.music.connect(model='models/lyria-realtime-exp') as session,
  asyncio.TaskGroup() as tg,
):
  # Set up task to receive server messages.
  tg.create_task(receive_audio(session))

  # Send initial prompts and config
  await session.set_weighted_prompts(
    prompts=[
      types.WeightedPrompt(text='minimal techno', weight=1.0),
    ]
  )
  await session.set_music_generation_config(
    config=types.LiveMusicGenerationConfig(bpm=90, temperature=1.0)
  )

  # Start streaming music
  await session.play()
```

## Options / Props

Client messages:

| Message | Description |
|------|-------------|
| BidiGenerateMusicSetup | Session configuration, sent only in the first message: `model` (required, `models/{model}`). Wait for `BidiGenerateMusicSetupComplete` before sending more. |
| BidiGenerateMusicClientContent | Weighted prompts as the model input: `weightedPrompts[]` (`WeightedPrompt`: `weight` float required, `text` string). Weights are normalized and must not be all 0. |
| BidiGenerateMusicGenerationConfig | Configuration for music generation. |
| BidiGenerateMusicPlaybackControl | Playback control signals: `PLAYBACK_CONTROL_UNSPECIFIED`, `PLAY`, `PAUSE`, `STOP` (stop and reset the context, prompts retained), `RESET_CONTEXT`. |

`BidiGenerateMusicGenerationConfig` fields:

| Name | Type | Description |
|------|------|-------------|
| temperature | float | Variance in audio generation. Range [0.0, 3.0]. Default 1.1. |
| topK | int32 | Range [1, 1000]. Default 40. |
| seed | int32 | Seeds audio generation. Random if not set. |
| guidance | float | How closely the model follows prompts; higher makes transitions more abrupt. Range [0.0, 6.0]. Default 4.0. |
| bpm | int32 | Beats per minute. Range [60, 200]. |
| density | float | Density of sounds. Range [0.0, 1.0]. |
| brightness | float | Higher value produces brighter audio. Range [0.0, 1.0]. |
| scale | enum (Scale) | Scale of the generated music (e.g. `C_MAJOR_A_MINOR`, `D_FLAT_MAJOR_B_FLAT_MINOR`, ... `B_MAJOR_A_FLAT_MINOR`; `SCALE_UNSPECIFIED` unused). |
| muteBass | bool | The audio output should not contain bass. |
| muteDrums | bool | The audio output should not contain drums. |
| onlyBassAndDrums | bool | The audio output should only contain bass and drums. |
| musicGenerationMode | enum | `MUSIC_GENERATION_MODE_UNSPECIFIED`, `QUALITY` (default), `DIVERSITY`, `VOCALIZATION`. |

Server messages (`BidiGenerateMusicServerMessage`), union `messageType`: `setupComplete`, `serverContent` (`audioChunks[]`), `filteredPrompt` (`filteredReason`, `text`), `warning` (string; warnings won't terminate the stream).

`AudioChunk`: `data` (string, raw bytes of the chunk), `mimeType` (e.g. "audio/wav"), `sourceMetadata` (`clientContent`, `musicGenerationConfig`; output only).

## Notes

- Availability: none (shut down December 15, 2026). The archived reference documents the `v1beta` WebSocket endpoint.
- `setup` is sent only in the first message; steer with `clientContent`, `musicGenerationConfig`, and `playbackControl` messages.
- Distinct from openai-realtime-audio (speech sessions); this API streams generated music audio chunks.
- The Python example adds the imports, a `v1beta` client, and a guard for messages without `server_content`; the source snippet indexes `audio_chunks[0]` unconditionally.
- The reference page lists `lyria-3.5` and `lyria-3-clip-preview` as alternatives; `lyria-4` comes from the guide (https://aistudio.google.com/docs/realtime-music-generation, fetched 2026-12-23).
- Source: https://aistudio.google.com/api-reference/live-music (fetched 2026-12-23).
- Source for the endpoint and examples: https://aistudio.google.com/api-reference/live-music/bidi-generate-music (fetched 2026-12-23).

## Related

- [Live API](./live.md)
- [Real-time music generation (Lyria RealTime)](../live-realtime/realtime-music-generation.md)
