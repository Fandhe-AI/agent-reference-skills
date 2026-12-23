---
source: https://opencode.ai/docs/console/models/#image-models
---

# Image, video, audio and embedding models

Console also serves image, video, embedding, transcription and speech models. They are not chat models, so OpenCode's `/models` picker does not list them; call them on their native API with a Console API key.

## Signature / Usage

### Image models

`gpt-image-2.5-sunburst`, `gemini-nano-banana-2.1`, `gemini-nano-banana-3`, `grok-imagine-image-2.0`, `minimax-h3-image`, and `seedream-5.5` generate and edit images. They aren't chat models, so they never appear in `/models`, and `opencode/<model-id>` doesn't select them. The models endpoint lists them with a `type` of `image`. Call them on their native API with a Console key, or let OpenCode's [`generate_image`](https://opencode.ai/docs/tools/#image-generate) tool use an image model by setting `experimental.image_generate.model`, for example `opencode/gpt-image-2.5-sunburst`.

```bash
curl https://opencode.ai/inference/openai/v1/images/generations \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2.5-sunburst",
    "prompt": "A mountain at sunrise",
    "size": "1024x1024"
  }'
```

Google takes its native `contents` and `generationConfig`, and xAI its native options such as `resolution` and `quality`. OpenAI Images and xAI Images also accept edits at `/images/edits`. See the [Images API](../api/images.md) for request and edit examples.

The `seedream-5.5` endpoint is `https://opencode.ai/inference/openrouter/api/v1/images`; a compatibility endpoint is also available at `https://opencode.ai/inference/openrouter/api/v1/images/generations`. It accepts up to 10 `input_references` for edits, returns PNG or JPEG, and supports RGBA transparency. Layer decomposition sets `provider.options.seed.layer_decomposition` to `true` and `layer_decomposition_options.max_images` to 2–16; a decomposition takes one reference and an opaque background, and `n` must be `1`. Watermarks are disabled and cannot be enabled.

The `minimax-h3-image` endpoint is `https://opencode.ai/inference/minimax/v1/images/generations`, with edits at `https://opencode.ai/inference/minimax/v1/images/edits`. It takes MiniMax's native fields such as `size` or `aspect_ratio` with `area`, returns `b64_json` or `url` rows per `response_format`, and streams with `stream: true` when `response_format` is `"url"`. Prompt enhancement is on by default for text-to-image and always on for edits; the enhanced prompt is in `revised_prompt`.

### Video models

`grok-imagine-video-1.5` and `grok-imagine-video-1.5-lite` generate videos on xAI's Grok Imagine API, and `minimax-h3-video`, `minimax-h3-highspeed`, and `minimax-h3-lite` generate videos on MiniMax's H3 video API. They aren't chat models. The models endpoint lists them with a `type` of `video`, and you call them on the native API with a Console key. The `@opencode/ai/providers/xai/videos` and `@opencode/ai/providers/minimax/videos` packages drive the create and poll from an application.

A create posts to `https://opencode.ai/inference/xai/v1/videos/generations` and answers a `request_id`. Poll `https://opencode.ai/inference/xai/v1/videos/<request_id>` for `status` and `progress`, and once the job is done, for `video.url` and `usage`. xAI offers no cancel for a running job, so a job finishes on its own. xAI retains these requests for 30 days, as [Privacy](./models-pricing.md#privacy) notes. See the [Videos API](https://opencode.ai/docs/console/api/videos/) for request and response examples.

A MiniMax H3 video create posts to `https://opencode.ai/inference/minimax/v2/video_generation` and answers a `task_id`. Poll `https://opencode.ai/inference/minimax/v2/query/video_generation/<task_id>` for `status`, and once the task succeeded, for `content.url` and `usage`. A `DELETE` to `https://opencode.ai/inference/minimax/v2/video_generation/<task_id>` cancels a queued task or deletes an ended record. The create requires `content`, `resolution`, and `duration`. `minimax-h3-video` takes `2K` or `768P`; `minimax-h3-highspeed` and `minimax-h3-lite` take `480P` or `768P` and support durations of 4 to 15 seconds. See the [Videos API](https://opencode.ai/docs/console/api/videos/) for request and response examples.

### Embedding models

`text-embedding-3-small`, `qwen3-embedding-8b`, and the other embedding models in the table above turn text into vectors. OpenCode doesn't use them for chat, so they never appear in `/models`, and the free tier doesn't include them. [Go](https://opencode.ai/docs/console/go/#embedding-models) includes some of them. Call them on OpenAI's Embeddings API with a Console key.

```bash
curl https://opencode.ai/inference/openai/v1/embeddings \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": ["hello world", "goodbye"]
  }'
```

- `input` takes a string or an array of strings. `data` returns one vector per input, in the same order.
- `dimensions` shortens the vectors on models that support it, such as `text-embedding-3-small`.
- `encoding_format: "base64"` returns the vectors base64-encoded instead of as floats.
- Each input must fit in the model's context window.
- The response reports `usage.cost` like any inference request. See [Cost](https://opencode.ai/docs/console/api/inference/#cost).

Vectors from different models aren't comparable, so embed your documents and your queries with the same model. A [connected provider](https://opencode.ai/docs/console/api/providers/#endpoints) serves its own embedding models at `/embeddings`.

### Transcription models

`gpt-transcribe`, `grok-voice-transcribe-2.0`, `gemini-transcribe-1`, `voxtral-mini-transcribe-3`, `voxtral-small-transcribe-3`, `whisper-large-v3`, and `whisper-large-v3-turbo` turn audio into text. They aren't chat models, so they never appear in `/models`, and the free tier and Go don't include them. The models endpoint lists them with a `type` of `transcription`.

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/audio/transcriptions" \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -F model=gpt-transcribe \
  -F file=@meeting.m4a
```

Most transcription models bill per minute of audio from the seconds the provider reports. `gemini-transcribe-1` bills input tokens and transcript output tokens instead. See the [Inference API](../api/inference.md#speech-to-text) for fields, streaming, and example responses.

### Speech models

`grok-voice-tts-1.0`, `sonic-3`, `kokoro-82m`, `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`, and `voxtral-tts-3` turn text into speech. They aren't chat models, so they never appear in `/models`, and the free tier and Go don't include them. The models endpoint lists them with a `type` of `speech`.

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/audio/speech" \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-voice-tts-1.0",
    "input": "Hello from Console",
    "voice": "eve"
  }' \
  --output speech.mp3
```

Most speech models bill the characters of `input`. Gemini's bill input text tokens and audio output tokens instead. See the [Inference API](../api/inference.md#text-to-speech) for fields, voices, formats, and example responses.

## Notes

- Source: https://opencode.ai/docs/console/models/#image-models (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23); sections `#image-models`, `#video-models`, `#embedding-models`, `#transcription-models` and `#speech-models`.
- "the table above" in the Embedding models section is verbatim from the source page, where the model table precedes it; here the models are listed in [Model pricing](./models-pricing.md) (Embedding pricing) and [model endpoints](./models-endpoints.md).
- Prices are in [Model pricing](./models-pricing.md) (Image, Video, Transcription, Speech and Embedding pricing).
- For layer decomposition the text above asks for an opaque background, while the [Images API](../api/images.md#decompose-a-seedream-image-into-layers) says to omit `background` because layer decomposition does not accept it. Both are as written in the source.
- All of these kinds appear in the [model endpoints](./models-endpoints.md) table with their native endpoints, and the models endpoint (`/inference/v1/models`) lists them by `type` (up to v2.5.1 the docs said image models never appear there). The vendor APIs themselves are covered by openai-api-core, google-gemini-api and xai-grok-api.
- Distinct from the OpenCode server HTTP API covered by opencode-build.

## Related

- [Model endpoints](./models-endpoints.md)
- [Model pricing](./models-pricing.md)
- [Go endpoints](./go-endpoints.md)
- [Inference API](../api/inference.md)
- [Images API](../api/images.md)
