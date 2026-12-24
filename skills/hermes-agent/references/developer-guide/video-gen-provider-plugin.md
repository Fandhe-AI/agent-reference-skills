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

`video_generate` tool schema (optional parameters appear only when the configured model's `capabilities()` declares them):

| Parameter | What it does |
|-----------|--------------|
| `prompt` | Text instruction (required) |
| `image_url` | Set = image-to-video; omitted = text-to-video |
| `end_image_url` | Last frame of an image-to-video job (`supports_end_image`) |
| `camera_motion` | One camera-move preset from the model's enum (`camera_motions`) |
| `reference_image_urls` | Reference images, up to `max_reference_images` (at least `min_reference_images` when set) |
| `reference_video_urls` | Reference video clips, up to `max_reference_videos` |
| `reference_audio_urls` | Reference audio clips, up to `max_reference_audios` |
| `video_url` | Source clip to edit: HTTPS URL, local file path, or the `video` of an earlier result (`video_input` spec) |
| `source_request_id` | The `request_id` of the earlier result whose `video` is passed as `video_url` |
| `audio_url` | Speech that drives a talking avatar, together with `image_url`, the face (`audio_input` spec) |
| `duration` | Seconds; provider clamps |
| `aspect_ratio` | `"16:9"`, `"9:16"`, `"1:1"`, ...; provider clamps |
| `resolution` | `"480p"` / `"540p"` / `"720p"` / `"1080p"`; provider clamps |
| `negative_prompt` | Content to avoid (Pixverse/Kling only) |
| `audio` | Native audio (Veo3 / Pixverse pricing tier) |
| `seed` | Reproducibility |

Response keys: success (`success`, `video` URL or absolute path, `model`, `prompt`, `modality` `"text"` / `"image"`, `aspect_ratio`, `duration`, `provider`, `extra`); error (`success`, `video` None, `error`, `error_type`, `model`, `prompt`, `aspect_ratio`, `provider`). Artifact helpers: `save_b64_video()` (the official page says it writes under `$HERMES_HOME/cache/videos/`; the v1.0.8 code writes under `$HERMES_HOME/cache/generated/videos/`), `save_bytes_video()`.

## Notes

- Discovery: bundled `plugins/video_gen/<name>/`, user `~/.hermes/plugins/video_gen/<name>/` (opt-in via `plugins.enabled`), pip entry point `hermes_agent.plugins`. Active provider: `video_gen.provider`; `hermes tools` > Video Generation. No in-tree legacy backend.
- One tool, two base modalities (text-to-video, image-to-video). Clip editing and talking avatars are per-model opt-ins through `video_url` / `audio_url` (below), although the official page's introduction still calls edit and extend out of scope.
- There is deliberately no `model` tool parameter: backend and model are user configuration. `generate()` still receives `model=` (the configured model). Model precedence: a nonblank `video_gen.model` from `config.yaml`, else the active provider's `default_model()`; a `model` in the agent's tool call is ignored. For FAL, `default_model()` keeps the first nonblank of `FAL_VIDEO_MODEL`, `video_gen.fal.model` and the built-in default family; the FAL provider ranks an explicit `generate(model=...)`, then `video_gen.model`, then `FAL_VIDEO_MODEL`, then `video_gen.fal.model`.
- A FAL selection resolves only when it is, tried in this order: a family ID (`seedance-2.0-mini`); a declared endpoint (`bytedance/seedance-2.0/mini/text-to-video`); `<vendor>/<family ID>` (`lightricks/ltx-2.5`); or an endpoint stem without its modality leaf (`bytedance/seedance-2.0/mini`) that exactly one family owns (a stem shared by two tiers is refused). Trailing slashes are ignored. An unknown nonblank selection returns `invalid_model`, naming the requested value and known families, without submitting a job; it never falls through to another family.
- Always accept and ignore unknown `**kwargs` for forward compatibility. `video_generate` refuses an input the configured model does not advertise, or a list longer than its limit, before calling `generate()`; a provider that still receives an input it cannot honor returns an error instead of dropping it. Use `success_response()` / `error_response()`; do not hand-roll the dict.
- Model families (FAL pattern): one catalog entry per family; pick `text_endpoint` vs `image_endpoint` inside `generate()` depending on `image_url`.
- The agent sees the active backend's `capabilities()` in the tool description, rebuilt when the user changes backend.
- Add a smoke test under `tests/plugins/video_gen/test_<name>_plugin.py` (xAI and FAL tests show the pattern).
- By default, local image paths never reach your `generate()`: the tool layer reads them through Hermes' guarded resolver and passes `data:image/...;base64,...` URLs (HTTPS URLs and existing `data:` URLs arrive unchanged). If your API caps the request body, return `"max_inline_image_chars": N` from `capabilities()` and the tool layer downscales inlined images until they fit N characters in total; without it, images are sent at full size. A provider that handles local files itself returns `"accepts_local_image_paths": True` and receives the paths unchanged. Callers that use the provider directly, such as the media studio, may pass local paths too.
- Reference videos and audio reach `generate()` as given (HTTPS URL, `data:` URL or a local path, which the tool layer confines under a sandboxed terminal backend), so a provider advertising them resolves local files itself. Local `video_url` / `audio_url` paths also reach `generate()` as paths; upload them with the helpers below.
- FAL upload helpers: `tools.fal_media_inputs.prepare_media_input(value, kind="image"|"video"|"audio", managed=..., task_id=...)` type-checks the content and names uploads neutrally; `prepare_media_batch([(value, kind), ...], managed=...)` validates every input, of any mix of kinds, before uploading any. Uploads through the Nous tool gateway are public to anyone with the link for 24 hours.
- Repeat `supports_end_image`, `camera_motions` and the `max_reference_*` keys (0 or absent = not taken) per model in `list_models()` entries when support differs by model.
- Source: https://hermesagent.com/docs/developer-guide/video-gen-provider-plugin (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Reference-to-video on FAL (new in v1.0.8)

Passing any reference list routes the FAL job to the family's reference-to-video endpoint. It cannot be combined with `image_url`, `end_image_url` or `camera_motion`. Direct `FAL_KEY` calls get fal's published limits; the Nous managed route takes only what its gateway admits for that endpoint and never takes reference video. Counts are from fal's live schemas (December 2026).

| Family | Direct FAL: images / videos / audio | Nous managed route |
|---|---|---|
| `wan-3.0`, `wan-3.0-prime` | 10 / 5 / 5 | 10 images |
| `wan-2.6` | 0 / 3 / 0 (at least 1 video; 5 or 10 s) | not yet |
| `happy-wan`, `happy-wan-prime` | 50 / 10 / 10 | 50 images, 10 audio clips (owned PCM WAV, see below) |
| `minimax-h3` | 9 / 3 / 3 (12 files in all) | 9 images |
| `minimax-h3-max`, `minimax-h3-max-turbo` | 9 / 3 / 3 (12 files in all) | not yet |
| `gemini-omni-flash` | 10 / 3 / 0 | 10 images |
| `kling-o3` | 7 / 0 / 0 | 7 images |
| `grok-imagine` | 7 / 0 / 0 (at least 1 image; 480p or 720p; 1-10 s) | 7 images (at least 1) |
| `grok-imagine-1.5` | 7 / 0 / 0 (at least 1 image; 480p or 720p) | behind `grok_15_reference_billing` |
| `happy-horse` | 9 / 0 / 0 (at least 1 image) | 9 images (at least 1) |
| `seedance-2.0`, `seedance-2.0-mini`, `seedance-2.0-fast` | 9 / 3 / 3 (12 files; audio needs an image or video) | not yet |
| `seedance-2.5` | 30 / 10 / 10 (50 files in all) | not yet |

"Not yet" means the managed gateway has no rule for that endpoint, so the route refuses the request. A reference kind outside these limits is refused with the reason, never dropped; blank or non-string list entries, and a blank `end_image_url` or `camera_motion`, are refused too. Local files and `data:` URLs are uploaded first, after every file has been read and checked.

Managed rollout switches (`MANAGED_ROLLOUT` in `plugins/video_gen/fal/references.py`): while a switch is off, the managed route does not advertise the input, and a caller that passes it gets an error saying a direct `FAL_KEY` runs it today. Direct FAL is unaffected. Turn a switch on only after the gateway change is live in production.

| Switch | State | Unlocks on the managed route | Rules |
|---|---|---|---|
| `happy_wan_reference_audio` | on (gateway live) | `reference_audio_urls` on `happy-wan` / `happy-wan-prime` (up to 10 clips) | Local files or `data:` URLs only (the gateway takes only audio uploaded through it), each a 16-bit PCM WAV (mono or stereo; 16, 22.05, 24, 32, 44.1 or 48 kHz) of 2-45 s and at most 15 MB, 45 s in all, and an explicit `duration`. Each clip uses two uploads from the daily upload allowance (yours plus the gateway's canonical copy). Convert with `ffmpeg -i in.mp3 -ac 2 -ar 44100 -c:a pcm_s16le -map_metadata -1 out.wav`. |
| `kling_45_end_frame` | on (gateway live) | `end_image_url` on `kling-v4.5-preview` | Needs `image_url` too. An omitted `duration` sends 10 s. |
| `grok_15_reference_billing` | off (no price row yet) | reference images on `grok-imagine-1.5` | Same limits as direct FAL. |

### Source video and driving audio (new in v1.0.8)

`video_url` and `audio_url` are opt-in per model. Declare a spec in `capabilities()` and the tool advertises the input for that model only:

```python
"video_input": {"operation": "edit", "params": ["resolution"], "resolutions": ["auto", "480p", "720p"],
                "note": "edit a clip: pass `video_url` ..."},
"audio_input": {"operation": "avatar", "params": ["resolution", "duration", "seed"], "resolutions": ["480p", "720p"],
                "requires_image": True, "note": "talking avatar: ..."},
```

`params` lists the optional arguments the operation honors; `resolutions`, `min_duration` / `max_duration` and `default_resolution` bound them. `agent.video_gen_provider.check_media_request(caps, args)` returns `(normalized, error)` and refuses blank or non-string media, mixing with references, end frames or camera moves, params outside the spec, and out-of-range numbers. `video_generate` runs it before anything is read or uploaded; run it in `generate()` too so direct callers get the same refusals. `generate()` receives the validated `video_url` / `audio_url` / `source_request_id` / `resolution` / `duration` / `seed` and no text-path defaults. Return the id of the job that produced `video` as `request_id` in `extra`, and `duration_seconds` only when the length is known.

## Related

- [Image Generation Provider Plugins](./image-gen-provider-plugin.md)
- [Build a Hermes Plugin](./plugins.md)
