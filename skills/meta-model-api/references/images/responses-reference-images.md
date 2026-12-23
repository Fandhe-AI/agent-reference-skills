---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md
---

# Reference images and photo edits (Responses API)

Attach `input_image` parts to steer a render, compose several images into one scene, or edit your own photo.

## Signature / Usage

```python
def data_url(path: str) -> str:
    """Read a local image and return a base64 data URL."""
    with open(path, "rb") as f:
        return "data:image/webp;base64," + base64.b64encode(f.read()).decode()
```

Compose: chain from the turn that holds the fox and attach only the new images.

```python
compose = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=turn1.id,
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": (
                        "combine into one watercolor scene: place the fox from the "
                        "previous image on a wooden table beside this ceramic mug, "
                        "with this vase of wildflowers next to the mug"
                    ),
                },
                {"type": "input_image", "image_url": data_url("mug.webp")},
                {"type": "input_image", "image_url": data_url("vase.webp")},
            ],
        }
    ],
)

save_image(compose, "fox_mug_vase.webp")
print("usage:", compose.usage)
```

Edit your own photo: upload it with the instruction in the first turn.

```python
turn1 = client.responses.create(
    model="muse-image-1.0",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": (
                        "add a small handwritten price tag next to each item, like "
                        "a piece of masking tape with a marker price: $25 on the "
                        "brass lamp, $80 on the acoustic guitar, and $15 on the "
                        "stack of books; keep the items and the floor otherwise "
                        "unchanged"
                    ),
                },
                {"type": "input_image", "image_url": data_url("items.webp")},
            ],
        }
    ],
)

save_image(turn1, "tagged.webp")
print("id:", turn1.id, "status:", turn1.status)
print("usage:", turn1.usage)
```

Later turns name the change and what must stay:

```python
turn2 = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=turn1.id,
    input=(
        "the acoustic guitar has been sold: remove the guitar and its $80 tag "
        "entirely, leaving that spot as empty bare floor. the books have been "
        "marked down: change their tag to show the old price $15 with a line "
        "struck through it and the new price $8 next to it. keep the lamp and "
        "its $25 tag unchanged"
    ),
)

save_image(turn2, "updated.webp")
print("usage:", turn2.usage)
```

Without server state, replay the prior image item:

```python
prior_image = next(
    item for item in turn1.output if item.type == "image_generation_call"
)

turn2_stateless = client.responses.create(
    model="muse-image-1.0",
    store=False,
    input=[
        prior_image.model_dump(),
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": (
                        "the guitar has been sold: remove the guitar and its $80 "
                        "tag, leaving bare floor. mark the books down: show $15 "
                        "struck through with $8 next to it. keep the lamp and its "
                        "$25 tag unchanged"
                    ),
                }
            ],
        },
    ],
)

save_image(turn2_stateless, "updated.webp")
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `input[].role` | `"user"` for the message that carries the parts |
| `input_text.text` | The instruction |
| `input_image.image_url` | A public URL or a base64 data URL |
| `previous_response_id` | Carries earlier images forward, so do not attach them again |
| `store` | `False` on a turn that replays the `image_generation_call` item itself |

## Notes

- Wrap the parts in a `{"role": "user", "content": [...]}` message. The source states that a bare list of parts is rejected with HTTP 400.
- `data_url` always writes `data:image/webp`. Change the media type if the file is not WebP.
- The model uses references to guide the render and does not necessarily copy them into the output.
- Reference images raise the input token count.
- One recipe replays `prior_image` as the SDK object and the other as `prior_image.model_dump()`; both appear in the source.
- In the compose example, `turn1` is the fox turn of [Generate and refine images](./responses-generate-and-edit.md). In the later examples it is the first photo turn, a separate conversation. To keep nothing on the server in the stateless example, the first photo turn also needs `store=False`, as the fundamentals recipe does.
- Prices and other text are drawn into the image. Check them before you publish.
- For images of real items for sale, the source advises prompting the model to preserve the true condition, and verifying the output.
- `client`, `save_image`, and the `base64` import are outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/04_image_editing_with_reasoning/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Generate and refine images (Responses API)](./responses-generate-and-edit.md)
- [Images edits endpoint](./edits.md)
- [Vision input](../chat-completions/vision-input.md)
