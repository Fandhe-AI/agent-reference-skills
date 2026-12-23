---
source: https://aistudio.google.com/docs/models/gemini-nano-banana-3
---

# Nano Banana / Imagen / Veo / Omni model cards

Aggregated model cards for image generation (Nano Banana family, Imagen 4) and video generation (Gemini Omni Flash, Veo). One section per source page.

## Signature / Usage

The cards contain no API code. Model codes:

Adapted (not in the official docs): a list of the model codes in the tables below, including deprecated and shut down ones.

```text
gemini-nano-banana-3
gemini-nano-banana-2.1
gemini-3.1-flash-image
gemini-3.1-flash-lite-image
gemini-3-pro-image
gemini-2.5-flash-image
imagen-4.0-generate-001 imagen-4.0-ultra-generate-001 imagen-4.0-fast-generate-001
gemini-omni-1.2-flash gemini-omni-1.1-flash
veo-3.1-generate-preview veo-3.1-fast-generate-preview
veo-3.1-lite-generate-preview
veo-2.0-generate-001
```

## Options / Props

Image models (Nano Banana):

| Model code | Name | Inputs / Output | Input / output token limit | Status | Latest update |
| --- | --- | --- | --- | --- | --- |
| `gemini-nano-banana-3` | Nano Banana 3 | Text, Image, Video / Image and Text | 131,072 / 65,536 | Stable (GA on the paid tier December 8, 2026) | December 2026 |
| `gemini-nano-banana-2.1` | Nano Banana 2.1 | Text, Image, Video, PDF / Image and Text | 131,072 / 32,768 | Stable | October 2026 |
| `gemini-3.1-flash-image` | Nano Banana 2 | Text, Image, Video, PDF / Image and Text | 131,072 / 32,768 | Stable | February 2026 |
| `gemini-3.1-flash-lite-image` | Nano Banana 2 Lite | Text, Image, Video, PDF / Image and Text | 65,536 / 4,096 | Stable | June 2026 |
| `gemini-3-pro-image` | Nano Banana Pro | Image and Text / Image and Text | 65,536 / 32,768 | Stable | November 2025 |
| `gemini-2.5-flash-image` | Nano Banana | Image and Text / Image and Text | 65,536 / 32,768 | Stable; shuts down March 15, 2027 (`gemini-2.5-flash-image-preview` already shut down) | October 2025 |

All six cards: Image generation and Batch API Supported; Audio generation, Context caching, Code execution, File search, Function calling, Maps grounding, Live API, Structured outputs, URL context, Flex and Priority inference Not supported.

| Model code | Search grounding | Thinking |
| --- | --- | --- |
| `gemini-nano-banana-3` | Supported | Supported (`minimal`, `medium` default, `high`) |
| `gemini-nano-banana-2.1` | Supported | Supported (`minimal`, `medium` default, `high`) |
| `gemini-3.1-flash-image` | Supported | Supported |
| `gemini-3.1-flash-lite-image` | Not supported | Supported (minimal and high) |
| `gemini-3-pro-image` | Supported | Supported |
| `gemini-2.5-flash-image` | Not supported | Not supported |

Key updates from the cards (Nano Banana 3 is in Notes):

| Model | Key updates |
| --- | --- |
| Nano Banana 2.1 | `1K`, `2K`, `4K` output (default `1K`); fixed tiling artifacts on `1:4`, `4:1`, `1:8`, `8:1` at 2K/4K; multi-image fusion up to 14 reference images (4 characters, 10 objects); Grounding with Google Web and Image Search; Thinking levels `minimal`, `medium` (default), `high` |
| Nano Banana 2 | 0.5K, 2K and 4K, default 1K; Image Search Grounding (with Thinking on or off); new 1:4, 4:1, 1:8, 8:1 aspect ratios |
| Nano Banana 2 Lite | Sub-2 second end-to-end latency; 14 aspect ratios; `image_size` `1024px` (1K) only (2K and 4K unsupported); SynthID watermarking (always on) + C2PA |

Imagen and video models:

| Model code | Inputs / Output | Limits | Status | Latest update |
| --- | --- | --- | --- | --- |
| `imagen-4.0-generate-001`, `imagen-4.0-ultra-generate-001`, `imagen-4.0-fast-generate-001` | Text / Images | Input 480 tokens (text); output images 1 to 4 (Ultra/Standard/Fast) | Shut down August 17, 2026 (replacement `gemini-nano-banana-3`) | June 2025 |
| `gemini-omni-1.2-flash` | Text, Image, Video (up to 15s for editing and 10s lookback for extension) / Video with native Audio, Text | Input 131,072 / output 65,536 tokens; output video 3s-15s (360p/720p/1080p/4K, 24 FPS; 3s-10s for first and last frame interpolation and per-turn video extension up to 30s total) | Stable (GA 2026-11-05) | November 2026 |
| `gemini-omni-1.1-flash` | not on the current card | not on the current card | Deprecated; routes to `gemini-omni-1.2-flash` since December 10, 2026 | not on the current card |
| `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` | Text, Image / Video with audio | Text input 1,024 tokens; output video 1 | Shut down October 22, 2026 (replacement `gemini-omni-1.2-flash`) | January 2026 |
| `veo-3.1-lite-generate-preview` | Text, Image / Video with audio | Text input 1,024 tokens; output video 1 | Shut down October 22, 2026 (replacement `gemini-omni-1.2-flash`) | March 2026 |
| `veo-2.0-generate-001` | Text, image / Video | Image input any resolution and aspect ratio up to 20MB; output video up to 2 | Shut down June 30, 2026 | April 2025 |

## Notes

- Source: https://aistudio.google.com/docs/models/gemini-nano-banana-3 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-nano-banana-2.1 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-image (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-lite-image (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3-pro-image (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-2.5-flash-image (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-omni-flash (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/imagen (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/veo-3.1-generate-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/veo-3.1-lite-generate-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/veo-2.0-generate-001 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/deprecations (fetched 2026-12-23), for shutdown dates and replacements
- The model code list is Adapted: the cards have no such block.
- Image model replacements (deprecations page): `gemini-nano-banana-3` for Imagen 4, `gemini-3.1-flash-image`, `gemini-3.1-flash-image-preview` and `gemini-2.5-flash-image-preview`; `gemini-3-pro-image` for `gemini-3-pro-image-preview`; `gemini-3.1-flash-lite-image` for `gemini-2.5-flash-image`. `gemini-nano-banana-2.1` remains available; the Nano Banana 2.1 card points new projects that need alpha transparency, layer decomposition or object segmentation to Nano Banana 3.
- The Veo cards say to migrate to Gemini Omni Flash (`gemini-omni-1.2-flash`) or the GA models available through the Gemini Enterprise Agent Platform (Google Cloud side, out of scope for this skill). Veo 3.1 Lite Preview did not support 4K outputs or Extension.
- Gemini Omni Flash: fast, conversational video generation and editing through the Interactions API, with video extension, up to 4K output resolution and interpolation. `gemini-omni-flash-preview` is shut down. See `../media-generation/omni.md`.
- Gemini Omni 1.2 Flash GA (changelog November 5, 2026): up to 15-second video generation and conversational editing, improved character and subject consistency across up to 6 reference images, and $12.00 per 1M video output tokens. Since December 10, 2026, requests to `gemini-omni-1.1-flash` route to `gemini-omni-1.2-flash`.
- Distance: openai-images-video covers gpt-image and Sora, which are different products.
- Nano Banana 3 (`gemini-nano-banana-3`): GA on the paid tier on December 8, 2026 (changelog), Interactions API and `generateContent`. Key updates: native alpha transparency (`response_format.background` `"auto"` / `"opaque"` / `"transparent"` in the Interactions API, `imageConfig.background` in `generateContent`), layer decomposition into 3 to 6 full-canvas layers, object segmentation, promptable dense visual perception (instance segmentation, metric depth, 3D surface normals), direct upsampling to `2K` / `4K` / `8K` (`generation_config.image_config.task: "upscale"`; `imageConfig.task: "UPSCALE"`), layered SVG generation (`task: "svg_layering"`; `"SVG_LAYERING"` in `generateContent`), hard mask-based editing (`ImageMetadata` `reference_type` `base_image` / `mask`; `BASE_IMAGE` / `MASK` in `generateContent`), `1K` (default) to `8K` output, Google Web and Image Search grounding, and thinking levels `minimal`, `medium` (default), `high`. See `../media-generation/image-generation.md`.
- Genie 4 (interactive world model) is not covered here; see `../media-generation/genie.md`.

## Related

- [Models](./models-catalog.md)
- [TTS / native audio / Live / transcribe model cards](./audio-live-models.md)
- [Lyria model cards](./music-models.md)
