---
source: https://aistudio.google.com/docs/models
---

# Models

Catalog of all models available through the Gemini API, grouped by generation and by purpose, with the model string naming patterns (stable / preview / latest / experimental).

## Signature / Usage

Adapted (not in the official docs): the "All Gemini 4 models" and "All Gemini 3 models" HTML tables are combined and shown as Markdown rows, with links reduced to their text.

```text
| Model | Endpoint |
|---|---|
| Gemini Carbon | `gemini-4-carbon` |
| Gemini Neon | `gemini-4-neon` |
| Gemini Helium | `gemini-helium` |
| Gemini Hydrogen | `gemini-4-hydrogen` |
| Gemini Live 1 (Live Interactions API and `BidiGenerateContent`) | `gemini-live-1` |
| Gemini Live Duplex 1 (Live Interactions API, `v1beta`) | `gemini-live-duplex-1` |
| Gemini 4 Live (Live API / WebSocket only) | `gemini-4-live` |
| Gemini 4 Live Translate (Live API / WebSocket only; audio input) | `gemini-4-live-translate` |
| Gemini 3.8 Flash | `gemini-3.8-flash` |
| Gemini 3.8 Live | `gemini-3.8-live` |
| Gemini 3.8 Live Extended Thinking | `gemini-3.8-live-extended-thinking` |
| Gemini 3.8 Flash TTS | `gemini-3.8-flash-tts` |
| Gemini 3.8 Flash-Lite TTS | `gemini-3.8-flash-lite-tts` |
| Gemini 3.6 Flash | `gemini-3.6-flash` |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` |
| Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` |
| Nano Banana 3 | `gemini-nano-banana-3` |
| Nano Banana 2.1 | `gemini-nano-banana-2.1` |
| Nano Banana 2 | `gemini-3.1-flash-image` |
| Nano Banana 2 Lite | `gemini-3.1-flash-lite-image` |
| Nano Banana Pro | `gemini-3-pro-image` |
| Gemini 3.5 Transcribe | `gemini-3.5-transcribe` `gemini-3.5-transcribe-live` |
| Gemini Omni Flash | `gemini-omni-1.2-flash` |
| Gemini 3.1 Pro | `gemini-3.1-pro-preview` |
| Gemini 3 Flash | `gemini-3-flash-preview` |
| Gemini 3.5 Live Translate | `gemini-3.5-live-translate-preview` |
| Gemini 3.1 Flash Live | `gemini-3.1-flash-live-preview` |
| Gemini 3.1 Flash TTS | `gemini-3.1-flash-tts-preview` |
```

## Options / Props

"Gemini 4" group cards on the page. Gemini Helium has no "4" in its name or model code, but the official catalog lists it in this group:

| Model | Endpoint | Card description | Context / max output | Modalities |
| --- | --- | --- | --- | --- |
| Gemini Carbon | `gemini-4-carbon` | Our strongest reasoning model for complex software engineering, multimodal knowledge work, science, and cybersecurity defense. | 1M tokens / 64K or 1M tokens | Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument) |
| Gemini Neon | `gemini-4-neon` | Frontier-level intelligence with fast task completion across complex software engineering, knowledge work, and science workflows. | 1M tokens / 64K or 1M tokens | Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument) |
| Gemini Helium | `gemini-helium` | Best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents, and complex everyday tasks. | 1M tokens / 64K or 1M tokens | Text, Image, Audio, Video, Documents (PDF, Office, OpenDocument) |
| Gemini Live 1 | `gemini-live-1` | Real-time conversational audio and video across 70+ languages and 2,000+ expressive voices, with thinking and WebRTC support. API: Live Interactions (WebRTC/WS) & BidiGenerateContent. | 128K tokens / 64K tokens | Audio, Video, Image, Text |
| Gemini Live Duplex 1 | `gemini-live-duplex-1` | Full-duplex audio-visual peer on v1beta that listens, sees 1 FPS video, and speaks at once with backchannels and barge-in. API: Live Interactions (WebRTC & WebSocket) only. Release: v1beta (Free & Paid tiers). | Not listed on the card | Streaming Audio & 1 FPS Video |
| Gemini 4 Live Translate | `gemini-4-live-translate` | Real-time speech-to-speech translation across 70+ languages in under two seconds, with voice replication or 2,000+ voices. API: Live API (WebSocket) only. | 16K tokens / 32K tokens | Audio input (speech); Audio & Text (transcript) output |

The "All Gemini 4 models" table also lists Gemini Hydrogen (`gemini-4-hydrogen`) and Gemini 4 Live (`gemini-4-live`, Live API / WebSocket only), which have no card in the group.

Other model groups on the page (model name to endpoint string; the page repeats some models across groups):

| Group | Model | Endpoint |
| --- | --- | --- |
| Gemini 2.5 Flash | Nano Banana | `gemini-2.5-flash-image` |
| Gemini 2.5 Flash | Gemini 2.5 Flash Live | `gemini-2.5-flash-native-audio-preview-12-2025` |
| Gemini 2.5 Flash | Gemini 2.5 Flash TTS | `gemini-2.5-flash-preview-tts` |
| Gemini 2.5 Flash-Lite | Gemini 2.5 Flash-Lite | `gemini-2.5-flash-lite` |
| Gemini 2.5 Pro | Gemini 2.5 Pro TTS | `gemini-2.5-pro-preview-tts` |
| Audio | Gemini Live 1 | `gemini-live-1` |
| Audio | Gemini Live Duplex 1 | `gemini-live-duplex-1` |
| Audio | Gemini 4 Live | `gemini-4-live` |
| Audio | Gemini 4 Live Translate | `gemini-4-live-translate` |
| Audio | Gemini Transcribe 1 | `gemini-transcribe-1` |
| Audio | Gemini Transcribe Live 1 | `gemini-transcribe-live-1` |
| Audio | Gemini 3.8 Live | `gemini-3.8-live` |
| Audio | Gemini 3.8 Live Extended Thinking | `gemini-3.8-live-extended-thinking` |
| Audio | Gemini 3.8 Flash TTS | `gemini-3.8-flash-tts` |
| Audio | Gemini 3.8 Flash-Lite TTS | `gemini-3.8-flash-lite-tts` |
| Audio | Gemini 3.1 Flash Live | `gemini-3.1-flash-live-preview` |
| Audio | Gemini 3.1 Flash TTS | `gemini-3.1-flash-tts-preview` |
| Audio | Gemini 2.5 Flash Live | `gemini-2.5-flash-native-audio-preview-12-2025` |
| Audio | Gemini 2.5 Flash TTS | `gemini-2.5-flash-preview-tts` |
| Audio | Gemini 2.5 Pro TTS | `gemini-2.5-pro-preview-tts` |
| Generative media | Nano Banana 3 | `gemini-nano-banana-3` |
| Generative media | Nano Banana 2.1 | `gemini-nano-banana-2.1` |
| Generative media | Nano Banana 2 | `gemini-3.1-flash-image` |
| Generative media | Nano Banana 2 Lite | `gemini-3.1-flash-lite-image` |
| Generative media | Nano Banana Pro | `gemini-3-pro-image` |
| Generative media | Genie 4 | `genie-4` |
| Generative media | Gemini Omni Flash | `gemini-omni-1.2-flash` |
| Generative media | Nano Banana | `gemini-2.5-flash-image` |
| Generative media | Imagen 4 (Shut down) | `imagen-4.0-generate` |
| Music generation | Lyria 4 | `lyria-4` |
| Music generation | Lyria 3.5 | `lyria-3.5` |
| Music generation | Lyria 3 Clip | `lyria-3-clip-preview` |
| Music generation | Lyria 3 Pro | `lyria-3-pro-preview` |
| Tool and agent | Gemini Deep Research | `deep-research-preview-04-2026` |
| Tool and agent | Gemini Deep Research Max | `deep-research-max-preview-04-2026` |
| Tool and agent | Antigravity Agent | `antigravity-preview-09-2026` |
| Specialized task | Gemini Decision 2 | `gemini-decision-2` |
| Specialized task | Gemini Decision 1 | `gemini-decision-1` |
| Specialized task | Gemini Embedding 2 | `gemini-embedding-2` |
| Specialized task | Gemini Embedding | `gemini-embedding-001` |
| Specialized task | Gemini Robotics ER 2 | `gemini-robotics-er-2-preview` |
| Previous models | Lyria RealTime (Shut down) | `lyria-realtime-exp` |
| Previous models | Gemini Robotics ER 1.6 (Shut down) | `gemini-robotics-er-1.6-preview` |
| Previous models | Computer Use (Shut down) | `gemini-2.5-computer-use-preview-10-2025` |
| Previous models | Gemini 2.0 Flash (Shut down) | `gemini-2.0-flash` |
| Previous models | Gemini 2.0 Flash-Lite (Shut down) | `gemini-2.0-flash-lite` |
| Previous models | Gemini 3.1 Flash-Lite Preview (Shut down) | `gemini-3.1-flash-lite-preview` |
| Previous models | Gemini 3 Pro Preview (Shut down) | `gemini-3-pro-preview` |

Model version name patterns:

| Pattern | Meaning (source wording) | Example |
| --- | --- | --- |
| Stable | Points to a specific stable model. Stable models usually don't change. Most production apps should use a specific stable model. | `gemini-3.6-flash` |
| Preview | May be used for production. Typically has billing enabled, might come with more restrictive rate limits and will be deprecated with at least 2 weeks notice. | `gemini-2.5-flash-preview-09-2025` |
| Latest | Points to the latest release for a specific model variation; hot-swapped with every new release. A 2-week notice is provided through email before the version behind latest is changed. | `gemini-flash-latest` |
| Experimental | Typically not suitable for production, more restrictive rate limits; availability subject to change. | — |

## Notes

- Source: https://aistudio.google.com/docs/models (fetched 2026-12-23; the whole page was compared). Per-model specs are aggregated in `gemini-4-3-models.md`, `gemini-2-models.md`, `audio-live-models.md`, `image-video-models.md`, `music-models.md`, `embedding-models.md`, `agent-models.md`, `specialized-models.md`.
- Adapted from the official page: the HTML tables are written as Markdown tables with links reduced to their text.
- Gemini Helium is grouped with Gemini 4 on the page, but its behavior differs from the other Gemini 4 text models: it adds the `minimal` thinking level and defaults video processing to `"auto"` (see `whats-new-gemini-helium.md`).
- `gemini-4-argon` is not in the model tables; a caution says it is deprecated and that, since December 15, 2026, requests from existing projects route to `gemini-4-carbon` at Gemini Carbon rates and new projects cannot call it.
- `gemini-2.5-flash` and `gemini-2.5-pro` are also only in cautions: they are deprecated, no longer selectable in Google AI Studio, and their requests automatically route to `gemini-3.5-flash-lite` and `gemini-3.8-flash`.
- `gemini-2.5-flash-lite` is not deprecated, but access is limited to users who have actively used the 2.5 models. For new projects the page recommends Gemini Helium or 3.5 Flash-Lite.
- Gemini 3.8 Flash and Gemini 3.6 Flash are described on the page as previous-generation Flash models. The page also recommends updating from the 3.8 Live, 3.1 Flash Live and 2.5 Flash Live models to Gemini Live 1, from Gemini 3.5 Transcribe to Gemini Transcribe 1 or Transcribe Live 1, and from Gemini 3.5 Live Translate to Gemini 4 Live Translate.
- Models under "Previous models" have been shut down. Imagen 4 is marked shut down as well, and Veo is not listed (see `../migration/deprecations.md`).
- The naming convention list is stated "as of September, 2025"; models released earlier may have different naming conventions. A "latest" alias can point to a stable, preview or experimental release.
- API surface: the catalog covers both the Interactions API and `generateContent`, but some models support only one surface: Live Duplex 1 is Live Interactions API only, and Gemini 4 Live and Gemini 4 Live Translate are Live API (WebSocket) only.

## Related

- [Gemini 3 developer guide](./gemini-3-developer-guide.md)
- [What's new in Gemini Carbon](./whats-new-gemini-4-carbon.md)
- [What's new in Gemini 4 Argon](./whats-new-gemini-4-argon.md)
- [What's new in Gemini Hydrogen](./whats-new-gemini-4-hydrogen.md)
- [What's new in Gemini Neon](./whats-new-gemini-4-neon.md)
- [Gemini 4 / 3.x model cards](./gemini-4-3-models.md)
- [What's new in Gemini Helium](./whats-new-gemini-helium.md)
- [TTS / native audio / Live / transcribe model cards](./audio-live-models.md)
- [Nano Banana / Imagen / Veo / Omni model cards](./image-video-models.md)
- [Lyria model cards](./music-models.md)
