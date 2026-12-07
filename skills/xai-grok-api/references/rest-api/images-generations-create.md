---
source: https://docs.grok.com/developers/rest-api-reference/inference/images
---

# POST /v1/images/generations

Generate an image based on a prompt. This is the endpoint for making generation requests to image generation models.

## Signature / Usage

```
POST /v1/images/generations
```

```bash
curl -s https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A collage of London landmarks in a stenciled street‑art style"
  }'
```

Response example:

```json
{
  "data": [
    {
      "url": "..."
    },
    {
      "url": "..."
    }
  ]
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `aspect_ratio` | "1:1" \| "3:4" \| "4:3" \| "9:16" \| "16:9" \| "2:3" \| "3:2" \| "9:19.5" \| "19.5:9" \| "9:20" \| "20:9" \| "1:2" \| "2:1" \| "21:9" \| "5:2" \| "auto" | — | — |
| `deferred` | boolean \| null | — | If set, the request returns immediately with a `request_id` and the image is generated in the background. Poll `GET /v1/images/{request_id}` for the result. Only `response_format: "url"` is supported in this mode. |
| `model` | string \| null | — | Model to be used. |
| `n` | integer \| null | — | Number of images to be generated |
| `output` | object | — | — |
| `output.upload_urls` | array\<string> | required | Signed URLs to upload the generated images via HTTP PUT, one per image: the list length must equal `n` (default 1). Each PUT sends a `Content-Type` equal to the image's `mime_type` in the response (`image/jpeg` unless the requested quality produces PNG), so sign the URL for that type or without a Content-Type constraint. Azure Blob SAS URLs also get `x-ms-blob-type: BlockBlob`. |
| `prompt` | string | — | Prompt for image generation. |
| `resolution` | "1k" \| "2k" \| "1.5k" | — | — |
| `response_format` | string \| null | — | Response format to return the image in. Can be url or b64_json. If b64_json is specified, the image will be returned as a base64-encoded string instead of a url to the generated image file. |
| `storage_options` | object | — | — |
| `storage_options.expires_after` | integer \| null | — | Seconds from now until the file auto-expires. Maximum 2592000 (30 days). If omitted, the file does not expire. |
| `storage_options.filename` | string | required | Filename for the stored file. |
| `storage_options.public_url` | boolean \| object | — | — |
| `user` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `data` | array\<object> | required | A list of generated image objects. |
| `data[].b64_json` | string \| null | — | A base64-encoded string representation of the generated image (without the data-URI prefix), if `b64_json` is specified as `response_format` in the request. |
| `data[].file_output` | object | — | — |
| `data[].file_output.expires_at` | integer \| null | — | Unix timestamp (seconds) when the stored file expires and will be automatically deleted. Only present when the file has an expiration. |
| `data[].file_output.file_id` | string | required | Files API file_id of the stored file. |
| `data[].file_output.filename` | string | required | Filename of the stored file. |
| `data[].file_output.public_url` | string \| null | — | Public URL for the stored file. Only present when the request included `storage_options.public_url` and creation succeeded. |
| `data[].file_output.public_url_error` | string \| null | — | Human-readable error when `storage_options.public_url` was set but public URL creation failed. The file was stored successfully. |
| `data[].file_output.public_url_expires_at` | integer \| null | — | Unix timestamp (seconds) when the public URL expires. Present when the public URL has an expiry, either from an explicit `expires_after` in the request or inherited from the file's TTL. |
| `data[].mime_type` | string \| null | — | The MIME type of the generated image (e.g. `image/png`, `image/jpeg`, `image/webp`). |
| `data[].storage_error` | string \| null | — | Human-readable error when `storage_options` was set but the upload failed. Absent on success or when storage was not requested. |
| `data[].url` | string \| null | — | A url to the generated image, if `response_format` is not specified or with `url` in the request. |
| `usage` | object | — | — |
| `usage.cost_in_usd_ticks` | integer | required | The cost of this request expressed in USD ticks. One USD cent equals 100,000,000 ticks, so one US dollar equals 10,000,000,000 ticks. |
| `usage.input_tokens` | integer \| null | — | Total input tokens: prompt text tokens + input image tokens (the sum of `input_tokens_details`, where `cached_tokens` is a subset of `text_tokens`, not additive). |
| `usage.input_tokens_details` | object | — | — |
| `usage.input_tokens_details.cached_tokens` | integer | required | Text tokens served from cache from previous requests (a subset of `text_tokens`). |
| `usage.input_tokens_details.image_tokens` | integer | required | Input image tokens, as reported by the image engine. |
| `usage.input_tokens_details.text_tokens` | integer | required | Prompt text tokens consumed by the prompt-rewriting (upsampler) LLM, including any served from cache. |
| `usage.output_tokens` | integer \| null | — | Total output tokens: rewritten-prompt text tokens + reasoning tokens + generated image tokens (the sum of `output_tokens_details`). |
| `usage.output_tokens_details` | object | — | — |
| `usage.output_tokens_details.image_tokens` | integer | required | Generated image tokens, as reported by the image engine. |
| `usage.output_tokens_details.reasoning_tokens` | integer | required | Reasoning (thinking) tokens generated by the prompt-rewriting (upsampler) LLM. |
| `usage.output_tokens_details.text_tokens` | integer | required | Rewritten-prompt text tokens generated by the prompt-rewriting (upsampler) LLM, excluding reasoning tokens. |
| `usage.total_tokens` | integer \| null | — | Total tokens (input + output). |

## Notes

- The official page also shows an OpenAI SDK (Python / JavaScript) example; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/images (retrieved 2026-12-07)

## Related

- [images-edits-create.md](./images-edits-create.md)
- [images-deferred-get.md](./images-deferred-get.md)
