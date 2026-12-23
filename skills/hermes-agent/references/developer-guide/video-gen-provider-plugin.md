# Video Generation Provider Plugins

Video-gen provider plugins register a backend that services every `video_generate` tool call. Built-in providers (xAI, FAL, OpenRouter, DeepInfra) ship as plugins; add or override by dropping a directory into `plugins/video_gen/<name>/`. Mirrors the image-gen plugin shape.

## Signature / Usage

```
plugins/video_gen/my-backend/
├── __init__.py      # VideoGenProvider subclass + register()
└── plugin.yaml      # Manifest with kind: backend
```

```python
import os

from agent.video_gen_provider import VideoGenProvider, error_response, success_response

class MyVideoGenProvider(VideoGenProvider):
    @property
    def name(self) -> str:
        return "my-backend"

    def is_available(self) -> bool:
        return bool(os.environ.get("MY_API_KEY"))

    def list_models(self):
        return [{"id": "fast", "display": "Fast", "speed": "~30s",
                 "strengths": "Cheapest tier", "price": "$0.05/s",
                 "modalities": ["text", "image"]}]

    def default_model(self):
        return "fast"

    def capabilities(self):
        return {
            "modalities": ["text", "image"],
            "aspect_ratios": ["16:9", "9:16"],
            "resolutions": ["720p", "1080p"],
            "min_duration": 1,
            "max_duration": 10,
            "supports_audio": False,
            "supports_negative_prompt": True,
            "max_reference_images": 0,
        }

    def generate(self, prompt: str, *, model=None, image_url=None, reference_image_urls=None,
                 duration=None, aspect_ratio: str = "16:9", resolution: str = "720p",
                 negative_prompt=None, audio=None, seed=None, **kwargs):
        # ROUTE: image_url presence picks the endpoint.
        modality_used = "image" if image_url else "text"
        return success_response(
            video="https://your-cdn/output.mp4", model=model or "fast", prompt=prompt,
            modality=modality_used, aspect_ratio=aspect_ratio,
            duration=duration or 5, provider=self.name,
        )

def register(ctx) -> None:
    ctx.register_video_gen_provider(MyVideoGenProvider())
```

```yaml
name: my-backend
version: 1.0.0
description: "My video generation backend"
author: Your Name
kind: backend
requires_env:
  - MY_API_KEY
```

## Options / Props

`video_generate` tool schema (providers ignore parameters they do not support):

| Parameter | What it does |
|-----------|--------------|
| `prompt` | Text instruction (required) |
| `image_url` | Set = image-to-video; omitted = text-to-video |
| `reference_image_urls` | Style/character references (provider-dependent) |
| `duration` | Seconds; provider clamps |
| `aspect_ratio` | `"16:9"`, `"9:16"`, `"1:1"`, ...; provider clamps |
| `resolution` | `"480p"` / `"540p"` / `"720p"` / `"1080p"`; provider clamps |
| `negative_prompt` | Content to avoid (Pixverse/Kling only) |
| `audio` | Native audio (Veo3 / Pixverse pricing tier) |
| `seed` | Reproducibility |

Response keys: success (`success`, `video` URL or absolute path, `model`, `prompt`, `modality` `"text"` / `"image"`, `aspect_ratio`, `duration`, `provider`, `extra`); error (`success`, `video` None, `error`, `error_type`, `model`, `prompt`, `aspect_ratio`, `provider`). Artifact helpers: `save_b64_video()` (writes under `$HERMES_HOME/cache/videos/`), `save_bytes_video()`.

## Notes

- Discovery: bundled `plugins/video_gen/<name>/`, user `~/.hermes/plugins/video_gen/<name>/` (opt-in via `plugins.enabled`), pip entry point `hermes_agent.plugins`. Active provider: `video_gen.provider`; `hermes tools` > Video Generation. No in-tree legacy backend.
- One tool, two modalities; edit and extend are intentionally out of scope.
- There is deliberately no `model` tool parameter: backend and model are user configuration. `generate()` still receives `model=` (the configured model). Model precedence (v1.0.8): a nonblank `video_gen.model` from `config.yaml`, else the provider's `default_model()`; a `model` in the agent's tool call is ignored. For FAL, `default_model()` keeps the first nonblank of `FAL_VIDEO_MODEL`, `video_gen.fal.model` and the built-in default family, and an unknown nonblank selection returns `invalid_model` without submitting a job.
- Always accept and ignore unknown `**kwargs` for forward compatibility. Use `success_response()` / `error_response()`; do not hand-roll the dict.
- Model families (FAL pattern): one catalog entry per family; pick `text_endpoint` vs `image_endpoint` inside `generate()` depending on `image_url`.
- The agent sees the active backend's `capabilities()` in the tool description, rebuilt when the user changes backend.
- Add a smoke test under `tests/plugins/video_gen/test_<name>_plugin.py` (xAI and FAL tests show the pattern).
- Local image paths never reach your `generate()`: the tool layer reads them through Hermes' guarded resolver and passes `data:image/...;base64,...` URLs (HTTPS URLs and existing `data:` URLs arrive unchanged). If your API caps the request body, return `"max_inline_image_chars": N` from `capabilities()` and the tool layer downscales inlined images until they fit N characters in total; without it, images are sent at full size.
- Source: https://hermesagent.com/docs/developer-guide/video-gen-provider-plugin (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)

### v1.0.8 additions

- New optional parameters, shown only when the model's `capabilities()` declares them: `end_image_url`, `camera_motion`, `reference_image_urls`, `reference_video_urls`, `reference_audio_urls` (`supports_end_image`, `camera_motions`, `max_reference_*`, `max_inline_image_chars`).
- Source video and driving audio: `video_url`, `source_request_id`, `audio_url`, declared with `video_input` / `audio_input` specs; `agent.video_gen_provider.check_media_request(caps, args)` validates a call.
- Reference lists on FAL route to the reference-to-video endpoint and cannot be combined with `image_url`, `end_image_url` or `camera_motion`; limits differ between direct `FAL_KEY` and the Nous managed route, and unsupported input is refused, not dropped.

## Related

- [Image Generation Provider Plugins](./image-gen-provider-plugin.md)
- [Build a Hermes Plugin](./plugins.md)
