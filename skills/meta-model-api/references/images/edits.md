---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md
---

# Images edits endpoint

`POST /v1/images/edits` edits one image or combines up to 10, passed in `images` and named `@Image1`, `@Image2` in the prompt.

## Signature / Usage

An inline image input from a local file:

```python
MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
}
```

```python
def ref(path):
    """An image input, {"image_url": data URL}, for `images` (edits) and `reference_images` (video)."""
    mime = MIME.get(Path(path).suffix.lower(), "image/webp")
    data = base64.b64encode(Path(path).read_bytes()).decode()
    return {"image_url": f"data:{mime};base64,{data}"}
```

Change one thing per turn, passing the previous output back in:

```python
    turn1 = image(
        {
            "model": IMAGE_MODEL,
            "prompt": TURN_1,
            "images": [ref(turn0)],
            "size": SIZE,
            "output_format": FORMAT,
        },
        OUT / "turn_1.png",
    )
```

Combine uploaded files by id:

```python
    end_card_png = image(
        {
            "model": IMAGE_MODEL,
            "prompt": END_CARD,
            "images": [{"file_id": product}, {"file_id": sheet}],
            "size": "1280x720",
            "output_format": "png",
        },
        OUT / "end_card.png",
    )
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-image-2.0"` |
| `prompt` | Names each input `@Image1`, `@Image2`, and so on, counting from 1 in the order sent |
| `images` | 1 to 10 objects: `{"image_url": "…"}` (URL or data URL) or `{"file_id": "…"}` |
| `size` | `"WxH"` or `"auto"` |
| `output_format` | `"png"` in the recipes; the default is WebP |
| `data[0].b64_json` | The edited image in the response, base64 |

## Notes

- Tags are case-sensitive, and a tag beyond the number of inputs returns a 400 error.
- The endpoint keeps no history. Send the previous image again on every turn.
- Say what to change and list what must stay the same, including every line of text.
- `image()` posts to `/images/edits` when the body has `images`; its code is on the [generations page](./generations.md).
- `ref()` labels any suffix missing from `MIME` as `image/webp`, whatever the file is.
- `product` and `sheet` are ids returned by [`upload()`](../files/upload.md). `turn0` is the path of the first image, and `TURN_1`, `END_CARD`, `SIZE`, `FORMAT`, `OUT`, and `IMAGE_MODEL` are constants of the recipes.
- `SIZE` is `"1024x1536"` and `FORMAT` is `"png"` in the recipe.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/04_precise_multi_turn_edit/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/01_multi_shot_story/media_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/04_precise_multi_turn_edit/run.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/09_muse_image_video/03_single_image_product_ad/run.py (commit a734562; retrieved 2026-12-23)

## Related

- [Images generations endpoint](./generations.md)
- [Reference images and photo edits (Responses API)](./responses-reference-images.md)
- [Upload a file](../files/upload.md)
