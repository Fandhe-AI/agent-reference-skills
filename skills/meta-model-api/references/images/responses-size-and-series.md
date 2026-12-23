---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/03_anchored_generation/README.md
---

# Image size and consistent series (Responses API)

Set `size` on the `image_generation` tool, and keep a series consistent by chaining every image from generated anchors.

## Signature / Usage

Generate each recurring subject once as an anchor:

```python
STYLE = (
    "bold clean comic-book line art with thick black outlines, flat vivid "
    "colors"
)

hero = client.responses.create(
    model="muse-image-1.0",
    input=(
        "an original comic-book superhero character sheet, a stylized man "
        "wearing a bright green flowing cape and a green eye mask, dark hair, "
        "muscular build, confident heroic pose, plain white background, full "
        f"body centered, {STYLE}"
    ),
)
save_image(image_b64(hero), "hero.webp")

cat = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=hero.id,
    input=(
        "an original comic-book cat character sheet, a small orange tabby "
        "kitten with bold darker orange tiger stripes and a distinctive white "
        "chest and white paws, big round eyes, sitting alert, plain white "
        f"background, centered, {STYLE}"
    ),
)
save_image(image_b64(cat), "cat.webp")
```

Render each image of the series as a chained turn with its own size:

```python
def panel(prompt, size, prev, out):
    """Render one chained panel, continuing from the previous turn."""
    response = client.responses.create(
        model="muse-image-1.0",
        previous_response_id=prev,
        input=f"{prompt}, {STYLE}, no speech bubbles, no text, single comic panel",
        tools=[{"type": "image_generation", "size": size}],
    )
    save_image(image_b64(response), out)
    return response
```

```python
city = panel(
    "the hero walking down the city street shown earlier, relaxed confident "
    "stride",
    "1536x1024",
    bg_park.id,
    "01_panel_city.webp",
)
```

Compose the images the conversation already holds:

```python
clean_page = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=interview.id,
    input=(
        "Arrange the six comic panels into one portrait comic-book page. Place "
        "each panel as-is and keep its artwork unchanged; do not redraw, "
        "restyle, or duplicate any panel.\n"
        "Row 1: the hero in town, full width.\n"
        "Middle: a left column and a right column. The left column stacks two "
        "panels: the shop owner warning the hero on top, and the cat in the "
        "tree below. The right column is the single tall hero-flying panel, "
        "spanning the full height of both left panels.\n"
        "Bottom row: the rescue on the left and the interview on the right.\n"
        "Clean black borders and white gutters between panels."
    ),
    tools=[{"type": "image_generation", "size": "1024x1536"}],
)
save_image(image_b64(clean_page), "07_page_clean.webp")
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `tools=[{"type": "image_generation", "size": size}]` | Sets the output shape |
| `size` | `"1024x1024"`, `"1024x1536"` (portrait), `"1536x1024"` (landscape) |
| `previous_response_id` | Last turn of the chain that holds the anchors |

## Notes

- Anchor every subject or setting that appears in more than one image, then refer to it by name in later prompts.
- Repeat the art-style words in every prompt.
- Each turn reads the earlier context again, so keep the chain to the anchors and images you need.
- The recipe composes the layout first and adds lettering in a second turn.
- An anchor that exists only as a file can be attached once as an `input_image` part; see [reference images](./responses-reference-images.md).
- `bg_park` is the last anchor turn and `interview` the last panel turn; their code is omitted, as are `client`, `image_b64(response)`, which returns the base64 `result`, and `save_image(b64, path)`, which writes it. This `save_image` takes the base64 string, unlike the one in [Generate and refine images (Responses API)](./responses-generate-and-edit.md).
- The [`/v1/images/*` endpoints](./generations.md) take `size` as a top-level field instead.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/03_anchored_generation/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Generate and refine images (Responses API)](./responses-generate-and-edit.md)
- [Images generations endpoint](./generations.md)
