# Video Understanding

The native `video_read` tool lets the model inspect parts of a video file, either from a file uploaded with the Files API (hosted reads) or from your app answering `video_read` calls (client reads). Only GPT-6.3 Astra currently supports video understanding.

## Signature / Usage

Upload the video with `purpose` set to `user_data`, then reference its file ID:

```python
from openai import OpenAI

client = OpenAI()
video_file_id = "file-abc123"

response = client.responses.create(
    model="gpt-6.3-astra",
    tools=[{"type": "video_read", "execution": "server"}],
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_video_reference",
                    "execution": "server",
                    "file_id": video_file_id,
                },
                {
                    "type": "input_text",
                    "text": "Where did each shot land? Include the timestamp of the first bounce after each hit.",
                },
            ],
        }
    ],
)
print(response.output_text)
```

Client read: the model returns a `video_read_call`, and the app answers with a `video_read_call_output` for the same `call_id`:

```json
{
  "type": "video_read_call",
  "id": "vrc_123",
  "call_id": "call_123",
  "execution": "client",
  "status": "completed",
  "video_id": "checkout",
  "start_seconds": 1,
  "end_seconds": 3,
  "modalities": ["frames", "audio"],
  "frames": { "fps": 2, "size": { "width": 768, "height": 432 } },
  "compression": 0.05
}
```

```json
{
  "type": "video_read_call_output",
  "call_id": "call_123",
  "execution": "client",
  "status": "completed",
  "output": {
    "frames": [
      { "timestamp_seconds": 1, "image_url": "data:image/jpeg;base64,..." },
      { "timestamp_seconds": 1.5, "image_url": "data:image/jpeg;base64,..." },
      { "timestamp_seconds": 2, "image_url": "data:image/jpeg;base64,..." },
      { "timestamp_seconds": 2.5, "image_url": "data:image/jpeg;base64,..." }
    ],
    "audio": { "start_seconds": 1, "audio_url": "data:audio/wav;base64,..." }
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `execution` | `server` \| `client` | Set `client` on both the tool and the video reference for client reads |
| `modalities` | `["frames", "audio"]` | What the call asks for; return all requested ones in one output |
| `frames.fps` / `frames.size` / `frames.crop` | number / object / object | Sampling rate, output size, and crop (source pixels from the top left, applied before resizing) |
| `compression` | number | Preserve the returned value during replay |
| `video_metadata_call_output` | item | `duration_seconds`, `width`, `height`, `source_fps`, `has_audio` for a metadata request |

## Notes

- Use client reads to keep the original file in your own storage, for example when the project has regional processing restrictions.
- Frames: inline JPEG or PNG in strictly increasing timestamp order, seconds from the start of the source, stopping before `end_seconds` or the end of the video.
- Audio: one inline WAV or M4A clip starting at `start_seconds`, at least 12.5 ms long; omit it for a silent source when returning frames.
- If a read cannot be fulfilled, return a short explanation as an `output` string with the same `call_id` and `status: "completed"`; keep local paths and private decoder errors out of it.
- Limits: each image up to 50 MiB before encoding, each audio data URL up to 50 MiB, all inline data URLs in a request (including replayed items and URL prefixes) under 512 MiB in total; decoded audio, including earlier read results, counts toward a 64 MiB limit. On `audio_too_large`, start a new request with a text summary and the time range, without `previous_response_id` and earlier clips.
- A hosted read can return only audio or only frames even when both are requested: check `output.audio.start_seconds` and each frame's `timestamp_seconds`. A missing result or `output`, or a diagnostic string, means coverage is unknown.
- Stored responses: send only the new results with `previous_response_id`. Stateless requests (including Zero Data Retention): `store: false`, include `reasoning.encrypted_content` from the first request, and append the full output plus results to the input.
- Background mode requires `store: false`, with the history in `input` and no `previous_response_id`.
- With compaction, return pending client results first and keep the original video available; re-add the video reference if the compacted history no longer includes it.
- There is no separate fee for a video read; you pay for the frames and audio processed, including repeated reads of the same segment.
- Hosted processing uses a temporary copy (deleted after each read under Zero Data Retention); the Files API upload stays until you delete it or it expires.
- Source: https://developers.openai.com/api/docs/guides/tools-video-understanding (fetched 2026-12-23).

## Related

- [Using Tools](./tools-overview.md)
- [File Search](./file-search.md)
