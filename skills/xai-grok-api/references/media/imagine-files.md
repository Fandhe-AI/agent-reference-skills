---
source: https://docs.grok.com/developers/model-capabilities/imagine/files
---

# Files API integration (image & video)

The image & video API integrates with the Files API in two directions: inputs (substitute a `file_id` for a public URL or base64 data) and outputs (persist the generated asset to Files storage, optionally with a permanent public URL).

## Signature / Usage

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

# 1. Generate an image and store it
gen = client.image.sample(
    prompt="A futuristic city skyline at night",
    model="grok-imagine-image-2.0",
    storage_options={"filename": "city.jpg"},  # store privately, no public URL needed
)
city = gen.file_output.file_id

# 2. Edit the stored image without re-uploading
edit = client.image.sample(
    prompt="Add neon signs to the buildings",
    model="grok-imagine-image-2.0",
    image_file_id=city,
    storage_options={"filename": "city-neon.jpg"},
)

# 3. Animate the edited result into a video
vid = client.video.generate(
    prompt="A camera pulls back through the city",
    model="grok-imagine-video-1.5",
    duration=5,
    image_file_id=edit.file_output.file_id,
)

print(vid.url)
```

## Notes

- By default, image & video requests return an ephemeral URL on `imgen.x.ai` or `vidgen.x.ai` that is only good for fetching the asset shortly after generation. The Files integration lets you reuse stored inputs and persist outputs in the same request.
- Chaining calls through `file_output` needs no download, re-upload, or public URL.
- To make an already uploaded file public, see the standalone Files → Public URLs docs.
- Source: https://docs.grok.com/developers/model-capabilities/imagine/files (retrieved 2026-12-07)

## Related

- [Referencing files as input](./imagine-files-inputs.md)
- [Persisting generated output](./imagine-files-outputs.md)
- [Image & video overview](./imagine-overview.md)
