# Image Generation

Hermes generates images from text prompts via FAL.ai (models below) and other backends. The active model is chosen with `hermes tools` and persists in `config.yaml`. The same `image_generate` tool also edits images when the model supports it.

## Signature / Usage

```bash
hermes tools   # Image Generation -> pick backend and model
```

```yaml
image_gen:
  provider: fal                 # `nous` if you picked Nous Subscription
  model: fal-ai/flux-2/klein/9b
  max_parallel_requests: 4      # concurrent images in one tool-call batch
```

## Supported FAL Models

| Model | Speed | Strengths | Price |
|---|---|---|---|
| `fal-ai/flux-2/klein/9b` (default) | `<1s` | Fast, crisp text | $0.006/MP |
| `fal-ai/flux-2-pro` | ~6s | Studio photorealism | $0.03/MP |
| `fal-ai/z-image/turbo` | ~2s | Bilingual EN/CN, 6B params | $0.005/MP |
| `fal-ai/nano-banana-pro` | ~8s | Gemini 3 Pro, reasoning depth, text rendering | $0.15/image (1K) |
| `google/nano-banana-3` | ~20s | Gemini's newest image model, precise multi-image edits | ~$0.05/image (1K) |
| `openai/gpt-image-2` | ~20s | SOTA text rendering + CJK, photorealism; runs at `medium` quality | $0.04-0.06/image |
| `fal-ai/ideogram/v3` | ~5s | Best typography | $0.03-0.09/image |
| `fal-ai/recraft/v4/pro/text-to-image` | ~8s | Design, brand systems | $0.25/image |
| `fal-ai/qwen-image` | ~12s | LLM-based, complex text | $0.02/MP |
| `fal-ai/krea/v2/medium/text-to-image` | ~15-25s | Illustration, anime, painting | $0.030-0.035/image |
| `fal-ai/krea/v2/large/text-to-image` | ~25-60s | Photorealism, raw textured looks | $0.060-0.065/image |

Prices are FAL's at time of writing; check fal.ai for current numbers.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `image_gen.provider` | string | Single selection key: `nous` (managed Tool Gateway) or a vendor (`fal`, `openai`, `xai`, `krea`, `openrouter`, `meta-ai`) with your own key |
| `image_gen.model` | string | Model id for the provider |
| `image_gen.max_parallel_requests` | int | Default 4; clamped to at least 1 and the global tool-worker limit |
| `image_gen.openai.model` | string | e.g. `gpt-image-2.5-flare`; append `-low`/`-medium`/`-high`/`-xhigh`/`-max` for fixed quality |
| `image_gen.openai.base_url` / `key_env` / `provider` | string | Custom OpenAI-compatible endpoint; `provider` reuses a named `providers:` entry |
| `image_gen.openrouter.resolution` / `quality` / `output_format` | string | Per-request knobs for Image API models |
| `FAL_KEY` | env | FAL credential; ignored while `provider: nous` |
| `FAL_IMAGE_MODEL` | env | Fallback model before the default |
| `IMAGE_TOOLS_DEBUG=true` | env | Debug logs in `./logs/image_tools_debug_<session_id>.json` |

Tool inputs: `image_url` (primary source image to edit), `reference_image_urls` (extra references), `upscale` (opt-in), aspect ratio `landscape` / `square` / `portrait`.

## Notes

- `provider: fal` without `FAL_KEY` errors rather than silently rerouting; change providers via `hermes tools`, not by adding or removing keys. The legacy `use_gateway` boolean is still read as `nous` when true but never written.
- Nous Subscription is the only managed row; its picker spans the FAL catalog, native Krea 3 (`krea-3`), native Krea 2 (`krea-2-medium`, `krea-2-large`, `krea-2-medium-turbo`) and Nous Portal image models. Free tool-pool accounts see FAL models only; Krea and Portal models are paid-subscription, and so is `google/nano-banana-3` (the free tool pool does not cover it).
- Krea 3 selected: `image_url` is a picture to edit (up to 4 reference images in total; an edit keeps the picture's own framing) and `image_generate` offers `thinking` (`fast` or `high`) and `resolution` (`1K` or `2K`). Krea 2 selected: it offers `creativity` plus `intensity`, `complexity` and `movement` sliders (-100 to 100) instead.
- `openai/gpt-image-2` quality is pinned to `medium` on FAL. GPT Image 2 maps to 4:3 presets because its minimum pixel count is 655,360.
- GPT Image 2.6 on FAL (November 2026): `openai/gpt-image-2.6/flare/text-to-image` and `openai/gpt-image-2.6/sunburst/text-to-image` (listed under `hermes tools` -> Image Generation -> FAL.ai as GPT Image 2.6 Flare / Sunburst). Same as 2.5 in Hermes: reference images route to the matching `openai/gpt-image-2.6/<variant>/edit` endpoint (up to 16), quality is pinned to `medium`, token pricing matches 2.5; the 2.6 GIF/SVG output formats are not exposed (raster PNG only).
- GPT Image 2.5 on FAL: `openai/gpt-image-2.5/flare/text-to-image` and `openai/gpt-image-2.5/sunburst/text-to-image` (edit endpoints chosen automatically, up to 16 source images). The OpenAI (Codex auth) provider does not offer 2.5; use the direct OpenAI API provider or FAL.
- `google/nano-banana-3` is billed by tokens (prompt, thinking and output image), so Hermes pins `resolution: 1K`, `thinking_level: medium` and `limit_generations: true`; callers cannot override them. Pass `image_url` plus `reference_image_urls` to edit with up to 14 images in total (`google/nano-banana-3/edit`).
- v1.0.8: saved FAL selections of `fal-ai/gpt-image-1.5` (retired) and `fal-ai/gpt-image-2` (renamed) run on `openai/gpt-image-2` without a config change. On OpenRouter, `openai/gpt-image-1-mini` now selects `openai/gpt-image-2.5-flare`, which supports `background: transparent` on the Image API.
- Meta Model API: `image_gen.provider: meta-ai`, model `muse-image-1.0` (~10s, $0.01/image), key `MODEL_API_KEY` (aliases `META_API_KEY`, `META_MODEL_API_KEY`), base URL override `META_BASE_URL`; text-to-image only.
- OpenRouter lists its live Image API catalog (40+ ids) fetched from `GET /images/models` and `GET /models`.
- Editing backends: FAL edit-capable models (`flux-2/klein/9b`, `flux-2-pro`, `nano-banana-pro`, `nano-banana-3`, `gpt-image-2`, `ideogram/v3`, `qwen-image`, GPT Image 2.5), OpenAI (up to 16 references), xAI Grok Imagine (1 reference), Krea 3 (up to 4; instruction-following edit via `image_urls`, local files embedded in the request up to 3 MB in total), Krea 2 (up to 10; reference-guided generation via `image_style_references`), OpenAI Codex auth (up to 16; backend treats quality and size as advisory), OpenRouter. Text-only FAL models (`z-image/turbo`, `recraft`, `krea/*`) reject image inputs.
- Local files as FAL edit sources: on the Nous Tool Gateway (paid plans) a local image (and, for video generation, a local start or end frame) is uploaded to FAL's CDN before the job runs, and anyone with the returned link can open it until FAL deletes it 24 hours later. The upload is named neutrally (`image.png`), counts against the gateway's per-account daily limits, and is downscaled first when over 50 MB. To keep a file off the CDN, use your own `FAL_KEY` (images are then embedded in the request, downscaled to fit 3.5 MB in total) or pass a URL you host.
- Upscaling is opt-in per call (`upscale: true`): FAL uses Clarity Upscaler (2x, +$0.03/MP; creativity 0.35, resemblance 0.6, guidance 4, steps 18), Krea uses Krea Enhance; other backends return native resolution. If upscaling fails the original is returned and `upscaled: false` is reported. `video_generate` on FAL can chain SeedVR2 (2x, $0.001/MP).
- Resolution of the FAL model: `image_gen.model`, then `FAL_IMAGE_MODEL`, then `fal-ai/flux-2/klein/9b`. Returned URLs are temporary; Hermes materializes them to the local cache and delivers via `MEDIA:<url>`.
- Token-billed image models (OpenRouter, OpenAI `gpt-image`) are recorded in `session_model_usage` as task `image_generation`; per-image backends are not.
- Delivery: CLI prints markdown `![](url)`; Telegram photo with caption; Discord embed; Slack unfurl; WhatsApp media; others plain URL.
- Source: https://hermesagent.com/docs/user-guide/features/image-generation (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

## Related

- [Tool Gateway](./tool-gateway.md)
- [Vision](./vision.md)
- [Built-in Plugins](./built-in-plugins.md)
