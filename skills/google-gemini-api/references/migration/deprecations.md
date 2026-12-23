---
source: https://aistudio.google.com/docs/deprecations
---

# Gemini deprecations

Known deprecation schedules for stable (GA) and preview models and managed agents in the Gemini API. A "deprecation" is the announcement that a model is no longer supported and will be "shut down" soon; after shutdown the endpoint is no longer available. Announcements are made on the Release notes page; the earliest shutdown dates are tracked here (docs fetched 2026-12-23).

## Signature / Usage

Adapted (not in the official docs): the official HTML tables are shown as Markdown rows (table columns and three sample rows).

```text
| Model | Release date | Shutdown date | Recommended replacement |
| `gemini-3.7-flash` | August 13, 2026 | N/A | `gemini-3.8-flash` (`gemini-3.7-flash` is no longer available in Google AI Studio; the endpoint is not shutting down and automatically routes API requests to `gemini-3.8-flash`) |
| `gemini-2.0-flash` | February 5, 2025 | June 1, 2026 | `gemini-3.6-flash` |
| `gemini-embedding-2-preview` | March 10, 2026 | November 6, 2026 | `gemini-embedding-2` (effective November 6, 2026, API requests to `gemini-embedding-2-preview` route to `gemini-embedding-2`) |
```

## Options / Props

Each table lists Model (or Agent), Release date, Shutdown date, Recommended replacement. Families, "Preview models" / "Deprecated models" subsections and row order follow the official page; "Deprecated models" holds models that are shut down or whose requests are now routed to a replacement. "No shutdown date announced" means none announced.

### Gemini 4 models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-helium` | December 18, 2026 | No shutdown date announced | |
| `gemini-4-live` | December 2, 2026 | No shutdown date announced | |
| `gemini-4-live-translate` | December 2, 2026 | No shutdown date announced | |
| `gemini-4-neon` | November 18, 2026 | No shutdown date announced | |
| `gemini-4-hydrogen` | November 12, 2026 | No shutdown date announced | |
| `gemini-4-carbon` | November 10, 2026 | No shutdown date announced | |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-4-argon` | October 13, 2026 | December 15, 2026 | `gemini-4-carbon` (`gemini-4-argon` is deprecated and is no longer available in Google AI Studio. Effective December 15, 2026, API requests to `gemini-4-argon` from existing projects automatically route to `gemini-4-carbon`. New projects cannot call `gemini-4-argon`. Use `gemini-4-neon` for faster responses.) |

### Gemini 3 models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-3.8-flash-tts` | September 22, 2026 | No shutdown date announced | |
| `gemini-3.8-flash-lite-tts` | September 22, 2026 | No shutdown date announced | |
| `gemini-3.8-live` | September 15, 2026 | No shutdown date announced | `gemini-live-1` |
| `gemini-3.8-live-extended-thinking` | September 15, 2026 | No shutdown date announced | `gemini-live-1` |
| `gemini-3.8-flash` | September 2, 2026 | No shutdown date announced | |
| `gemini-3.7-flash` | August 13, 2026 | N/A | `gemini-3.8-flash` (`gemini-3.7-flash` is no longer available in Google AI Studio; the endpoint is not shutting down and automatically routes API requests to `gemini-3.8-flash`) |
| `gemini-3.6-flash` | July 21, 2026 | No shutdown date announced | |
| `gemini-3.5-flash-lite` | July 21, 2026 | No shutdown date announced | |
| `gemini-3.5-flash` | May 19, 2026 | N/A | `gemini-3.6-flash` (`gemini-3.5-flash` is no longer available in Google AI Studio; the endpoint is not shutting down and automatically routes API requests to `gemini-3.6-flash`) |
| `gemini-3.1-flash-lite` | May 7, 2026 | May 7, 2027 | `gemini-3.5-flash-lite` |

#### Preview models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-3.1-flash-tts-preview` | February 26, 2026 | January 30, 2027 | `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` |
| `gemini-3.1-pro-preview` | February 19, 2026 | No shutdown date announced | |
| `gemini-3-flash-preview` | December 17, 2025 | No shutdown date announced | `gemini-3.6-flash` |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-3-pro-preview` | November 18, 2025 | March 9, 2026 | `gemini-3.1-pro-preview` |
| `gemini-3.1-flash-lite-preview` | March 3, 2026 | May 25, 2026 | `gemini-3.1-flash-lite` |

### Gemini 2.5 Pro models

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-2.5-pro` | June 17, 2025 | December 1, 2026 | `gemini-3.8-flash` (`gemini-2.5-pro` is deprecated and is no longer available in Google AI Studio. Effective December 1, 2026, the endpoint automatically routes API requests to `gemini-3.8-flash`.) |
| `gemini-2.5-computer-use-preview-10-2025` | October 7, 2025 | July 28, 2026 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-03-25` | March 3, 2025 | December 2, 2025 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-05-06` | May 6, 2025 | December 2, 2025 | `gemini-3.8-flash` |
| `gemini-2.5-pro-preview-06-05` | June 5, 2025 | December 2, 2025 | `gemini-3.8-flash` |

### Gemini 2.5 Flash models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-2.5-flash-lite` | July 22, 2025 | No shutdown date announced | |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-2.5-flash` | June 17, 2025 | December 1, 2026 | `gemini-3.5-flash-lite` (`gemini-2.5-flash` is deprecated and is no longer available in Google AI Studio. Effective December 1, 2026, the endpoint automatically routes API requests to `gemini-3.5-flash-lite`.) |
| `gemini-2.5-flash-lite-preview-09-2025` | September 25, 2025 | March 31, 2026 | `gemini-3.1-flash-lite` |
| `gemini-2.5-flash-preview-05-20` | May 20, 2025 | November 18, 2025 | `gemini-3.6-flash` |
| `gemini-2.5-flash-preview-09-2025` | September 25, 2025 | February 17, 2026 | `gemini-3.5-flash-lite` |

### Gemini 2.0 models

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-2.0-flash` | February 5, 2025 | June 1, 2026 | `gemini-3.6-flash` |
| `gemini-2.0-flash-001` | February 5, 2025 | June 1, 2026 | `gemini-3.6-flash` |
| `gemini-2.0-flash-lite` | February 25, 2025 | June 1, 2026 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-001` | February 25, 2025 | June 1, 2026 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-preview` | February 5, 2025 | December 9, 2025 | `gemini-3.1-flash-lite` |
| `gemini-2.0-flash-lite-preview-02-05` | February 5, 2025 | December 9, 2025 | `gemini-3.1-flash-lite` |

### Live API models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-live-1` | December 16, 2026 | No shutdown date announced | |
| `gemini-live-duplex-1` (`v1beta`) | December 16, 2026 | No shutdown date announced | |
| `gemini-transcribe-live-1` | December 10, 2026 | No shutdown date announced | |
| `gemini-4-live` | December 2, 2026 | No shutdown date announced | |
| `gemini-4-live-translate` | December 2, 2026 | No shutdown date announced | |
| `gemini-3.8-live` | September 15, 2026 | No shutdown date announced | `gemini-live-1` |
| `gemini-3.8-live-extended-thinking` | September 15, 2026 | No shutdown date announced | `gemini-live-1` |
| `gemini-3.5-transcribe-live` | August 2026 | No shutdown date announced | `gemini-transcribe-live-1` |

#### Preview and experimental models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-3.5-live-translate-preview` | June 2026 | No shutdown date announced | `gemini-4-live-translate` |
| `gemini-3.1-flash-live-preview` | March 11, 2026 | No shutdown date announced | `gemini-live-1` |
| `gemini-2.5-flash-native-audio-preview-12-2025` | December 12, 2025 | March 31, 2027 | `gemini-live-1` |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-live-2.5-flash-preview` | June 17, 2025 | December 9, 2025 | `gemini-4-live` |
| `gemini-2.0-flash-live-001` | April 9, 2025 | December 9, 2025 | `gemini-4-live` |

### Audio models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-transcribe-1` | December 10, 2026 | No shutdown date announced | |
| `gemini-3.5-transcribe` | August 2026 | No shutdown date announced | `gemini-transcribe-1` |

#### Preview models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-2.5-flash-preview-tts` | May 20, 2025 | January 30, 2027 | `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` |
| `gemini-2.5-pro-preview-tts` | May 20, 2025 | January 30, 2027 | `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` |

### Embedding models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-embedding-2` | April 22, 2026 | No shutdown date announced | |
| `gemini-embedding-001` | July 14, 2025 | May 14, 2028 | `gemini-embedding-2` |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-embedding-2-preview` | March 10, 2026 | November 6, 2026 | `gemini-embedding-2` (effective November 6, 2026, API requests to `gemini-embedding-2-preview` route to `gemini-embedding-2`) |
| `text-embedding-004` | April 9, 2024 | January 14, 2026 | `gemini-embedding-2` |
| `embedding-001` | April 9, 2024 | October 30, 2025 | `gemini-embedding-2` |
| `embedding-gecko-001` | | October 30, 2025 | `gemini-embedding-2` |
| `gemini-embedding-exp` | | October 30, 2025 | `gemini-embedding-2` |
| `gemini-embedding-exp-03-07` | | October 30, 2025 | `gemini-embedding-2` |

### Nano Banana models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-nano-banana-3` | December 8, 2026 | No shutdown date announced | |
| `gemini-nano-banana-2.1` | October 6, 2026 | No shutdown date announced | |
| `gemini-3.1-flash-lite-image` | June 30, 2026 | No shutdown date announced | |
| `gemini-3.1-flash-image` | May 28, 2026 | No shutdown date announced | `gemini-nano-banana-3` |
| `gemini-3-pro-image` | May 28, 2026 | No shutdown date announced | |
| `gemini-2.5-flash-image` | October 2, 2025 | March 15, 2027 | `gemini-3.1-flash-lite-image` |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-3.1-flash-image-preview` | February 26, 2026 | June 25, 2026 | `gemini-nano-banana-3` |
| `gemini-3-pro-image-preview` | November 20, 2025 | June 25, 2026 | `gemini-3-pro-image` |
| `gemini-2.5-flash-image-preview` | May 7, 2025 | January 15, 2026 | `gemini-nano-banana-3` |
| `gemini-2.0-flash-preview-image-generation` | May 7, 2025 | November 14, 2025 | `gemini-nano-banana-3` |

### Imagen models

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `imagen-4.0-generate-001` | June 24, 2025 | August 17, 2026 | `gemini-nano-banana-3` |
| `imagen-4.0-ultra-generate-001` | June 24, 2025 | August 17, 2026 | `gemini-nano-banana-3` |
| `imagen-4.0-fast-generate-001` | June 24, 2025 | August 17, 2026 | `gemini-nano-banana-3` |
| `imagen-4.0-generate-preview-06-06` | June 24, 2025 | February 17, 2026 | `gemini-nano-banana-3` |
| `imagen-4.0-ultra-generate-preview-06-06` | June 24, 2025 | February 17, 2026 | `gemini-nano-banana-3` |
| `imagen-3.0-generate-002` | February 6, 2025 | November 10, 2025 | `gemini-nano-banana-3` |

### Veo models

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `veo-3.1-lite-generate-preview` | March 31, 2026 | October 22, 2026 | `gemini-omni-1.2-flash` |
| `veo-3.1-generate-preview` | October 15, 2025 | October 22, 2026 | `gemini-omni-1.2-flash` |
| `veo-3.1-fast-generate-preview` | October 15, 2025 | October 22, 2026 | `gemini-omni-1.2-flash` |
| `veo-3.0-generate-001` | September 9, 2025 | June 30, 2026 | `gemini-omni-1.2-flash` or the GA models on the [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) |
| `veo-3.0-fast-generate-001` | September 9, 2025 | June 30, 2026 | `gemini-omni-1.2-flash` or the GA models on the [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) |
| `veo-2.0-generate-001` | April 9, 2025 | June 30, 2026 | `gemini-omni-1.2-flash` or the GA models on the [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) |
| `veo-3.0-generate-preview` | July 31, 2025 | November 12, 2025 | `gemini-omni-1.2-flash` |
| `veo-3.0-fast-generate-preview` | July 31, 2025 | November 12, 2025 | `gemini-omni-1.2-flash` |

### Gemini Omni Flash models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-omni-1.2-flash` | November 5, 2026 | No shutdown date announced | |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-omni-1.1-flash` | August 27, 2026 | December 10, 2026 | `gemini-omni-1.2-flash` (`gemini-omni-1.1-flash` is no longer available in Google AI Studio. Effective December 10, 2026, API requests to `gemini-omni-1.1-flash` route to `gemini-omni-1.2-flash`.) |
| `gemini-omni-flash-preview` | June 30, 2026 | October 22, 2026 | `gemini-omni-1.2-flash` |

### Genie models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| [`genie-4`](https://aistudio.google.com/docs/models/genie-4) | November 19, 2026 | No shutdown date announced | |

### Lyria models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| [`lyria-4`](https://aistudio.google.com/docs/models/lyria-4) | December 15, 2026 | No shutdown date announced | |
| `lyria-3.5` | September 3, 2026 | No shutdown date announced | |

#### Preview models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `lyria-3-clip-preview` | March 25, 2026 | No shutdown date announced | |
| `lyria-3-pro-preview` | March 25, 2026 | No shutdown date announced | `lyria-3.5` |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `lyria-realtime-exp` | May 20, 2025 | December 15, 2026 | None (`lyria-realtime-exp` and the [Live Music API](https://aistudio.google.com/api-reference/live-music) `BidiGenerateMusic` endpoint were shut down on December 15, 2026, with no automatic rerouting. For non-real-time music generation, see [`lyria-4`](https://aistudio.google.com/docs/models/lyria-4), [`lyria-3.5`](https://aistudio.google.com/docs/models/lyria-3.5), and [`lyria-3-clip-preview`](https://aistudio.google.com/docs/models/lyria-3-clip-preview).) |

### Robotics models

#### Preview models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-robotics-er-2-preview` | July 30, 2026 | No shutdown date announced | |
| `gemini-robotics-er-2-streaming-preview` | July 30, 2026 | No shutdown date announced | |

#### Deprecated models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `gemini-robotics-er-1.6-preview` | April 14, 2026 | August 31, 2026 | `gemini-robotics-er-2-preview` |
| `gemini-robotics-er-1.5-preview` | September 25, 2025 | April 30, 2026 | `gemini-robotics-er-2-preview` |

### Gemini Decision models

| Model | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| [`gemini-decision-2`](https://aistudio.google.com/docs/models/gemini-decision-2) | December 15, 2026 | No shutdown date announced | |
| [`gemini-decision-1`](https://aistudio.google.com/docs/models/gemini-decision-1) | November 11, 2026 | No shutdown date announced | |

### Managed agents

#### Preview agents

| Agent | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `antigravity-preview-09-2026` | September 17, 2026 | No shutdown date announced | |
| `deep-research-preview-04-2026` | April 21, 2026 | No shutdown date announced | |
| `deep-research-max-preview-04-2026` | April 21, 2026 | No shutdown date announced | |

#### Deprecated agents

| Agent | Release date | Shutdown date | Recommended replacement |
|---|---|---|---|
| `deep-research-pro-preview-12-2025` | December 11, 2025 | October 23, 2026 | `deep-research-preview-04-2026` |
| `antigravity-preview-05-2026` | May 19, 2026 | October 5, 2026 | `antigravity-preview-09-2026` |

## Notes

- Source: https://aistudio.google.com/docs/deprecations (fetched 2026-12-23; every table row compared with the official page).
- Adapted from the official page: the HTML tables are written as Markdown tables and site-relative links are absolute.
- Shutdown dates are the earliest possible dates; exact dates are communicated to users with advance notice. The page lists already-shutdown models and agents under "Deprecated models" and "Deprecated agents".
- Gemini 4 Argon: no longer selectable in Google AI Studio. Requests to `gemini-4-argon` from existing projects route to `gemini-4-carbon` at Gemini Carbon rates; new projects cannot call it.
- Gemini 2.5 Pro: requests to `gemini-2.5-pro` automatically route to `gemini-3.8-flash` and are billed at Gemini 3.8 Flash rates. Update the model string and review the breaking API changes in the Gemini 3.8 Flash migration guide.
- Gemini 2.5 Flash: requests to `gemini-2.5-flash` automatically route to `gemini-3.5-flash-lite` and are billed at Gemini 3.5 Flash-Lite rates. `gemini-2.5-flash-lite` is not deprecated and remains available through the API until further notice, but access requires prior Gemini 2.5 model usage.
- For both routed 2.5 models, Grounding with Google Search and Grounding with Google Maps switch from per-prompt to per-query billing, and one prompt can run several queries.
- Rows with "N/A" shutdown (`gemini-3.7-flash`, `gemini-3.5-flash`) keep working and are auto-routed to the replacement model.
- Live replacements differ by model: `gemini-3.8-live`, `gemini-3.8-live-extended-thinking`, `gemini-3.1-flash-live-preview` and `gemini-2.5-flash-native-audio-preview-12-2025` list `gemini-live-1`; `gemini-3.5-live-translate-preview` lists `gemini-4-live-translate`; the already-shutdown `gemini-live-2.5-flash-preview` and `gemini-2.0-flash-live-001` list `gemini-4-live`.
- Image replacements also differ: most older image models and all Imagen models list `gemini-nano-banana-3`, but `gemini-3-pro-image-preview` lists `gemini-3-pro-image` and `gemini-2.5-flash-image` lists `gemini-3.1-flash-lite-image`.
- The preview TTS models (`gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts`) shut down on January 30, 2027.

## Related

- [api-versions.md](./api-versions.md)
- [interactions-breaking-changes-may-2026.md](./interactions-breaking-changes-may-2026.md)
