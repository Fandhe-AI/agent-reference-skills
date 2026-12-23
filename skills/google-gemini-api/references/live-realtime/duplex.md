---
source: https://aistudio.google.com/docs/live-api/duplex
---

# Full-duplex audio and video (Gemini Live Duplex 1)

`gemini-live-duplex-1` (`v1beta`, Live Interactions API only) listens, sees 1 FPS video, thinks and speaks on one continuous timeline, so users can backchannel and barge in without turn boundaries.

## Signature / Usage

Backend: create the session and return only the interaction ID and token to the browser:

```python
from google import genai

server_client = genai.Client(http_options={"api_version": "v1beta"})


def create_duplex_session() -> dict[str, str]:
  interaction = server_client.interactions.create(
      model="gemini-live-duplex-1",
      store=False,
      system_instruction=(
          "You are a sharp, collaborative brainstorming partner. "
          "Keep replies short, natural, and conversational."
      ),
      tools=[{"type": "google_search"}],
      generation_config={
          "thinking_level": "medium",
          "speech_config": [{"voice": "Fola", "language": "en-US"}],
      },
      api_version="v1beta",
  )

  token = server_client.interactions.auth_tokens.create(
      interaction.id,
      api_version="v1beta",
  )

  # Return only { interactionId, authToken } to the browser.
  return {"interactionId": interaction.id, "authToken": token.auth_token}
```

Send a video frame:

```python
import base64

# Send a single JPEG frame over WebSocket at 1 FPS.
with open("frame.jpg", "rb") as f:
  jpeg_b64 = base64.b64encode(f.read()).decode("ascii")

await session.send(
    {
        "event_type": "input.video.append",
        "mime_type": "image/jpeg",
        "data": jpeg_b64,
    }
)
```

Starter system instruction and backchannel knob (used verbatim, appended after the persona):

```none
You are a sharp, candid peer reviewing the user's pitch live.
Take a clear stance, challenge weak assumptions briefly as they come up, and
let brief acknowledgements like "yeah" or "right" pass without losing your train
of thought. Keep every spoken response under two sentences so the user can jump
in at any time.
```

```none
Model backchannel frequency: LOW.
- Do not emit mid-turn backchannels (e.g., "mm-hmm", "yeah", "right") while the user is speaking; remain completely silent until the user finishes their turn (unless explicitly asked to echo or confirm).
```

## Options / Props

| Setting | Behavior |
| --- | --- |
| `thinking_level` | `low` (fastest tool turnaround), `medium` (default), `high`; `minimal` returns `INVALID_ARGUMENT` |
| Voice | `generation_config.speech_config`; preset voices, default `Fola`; optimized for English |
| Tools | Custom functions and `google_search`; a background reasoning model calls them while the voice keeps talking. Active tools keep running through a barge-in, with no server-side cancellation event |
| Backchannel / interruption | `Model backchannel frequency: LOW / HIGH.` and `Model interruption frequency: LOW / HIGH.` blocks in `system_instruction`, set at session start and not changeable mid-session; best-effort soft steering, not a strict gate |
| Concurrency | 1 session on the Free tier (5 RPM, 5 RPD, 65,000 TPM); 10, 25, or 50 on Paid Tiers 1 to 3 |
| `interaction.update` | Custom-function `tools`-only on API-key sessions; `system_instruction` and `google_search` updates are rejected |

## Notes

- Don't use in always-on applications: it listens continuously and can capture bystanders. Tell end users when audio and video are captured and get any consent required by law.
- WebRTC is recommended. Over a direct WebSocket, stream zero-PCM 16 kHz chunks every 100 to 500 ms during pauses, mute and tool execution (otherwise inference stalls and the 60-second `session_idle_timeout` ends the session), keep playback buffers near 250 ms, and use echo cancellation or headphones. Keepalive silence bills as session time.
- Browser clients connect with `InteractionWebRTCTransport` from `@google/genai` (`google-genai` / `@google/genai` >= 3.11.0), passing the token as `apiKey`.
- Requires `"store": false`. Seed prior context at creation with `input` and `input_mode: "silent"` (it does not trigger a greeting); to have the model speak first, say so in `system_instruction` and start streaming audio or silence right away.
- No mid-session text turns, static files or URIs; no manual VAD, `output.interrupted`, translation, voice replication or `BidiGenerateContent`; 8 kHz telephony, SIP, partner integrations and Vertex AI are not supported. Upsample telephony audio to 16 kHz PCM before sending it.
- Keep client tools fast (under 15 to 20 seconds); verify state changes against actual `function_call` events, not spoken confirmation.
- To stop video over WebRTC, stop or remove the track (muting keeps sending black frames and keeps the audio + video rate).
- Ignore unrecognized `step.*` events, and handle `interaction.requires_reconnection` on long calls.
- Choose [Gemini Live 1](./live-interactions.md) for strict multi-step tool use, telephony, 70+ languages or partner media SDKs.
- Source: https://aistudio.google.com/docs/live-api/duplex (fetched 2026-12-23).

## Related

- [Live Interactions API](./live-interactions.md)
- [Live API overview](./overview.md)
