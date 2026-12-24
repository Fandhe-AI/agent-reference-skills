---
source: https://firebase.google.com/docs/ai-logic/models
---

# Supported models

The Gemini models that the Firebase AI Logic SDKs can call from mobile and web apps: inputs and outputs, capabilities, limits, model names with release stage and shutdown dates, and languages. The tables describe each model when used with Firebase AI Logic; a model might have additional capabilities that are not available through the SDKs.

## Signature / Usage

Pass the model name when you create the model instance. `firebaseApp` is your initialized Firebase app, and the functions and classes are imported from `firebase/ai`.

Snippet taken from <https://firebase.google.com/docs/ai-logic/get-started>

```javascript
// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });
// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, { model: "gemini-4-hydrogen" });
```

For the Agent Platform Gemini API, use `AgentPlatformBackend` instead of `GoogleAIBackend` (see [Locations](./locations.md)).

## Options / Props

### Featured and general-use models

| Model name | Description (official) | Billing |
| --- | --- | --- |
| `gemini-4-hydrogen` | Gemini 4 Hydrogen (featured): high-intelligence model built for speed and efficiency across everyday coding, multimodal, and agentic workflows | Not required |
| `gemini-helium` | Gemini Helium: refresh of Gemini 4 Hydrogen with support for the `MINIMAL` thinking level | Not required |
| `gemini-4-neon` | Near-Carbon intelligence with faster task completion for daily production coding, analytical reasoning, and enterprise workflows | Required |
| `gemini-4-carbon` | Strongest reasoning model, for complex software engineering, multimodal knowledge work, scientific reasoning, and cybersecurity defense | Required |
| `gemini-3.8-flash` | Frontier-class performance that rivals larger models at a fraction of the cost | Not required |
| `gemini-3.5-flash-lite` | High-volume, cost-sensitive workhorse with the performance and quality of the Gemini 3 series | Not required |

### Image-generating (Nano Banana) models

| Model name | Description (official) | Billing |
| --- | --- | --- |
| `gemini-nano-banana-3` | Gemini Nano Banana 3 (featured): flagship multimodal model for high-quality image generation and conversational editing, with improved visual fidelity, text rendering, and multi-turn consistency | Required |
| `gemini-nano-banana-2.1` | Fast, cost-efficient workhorse for image generation and conversational editing | Required |
| `gemini-3.1-flash-image` | Nano Banana 2: high-efficiency model for fast, reliable image generation across production workloads | Required |
| `gemini-3.1-flash-lite-image` | Nano Banana 2 Lite: ultra-low latency, cost-effective model for high-volume, real-time interactive use | Required |
| `gemini-3-pro-image` | Nano Banana Pro: complex image prompts, structured output, and maximum visual fidelity | Required |

### Audio-generating models

| Model name | Description (official) | Billing |
| --- | --- | --- |
| `gemini-3.8-flash-tts` | Studio-grade, expressive single-speaker and multi-speaker speech with fine-grained style and vocal control | Not required |
| `gemini-3.8-flash-lite-tts` | Low-latency, cost-efficient single-speaker and multi-speaker speech for real-time agents and high-volume workloads | Not required |
| `gemini-4-live` | Gemini 4 Live: low-latency, real-time bidirectional voice and video. Gemini Developer API only (**not supported** on Agent Platform) | Not required |
| `gemini-3.8-live` | Gemini 3.8 Live: low-latency, real-time bidirectional voice and video. Both providers | Not required |

### Supported input and output

Column keys: **H/N** = Gemini Helium, 4 Hydrogen, 4 Neon; **A/C** = Gemini 4 Argon, Carbon; **3.x** = Gemini 3.x Flash, Flash-Lite; **NB3** = Nano Banana 3; **NB2** = Nano Banana 2, 2.1; **NB2L** = Nano Banana 2 Lite; **NBPro** = Nano Banana Pro; **TTS** = Gemini 3.x Flash TTS, Flash-Lite TTS; **Live** = Gemini Live.

| Input type | H/N | A/C | 3.x | NB3 | NB2 | NB2L | NBPro | TTS | Live |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Text | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Code | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| Documents (PDFs or plain-text; also Office & OpenDocument for 4.x) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| Images | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes |
| Video | Yes | Yes | Yes | Yes | Yes | Yes | No | No | Yes |
| Audio | Yes | Yes | Yes | No | No | No | No | No | Yes |

| Output type | H/N | A/C | 3.x | NB3 | NB2 | NB2L | NBPro | TTS | Live |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Text | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes |
| Text (streaming) | Yes | Yes | Yes | No | No | No | No | No | Yes |
| Code | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| Structured output (like JSON) | Yes | Yes | Yes | No | No | No | No | No | No |
| Images | No | No | No | Yes | Yes | Yes | Yes | No | No |
| Video | No | No | No | No | No | No | No | No | No |
| Audio | No | No | No | No | No | No | No | Yes | Yes |

### Supported capabilities and features

"Image part" means *interleaved or as part of image*.

| Capability | H/N | A/C | 3.x | NB3 | NB2 | NB2L | NBPro | TTS | Live |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Thinking](./thinking.md) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Built-in (not configurable) |
| [Generate text](./generate-text.md) from text-only or multimodal inputs | Yes | Yes | Yes | Image part | Image part | Image part | Image part | No | Transcription of audio |
| [Generate images](./generate-images-gemini.md) | No | No | No | Yes | Yes | Yes | Yes | No | No |
| Edit images | No | No | No | Yes | Yes | Yes | Yes | No | No |
| Generate audio | No | No | No | No | No | No | No | Speech | Streamed audio |
| [Structured output](./generate-structured-output.md) (like JSON) | Yes | Yes | Yes | No | No | No | No | No | No |
| [Analyze documents](./analyze-documents.md) (PDFs or plain-text; text or image output) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| [Analyze images](./analyze-images.md) (text or image output) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| [Analyze video](./analyze-video.md) (text or image output) | Yes | Yes | Yes | Yes | Yes | Yes | No | No | Streamed video |
| [Analyze audio](./analyze-audio.md) | Yes | Yes | Yes | No | No | No | No | No | Streamed audio |
| [Multi-turn chat](./chat.md) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| [Bidirectional multimodal streaming](./live-api.md) | No | No | No | No | No | No | No | No | Yes |

| Tool | H/N | A/C | 3.x | NB3 | NB2 | NB2L | NBPro | TTS | Live |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Function calling](./function-calling.md) | Yes | Yes | Yes | No | No | No | No | No | Yes |
| [Code execution](./code-execution.md) | Yes | Yes | Yes | No | No | No | No | No | No |
| [URL context](./url-context.md) | Yes | Yes | Yes | No | No | No | No | No | No |
| [Grounding with Google Search](./grounding-google-search.md) | Yes | Yes | Yes | Yes | Yes | No | Yes | No | Yes |
| [Grounding with Google Maps](./grounding-google-maps.md) | Yes | Yes | Yes | No | No | No | No | No | No |

### Specifications and limitations

"Live docs" means the official page points to [Live API limits and specs](./live-api-limits-and-specs.md). Footnote numbers are explained under Notes.

| Property | H/N | A/C | 3.x | NB3 | NB2 | NB2L | NBPro | TTS | Live |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Input token limit (1) | 1,048,576 | 1,048,576 | 1,048,576 | 131,072 | 131,072 | 65,536 | 65,536 | 8,192 | Live docs |
| Output token limit (1) | 65,536 (2) | 32,768 non-streaming, 65,536 streaming (2) | 65,536 | 65,536 | 32,768 | 4,096 | 32,768 | 16,384 | Live docs |
| Max input PDF files (3) | 900 | 900 | 900 | 14 | 14 | 14 | 14 | --- | Live docs |
| Max pages per input PDF (3) | 900 | 900 | 900 | 14 | 14 | 14 | 14 | --- | Live docs |
| Max size per input PDF | 50 MB | 50 MB | 50 MB | 50 MB | 50 MB | 50 MB | 50 MB | --- | Live docs |
| Max *input* images | 1,000 | 1,000 | 1,000 | 14 | 14 | 14 | 14 | --- | Live docs |
| Max size per input base64-encoded image | 7 MB | 7 MB | 7 MB | 7 MB | 7 MB | 7 MB | 7 MB | --- | Live docs |
| Max *output* images | --- | --- | --- | Up to output token limit | Up to output token limit | Up to output token limit | Up to output token limit | --- | Live docs |
| Max input video files | 10 | 10 | 10 | Up to input token limit | Up to input token limit | Up to input token limit | --- | --- | Live docs |
| Max length of all input video (frames only) | \~60 min | \~60 min | \~60 min | \~25 min | \~25 min | \~12 min | --- | --- | Live docs |
| Max length of all input video (frames+audio) | \~45 min | \~45 min | \~45 min | --- | --- | --- | --- | --- | Live docs |
| Max input audio files | 1 | 1 | 1 | --- | --- | --- | --- | --- | Live docs |
| Max length of all input audio | \~8.4 hours | \~8.4 hours | \~8.4 hours | --- | --- | --- | --- | --- | Live docs |

### Versioning and naming patterns

| Stage | Description | Model name pattern |
| --- | --- | --- |
| Stable | Supported for production use from the release date. Typically released with a retirement date, after which the model is no longer accessible or supported. Most are available for 12 months after release (even if a replacement is released). On Agent Platform some have only [short-term availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#short-term-availability): shutdown as early as 45 days after a replacement is released | No suffix, for example `gemini-4-hydrogen`, `gemini-3.8-flash` |
| Preview | New capabilities, *not stable*, not recommended for production, more restrictive rate limits, may have billing requirements. Shut down within a few weeks or months after the associated stable version. On Agent Platform, *only* in the `global` location | `-preview` suffix, for example `gemini-3-pro-preview` |
| Experimental | New capabilities, *not stable*, not recommended for production, more restrictive rate limits; for gathering feedback. Shut down within a few weeks or months after the associated stable version. On Agent Platform, *only* in the `global` location | `-exp` plus release date `-MM-DD`, for example `gemini-2.5-pro-exp-03-25` (released March 25, 2025) |
| Shutdown (retired) | Past the shutdown date and permanently deactivated; a request using the name returns a 404 error | --- |

### Available model names: general-use

**B** = requires the pay-as-you-go Blaze plan regardless of provider. **S** = "short-term availability model" on Agent Platform.

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-helium` S (Dec 18, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-4-hydrogen` S (Nov 12, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-4-neon` B S (Nov 18, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-4-carbon` B S (Nov 10, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-4-argon` B (Oct 13, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.8-flash` (Sep 2, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.7-flash` S (Aug 13, 2026, Stable) | Requests routed to `gemini-3.8-flash`; replacement `gemini-3.8-flash` | Shutdown January 28, 2027; replacement `gemini-3.8-flash` |
| `gemini-3.6-flash` S (Jul 21, 2026, Stable) | No shutdown date announced; replacement `gemini-3.8-flash` | Shutdown November 19, 2026; replacement `gemini-3.8-flash` |
| `gemini-3.5-flash` (May 19, 2026, Stable) | Requests routed to `gemini-3.6-flash`; replacement `gemini-3.8-flash` | No shutdown date announced; replacement `gemini-3.8-flash` |
| `gemini-3.5-flash-lite` (Jul 21, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.1-flash-lite` (May 7, 2026, Stable) | No shutdown date announced; replacement `gemini-3.5-flash-lite` | No shutdown date announced; replacement `gemini-3.5-flash-lite` |
| `gemini-3.1-pro-preview` (Feb 19, 2026, **Preview**) | No shutdown date announced; replacement `gemini-4-hydrogen` | No shutdown date announced; replacement `gemini-4-hydrogen` |
| `gemini-2.5-pro` (Jun 17, 2025, Stable) | Requests routed to `gemini-3.8-flash` (starting December 1, 2026); replacement `gemini-3.8-flash` | Shutdown October 20, 2026; replacement `gemini-3.8-flash` |
| `gemini-2.5-flash` (Jun 17, 2025, Stable) | Requests routed to `gemini-3.5-flash-lite` (starting December 1, 2026); replacement `gemini-3.5-flash-lite` | Shutdown October 20, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.5-flash-lite` (Jul 22, 2025, Stable) | No shutdown date announced; replacement `gemini-3.5-flash-lite` | Shutdown October 20, 2026; replacement `gemini-3.5-flash-lite` |

### Available model names: image, TTS, and Live API

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-nano-banana-3` B S (Dec 8, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-nano-banana-2.1` B S (Oct 6, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.1-flash-image` B (May 28, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.1-flash-lite-image` B (Jun 30, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3-pro-image` B (May 28, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.8-flash-tts` (Sep 23, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.8-flash-lite-tts` (Sep 23, 2026, Stable) | No shutdown date announced | No shutdown date announced |
| `gemini-3.1-flash-tts-preview` (Jun 17, 2026, **Preview**) | Shutdown November 17, 2026; replacement `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` | Shutdown November 17, 2026; replacement `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` |
| `gemini-4-live` (Stable) | Released Dec 2, 2026; no shutdown date announced | **Not supported** |
| `gemini-3.8-live` (Stable) | Released Sep 15, 2026; no shutdown date announced | Released Sep 24, 2026; no shutdown date announced |

### Previous models: input and output

Column keys: **2.5** = Gemini 2.5 Pro, Flash, Flash-Lite; **2.5 Img** = Gemini 2.5 Flash Image; **2.0** = Gemini 2.0 Flash; **2.0 Lite** = Gemini 2.0 Flash-Lite; **Gen** = Imagen (generate); **Cap** = Imagen (capability).

| Input type | 2.5 | 2.5 Img | 2.0 | 2.0 Lite | Gen | Cap |
| --- | --- | --- | --- | --- | --- | --- |
| Text | Yes | Yes | Yes | Yes | Yes | Yes |
| Code | Yes | Yes | Yes | Yes | No | No |
| Documents (PDFs or plain-text) | Yes | Yes | Yes | Yes | No | No |
| Images | Yes | Yes | Yes | Yes | No | Yes |
| Video | Yes | No | Yes | Yes | No | No |
| Audio | Yes | No | Yes | Yes | No | No |
| Audio (streaming) | No | No | No | No | No | No |

| Output type | 2.5 | 2.5 Img | 2.0 | 2.0 Lite | Gen | Cap |
| --- | --- | --- | --- | --- | --- | --- |
| Text | Yes | Yes | Yes | Yes | No | No |
| Text (streaming) | Yes | No | Yes | Yes | No | No |
| Code | Yes | Yes | Yes | Yes | No | No |
| Structured output (like JSON) | Yes | No | Yes | Yes | No | No |
| Images | No | Yes | No | No | Yes | Yes |
| Video | No | No | No | No | No | No |
| Audio | No | No | No | No | No | No |
| Audio (streaming) | No | No | No | No | No | No |

### Previous models: capabilities and tools

| Capability | 2.5 | 2.5 Img | 2.0 | 2.0 Lite | Gen | Cap |
| --- | --- | --- | --- | --- | --- | --- |
| Thinking | Yes | No | No | No | No | No |
| Generate text from text-only or multimodal inputs | Yes | Image part | Yes | Yes | No | No |
| Generate images (Gemini or Imagen) | No | Yes | No | No | Yes | Yes |
| Edit images (Gemini or Imagen) | No | Yes | No | No | No | Yes |
| Generate audio | No | No | No | No | No | No |
| Structured output (like JSON) | Yes | No | Yes | Yes | No | No |
| Analyze documents (text or image output) | Yes | Yes | Yes | Yes | No | No |
| Analyze images (text or image output) | Yes | Yes | Yes | Yes | No | No |
| Analyze video (text or image output) | Yes | No | Yes | Yes | No | No |
| Analyze audio | Yes | No | Yes | Yes | No | No |
| Multi-turn chat | Yes | Yes | Yes | Yes | No | No |
| Bidirectional multimodal streaming | No | No | No | No | No | No |
| Function calling | Yes | No | Yes | Yes | No | No |
| Code execution | Yes | No | Yes | No | No | No |
| URL context | Yes | No | No | No | No | No |
| Grounding with Google Search | Yes | No | Yes | No | No | No |
| Grounding with Google Maps | Yes | No | Yes | No | No | No |
| [System instructions](./system-instructions.md) | Yes | Yes | Yes | Yes | No | No |
| [Count tokens](./count-tokens.md) | Yes | Yes | Yes | Yes | No | No |

### Previous models: specifications

| Property | 2.5 | 2.5 Img | 2.0 | 2.0 Lite | Gen | Cap |
| --- | --- | --- | --- | --- | --- | --- |
| Input token limit (1) | 1,048,576 | 32,768 | 1,048,576 | 1,048,576 | 480 | 480 |
| Output token limit (1) | 65,536 | 8,192 | 8,192 | 8,192 | --- | --- |
| Knowledge cutoff date | January 2025 | --- | June 2024 | June 2024 | --- | --- |
| Max input PDF files (3) | 3,000 | 3 | 3,000 | 3,000 | --- | --- |
| Max pages per input PDF (3) | 1,000 | 3 | 1,000 | 1,000 | --- | --- |
| Max size per input PDF | 50 MB | 50 MB | 50 MB | 50 MB | --- | --- |
| Max *input* images | 3,000 | 3 | 3,000 | 3,000 | --- | 4 |
| Max *output* images | --- | Up to output token limit | --- | --- | 4 | 4 |
| Max size per input base64-encoded image | 7 MB | 7 MB | 7 MB | 7 MB | --- | --- |
| Max input video files | 10 | --- | 10 | 10 | --- | --- |
| Max length of all input video (frames only) | \~60 min | --- | \~60 min | \~60 min | --- | --- |
| Max length of all input video (frames+audio) | \~45 min | --- | \~45 min | \~45 min | --- | --- |
| Max *input* audio files | 1 | --- | 1 | 1 | --- | --- |
| Max *output* audio files | --- | --- | --- | --- | --- | --- |
| Max length of all *input* audio | \~8.4 hours | --- | \~8.4 hours | \~8.4 hours | --- | --- |
| Max length of all *output* audio | --- | --- | --- | --- | --- | --- |

### Previous model names and shutdown dates

The official list also repeats the `gemini-3.7-flash`, `gemini-3.6-flash`, `gemini-3.5-flash`, `gemini-3.1-pro-preview`, `gemini-2.5-*`, and `gemini-3.1-flash-tts-preview` rows shown above. The remaining rows follow.

| Model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-2.0-flash-001` (Feb 5, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.0-flash` (Feb 10, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.0-flash-lite-001` (Feb 25, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.0-flash-lite` (Feb 25, 2025, Shutdown) | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` | Shutdown June 1, 2026; replacement `gemini-3.5-flash-lite` |
| `gemini-2.5-flash-image` (Oct 2, 2025, Shutdown) | Shutdown October 2, 2026; replacement `gemini-nano-banana-3` | Shutdown October 2, 2026; replacement `gemini-nano-banana-3` |
| `imagen-4.0-generate-001` (Aug 14, 2025, Shutdown) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-4.0-fast-generate-001` (Aug 14, 2025, Shutdown) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-4.0-ultra-generate-001` (Aug 14, 2025, Shutdown) | Shutdown June 30, 2026; replacement `gemini-3-pro-image` | Shutdown June 30, 2026; replacement `gemini-3-pro-image` |
| `imagen-3.0-capability-001` (Dec 10, 2024, Shutdown) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-3.0-generate-002` (Jan 23, 2025, Shutdown) | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-3.0-generate-001` (Jul 31, 2024, Shutdown) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |
| `imagen-3.0-fast-generate-001` (Jul 31, 2024, Shutdown) | Not supported | Shutdown June 30, 2026; replacement `gemini-nano-banana-3` |

| Live API model (released, stage) | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| `gemini-3.1-flash-live-preview` (Mar 26, 2026, **Preview**) | No shutdown date announced; replacement `gemini-3.8-live` | Not supported |
| `gemini-live-2.5-flash-native-audio` (Dec 12, 2025, Stable) | Not supported | Shutdown December 13, 2026; replacement `gemini-3.8-live` |
| `gemini-2.5-flash-native-audio-preview-12-2025` (Dec 12, 2025, **Preview**) | Shutdown March 31, 2027; replacement `gemini-3.8-live` | Not supported |
| `gemini-2.5-flash-native-audio-preview-09-2025` (Sep 18, 2025, **Preview**) | Shutdown March 31, 2027; replacement `gemini-3.8-live` | Not supported |
| `gemini-live-2.5-flash-preview-native-audio-09-2025` (Sep 18, 2025, Shutdown) | Not supported | Shutdown August 26, 2026; replacement `gemini-3.8-live` |
| `gemini-live-2.5-flash-preview` (Jun 17, 2025, Shutdown) | Shutdown December 9, 2025; replacement `gemini-3.8-live` | Shutdown December 9, 2025; replacement `gemini-3.8-live` |
| `gemini-2.0-flash-live-001` (Apr 9, 2025, Shutdown) | Shutdown December 9, 2025; replacement `gemini-3.8-live` | Shutdown December 9, 2025; replacement `gemini-3.8-live` |
| `gemini-2.0-flash-live-preview-04-09` (Apr 9, 2025, Shutdown) | Not supported | Shutdown December 9, 2025; replacement `gemini-3.8-live` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/models (retrieved 2026-12-23)
- (1) For all Gemini models a token is about 4 characters (100 tokens are about 60-80 English words); count tokens with [`countTokens`](./count-tokens.md).
- (2) For `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, and `gemini-4-carbon`, Firebase AI Logic **does not yet support long decode**.
- (3) PDFs are treated as images (one page is one image); the pages allowed in a request are limited to the number of images the model supports.
- **Not supported** with Firebase AI Logic: grounding with Google Image Search, fine tuning a model, embeddings generation, and semantic retrieval.
- **Important:** the total request size limit is **20 MB**. See [input file requirements](./input-file-requirements.md) for sending large files.
- Billing "Not required" refers to the model lists above; the Agent Platform Gemini API itself always requires billing (see [Pricing](./pricing.md)).
- The Gemini Developer API provides only global access; Agent Platform provides global access (recommended for most use cases) and specific locations, depending on the model. See [Locations](./locations.md).
- [Quotas](./quotas.md) and [pricing](./pricing.md) differ per model; pricing also depends on input and output.

### Version best practices

- In production apps, use the explicit model name of the most recent **stable** version. With a short-term availability model on Agent Platform it is even more critical to control the name with [Firebase Remote Config](./change-model-name-remotely.md) or [server prompt templates](./server-prompt-templates-get-started.md).
- Use preview and experimental versions **only during prototyping**.
- Do not use the `-latest` aliases, even in development: they are hot-swapped with every release (stable, preview, or experimental), and only breaking changes get a 2-week prior notification email.
- **Caution:** it is *strongly* recommended to use Remote Config or server prompt templates so that you can change the model name on demand without releasing a new app version.

### Shutdowns

- **Important:** several weeks before the shutdown date, projects with no prior usage of a model are blocked from starting to use it. When a stable version is released, its experimental and preview versions are usually shut down within a few days or weeks (not every one is listed).
- **Warning:** to avoid service disruption, keep your app updated with the latest models (for example `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, or `gemini-nano-banana-3`), and use Remote Config or server prompt templates.
- See the [deprecated and shutdown models FAQ](./faq-and-troubleshooting-2.md) for replacements and required code changes.
- Very old general-use models that are shut down: `gemini-1.0-pro`, `gemini-1.0-pro-001`, `gemini-1.0-pro-002`, `gemini-1.0-pro-vision`, `gemini-1.0-pro-vision-001`, `gemini-1.5-flash-001`, `gemini-1.5-flash`, `gemini-1.5-flash-002`, `gemini-1.5-pro-001`, `gemini-1.5-pro`, `gemini-1.5-pro-002`, `gemini-2.0-flash-lite`, `gemini-2.0-flash-lite-001`, `gemini-2.0-flash`, `gemini-2.0-flash-001`.
- Very old image-generating models that are shut down: `gemini-2.5-flash-image`, `imagen-3.0-fast-generate-001`, `imagen-3.0-generate-001`, `imagen-3.0-generate-002`, `imagen-3.0-capability-001`, `imagen-4.0-ultra-generate-001`, `imagen-4.0-fast-generate-001`, `imagen-4.0-generate-001`.
- Live API models that are shut down: `gemini-2.0-flash-live-preview-04-09`, `gemini-2.0-flash-live-001`, `gemini-live-2.5-flash-preview`, `gemini-live-2.5-flash-preview-native-audio-09-2025`.
- Older Live API models are still supported (see the previous-model tables), but the Live API documentation focuses on `gemini-4-live` (Gemini Developer API) and `gemini-3.8-live` (Agent Platform).

### Listing models programmatically

- Gemini Developer API: the [`models.list` endpoint](https://ai.google.dev/api/models#method:-models.list).
- Agent Platform: the [`publishers.models.list` endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list).
- The returned list includes all models of the provider, but Firebase AI Logic only supports the models on this page.

### Supported languages

These are the languages the models understand and respond in, not the locations for accessing a model.

- **General-use models** (Helium, 4 Hydrogen, 4 Neon, 4 Carbon, 4 Argon, 3.8 Flash, 3.5 Flash-Lite, and earlier 3.x) support over 100 languages: Afrikaans (`af`), Albanian (`sq`), Amharic (`am`), Arabic (`ar`), Armenian (`hy`), Assamese (`as`), Azerbaijani (`az`), Basque (`eu`), Belarusian (`be`), Bengali (`bn`), Bosnian (`bs`), Bulgarian (`bg`), Catalan (`ca`), Cebuano (`ceb`), Chinese simplified and traditional (`zh`), Corsican (`co`), Croatian (`hr`), Czech (`cs`), Danish (`da`), Dhivehi (`dv`), Dutch (`nl`), English (`en`), Esperanto (`eo`), Estonian (`et`), Filipino (Tagalog) (`fil`), Finnish (`fi`), French (`fr`), Frisian (`fy`), Galician (`gl`), Georgian (`ka`), German (`de`), Greek (`el`), Gujarati (`gu`), Haitian Creole (`ht`), Hausa (`ha`), Hawaiian (`haw`), Hebrew (`iw`), Hindi (`hi`), Hmong (`hmn`), Hungarian (`hu`), Icelandic (`is`), Igbo (`ig`), Indonesian (`id`), Irish (`ga`), Italian (`it`), Japanese (`ja`), Javanese (`jv`), Kannada (`kn`), Kazakh (`kk`), Khmer (`km`), Korean (`ko`), Krio (`kri`), Kurdish (`ku`), Kyrgyz (`ky`), Lao (`lo`), Latin (`la`), Latvian (`lv`), Lithuanian (`lt`), Luxembourgish (`lb`), Macedonian (`mk`), Malagasy (`mg`), Malay (`ms`), Malayalam (`ml`), Maltese (`mt`), Maori (`mi`), Marathi (`mr`), Meiteilon (Manipuri) (`mni-Mtei`), Mongolian (`mn`), Myanmar (Burmese) (`my`), Nepali (`ne`), Norwegian (`no`), Nyanja (Chichewa) (`ny`), Odia (Oriya) (`or`), Pashto (`ps`), Persian (`fa`), Polish (`pl`), Portuguese (`pt`), Punjabi (`pa`), Romanian (`ro`), Russian (`ru`), Samoan (`sm`), Scots Gaelic (`gd`), Serbian (`sr`), Sesotho (`st`), Shona (`sn`), Sindhi (`sd`), Sinhala (Sinhalese) (`si`), Slovak (`sk`), Slovenian (`sl`), Somali (`so`), Spanish (`es`), Sundanese (`su`), Swahili (`sw`), Swedish (`sv`), Tajik (`tg`), Tamil (`ta`), Telugu (`te`), Thai (`th`), Turkish (`tr`), Ukrainian (`uk`), Urdu (`ur`), Uyghur (`ug`), Uzbek (`uz`), Vietnamese (`vi`), Welsh (`cy`), Xhosa (`xh`), Yiddish (`yi`), Yoruba (`yo`), and Zulu (`zu`).
- **Nano Banana** models accept prompts in many languages but are optimized (prompts and text rendered in images) for `ar-EG`, `de-DE`, `EN`, `es-MX`, `fr-FR`, `hi-IN`, `id-ID`, `it-IT`, `ja-JP`, `ko-KR`, `pt-BR`, `ru-RU`, `uk-UA`, `vi-VN`, and `zh-CN`.
- **TTS:** Gemini 3.8 Flash TTS detects and generates speech in over 130 languages; Gemini 3.8 Flash-Lite TTS supports over 100. See [speech generation](./generate-speech.md).
- **Live API:** nearly 80 languages and dialects. See [limits and specs](./live-api-limits-and-specs.md).

## Related

- [Locations](./locations.md)
- [Pricing](./pricing.md)
- [Change the model name remotely](./change-model-name-remotely.md)
- [FAQ: model shutdowns](./faq-and-troubleshooting-2.md)
