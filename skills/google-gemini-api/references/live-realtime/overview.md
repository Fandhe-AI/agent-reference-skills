---
source: https://ai.google.dev/gemini-api/docs/live-api
---

# Gemini Live API overview

The Gemini Live API powers low-latency, real-time voice and video applications across one Live model family with two tracks: Gemini Live 1 for turn-based conversational agents, and Gemini Live Duplex 1 for full-duplex, overlapping audio-visual peers.

## Signature / Usage

Start a `BidiGenerateContent` session with the GenAI SDK. Snippet taken from https://aistudio.google.com/docs/live-api/get-started-sdk (the overview page has no code):

```python
import asyncio
from google import genai

client = genai.Client(api_key="YOUR_API_KEY", http_options={"api_version": "v1beta"})

model = "gemini-live-1"
config = {"response_modalities": ["AUDIO"]}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started")
        # Send content...

if __name__ == "__main__":
    asyncio.run(main())
```

For the Live Interactions API (WebRTC and WebSocket) see [Live Interactions API](./live-interactions.md).

## Options / Props

Choosing a Live model:

| Model | Status and access | Billing | Interaction style | API / transport |
| --- | --- | --- | --- | --- |
| `gemini-live-1` | Stable (GA); Free and Paid tiers | Per token | Turn-based dialogue, barge-in, auto or manual VAD, Proactive Video | Live Interactions (WebRTC, WebSocket) and `BidiGenerateContent` (WebSocket) |
| `gemini-live-duplex-1` | Released on `v1beta`; Free and Paid tiers, 1/10/25/50 concurrent caps; not for always-on apps | Per minute of session time + thinking tokens | Full-duplex AV stream, backchannels, continuous 1 FPS vision | Live Interactions only (WebRTC recommended, WebSocket) |
| `gemini-4-live` | Stable (GA); Free and Paid tiers | Per token | Turn-based dialogue, barge-in, Proactive Video | `BidiGenerateContent` (WebSocket) only |
| `gemini-4-live-translate` | Stable (GA); Free and Paid tiers | Per token | Continuous speech-to-speech translation (audio only) | `BidiGenerateContent` (WebSocket) only |
| `gemini-transcribe-live-1` | Stable (GA); Free and Paid tiers | Per token | Continuous speech-to-text transcription (audio only) | `BidiGenerateContent` (WebSocket) only |

| Model | Languages and voices | Reasoning and tools | Best for |
| --- | --- | --- | --- |
| `gemini-live-1` | 70+ languages; 2,000+ preset voices; Tier 3 voice replication | `thinking_level` (`minimal` to `high`), async tools, Google Search | Production voice agents, customer support, telephony, partner SDKs |
| `gemini-live-duplex-1` | Optimized for English (other languages may vary); preset voices (no voice replication) | Async reasoning (`low` to `high`; no `minimal`), async tools, Google Search | Full-duplex peers, live critique, screen co-working, camera coaching |
| `gemini-4-live` | 70+ languages; 2,000+ preset voices; Tier 3 voice replication | `thinking_level` (`minimal` to `high`), tools, Google Search | Existing `BidiGenerateContent` apps |
| `gemini-4-live-translate` | 70+ languages; 2,000+ voices; instant voice replication | Dedicated real-time translation | Live multilingual speech translation |
| `gemini-transcribe-live-1` | 88 languages; 1,000-term custom vocabulary | Smart transcription and voice editing | Live captions, meeting ASR, 8 kHz telephony |

API surfaces:

| API surface | Transports | Supported models | When to choose |
| --- | --- | --- | --- |
| Live Interactions API | WebRTC (`/v1beta/interactions/{id}:webrtc`) and WebSocket (`wss://generativelanguage.googleapis.com/v1beta/interactions/live`) | `gemini-live-1`, `gemini-live-duplex-1` | Required for `gemini-live-duplex-1`. Recommended for browser and mobile WebRTC apps using `InteractionWebRTCTransport` and interaction-scoped ephemeral `auth_tokens` |
| Live API (`BidiGenerateContent`) | WebSocket (`BidiGenerateContent` and `BidiGenerateContentConstrained`) | `gemini-live-1`, `gemini-4-live`, `gemini-4-live-translate`, `gemini-transcribe-live-1` | Required for third-party partner integrations, Live Translate, and Live Transcription |

Technical specifications:

| Category | Live Interactions API | Live API (`BidiGenerateContent`) |
| --- | --- | --- |
| Input modalities | Audio (WebRTC Opus RTP or 16 kHz 16-bit PCM), video (WebRTC track or 1 FPS JPEG), text (`gemini-live-1` only) | Audio (raw 16-bit PCM, 16 kHz, little-endian; 8 kHz telephony supported), images/video (JPEG <= 1 FPS), text |
| Output modalities | Audio (WebRTC Opus RTP or 24 kHz 16-bit PCM), streaming transcripts (`output.transcript.*`) | Audio (raw 16-bit PCM, 24 kHz, little-endian), text transcripts |
| Transports | WebRTC (`:webrtc` + `"events"` DataChannel) and WebSocket (WSS) | Stateful WebSocket connection (WSS) |

Implementation approaches:

| Approach | Description |
| --- | --- |
| Client-to-server (recommended for browsers and mobile) | The frontend connects directly over WebRTC or WebSocket using short-lived ephemeral tokens minted by your backend. Avoiding a backend media proxy lowers latency. |
| Server-to-server | A Python or Node.js backend connects over WebSocket using your API key; suits telephony gateways, server-side tool execution, and audio replay pipelines. |

## Notes

- `gemini-live-1` and `gemini-4-live` converse in 70+ languages; the capabilities guide lists 99 language entries including regional variants (see [capabilities](./capabilities.md)).
- Ephemeral tokens differ per API surface: Live Interactions uses interaction-scoped `auth_tokens` ([Live Interactions API](./live-interactions.md)); `BidiGenerateContent` uses `/v1beta/auth_tokens` ([Ephemeral tokens](./ephemeral-tokens.md)).
- Partner integrations listed in the source: LiveKit, Pipecat by Daily, Agora, Stream Agents, Vercel (AI Gateway), Fishjam by Software Mansion, Voximplant, Firebase AI SDK (Firebase AI Logic is out of scope for this skill). They connect through `BidiGenerateContent` (`gemini-live-1`, `gemini-4-live`) and do not yet support `gemini-live-duplex-1` or the Live Interactions API.
- Agent Development Kit streaming is documented at `https://google.github.io/adk-docs/streaming/`.
- Availability: Live API is v1beta only (per the `api-versions` page of this skill's migration category).
- Distinct from the OpenAI Realtime API: for Realtime API WebRTC/WebSocket/SIP see the openai-realtime-audio skill. This page covers only the Gemini Live API.
- Source: https://aistudio.google.com/docs/live-api (fetched 2026-12-23).

## Related

- [Live Interactions API](./live-interactions.md)
- [Full-duplex guide](./duplex.md)
- [Get started with Live API (GenAI SDK)](./get-started-sdk.md)
- [Get started with Live API (WebSockets)](./get-started-websocket.md)
- [Live API capabilities guide](./capabilities.md)
- [Thinking in the Live API](./thinking.md)
- [Live transcription](./live-transcribe.md)
- [Live translation](./live-translate.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
