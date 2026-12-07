---
source: https://docs.grok.com/developers/model-capabilities/imagine/files/outputs
---

# Persisting generated output

Use `storage_options` on any image or video request to persist the generated asset to your Files API storage. Set `storage_options.public_url` to additionally generate a permanent, shareable, unauthenticated public URL that stays alive until you revoke it.

## Signature / Usage

```bash
curl -s -X POST https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A serene Japanese garden in winter",
    "response_format": "url",
    "storage_options": {
      "filename": "garden.jpg",
      "public_url": true
    }
  }'
```

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.image.sample(
    prompt="A serene Japanese garden in winter",
    model="grok-imagine-image-2.0",
    storage_options={"filename": "garden.jpg", "public_url": True},
)

# Ephemeral, short-lived URL.
print(f"Ephemeral:  {response.url}")

# Persistent file in your Files API storage.
print(f"File ID:    {response.file_output.file_id}")

# Permanent, shareable public URL.
print(f"Public URL: {response.public_url}")
```

Response body:

```json
{
  "data": [
    {
      "url": "https://imgen.x.ai/xai-imgen/xai-tmp-imgen-abc123.jpg",
      "file_output": {
        "file_id": "file_7de029f4-eb66-42ee-87f8-b2a9d9e7466a",
        "filename": "garden.jpg",
        "public_url": "https://files-cdn.x.ai/ZsqeMtdcSYWPPHTQdxXDKQ/file_7de029f4-eb66-42ee-87f8-b2a9d9e7466a.jpg"
      }
    }
  ]
}
```

### Private storage only

```bash
curl -s -X POST https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A red circle on a white background",
    "response_format": "url",
    "storage_options": {"filename": "circle.jpg"}
  }'
```

### Expiry

```bash
# Permanent file, 24h public URL
curl -s -X POST https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A futuristic city skyline at night",
    "response_format": "url",
    "storage_options": {
      "filename": "skyline.jpg",
      "public_url": {"expires_after": 86400}
    }
  }'
```

```python
# File expires in 24h, public URL expires in 1h (independent, shorter).
response = client.image.sample(
    prompt="A futuristic city skyline at night",
    model="grok-imagine-image-2.0",
    storage_options={
        "filename": "skyline.jpg",
        "expires_after": 86400,
        "public_url": {"expires_after": 3600},
    },
)
print(response.file_output.file_id)                # file_...
print(response.public_url)
print(response.file_output.expires_at)             # ~24h from now
print(response.file_output.public_url_expires_at)  # ~1h from now (URL dies before file)
```

### Multiple outputs (`n > 1`)

```python
responses = client.image.sample_batch(
    prompt="A cat wearing a hat, four different art styles",
    model="grok-imagine-image-2.0",
    n=4,
    storage_options={"filename": "cat-styles.jpg", "public_url": True},
)

for r in responses:
    print(r.file_output.file_id, r.public_url)
```

### Storing image edit outputs

```python
response = client.image.sample(
    prompt="Add a party hat to the dog",
    model="grok-imagine-image-2.0",
    image_url="https://docs.x.ai/assets/api-examples/images/style-realistic.png",
    storage_options={"filename": "party-dog.png", "public_url": True},
)

print(response.file_output.file_id)  # new file, not the input
print(response.public_url)
```

### Storing video outputs

```bash
# Start the generation
REQUEST_ID=$(curl -s -X POST https://api.x.ai/v1/videos/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A ball bouncing slowly on a flat surface",
    "duration": 5,
    "storage_options": {"filename": "bouncing-ball.mp4", "public_url": true}
  }' | jq -r '.request_id')

# Poll until done
while true; do
  RESULT=$(curl -s "https://api.x.ai/v1/videos/$REQUEST_ID" \
    -H "Authorization: Bearer $XAI_API_KEY")
  STATUS=$(echo "$RESULT" | jq -r '.status')
  if [ "$STATUS" = "done" ]; then
    echo "$RESULT" | jq '.video.file_output'
    break
  elif [ "$STATUS" = "failed" ]; then
    echo "$RESULT" | jq .
    break
  fi
  sleep 5
done
```

```python
# SDK handles polling automatically and returns the completed video.
response = client.video.generate(
    prompt="A ball bouncing slowly on a flat surface",
    model="grok-imagine-video-1.5",
    duration=5,
    storage_options={"filename": "bouncing-ball.mp4", "public_url": True},
)

print(response.url)                   # ephemeral vidgen URL
print(response.file_output.file_id)   # file_...
print(response.public_url)            # https://files-cdn.x.ai/<token>/file_....mp4
```

### Public URL errors

If public URL creation fails but storage succeeds, `public_url` is replaced by `public_url_error`:

```json
{
  "data": [
    {
      "url": "https://imgen.x.ai/.../xai-tmp-imgen-abc123.jpg",
      "file_output": {
        "file_id": "file_abc123",
        "filename": "poster.jpg",
        "public_url_error": "Public URL creation timed out. The file was stored successfully."
      }
    }
  ]
}
```

```python
response = client.image.sample(
    prompt="A vintage poster",
    model="grok-imagine-image-2.0",
    storage_options={"filename": "poster.jpg", "public_url": True},
)

if response.public_url_error:
    # The image is stored — just retry the public URL on the file directly.
    resp = client.files.create_public_url(response.file_output.file_id)
    public_url = resp.public_url
else:
    public_url = response.public_url

print(public_url)
```

### Managing generated files

```bash
FILE_ID="<file_output.file_id from the generation response>"

# Stop sharing publicly (file stays in your storage)
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url/revoke" \
  -H "Authorization: Bearer $XAI_API_KEY"

# Re-create with a 7-day expiry
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"expires_after": 604800}'

# Delete the file (also revokes the public URL)
curl -s -X DELETE "https://api.x.ai/v1/files/$FILE_ID" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

## Options / Props

### `storage_options`

| Field | Type | Description |
| --- | --- | --- |
| `filename` | string (**required**) | Filename for the stored file. The extension on the public URL path is derived from this filename. |
| `expires_after` | integer (optional) | Seconds from now until the stored file expires. Must be between `3600` (1 hour) and `2592000` (30 days). Omit for permanent storage. |
| `public_url` | boolean or object (optional) | Set to `true` to create a public URL with default settings, or pass an object to configure it. Omit (or `false`) to store privately. |
| `public_url.expires_after` | integer (optional) | Seconds from now until the public URL expires. Must be between `3600` (1h) and `2592000` (30d). |

### `file_output` response fields

| Field | Always present | Meaning |
| --- | --- | --- |
| `file_id` | yes | Stable Files API identifier. Use this for `client.files.*` operations. |
| `filename` | yes | The filename you provided in `storage_options`. |
| `expires_at` | only when the file has an expiration set | Unix timestamp when the file expires. |
| `public_url` | only when `storage_options.public_url` was set and creation succeeded | The permanent shareable URL. |
| `public_url_expires_at` | only when the public URL has an expiry | Unix timestamp when the public URL dies. Absent for permanent URLs. |
| `public_url_error` | only on partial failure | Human-readable error when the asset was stored but public URL creation failed. |

## Notes

- `data[i].url` is the ephemeral generation URL, always returned. `data[i].file_output.file_id` is the stable Files identifier; `data[i].file_output.public_url` is the permanent public URL.
- Storage and public URL creation are independent. `storage_options={"filename": "..."}` alone stores privately with no expiry and no public URL; call `create_public_url` later if needed.
- `storage_options.expires_after` controls when the stored file auto-deletes; `public_url.expires_after` controls when the public URL auto-revokes. Omit `public_url.expires_after` and the URL inherits the file's expiry (or never expires if the file has none). A public URL can never outlive its file.
- The Python SDK also exposes `response.public_url` and `response.public_url_error` as top-level shortcuts on `ImageResponse` and `VideoResponse`.
- With `n > 1`, each image gets its own `file_id` and `public_url` with a unique token; they are independent.
- `storage_options` works on `/v1/images/edits` and on the video endpoints (`/v1/videos/generations`, `/v1/videos/edits`, `/v1/videos/extensions`). For video, `file_output.public_url` is populated on the completed response.
- Public URL creation can fail (transient issue or active-URL quota) even when generation and storage succeed.
- Limitations: up to 1,000 active public URLs per team (hitting the cap sets `public_url_error`; revoke unused URLs). Both `expires_after` values must be between 1 hour and 30 days; `public_url.expires_after` must be ≤ the file's `expires_after`. A custom filename affects the public URL path extension, but stored content type is determined by the generated asset. `response_format` does not affect storage. The public URL is independent of the ephemeral URL. All validation is synchronous, before generation starts.
- Source: https://docs.grok.com/developers/model-capabilities/imagine/files/outputs (retrieved 2026-12-07)

## Related

- [Files API integration](./imagine-files.md)
- [Referencing files as input](./imagine-files-inputs.md)
- [Image generation](./image-generation.md)
- [Video generation](./video-generation.md)
