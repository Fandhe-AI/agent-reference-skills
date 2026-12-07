---
source: https://docs.grok.com/developers/model-capabilities/legacy/chat-completions
---

# Image understanding (Chat Completions)

Sending images as input through the legacy Chat Completions message format.

## Signature / Usage

`content` becomes a list of objects instead of a string:

```json
[
{
    "role": "user",
    "content": [
{
    "type": "image_url",
    "image_url": {
    "url": "data:image/jpeg;base64,<base64_image_string>",
    "detail": "high"
}
},
{
    "type": "text",
    "text": "What is in this image?"
}
    ]
}
]
```

```python
completion = client.chat.completions.create(
    model="grok-4.7",
    messages=messages,
)

print(completion.choices[0].message.content)
```

## Options / Props

| Name | Value | Description |
|------|-------|-------------|
| `detail` | `"auto"` | Default; system determines the resolution, balancing speed and detail |
| `detail` | `"low"` | Low-resolution version; faster, fewer tokens, may miss finer details |
| `detail` | `"high"` | High-resolution version; slower and more expensive, attends to nuanced details |

## Notes

- `image_url.url` can also be the image's URL on the Internet. Some models allow images in the input; the model considers the image context when generating the response.
- xAI SDK: `user("What's in this image?", image(image_url=image_url, detail="high"))` via `from xai_sdk.chat import user, image`.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/legacy/chat-completions (retrieved 2026-12-07)

### Image input general limits

- Maximum image size: 25 MiB per image
- Maximum number of images: no fixed limit
- Supported file types: JPEG, PNG, WebP, and ICO
- Minimum size: width and height at least 8 pixels, and at least 512 pixels in total (for example, 16×32 or 23×23)
- Image URLs must use `https://`, be publicly reachable, and download within 5 seconds
- Any image/text input order is accepted

## Related

- [Chat Completions (legacy)](./chat-completions-legacy.md)
- [Chat with files](./chat-with-files.md)
