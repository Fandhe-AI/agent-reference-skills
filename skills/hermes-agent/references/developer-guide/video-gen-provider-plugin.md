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
| `prompt` | Text instruction (required; use `""` when supplying a Kling storyboard) |
| `model_options` | Model-specific controls, advertised as a closed object by `capabilities()` |
| `image_url` | Set = image-to-video; omitted = text-to-video |
| `end_image_url` | Last frame of an image-to-video job (`supports_end_image`) |
| `camera_motion` | One camera-move preset from the model's enum (`camera_motions`) |
| `reference_image_urls` | Reference images, up to `max_reference_images` (at least `min_reference_images` when set) |
| `reference_video_urls` | Reference video clips, up to `max_reference_videos` |
| `reference_audio_urls` | Reference audio clips, up to `max_reference_audios` |
| `video_url` | Source clip to edit or extend: HTTPS URL, local file path, or the `video` of an earlier result (`video_input` spec) |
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
- One tool; the operation follows the media provided (v1.1.1): text-to-video, image-to-video, reference-to-video (reference lists guide identity, style, motion or sound without fixing the opening frame), edit or extend (`video_url` with `model_options.operation`; Seedance 2.5 / 2.6 use a reference clip and `model_options.task`; Muse Video 2 edits the first clip in `reference_video_urls`) and talking avatar (image plus speech track).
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
- v1.1.1: `ctx.register_video_gen_provider` is deprecated for new Python plugins; use `plugin.provider(...)` with `VideoGenProvider` (see the [Python SDK guide](./python-sdk-guide.md)). Existing plugins keep loading, and this page documents their API.
- v1.1.1 `capabilities()` keys: `"aspect_ratio_follows_input": True` (a start image sets the framing, or the model picks it beside a reference clip; `generate()` then gets no `aspect_ratio` when omitted), `"strict_duration": True` (refuse a non-whole or out-of-range `duration`) and `"strict_controls": True` (same for `audio`, `upscale`, `seed`, `aspect_ratio`, `resolution`, `negative_prompt`); repeat checks in `generate()` (`agent.video_gen_provider.whole_number(name, value)`).
- Source: https://hermesagent.com/docs/developer-guide/video-gen-provider-plugin (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Reference-to-video on FAL (v1.1.1)

Both direct FAL and Nous pass native reference fields to the selected endpoint. Managed access requires a price on the gateway; a published schema alone does not guarantee billing availability. Seedance 2.0 base references are direct-only because fal does not publish a price for that endpoint. Hermes never silently changes the selected tier.

| Family | Images / video clips / audio clips | Constraints |
|---|---|---|
| `seedance-2.5`, `seedance-2.6` | 30 / 10 / 10 | 50 files total; audio alone is allowed; reference video is billed alongside output |
| `seedance-2.0`, `seedance-2.0-mini`, `seedance-2.0-fast` | 9 / 3 / 3 | 12 total; audio needs an image or video |
| `wan-3.0`, `wan-3.0-prime` | 10 / 5 / 5 | |
| `wan-2.6` | 0 / 3 / 0 | At least one video; 5 or 10 s |
| `happy-wan`, `happy-wan-prime` | 50 / 10 / 10 | |
| `minimax-h3`, `minimax-h3-max`, `minimax-h3-max-turbo` | 9 / 3 / 3 | 12 total |
| `gemini-omni-flash` | 10 / 3 / 0 | |
| `muse-video-2` | 20 / 5 / 5 | Any kind works alone, including audio; clips at least 4 s each, 30 s combined |
| `kling-o3` | 7 / 0 / 0 | For character elements see below |
| `grok-imagine`, `grok-imagine-1.5` | 7 / 0 / 0 | At least one image; 480p or 720p |
| `happy-horse` | 9 / 0 / 0 | At least one image |
| `veo3.1` | 3 / 0 / 0 | 8 seconds only |
| `wan-2.7` | 3 / 3 / 0 | 3 total; 2–10 seconds |
| `flux-3` | 10 / 0 / 0 | One frame index per image, explicitly timed |

Use local files, data URLs or fetchable HTTPS URLs. Local files are staged together before upload; uploaded media can be accessible by link. Remote URLs pass through to the vendor. Media format, combined duration and size limits still apply. Do not combine ordinary references with a start frame, end frame or camera preset.

#### Swap a person or object in a clip (Seedance 2.5 and 2.6)

```json
{
  "prompt": "Replace the mug in @Video1 with the blue cup in @Image1. Keep the camera motion.",
  "reference_video_urls": ["desk.mp4"],
  "reference_image_urls": ["cup.png"],
  "resolution": "720p",
  "model_options": {"task": "editing", "return_last_frame": true}
}
```

`editing` follows the source framing and duration. Use `extension` to continue a clip, `reference` for visual guidance, or `auto` for model selection of the task. Ordinary reference clips are MP4/MOV, 1.8–30.2 s each, up to 200 MB each and 30.2 s combined. A single extension source may run up to 120 s; only the last 30.2 s guide generation. Both input and output video count toward the charge. Current limits and pricing: [2.5](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video/api), [2.6](https://fal.ai/models/bytedance/seedance-2.6/reference-to-video/api).

For Seedance 2.5 `draft` omit resolution or specify 480p. Seedance 2.6 runs at 720p, 1080p or 4k and has no drafts. It refuses a setting it cannot run as given (480p, 45 seconds, a seed without references) rather than adjusting it. Its `aspect_ratio` also takes `auto`; a start image always sets the framing, and with ordinary reference clips an omitted ratio means `auto`: the model decides, which may not match the clip. Omit duration for editing and aspect ratio for both editing and extension. `codec`, `output_format` and `bitrate_mode` select the encoding. When available, the result includes `last_frame_url`, `draft_id` and `seed`.

#### Edit, restyle or swap in a clip (Muse Video 2)

```json
{
  "prompt": "Replace the person in @Video1 with the woman in @Image1, speaking with the voice in @Audio1. Keep the camera move.",
  "reference_video_urls": ["street.mp4"],
  "reference_image_urls": ["woman.png"],
  "reference_audio_urls": ["voice.mp3"],
  "duration": 8
}
```

Put the clip to edit first. `@Image1`, `@Video1` and `@Audio1` number each list in order, and further clips act as references. There is no task switch: the prompt says what changes, and the same call covers object swaps, person swaps and style edits. Any `reference_video_urls` entry selects the video-to-video endpoint; images or audio without a clip select reference-to-video.

- **Length:** 4–30 whole seconds. When omitted, fal renders 5 seconds, not the source length.
- **Framing:** when `aspect_ratio` is omitted, fal uses the supported ratio closest to the start image or first clip. Without either it is 16:9.
- **Output:** 720p with generated audio, always. There is no seed, negative prompt, end frame or audio switch. Hermes refuses these, and out-of-range values, instead of adjusting them.
- **Audio references:** the first 30 seconds of each are used.
- **Price:** $0.08 per output second, plus $0.08 per second of every input clip. [Current limits and pricing](https://fal.ai/models/meta/muse-video-2/video-to-video/api).

Hermes does not measure clip length, so fal reports clips that are too short or too long.

#### Reuse a character and direct the shots (Kling O3)

```json
{
  "prompt": "",
  "reference_image_urls": ["front.png", "profile.png", "harbour.png"],
  "model_options": {
    "elements": [{"frontal_image": 0, "reference_images": [1]}],
    "multi_prompt": [
      {"prompt": "@Element1 steps onto the pier in @Image1", "duration": 3},
      {"prompt": "Close up as @Element1 looks up", "duration": 4}
    ]
  }
}
```

Direct FAL uploads original character views to fal storage when the batch exceeds the inline limit, rather than shrinking them below the required dimensions. On plans without uploads, use smaller files or HTTPS links.

Indices start at zero in the input lists; prompt tags start at one. Unused O3 images become the style list, so `@Image1` above means `harbour.png`. Each character takes a front view plus 1–3 additional views or a video index (`{"video": 0}`); only one video element is allowed. Voice IDs are tied to the direct FAL account. Kling 3.0 Standard, Pro and 4K require `image_url` for elements and do not accept leftover style images. Turbo models take storyboards but not elements. Kling 4.5 Preview takes start and end frames, not elements or shot lists.

#### Time keyframes (FLUX 3)

For a five-second clip set `duration: 5`, `reference_image_urls: ["start.png", "middle.png", "end.png"]` and `model_options: {"frame_indices": [0, 60, 120]}`. Positions must be distinct and within `0` through `duration × 24`.

### Source video and driving audio (v1.0.8, updated in v1.1.1)

`video_url` and `audio_url` are opt-in per model. For an existing clip use `video_url` with `model_options: {"operation": "edit"}` or `{"operation": "extend"}` (a single available operation is implied). Both: Grok Imagine and 1.5, FLUX 3, Happy Wan and Prime, LTX 2.3 (22B). Edit only: Kling O3, Wan 2.7, Gemini Omni Flash, Happy Horse, Luma Ray 3.2. Extend only: MiniMax H3 Max and Max Turbo, PixVerse v6, Veo 3.1 (Veo clip only). Motion transfer (Kling 3.0 Standard/Pro, 2.6 Pro): movement clip as `video_url`, one subject in `reference_image_urls`, `model_options: {"operation": "motion", "character_orientation": "video"}` (or `image`, up to 10 s; `video` up to 30 s). Declare a spec in `capabilities()` and the tool advertises the input for that model only:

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
