---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md
---

# Segment an image (SAM)

`sam-3.1` takes one short noun phrase and an image over the Responses API, and streams back boxes and masks that a separate parser package decodes.

## Signature / Usage

Python request (`sam_api.py`):

```python
BASE_URL = "https://api.meta.ai/v1"
MODEL = "sam-3.1"


def client() -> AsyncOpenAI:
    key = os.environ.get("MODEL_API_KEY")
    if not key:
        raise RuntimeError(
            "Set MODEL_API_KEY before calling the Segment Anything Model API."
        )
    return AsyncOpenAI(base_url=BASE_URL, api_key=key)
```

```python
def media_type(path: Path) -> str:
    guessed, _ = mimetypes.guess_type(path.name)
    if guessed is None:
        raise ValueError(f"Could not infer a media type for {path}.")
    return guessed


def image_data_url(path: Path) -> str:
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type(path)};base64,{encoded}"


def response_input(prompt: str, media: dict[str, str]) -> list[dict[str, Any]]:
    phrase = prompt.strip()
    if not phrase:
        raise ValueError("The concept must be a short noun phrase.")
    return [
        {
            "type": "message",
            "role": "user",
            "content": [{"type": "input_text", "text": phrase}, media],
        }
    ]
```

```python
async def segment_image(path: Path, concept: str) -> ImageSegmentationResult:
    # Stream the response and let the parser decode the segmentation grammar.
    async with client() as api:
        stream = await api.responses.create(
            model=MODEL,
            stream=True,
            input=response_input(
                concept, {"type": "input_image", "image_url": image_data_url(path)}
            ),
        )
        # The parser returns on the terminal event, so stream_events is still
        # suspended over the response body. Close it here, before the response,
        # or the loop's asyncgen finalizer aclose()s a generator that is running.
        async with stream, aclosing(stream_events(stream)) as events:
            return await parse_image_events(events)
```

The API does not send `response.output_text.done`, which the parser needs, so the recipe adds it:

```python
async def stream_events(stream: AsyncIterable[Any]) -> AsyncIterator[ResponsesEventLike]:
    """Convert the SDK's typed events to the plain Responses-event dicts the parser
    consumes, and finalize each output-text lane. The API streams
    `response.content_part.done` but not `response.output_text.done`, which the
    parser uses to close a lane, so synthesize it from the content part."""
    completed_lanes: set[tuple[object, object, object]] = set()
    async for event in stream:
        data = event.model_dump() if hasattr(event, "model_dump") else dict(event)
        lane = (
            data.get("item_id"),
            data.get("output_index"),
            data.get("content_index"),
        )
        if data.get("type") == "response.output_text.done":
            if lane not in completed_lanes:
                completed_lanes.add(lane)
                yield data
            continue
        yield data
        part = data.get("part")
        if (
            data.get("type") == "response.content_part.done"
            and lane not in completed_lanes
            and isinstance(part, dict)
            and part.get("type") == "output_text"
            and isinstance(part.get("text"), str)
        ):
            completed_lanes.add(lane)
            yield {
                "type": "response.output_text.done",
                "item_id": data.get("item_id"),
                "output_index": data.get("output_index"),
                "content_index": data.get("content_index"),
                "text": part["text"],
            }


async def parse_image_events(
    events: AsyncIterable[ResponsesEventLike],
) -> ImageSegmentationResult:
    return await parse_responses_stream(
        events, image_segmentation_format()
    ).final_result()
```

Check the result before using it:

```python
def validate_result(result: SegmentationResult) -> None:
    if result.outcome.status != "completed":
        reason = getattr(result.outcome, "reason", "unknown")
        detail = getattr(result.outcome, "detail", None)
        raise RuntimeError(f"Segmentation was incomplete: {reason} ({detail})")
    errors = [item for item in result.diagnostics if item.severity == "error"]
    if errors:
        messages = "; ".join(f"line {item.line}: {item.message}" for item in errors)
        raise RuntimeError(f"The parser rejected records: {messages}")
```

TypeScript:

```typescript
export async function segmentImage(
  filename: string,
  concept: string,
): Promise<ImageSegmentationResult> {
  const bytes = await readFile(filename);
  const image = {
    type: 'input_image',
    image_url: `data:${mediaType(filename)};base64,${bytes.toString('base64')}`,
  };
  const stream = await client().responses.create({
    model: MODEL,
    stream: true,
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    input: responseInput(concept, image) as any,
  });
  return parseImageStream(normalizedEvents(stream)).finalResult;
}
```

Run the recipe's script:

```bash
python python/01_segment_image.py assets/ducks.jpg \
  --concept duck \
  --output output/python-image
```

One mask record of `summary.json`:

```json
      { "object_id": "0", "frame": null, "encoding": "lossless", "width": 174, "height": 203, "foreground_pixels": 10063 }
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"sam-3.1"` |
| `stream` | `True` in every SAM request |
| `input_text.text` | One short noun phrase, such as `duck` |
| `input_image.image_url` | Base64 data URL of the image |
| `outcome` | `summary.json`: `"completed"`; the script stops on any other status |
| `boxes` | `summary.json`: `object_id`, `frame`, `left`, `top`, `right`, `bottom` |
| `masks` | `summary.json`: `object_id`, `frame`, `encoding`, `width`, `height`, `foreground_pixels` |
| `tracks` | `summary.json`: `object_id`, `first_frame`, `last_frame`, `visible_frames` (video) |
| `diagnostics` | `summary.json`: `severity`, `code`, `line`, `message` |
| `--concept` | Script flag; repeat it to send one request per noun phrase |
| `--output` | Script flag; directory for `summary.json` and `mask-*.svg` |

## Notes

- **License:** `meta_sam_parser` (Python) and `@meta-sam/parser` (npm) are distributed under the SAM License, not the MIT license of this code. Read it before you install or ship them. Their own API is not documented here; the `summary.json` fields above are what the cookbook's own code writes.
- The Python recipe also imports `openai`. `requirements.txt` lists `openai>=1.0` and `meta_sam_parser` without a version; `package.json` lists `@meta-sam/parser` `^0.0.10` and `openai` `^4.104.0`.
- A completed request with zero masks is a valid empty match, not an API error.
- In the source's example the mask is 174x203, exactly the width and height of its box (751, 290 to 925, 493). This suggests that a mask covers its box, not the whole image, but the source does not state the coordinate system.
- `write_outputs` creates the directory and overwrites `summary.json` and same-numbered `mask-*.svg` files. Masks left by an earlier, larger run are not removed.
- `response_input` is shared with video; only the media part differs. See [Segment a video](./segment-video.md).
- `parse_responses_stream` and `image_segmentation_format` (Python), and `parseImageStream` (TypeScript), come from the parser package. `client()`, `MODEL`, `mediaType`, `responseInput`, and `normalizedEvents` are the TypeScript helpers of the same file, omitted here. Imports are omitted too.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/sam_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/01_segment_image.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/typescript/sam-api.ts (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/requirements.txt (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/package.json (commit a734562; retrieved 2026-12-23)

## Related

- [Segment a video (SAM)](./segment-video.md)
- [Responses streaming](../responses/streaming.md)
- [Vision input](../chat-completions/vision-input.md)
