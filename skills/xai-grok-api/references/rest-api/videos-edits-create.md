---
source: https://docs.grok.com/developers/rest-api-reference/inference/videos
---

# POST /v1/videos/edits

Edit a video based on a prompt. This is an asynchronous operation that returns a request_id for polling.

## Signature / Usage

```
POST /v1/videos/edits
```

```bash
curl -s https://api.x.ai/v1/videos/edits \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d "{
    \"model\": \"grok-imagine-video\",
    \"prompt\": \"Give the woman a silver necklace\",
    \"video\": {
      \"url\": \"$VIDEO_URL\"
    }
  }"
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
| `model` | string \| null | — | Model to be used. |
| `output` | object | — | — |
| `output.upload_url` | string | required | Signed URL to upload the generated video via HTTP PUT, e.g. an S3 / GCS presigned URL or an Azure Blob SAS URL. The PUT sends `Content-Type: video/mp4`, plus `x-ms-blob-type: BlockBlob` for Azure Blob Storage hosts. |
| `prompt` | string | required | Prompt for video editing. |
| `storage_options` | object | — | — |
| `storage_options.expires_after` | integer \| null | — | Seconds from now until the file auto-expires. Maximum 2592000 (30 days). If omitted, the file does not expire. |
| `storage_options.filename` | string | required | Filename for the stored file. |
| `storage_options.public_url` | boolean \| object | — | — |
| `user` | string \| null | — | A unique identifier representing your end-user. |
| `video` | object | required | Video input for editing and extension requests. Accepts a public URL, a base64-encoded data URL, or a file_id from the xAI Files API. |
| `video.file_id` | string \| null | — | File ID from the xAI Files API. Mutually exclusive with `url`. The file must be a video (e.g., MP4) and fully uploaded. |
| `video.url` | string | — | URL of the video (public URL or base64-encoded data URL). The video must have the `.mp4` file extension and be encoded with `.mp4` supported codecs such as H.265, H.264, AV1, etc. Required when `file_id` is not set. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | string | required | A unique request ID to poll for the result. |

## Notes

- Asynchronous: poll the returned `request_id` with [videos-get.md](./videos-get.md).
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/videos (retrieved 2026-12-07)

## Related

- [videos-generations-create.md](./videos-generations-create.md)
- [videos-extensions-create.md](./videos-extensions-create.md)
- [videos-get.md](./videos-get.md)
