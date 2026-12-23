# Getting started with GPT-Live

GPT-Live handles a spoken conversation while a backend agent looks up information, uses tools, and completes tasks. It listens while speaking (full duplex); sending work to the backend is called delegation.

## Signature / Usage

Session creation (server side, WebRTC transport; from the quickstart):

```javascript
const result = await client.live.create({
  session: {
    model: "gpt-live-1.2",
    instructions:
      "Be concise. Delegate requests needing current information to the backend, which can search the web.",
    delegation: {
      type: "responses",
      responses: {
        model: "gpt-6-luna",
        instructions:
          "Use web search when current facts are needed. Return concise, grounded results for a spoken conversation.",
        tools: [{ type: "web_search" }],
        tool_choice: "auto",
      },
    },
  },
  transport: { type: "webrtc", sdp: request.body.sdp },
});
```

## Options / Props

`gpt-live-1.2` (added Dec 18, 2026) accepts live video input over the same WebRTC connection and takes `speech_eagerness`; the official quickstart and migration guide set it. `gpt-live-1` is deprecated and shuts down Jun 1, 2027.

| Item | `gpt-live-1.2` | `gpt-live-1.1` |
|------|----------------|----------------|
| Input modalities | audio, text, video | audio, text (image, video unsupported) |
| Output modalities | audio, text | audio, text |
| Supported features | streaming, function_calling | streaming, function_calling |
| Endpoint | `v1/live/sessions` | `v1/live/sessions` |
| Active price per minute | $0.05 ($0.07 while sharing video) | $0.05 |
| Standby price per minute | $0.02 | $0.02 |

Backend model and tool usage is billed separately. Standby applies to WebRTC sessions while inference is paused. `gpt-live-1.1` (Nov 19, 2026) improved pronunciation, accent consistency, and transcription in multilingual conversations.

The `gpt-live-1.1` and `gpt-live-1` model pages mark these as not supported: Chat Completions, Responses, Realtime, Realtime translation, Realtime transcription, Batch, Fine-tuning, Embeddings, Image generation, Image edit, Speech generation, Transcription, Translation, Moderation, and Completions (legacy). The `gpt-live-1` page also lists structured_outputs, fine_tuning, and predicted_outputs as unsupported features; the `gpt-live-1.2` page lists only `v1/live/sessions` and no such lists (model pages retrieved 2026-12-23).

`gpt-live-1.1` and `gpt-live-1` have separate concurrent-session limits, each applied across inference regions; the `gpt-live-1.1` model page lists no per-tier table (see the organization limits page). The `gpt-live-1.2` model page (retrieved 2026-12-23) states no concurrent-session limit (see the organization limits page). The `gpt-live-1` model page lists (Free tier unsupported):

| Tier | Concurrent sessions |
|------|---------------------|
| Build | 50 |
| Launch | 300 |
| Grow | 500 |

Connection choices:

| Connection | Use |
|------------|-----|
| WebRTC | Recommended for browser, mobile, and server audio; audio on media tracks, JSON events on a data channel |
| WebSockets | Supported alternative; one connection carries audio and control events |
| Telephony and SIP | Connect phone calls |
| Sideband (server-side WebSocket) | Monitor or control an existing session; audio stays on the primary connection |

## Notes

- Updated 2026-12-23: the example uses `gpt-live-1.2` with the `gpt-6-luna` backend, following the current official guides.
- GPT-Live handles conversation (short prompt for style and when to delegate); the backend handles delegated tasks (detailed instructions, business rules, tool workflows).
- Responses delegation: OpenAI runs the backend model. Client delegation: connect any model, agent harness, or service your application runs. Choose the mode at session creation; to change modes, start a new session.
- Your application checks permissions, obtains confirmations, runs functions that access your systems, and saves task progress. Backend work can continue when the caller interrupts; your application decides whether to finish or cancel.
- Requires a microphone, a browser page on HTTPS or localhost, and a trusted server holding the project API key (keep the key on the server).
- First-session steps: write a short conversation prompt; connect microphone, playback, and event channel; wait for `session.started`; end the conversation and close the session to collect final usage.
- Sample apps: OpenAI Live Console (`openai/openai-live-console`, local sample); Switchboard OpenAI Live Toolkit (third-party React Native SDK for iOS).
- Partner integrations: LiveKit, Twilio, Telnyx, Bandwidth, Daily/Pipecat.
- Distinct from the Realtime API (`/v1/realtime`); GPT-Live models are served on `v1/live/sessions`, not that endpoint.
- Source: https://developers.openai.com/api/docs/models/gpt-live-1.1 and https://developers.openai.com/api/docs/models/gpt-live-1 (fetched 2026-12-10); https://developers.openai.com/api/docs/models/gpt-live-1.2 (fetched 2026-12-23)
- Source: https://developers.openai.com/api/docs/guides/live

## Related

- [WebRTC](./webrtc.md)
- [WebSockets](./websocket.md)
- [SIP](./sip.md)
- [Server-side controls](./server-controls.md)
- [Sessions](./sessions.md)
- [Delegation](./delegation.md)
- [Prompting](./prompting.md)
- [Migration](./migration.md)
- [Costs](./costs.md)
- [Partner integrations](./partner-integrations.md)
