---
source: https://docs.grok.com/developers/rest-api-reference/inference/videos
---

# POST /v1/videos/generations

Generate a video from a text prompt and optionally an image. This is an asynchronous operation that returns a request_id for polling.

## Signature / Usage

```
POST /v1/videos/generations
```

```bash
curl -s https://api.x.ai/v1/videos/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A serene lake at sunrise with mist rolling over the water"
  }'
```

Response example:

```json
{
  "request_id": "a3d1008e-4544-40d4-d075-11527e794e4a"
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `aspect_ratio` | "1:1" \| "16:9" \| "9:16" \| "4:3" \| "3:4" \| "3:2" \| "2:3" \| "21:9" \| "5:2" | — | — |
| `duration` | integer \| null | — | Video duration in seconds. Range: [1, 15]. Default: 8. Also accepts `seconds` for OpenAI API compatibility. Accepts both number (8) and string ("8") values. |
| `image` | object | — | — |
| `image.file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be an image (JPEG, PNG, or WebP) and fully uploaded. |
| `image.url` | string | — | Public URL or base64-encoded data URL of the image (JPEG, PNG, or WebP). Also accepts `image_url` for compatibility. Required when `file_id` is not set. |
| `keyframes` | array\<object> | — | Optional mid-video keyframe anchors, strictly between the endpoint pins (`image` as the first frame, `last_frame` as the last). Each entry pins an image to appear literally at its timestamp. Only supported by select video models; at most 4 entries. |
| `keyframes[].image` | object | required | Image input for generation and editing requests. Accepts a public URL, a base64-encoded data URL, or a file_id from the xAI Files API. |
| `keyframes[].image.file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be an image (JPEG, PNG, or WebP) and fully uploaded. |
| `keyframes[].image.url` | string | — | Public URL or base64-encoded data URL of the image (JPEG, PNG, or WebP). Also accepts `image_url` for compatibility. Required when `file_id` is not set. |
| `keyframes[].timestamp_s` | number | required | Anchor time in seconds, strictly inside the clip (0 < t < duration). |
| `model` | string \| null | — | Model to be used. |
| `output` | object | — | — |
| `output.upload_url` | string | required | Signed URL to upload the generated video via HTTP PUT, e.g. an S3 / GCS presigned URL or an Azure Blob SAS URL. The PUT sends `Content-Type: video/mp4`, plus `x-ms-blob-type: BlockBlob` for Azure Blob Storage hosts. |
| `prompt` | string | — | Prompt for video generation. Required for text-to-video (T2V) and reference-to-video (R2V). Optional for image-to-video (I2V) — when omitted, the model generates a video from the image alone. |
| `reference_audios` | array\<object> | — | Optional reference audio clips (voice identity) for reference-to-video generation. Each entry supplies a clip via `url` or selects a voice via `voice_id`; caller-supplied clips must be at most 15 seconds long. Only supported by select video models; at most 3 entries. May be provided without `reference_images` (audio-only reference-to-video) — at least one reference of either kind selects the reference-to-video mode. |
| `reference_audios[].url` | string \| null | — | Base64-encoded audio data URL (e.g. `data:audio/wav;base64,...`) or an http(s) URL to a downloadable audio clip of at most 15 seconds. Mutually exclusive with `voice_id`. |
| `reference_audios[].voice_id` | string \| null | — | Identifier of a first-party preset voice (e.g. "ara"; same voice identifiers as the TTS API), resolved server-side to a curated reference clip from the model's voice-preset catalog. Models configured for custom voices also accept a custom voice identifier. Mutually exclusive with `url`. |
| `reference_images` | array\<object> | — | Optional reference images for reference-to-video (R2V) generation. When provided generates video using these images as style/content references. |
| `reference_images[].file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be an image (JPEG, PNG, or WebP) and fully uploaded. |
| `reference_images[].url` | string | — | Public URL or base64-encoded data URL of the image (JPEG, PNG, or WebP). Also accepts `image_url` for compatibility. Required when `file_id` is not set. |
| `resolution` | "480p" \| "720p" \| "1080p" | — | — |
| `storage_options` | object | — | — |
| `storage_options.expires_after` | integer \| null | — | Seconds from now until the file auto-expires. Maximum 2592000 (30 days). If omitted, the file does not expire. |
| `storage_options.filename` | string | required | Filename for the stored file. |
| `storage_options.public_url` | boolean \| object | — | — |
| `user` | string \| null | — | A unique identifier representing your end-user. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | string | required | A unique request ID to poll for the result. |

## Notes

- Source inconsistency: the REST reference (https://docs.grok.com/developers/rest-api-reference/inference/videos, retrieved 2026-12-07) says `prompt` is required for text-to-video and reference-to-video, while the video generation guide (https://docs.grok.com/developers/model-capabilities/video/generation, retrieved 2026-12-07) says that for `grok-imagine-video-1.5` `prompt` is optional for any request that includes `image`, `reference_images`, `last_frame`, or `keyframes` and required only for text-to-video. Send a `prompt` with reference-to-video requests to satisfy both.
- Asynchronous: poll the returned `request_id` with [videos-get.md](./videos-get.md).
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/videos (retrieved 2026-12-07)

## Related

- [videos-edits-create.md](./videos-edits-create.md)
- [videos-extensions-create.md](./videos-extensions-create.md)
- [videos-get.md](./videos-get.md)
