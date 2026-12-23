---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md
---

# Segment a video (SAM)

Upload a video, then send its `file_id` as `input_video` with a noun phrase to `sam-3.1` to get boxes, masks, and tracks per frame.

## Signature / Usage

```python
async def segment_video(file_id: str, concept: str) -> VideoSegmentationResult:
    if not file_id.startswith("file-"):
        raise ValueError("Expected a Files API ID beginning with 'file-'.")
    async with client() as api:
        stream = await api.responses.create(
            model=MODEL,
            stream=True,
            input=response_input(concept, {"type": "input_video", "file_id": file_id}),
        )
        # See segment_image: close the event generator before the response.
        async with stream, aclosing(stream_events(stream)) as events:
            parsed = parse_responses_stream(events, video_segmentation_format())
            # Claim final_result() inside the context manager: aclose() rejects
            # the result of a stream the consumer has not finished draining.
            async with parsed:
                await report_snapshots(parsed)
                return await parsed.final_result()
```

Progress from cumulative snapshots:

```python
async def report_snapshots(
    parsed: ParsedResponsesStream[VideoSegmentationSnapshot, VideoSegmentationResult],
) -> None:
    async for snapshot in parsed:
        if snapshot.revision == 1 or snapshot.revision % 30 == 0:
            print(
                f"revision={snapshot.revision} records={len(snapshot.records)}",
                flush=True,
            )
```

Upload first, or reuse an earlier upload:

```python
    if args.file_id is None:
        if not args.video.is_file():
            raise FileNotFoundError(args.video)
        print(f"Uploading {args.video}...")
        file_id = await upload_video(args.video)
        print(f"Uploaded as {file_id}")
    else:
        file_id = args.file_id

    result = await segment_video(file_id, args.concept)
    write_outputs(args.output, [(args.concept, result)])
```

TypeScript:

```typescript
export async function segmentVideo(
  fileId: string,
  concept: string,
): Promise<VideoSegmentationResult> {
  if (!fileId.startsWith('file-')) {
    throw new Error("Expected a Files API ID beginning with 'file-'.");
  }
  const stream = await client().responses.create({
    model: MODEL,
    stream: true,
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    input: responseInput(concept, { type: 'input_video', file_id: fileId }) as any,
  });
  const parsed = parseVideoStream(normalizedEvents(stream));
  for await (const snapshot of parsed) {
    if (snapshot.revision === 1 || snapshot.revision % 30 === 0) {
      console.log(`revision=${snapshot.revision} records=${snapshot.records.length}`);
    }
  }
  return parsed.finalResult;
}
```

Run the recipe's script:

```bash
python python/02_upload_and_segment_video.py assets/pingpong.mp4 \
  --concept "ping pong ball" \
  --output output/python-video
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"sam-3.1"` |
| `stream` | `True` |
| `input_video.file_id` | Id from `POST /v1/files` with `purpose="user_data"`; starts with `file-` |
| `input_text.text` | One short noun phrase, such as `ping pong ball` |
| `tracks` | `summary.json`: `object_id`, `first_frame`, `last_frame`, `visible_frames` |
| `boxes[].frame`, `masks[].frame` | `summary.json`: frame index of the record |
| `--file-id` | Script flag; reuses an upload instead of a video path |

## Notes

- **License:** the parser packages `meta_sam_parser` and `@meta-sam/parser` are under the SAM License, not MIT. See [Segment an image](./segment-image.md).
- `input_video` appears in the source only for SAM segmentation. Asking a text model about a video is not shown.
- The final result contains the complete frame and object history.
- Each snapshot printed by `report_snapshots` is cumulative.
- Drain the snapshots before the parser context closes; the source notes that it rejects the result of a stream that was not fully read.
- The recipe's upload reads the whole file into memory. Its code is in [Upload a file](../files/upload.md).
- Size and length limits, accepted containers, and deletion of the uploaded file are not shown in the source. The TypeScript helper maps only `.mp4` and `.mov` for video.
- `client()`, `response_input()`, and `stream_events()` are on the [image page](./segment-image.md). `parse_responses_stream`, `video_segmentation_format`, and `parseVideoStream` come from the parser package. Imports are omitted.
- Call `validate_result` before using a result, as on the image page.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/sam_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/02_upload_and_segment_video.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/typescript/sam-api.ts (commit a734562; retrieved 2026-12-23)

## Related

- [Segment an image (SAM)](./segment-image.md)
- [Upload a file](../files/upload.md)
