---
source: https://docs.grok.com/developers/rest-api-reference/inference/images
---

# POST /v1/images/edits

Edit an image based on a prompt. This is the endpoint for making edit requests to image generation models.

## Signature / Usage

```
POST /v1/images/edits
```

```bash
curl -s https://api.x.ai/v1/images/edits \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "Render this as a pencil sketch with detailed shading",
    "image": {
      "url": "https://docs.x.ai/assets/api-examples/images/style-realistic.png",
      "type": "image_url"
    }
  }'
```

Response example:

```json
{
  "data": [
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
| `deferred` | boolean \| null | — | If set, the request returns immediately with a `request_id` and the edit is generated in the background. Poll `GET /v1/images/{request_id}` for the result. Only `response_format: "url"` is supported in this mode. |
| `image` | object | — | — |
| `image.file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be an image (JPEG, PNG, or WebP) and fully uploaded. |
| `image.url` | string | — | Public URL or base64-encoded data URL of the image (JPEG, PNG, or WebP). Also accepts `image_url` for compatibility. Required when `file_id` is not set. |
| `images` | array\<object> | — | List of input images for multi-reference editing. Mutually exclusive with `image`. When multiple images are provided, refer to them as `<IMAGE_0>`, `<IMAGE_1>`, etc. in the prompt. |
| `images[].file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be an image (JPEG, PNG, or WebP) and fully uploaded. |
| `images[].url` | string | — | Public URL or base64-encoded data URL of the image (JPEG, PNG, or WebP). Also accepts `image_url` for compatibility. Required when `file_id` is not set. |
| `model` | string \| null | — | Model to be used. |
| `n` | integer \| null | — | Number of image edits to be generated. |
| `output` | object | — | — |
| `output.upload_urls` | array\<string> | required | Signed URLs to upload the generated images via HTTP PUT, one per image: the list length must equal `n` (default 1). Each PUT sends a `Content-Type` equal to the image's `mime_type` in the response (`image/jpeg` unless the requested quality produces PNG), so sign the URL for that type or without a Content-Type constraint. Azure Blob SAS URLs also get `x-ms-blob-type: BlockBlob`. |
| `prompt` | string | required | Prompt for image editing. |
| `resolution` | "1k" \| "2k" \| "1.5k" | — | — |
| `response_format` | string \| null | — | Response format to return the image in. Can be `url` or `b64_json`. If `b64_json` is specified, the image will be returned as a base64-encoded string instead of a url to the generated image file. |
| `storage_options` | object | — | — |
| `storage_options.expires_after` | integer \| null | — | Seconds from now until the file auto-expires. Maximum 2592000 (30 days). If omitted, the file does not expire. |
| `storage_options.filename` | string | required | Filename for the stored file. |
| `storage_options.public_url` | boolean \| object | — | — |
| `user` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields `data[]` and `usage` identical to the Response Body of [images-generations-create.md](./images-generations-create.md). |

## Notes

- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- The official page repeats the full response schema verbatim; this page points to the generations page instead of duplicating it.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/images (retrieved 2026-12-07)

## Related

- [images-generations-create.md](./images-generations-create.md)
- [images-deferred-get.md](./images-deferred-get.md)
