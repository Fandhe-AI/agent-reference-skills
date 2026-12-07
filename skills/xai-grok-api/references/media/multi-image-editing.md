---
source: https://docs.grok.com/developers/model-capabilities/images/multi-image-editing
---

# Multi-image editing

Use up to five source images for a single image edit. You can specify images in the order they are sent in the request. By default, the output aspect ratio follows the first input image. You can override this by setting the `aspect_ratio` parameter to a specific ratio, such as `"1:1"` or `"16:9"`.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/model-capabilities/images/editing (single-image form of the same endpoint; the official multi-image page has no code):

```bash
curl -X POST https://api.x.ai/v1/images/edits \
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

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| source images | up to 5 | Each can be a public URL, a base64-encoded data URI, or a `file_id` from the Files API; kinds can be mixed in one request |
| aspect_ratio | string | Defaults to the first input image's ratio; override e.g. `"1:1"` or `"16:9"` |

## Notes

- The official page gives no request-body example for the multiple-image field shape; consult the xAI API reference rather than inferring it.
- xAI Grok API, not Groq.
- Source: https://docs.grok.com/developers/model-capabilities/images/multi-image-editing (retrieved 2026-12-07)

## Related

- [Image editing](./image-editing.md)
- [Image generation](./image-generation.md)
- [Files API inputs](./imagine-files-inputs.md)
