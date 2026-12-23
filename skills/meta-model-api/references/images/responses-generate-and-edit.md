---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md
---

# Generate and refine images (Responses API)

`muse-image-1.0` generates an image from text through `client.responses.create()`, and later turns refine it with `previous_response_id`.

## Signature / Usage

```python
def save_image(response, path: str) -> None:
    """Find the image in a Responses output list and write it to disk."""
    b64 = next(
        item.result
        for item in response.output
        if item.type == "image_generation_call"
    )
    with open(path, "wb") as f:
        f.write(base64.b64decode(b64))
    print(f"saved {path}")
```

Generate:

```python
turn1 = client.responses.create(
    model="muse-image-1.0",
    input=(
        "a watercolor painting of a red fox sitting in a snowy pine forest, "
        "soft golden morning light"
    ),
)

print("status:", turn1.status)
save_image(turn1, "fox.webp")
print("usage:", turn1.usage)
```

Refine: send only the change. The server carries the prior image.

```python
turn2 = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=turn1.id,
    input="add a small red wool hat on the fox's head, keep the snowy forest background",
)

save_image(turn2, "fox_hat.webp")
print("usage:", turn2.usage)
```

Shape of a successful response (abbreviated in the source):

```text
{
  "id": "resp_...",
  "status": "completed",
  "output": [
    { "type": "reasoning", "id": "rs_..." },
    { "type": "message", "id": "msg_...", "content": [ ... ] },
    { "type": "image_generation_call", "id": "ig_...", "status": "completed", "result": "UklGR..." }
  ],
  "usage": { "input_tokens": 9996, "output_tokens": 908, "total_tokens": 10904 }
}
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-image-1.0"` |
| `input` | A text prompt, or a list of messages (see [reference images](./responses-reference-images.md)) |
| `previous_response_id` | `id` of the turn to continue from |
| `store` | Defaults to `true`; `False` keeps no state on the server |
| `status` | `"completed"` on a successful response |
| `output` | List that interleaves `reasoning`, `message`, and `image_generation_call` items |
| `image_generation_call.result` | The image, base64 |
| `usage` | `input_tokens`, `input_tokens_details.cached_tokens`, `output_tokens`, `output_tokens_details.reasoning_tokens`, `total_tokens` |

## Notes

- Find the image by `item.type`, not by position.
- `save_image` calls `next()` without a default, so a response with no `image_generation_call` item raises `StopIteration`. Check `status` and handle a missing item in your own code.
- The recipe saves the bytes as `.webp`. No output-format option is shown for this route.
- Input tokens grow along a chain because the prior turns are read again: 9,996 on the first turn and 13,710 on the second in the source's run.
- With `store=False`, `previous_response_id` is not used; replay the prior image item instead. See [reference images](./responses-reference-images.md).
- The model is non-deterministic, so results differ between runs.
- `client` and the `base64` import are outside the excerpts; see [Client setup](../getting-started/client-setup.md).
- The response shape is not valid JSON: the source abbreviates `content` as `[ ... ]`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/05_muse_image/01_image_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Reference images and photo edits (Responses API)](./responses-reference-images.md)
- [Image size and consistent series (Responses API)](./responses-size-and-series.md)
- [Images generations endpoint](./generations.md)
- [Create and state](../responses/create-and-state.md)
