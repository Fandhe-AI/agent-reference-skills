---
source: https://docs.grok.com/developers/model-capabilities/images/generation
---

# Image generation

Generate images from text prompts with Grok image models. The API supports batch generation of multiple images, and control over aspect ratio, resolution, and quality.

## Signature / Usage

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A collage of London landmarks in a stenciled street‑art style"
  }'
```

```python
import xai_sdk

client = xai_sdk.Client()

response = client.image.sample(
    prompt="A collage of London landmarks in a stenciled street‑art style",
    model="grok-imagine-image-2.0",
)

print(response.url)
```

Images are returned as URLs by default. URLs are temporary, so download or process promptly.

### Multiple images

Generate multiple images in a single request with the `n` parameter (`1`–`10`). On the REST API and OpenAI-compatible SDKs, `n` is optional and defaults to `1`. The xAI Python SDK uses `sample()` for a single image and `sample_batch(n=...)` for more than one — `n` is required on `sample_batch()`.

```python
import xai_sdk

client = xai_sdk.Client()

responses = client.image.sample_batch(
    prompt="A futuristic city skyline at night",
    model="grok-imagine-image-2.0",
    n=4,
)

for i, image in enumerate(responses):
    print(f"Variation {i + 1}: {image.url}")
```

### Aspect ratio

Control image dimensions with `aspect_ratio`. When omitted, the default is `auto`.

| Ratio | Use case |
|-------|----------|
| `1:1` | Social media, thumbnails |
| `16:9` / `9:16` | Widescreen, mobile, stories |
| `4:3` / `3:4` | Presentations, portraits |
| `3:2` / `2:3` | Photography |
| `2:1` / `1:2` | Banners, headers |
| `19.5:9` / `9:19.5` | Modern smartphone displays (iPhone) |
| `20:9` / `9:20` | Modern smartphone displays (Android) |
| `21:9` | Cinematic widescreen |
| `5:2` | Wide banners |
| `auto` | Model auto-selects the best ratio for the prompt |

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "Mountain landscape at sunrise",
    "aspect_ratio": "16:9"
  }'
```

### Resolution

```bash
curl -X POST https://api.x.ai/v1/images/generations \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $XAI_API_KEY" \
-d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "An astronaut performing EVA in LEO.",
    "resolution": "2k"
}'
```

### Quality

Allowed values are `low`, `medium`, and `auto`. When omitted, the default is `auto`, which lets the service choose the quality for each request. Auto currently uses `low` for image generation and `medium` for image editing. Images are billed at the quality they are served at (see the pricing page). The parameter is only supported for `grok-imagine-image-2.0`.

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A watercolor painting of a lighthouse at dawn",
    "quality": "low"
  }'
```

### Base64 output

When `response_format` is omitted, the default is `url`, which returns temporary hosted URLs. For embedding images directly without downloading, request base64:

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A serene Japanese garden",
    "response_format": "b64_json"
  }'
```

```python
import xai_sdk

client = xai_sdk.Client()

response = client.image.sample(
    prompt="A serene Japanese garden",
    model="grok-imagine-image-2.0",
    image_format="base64",
)

# Save to file
with open("garden.jpg", "wb") as f:
    f.write(response.image)
```

### Deferred generation

Image generation normally completes within the request. For long-running batches, or to avoid holding a connection open, set `deferred: true` on `/v1/images/generations` or `/v1/images/edits`. The request returns a `request_id` immediately; poll `GET /v1/images/{request_id}` for the result. Deferred requests support `response_format: "url"` only (the default). Results are stored alongside deferred chat completions and retained for 24 hours.

The poll response carries a `status`:

- `pending` (HTTP `202`): still generating
- `done` (HTTP `200`): `data` and `usage` are populated, in the same shape as a synchronous response
- `failed` (HTTP `200`): `error` holds a `code` and `message`

Adapted (not in the official docs): the polling URL is double-quoted so the shell does not parse `<` and `>` in `<request_id>` as redirections.

```bash
# Step 1: Start generation
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A serene Japanese garden",
    "deferred": true
  }'
# => {"request_id": "..."}

# Step 2: Poll for the result
curl "https://api.x.ai/v1/images/<request_id>" \
  -H "Authorization: Bearer $XAI_API_KEY"
# => 202 {"request_id": "...", "status": "pending"}
# => 200 {"request_id": "...", "status": "done", "data": [{"url": "...", "mime_type": "image/jpeg"}], "usage": {...}}
```

### Response details (xAI SDK)

Check whether the generated image passed content moderation:

```python
if response.respect_moderation:
    print(response.url)
else:
    print("Image filtered by moderation")
```

Get the actual model used (resolving any aliases):

```python
print(f"Model: {response.model}")
```

### Concurrent requests

For multiple images with **different prompts**, use `AsyncClient` with `asyncio.gather`. For multiple variations from the **same prompt**, use `sample_batch()` with `n`.

```python
import asyncio
import xai_sdk

async def generate_concurrently():
    client = xai_sdk.AsyncClient()

    # Each request uses a different prompt
    prompts = [
        "A futuristic city skyline at sunset",
        "A serene Japanese garden in winter",
        "An astronaut floating above Earth",
        "A medieval castle on a misty mountain",
    ]

    # Fire all requests concurrently
    tasks = [
        client.image.sample(
            prompt=prompt,
            model="grok-imagine-image-2.0",
        )
        for prompt in prompts
    ]

    results = await asyncio.gather(*tasks)

    for prompt, result in zip(prompts, results):
        print(f"{prompt}: {result.url}")

asyncio.run(generate_concurrently())
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| model | string | e.g. `grok-imagine-image-2.0` |
| prompt | string | Text prompt |
| n | integer | `1`–`10`; optional, defaults to `1` on REST and OpenAI-compatible SDKs |
| aspect_ratio | string | See table above; default `auto` |
| resolution | string | `1k` (default when omitted) or `2k` |
| quality | string | `low`, `medium`, `auto` (default); `grok-imagine-image-2.0` only |
| response_format | string | `url` (default) or `b64_json` |
| deferred | boolean | `true` returns a `request_id` to poll via `GET /v1/images/{request_id}`; `url` format only; results retained 24 hours |

## Notes

- Also available through the OpenAI SDK (`client.images.generate`, extra parameters via `extra_body` in Python) and the AI SDK (`xai.image(...)`, `aspectRatio`, `providerOptions.xai.resolution`); see the official page.
- Generated URLs are temporary; download promptly or use `b64_json`.
- xAI Grok API (`api.x.ai`), not Groq, and separate from the OpenAI Images API (openai-images-video) and Gemini image generation (google-gemini-api).
- Adapted from the official docs: the polling `curl` URL containing the `<request_id>` placeholder is double-quoted; unquoted, the shell parses `<` and `>` as redirections (input from a file named `request_id`, output to the next word).
- Source: https://docs.grok.com/developers/model-capabilities/images/generation (retrieved 2026-12-07)

## Related

- [Image editing](./image-editing.md)
- [Image prompting guide](./image-prompting-guide.md)
- [Video generation](./video-generation.md)
- [Files API outputs](./imagine-files-outputs.md)
