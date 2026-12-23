---
source: https://aistudio.google.com/docs/models/lyria-4
---

# Lyria model cards

Aggregated model cards for the Lyria 4, Lyria 3.5, and Lyria 3 (Pro / Clip) music generation models, and for Lyria RealTime, which was shut down on December 15, 2026. One table row per source page.

## Signature / Usage

Adapted (not in the official docs): the cards contain no code, so this lists the model codes they name.

```text
lyria-4
lyria-3.5
lyria-3-pro-preview
lyria-3-clip-preview
lyria-realtime-exp
```

## Options / Props

| Model code | Description (card) | Inputs / Output | Limits | Status | Latest update |
| --- | --- | --- | --- | --- | --- |
| `lyria-4` | Music generation and editing: 48 kHz stereo songs (roughly 45 seconds to 5 minutes) with a labeled song plan and lyrics; instrumental audio references; multi-turn song and single-stem editing | Text and Audio (purely instrumental uploads only; no vocal uploads or image inputs) / Audio (48 kHz stereo MP3 or WAV), Text (song plan and lyrics) | Input 1,048,576 / output 65,536 tokens | Stable (`v1beta` required) | December 2026 |
| `lyria-3.5` | Previous-generation model for full-length songs with complex structural coherence (multiple verses, choruses, bridges); 44.1 kHz stereo audio | Text and Image / Audio (MP3), Text (Lyrics) | Input token limit 131,072 | Stable | September 2026 |
| `lyria-3-pro-preview` | Previous-generation model for full-length songs with multiple verses, choruses, and bridges; 44.1 kHz stereo audio | Text and Image / Audio (MP3), Text (Lyrics) | Input token limit 131,072 | Preview | March 2026 |
| `lyria-3-clip-preview` | Short musical clips, loops, previews; 30-second 44.1 kHz stereo audio | Text and Image / Audio (MP3), Text (Lyrics) | Input token limit 131,072 | Preview | March 2026 |
| `lyria-realtime-exp` | Was an experimental model for real-time streaming music generation over WebSockets with weighted prompt steering; instrumental by default with an optional `VOCALIZATION` mode | Text (Weighted prompts) / Audio (Raw 16-bit PCM) | Sample rate 48kHz (Stereo); control latency maximum 2 seconds | Shut down December 15, 2026 | May 2025 |

Lyria 4 key features (card):

| Feature | Details |
| --- | --- |
| Output format | Default 192 kbps MP3; opt-in 48 kHz WAV |
| Audio references | Purely instrumental WAV or MP3, 3-second minimum, up to ~5 minutes uploaded, ~30-second style window |
| Multi-turn editing | `previous_interaction_id` (Interactions API) or `Part.thought_signature` (`generateContent`): extend, inpaint, cover, or edit lyrics |
| Stem edits | Isolate, add, remove, or swap one stem per call |
| Uploaded tracks | Direct editing of purely instrumental uploads without a prior turn |
| Provenance | SynthID audio watermarking and C2PA metadata on every output |

Prices (paid tier only, per request in USD):

| Model code | Price |
| --- | --- |
| `lyria-4` | $0.10 per song; each editing turn is billed, blocked requests aren't |
| `lyria-3.5` | $0.08 per song |
| `lyria-3-pro-preview` | $0.08 per song |
| `lyria-3-clip-preview` | $0.04 per song (30s) |

On the four non-realtime cards, audio / music generation is the only supported capability: caching, code execution, file search, function calling, Maps and Search grounding, image generation, Live API, structured outputs, thinking, and URL context are not supported, and neither are the Batch API, Flex inference, or Priority inference.

## Notes

- Source: https://aistudio.google.com/docs/models/lyria-4, https://aistudio.google.com/docs/models/lyria-3.5, https://aistudio.google.com/docs/models/lyria-3-pro-preview, https://aistudio.google.com/docs/models/lyria-3-clip-preview, https://aistudio.google.com/docs/models/lyria-realtime-exp (all fetched 2026-12-23).
- `lyria-4` is available on API version `v1beta` only. Recent Google Gen AI SDKs default to `v1`, so pin `v1beta` when creating the client to avoid `404` errors.
- For new full-length songs and editing the cards recommend Lyria 4; Lyria 3.5 is the option for image-to-music, because Lyria 4 does not accept image inputs.
- The `lyria-3-pro-preview` and `lyria-3-clip-preview` cards both list the two preview codes in their Model code and Versions rows.
- `lyria-3.5-pro-preview` and `lyria-3.5-clip-preview` had their own cards in earlier versions of the docs. On 2026-12-23 the first URL served the `lyria-3.5` card and the second returned 404, and neither ID is in the model catalog or the deprecations page, so they are not listed here.
- Lyria RealTime: the Live Music API (`BidiGenerateMusic` endpoint) supported only this model and was shut down with it. Sessions fail with WebSocket close errors, REST calls return HTTP `4xx`, requests are not rerouted, and the GenAI SDK `live.music.connect` methods are no longer available. There is no real-time replacement; for non-real-time generation use `lyria-4`, `lyria-3.5` or `lyria-3-clip-preview`.
- API surface: Lyria 4 supports the Interactions API and `generateContent`; see the music generation guides in this skill for usage.

## Related

- [Models](./models-catalog.md)
- [Nano Banana / Imagen / Veo / Omni model cards](./image-video-models.md)
- [Music generation](../media-generation/music-generation.md)
