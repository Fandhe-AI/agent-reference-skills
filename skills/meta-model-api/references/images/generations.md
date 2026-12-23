---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md
---

# Images generations endpoint

`POST /v1/images/generations` returns one finished image as base64 from a prompt.

## Signature / Usage

Request body:

```json
{
  "model": "muse-image-2.0",
  "prompt": "A clean editorial product poster for a fictional ceramics brand. In the center, a faceted ceramic mug in a deep teal speckled glaze with a natural cork band around its base, standing on a pale sand-colored backdrop in soft window light, with a gentle soft shadow. Minimal, modern layout with generous negative space and a refined magazine feel. At the top, the headline \"Warm Up Season\" in large elegant serif type. Directly under the headline, a smaller line of text: \"Kiln & Tide · Handmade stoneware\". At the bottom right, in small type: \"Shop the winter collection\". No other text, no logos.",
  "size": "1024x1536",
  "output_format": "png"
}
```

With cURL, where `body.json` holds the body:

```bash
curl https://api.meta.ai/v1/images/generations \
  -H "Authorization: Bearer $MODEL_API_KEY" \
  -H "Content-Type: application/json" \
  -d @body.json | jq -r '.data[0].b64_json' | base64 --decode > image.webp
```

With `requests`; the same helper serves edits:

```python
def image(body, out):
    """Send an image request and save the returned image (base64, WebP by default).

    A body with `images` goes to /images/edits; a body without goes to /images/generations.
    """
    endpoint = "edits" if "images" in body else "generations"
    r = requests.post(
        f"{API}/images/{endpoint}", headers=HEADERS, json=body, timeout=300
    )
    _ok(r)
    with open(out, "wb") as f:
        f.write(base64.b64decode(r.json()["data"][0]["b64_json"]))
    print(f"saved {out}")
    return out
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-image-2.0"` |
| `prompt` | Text prompt |
| `size` | `"WxH"` or `"auto"`; the recipes use `2048x1152`, `1280x720`, `1024x1536`, `1536x1024` |
| `output_format` | The recipes send `"png"`; the default is WebP |
| `data[0].b64_json` | The image in the response, base64 |

## Notes

- The source sends these bodies with `requests` because the OpenAI SDK does not model some fields of these recipes (`images`, `reference_images`, `duration`, `ratio`).
- The cURL example saves to `image.webp`, which fits the default output. With `"output_format": "png"`, as in the body above, the bytes are PNG, so name the file `.png`.
- The cURL pipeline does not check the HTTP status: an error body has no `data[0].b64_json`, so `image.webp` will not be a valid image. Check the response before decoding it.
- `API`, `HEADERS`, and `_ok` are shown in [Upload a file](../files/upload.md). The `base64` and `requests` imports are outside the excerpts.
- `muse-image-1.0` on the [Responses API](./responses-generate-and-edit.md) is a separate route that keeps conversation state; this endpoint keeps no history.
- Values accepted for `size` and `output_format` beyond those above are not listed in the source.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/media_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/04_precise_multi_turn_edit/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Images edits endpoint](./edits.md)
- [Upload a file](../files/upload.md)
- [Models seen in the cookbook](../getting-started/models-seen.md)
