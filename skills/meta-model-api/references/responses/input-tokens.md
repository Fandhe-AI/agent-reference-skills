---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/07_vision_input.ipynb
---

# Input tokens

`POST /v1/responses/input_tokens` counts the input tokens of a request without generating anything.

## Signature / Usage

The notebooks call it through the SDK's low-level `post`:

```python
def count_input_tokens(text):
    result = client.post(
        "/responses/input_tokens",
        body={"model": "muse-spark-1.3", "input": text},
        cast_to=object,
    )
    return result["input_tokens"]
```

With content items, including an image:

```python
def count_input_tokens(input_items):
    result = client.post(
        "/responses/input_tokens",
        body={"model": "muse-spark-1.3", "input": input_items},
        cast_to=object,
    )
    return result["input_tokens"]


text_only = [
    {
        "role": "user",
        "content": [{"type": "input_text", "text": "Describe this image."}],
    }
]
with_image = [
    {
        "role": "user",
        "content": [
            {"type": "input_text", "text": "Describe this image."},
            {"type": "input_image", "image_url": SAMPLE_IMAGE},
        ],
    }
]
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `muse-spark-1.3` |
| `input` | A string, or items with `input_text` and `input_image` parts |
| `input_tokens` | The count in the response |

## Notes

- Content part names differ from Chat Completions: `input_text` and `input_image` (with `image_url` as a string).
- `SAMPLE_IMAGE` in the second example is a data URL defined earlier in the vision notebook.
- The vision recipe says the image cost is the same on either endpoint.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/07_vision_input.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/08_long_context.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Long context](../chat-completions/long-context.md)
- [Vision input](../chat-completions/vision-input.md)
