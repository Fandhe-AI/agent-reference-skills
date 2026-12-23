---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/07_vision_input.ipynb
---

# Vision input

Send images as `image_url` content parts inside a `user` message.

## Signature / Usage

A hosted image, which the server fetches:

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What animal is this?"},
                {"type": "image_url", "image_url": {"url": "https://example.com/cat.jpg"}},
            ],
        }
    ],
)
```

A standard-library helper that builds a base64 data URL:

```python
def solid_png(rgb, size=64):
    """Return a base64 PNG data URL for a size x size solid-color square."""

    def chunk(tag, data):
        body = tag + data
        return (
            struct.pack(">I", len(data))
            + body
            + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)  # 8-bit RGB
    row = b"\x00" + bytes(rgb) * size  # filter byte + one pixel row
    idat = zlib.compress(row * size)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", idat)
        + chunk(b"IEND", b"")
    )
    return "data:image/png;base64," + base64.b64encode(png).decode()
```

Several images in one message:

```python
swatches = {
    "red": solid_png((220, 30, 30)),
    "green": solid_png((30, 200, 60)),
    "blue": solid_png((30, 60, 220)),
}

response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Each image is a solid-color swatch. List the colors in the order shown.",
                },
                *(
                    {"type": "image_url", "image_url": {"url": url}}
                    for url in swatches.values()
                ),
            ],
        }
    ],
)
print(response.choices[0].message.content)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Item | Value |
| --- | --- |
| `image_url.url` | Public URL or base64 data URL |
| Supported types | `jpeg`, `jpg`, `png`, `gif`, `webp`, `x-icon` |
| Images per request | About 50 (a model guideline, also bounded by payload size and context window) |
| Size | 50 MB per inline image, or up to 1 GiB via the Files API |

## Notes

- Image content is accepted only on `user` messages; on `developer` or `system` it returns `HTTP 400`.
- PDF page images count toward the same image budget.
- Image token cost scales with resolution; measure it with [Input tokens](../responses/input-tokens.md).
- A URL is fetched by the server, so send only URLs you are willing to have it request.
- The `base64`, `struct`, and `zlib` imports and `client` are outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/07_vision_input.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Upload a file](../files/upload.md)
- [Ground pixels in a photo](../../samples/ground-pixels-in-photo.md)
