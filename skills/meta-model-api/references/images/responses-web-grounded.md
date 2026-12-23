---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/02_backyard_restyle/README.md
---

# Web-grounded image generation (Responses API)

`muse-image-1.0` can search the web before it renders when the prompt asks it to look something up.

## Signature / Usage

```python
def image_from(response) -> str:
    """Return the base64 image on the response's image_generation_call item."""
    for item in response.output:
        if item.type == "image_generation_call":
            return item.result
    raise ValueError("no image in response")
```

```python
set_turn = client.responses.create(
    model="muse-image-1.0",
    input=(
        "Search the web for a coordinated modern rattan outdoor lounge set with "
        "white cushions sold as one collection: a full sofa, a two-seat "
        "loveseat, and two matching single armchairs. Render a clean e-commerce "
        "product grid with one cell per piece: the sofa, the loveseat, and each "
        "single armchair shown individually on a plain white background, catalog "
        "style, each piece by itself and not combined into a room scene. Each "
        "rendered piece should be a faithful reproduction of the real product "
        "you find in the search, matching its rattan frame, proportions, "
        "materials, and white cushions so the four pieces read as the actual "
        "collection."
    ),
)

save_image(image_from(set_turn), "set.webp")
```

Search again in a later turn:

```python
refine_turn = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=compose_turn.id,
    input=(
        "Search the web for a matching outdoor coffee table for this set, then "
        "add it in the open centre between the pieces. Keep everything else "
        "unchanged: do not alter the backyard or move the existing furniture. "
        "Only add the table, matching the existing daylight and shadows."
    ),
)

save_image(image_from(refine_turn), "restyled.webp")
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-image-1.0"` |
| `input` | A prompt that says what to search for and what to render from it |
| `previous_response_id` | Continues from the image of an earlier turn |

## Notes

- The recipe passes no `tools` entry; the prompt alone asks for the search. The [`web_search` tool](../responses/web-search.md) is a separate example with `muse-spark-1.3`.
- The recipe does not show citations or the pages that were searched, so it gives no way to confirm what a render is based on.
- To pin a product, name it in the prompt by manufacturer and product name, SKU, or product-page URL.
- Web content the model reads is untrusted and can influence the render. Check the image before you use it.
- `compose_turn` is the turn between the two examples; it attaches a photo as `input_image` (see [reference images](./responses-reference-images.md)).
- `client`, `save_image` (here it takes the base64 string), and the imports are outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/02_backyard_restyle/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Reference images and photo edits (Responses API)](./responses-reference-images.md)
- [Web search](../responses/web-search.md)
