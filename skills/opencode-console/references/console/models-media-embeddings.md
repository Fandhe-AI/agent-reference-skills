---
source: https://opencode.ai/docs/console/models/#endpoints
---

# Image, video and embedding models

Console also serves image, video and embedding models. They are not chat models, so OpenCode's `/models` picker does not list them; call them on their native API with a Console API key.

## Signature / Usage

### Image models

`gpt-image-2.5-sunburst`, `gemini-nano-banana-2.1`, and `grok-imagine-image-2.0` generate and edit images. They aren't chat models, so they never appear in `/models` or the models endpoint, and `opencode/<model-id>` doesn't select them. Call them on their native API with a Console key, or let OpenCode's [`generate_image`](https://opencode.ai/docs/tools/#image-generate) tool use an image model by setting `experimental.image_generate.model`, for example `opencode/gpt-image-2.5-sunburst`.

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

Google takes its native `contents` and `generationConfig`, and xAI its native options such as `resolution` and `quality`. OpenAI Images and xAI Images also accept edits at `/images/edits`.

### Video models

`grok-imagine-video-1.5` and `grok-imagine-video-1.5-lite` generate videos on xAI's Grok Imagine API. They aren't chat models. The models endpoint lists them with a `type` of `video`, and you call them on the native API with a Console key. The `@opencode/ai/providers/xai/videos` package drives the create and poll from an application.

A create posts to `https://opencode.ai/inference/xai/v1/videos/generations` and answers a `request_id`. Poll `https://opencode.ai/inference/xai/v1/videos/<request_id>` for `status` and `progress`, and once the job is done, for `video.url` and `usage`. xAI offers no cancel for a running job, so a job finishes on its own. xAI retains these requests for 30 days, as [Privacy](./models-pricing.md) notes.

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

## Notes

- Source: https://opencode.ai/docs/console/models/#endpoints (anomalyco/opencode tag v2.5.1, commit d98c6c1, retrieved 2026-12-10). The "Image models", "Video models" and "Embedding models" sections are H3 headings under "Endpoints"; their anchors were not measured, so `source` points at `#endpoints`.
- "the table above" in the Embedding models section is verbatim from the source page, where the model table precedes it; here the models are listed in [Model pricing](./models-pricing.md) (Embedding pricing) and [model endpoints](./models-endpoints.md).
- Prices are in [Model pricing](./models-pricing.md) (Image pricing, Video pricing, Embedding pricing).
- All three kinds appear in the [model endpoints](./models-endpoints.md) table with their native endpoints. Image models never appear in the models endpoint (`/inference/v1/models`), while video models are listed there with a `type` of `video`. The vendor APIs themselves are covered by openai-api-core, google-gemini-api and xai-grok-api.
- Distinct from the OpenCode server HTTP API covered by opencode-build.

## Related

- [Model endpoints](./models-endpoints.md)
- [Model pricing](./models-pricing.md)
- [Go endpoints](./go-endpoints.md)
- [Inference API](../api/inference.md)
