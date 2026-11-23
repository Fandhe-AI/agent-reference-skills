---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams
---

# Send audio and video streams to Gemini Live API

How to configure and transmit audio and video data for real-time, bidirectional communication with Gemini models. Real-time audio needs strict adherence to sample rates and careful buffer management for low latency and natural interruptibility.

## Signature / Usage

### Send streaming audio

The send and receive snippets on this page are fragments: run inside an `async` function that holds an active Live API `session` (as in the `async with client.aio.live.connect(...) as session:` examples in [start-manage-session.md](./start-manage-session.md)), with `chunk_data` or `audio_queue` prepared as their comments say.

```python
import asyncio
# Assumes session is an active Live API session
# and chunk_data contains bytes of raw 16-bit PCM audio at 16 kHz.
from google.genai import types
# Send audio input data in chunks
await session.send_realtime_input(
    audio=types.Blob(data=chunk_data, mime_type="audio/pcm;rate=16000")
)
```

### Process streaming audio

The client must maintain a playback buffer. The server streams audio in chunks within `server_content` messages; the client decodes, buffers and plays the data.

Adapted (not in the official docs): creates one bounded queue to share with the playback worker. `maxsize=50` is an example, not a value from the docs; size it for your chunk size and acceptable latency (Notes).

```python
import asyncio

audio_queue = asyncio.Queue(maxsize=50)
```

Not in the official docs: the loop assumes audio-only 16-bit PCM; for other output, such as live avatar video, check `mime_type` and the byte length before converting.

Adapted (not in the official docs): in google-genai 3.6.1 `session.receive()` ends at `IDLE` (with no status, at `turn_complete`), so the loop calls it again until the connection closes, any other `errors.APIError` is re-raised (the check relies on google-genai 3.6.1 internals), `enqueue_latest` keeps the loop from waiting on playback by dropping audio from a full queue, and `dtype='<i2'` reads the little-endian output (Notes).

```python
import asyncio
# Assumes session is an active Live API session
# and audio_queue is an asyncio.Queue for buffering audio for playback.
import numpy as np
from google.genai import errors
from websockets.exceptions import ConnectionClosed

def enqueue_latest(queue, item):
    if not queue.full():
        return queue.put_nowait(item)
    items = [queue.get_nowait() for _ in range(queue.qsize())]
    audio = [i for i, x in enumerate(items) if x is not None]
    if audio:
        del items[audio[0]]
        items.append(item)
    for x in items:
        queue.put_nowait(x)
    for _ in items:
        queue.task_done()

try:
    while True:
        async for msg in session.receive():
            server_content = msg.server_content
            if server_content:
                # 1. Handle Interruption
                if server_content.interrupted:
                    print("\n[Interrupted] Flushing buffer...")
                    dropped = audio_queue.qsize()
                    # Clear the Python queue
                    while not audio_queue.empty():
                        try: audio_queue.get_nowait()
                        except asyncio.QueueEmpty: break
                    # Send signal to worker to reset hardware buffers if needed
                    audio_queue.put_nowait(None)
                    for _ in range(dropped):
                        audio_queue.task_done()
                    continue

                # 2. Process Audio chunks
                if server_content.model_turn:
                    for part in server_content.model_turn.parts:
                        if part.inline_data:
                            # Add PCM data to playback queue
                            enqueue_latest(audio_queue, np.frombuffer(part.inline_data.data, dtype='<i2'))
except (ConnectionClosed, errors.APIError) as e:
    if isinstance(e, errors.APIError) and not isinstance(e.__context__, ConnectionClosed):
        raise
    print(f"Connection closed: {e}")
```

### Send streaming video

Like the audio snippets, the first video snippet must run inside an `async` function that holds an active Live API `session` (as in the `async with client.aio.live.connect(...) as session:` examples in [start-manage-session.md](./start-manage-session.md)).

```python
import asyncio
# Assumes session is an active Live API session
# and chunk_data contains bytes of a JPEG image.
from google.genai import types
# Send video input data in chunks
await session.send_realtime_input(
    media=types.Blob(data=chunk_data, mime_type="image/jpeg")
)
```

Capture a frame, encode it as a JPEG blob and transmit it using the `realtime_input` message structure:

Adapted (not in the official docs): the loop runs in `try` and `cap.release()` in `finally`, and a failed JPEG encoding raises instead of sending (Notes).

```python
import cv2
import asyncio
from google.genai import types

async def send_video_stream(session):
    # Open webcam
    cap = cv2.VideoCapture(0)

    try:
        while True:
            ret, frame = cap.read()
            if not ret: break

            # 1. Resize to optimal resolution (768x768 max)
            frame = cv2.resize(frame, (768, 768))

            # 2. Encode as JPEG
            ok, buffer = cv2.imencode('.jpg', frame,)
            if not ok:
                raise RuntimeError("JPEG encoding failed")

            # 3. Send as realtime input
            await session.send_realtime_input(
                media=types.Blob(data=buffer.tobytes(), mime_type="image/jpeg")
            )

            # 4. Wait 1 second (1 FPS)
            await asyncio.sleep(1.0)
    finally:
        cap.release()
```

### Configure media resolution

Adapted (not in the official docs): `"low"` is written as `MEDIA_RESOLUTION_LOW` (Notes).

```python
config = {
    "response_modalities": ["audio"],
    "media_resolution": "MEDIA_RESOLUTION_LOW",
}
```

## Options / Props

| Name | Type | Default | Description |
|---|---|---|---|
| `media_resolution` | — | — | "Lower resolution reduces token usage and latency, while higher resolution improves detail recognition. Supported values include `low`, `medium`, and `high`." In google-genai 3.6.1 set `MEDIA_RESOLUTION_LOW`, `MEDIA_RESOLUTION_MEDIUM` or `MEDIA_RESOLUTION_HIGH` (Notes). |

## Notes

- Audio formats (from the source): "**Input audio**: Raw 16-bit PCM audio at 16 kHz, little-endian"; "**Output audio**: Raw 16-bit PCM audio at 24 kHz, little-endian".
- Video: "Gemini Live API expects a sequence of discrete image frames and supports video frames input at 1 FPS. For best results, use 768x768 resolution at 1 FPS."
- Adapted from the official docs: `dtype='int16'` uses the host's byte order; the source's output is "Raw 16-bit PCM audio at 24 kHz, little-endian", so the example uses `dtype='<i2'`.
- Adapted from the official docs: the source's `await audio_queue.put(...)` stops the receive loop on a full bounded queue, so a later `server_content.interrupted` is not read. `enqueue_latest` never waits: when playback falls behind, a full bounded queue loses its oldest audio (the source drops nothing) but keeps a queued `None`, and the new chunk is dropped if only `None` is queued. Removed items get `task_done()` after the re-puts, so `audio_queue.join()` stays accurate for a worker that calls `task_done()`. `maxsize=50` is an example, not from the docs. The default unbounded queue drops nothing and grows while playback lags.
- Adapted from the official docs: the source's playback snippet is one `async for msg in session.receive():`, which in google-genai 3.6.1 stops at the first `IDLE`, or `turn_complete` with no status, so later audio and interruptions would not be read; the example repeats it in `while True` as on start-manage-session.md. A close ends the loop. `_receive` raises `errors.APIError` for a close and for a server error frame that carries a `code`, so any other `errors.APIError` is re-raised; only the close has the `ConnectionClosed` as its `__context__`. With a websocket whose `recv` has no `decode` argument, a close is raised as `ConnectionClosed` itself, so the example catches that too. This relies on the google-genai 3.6.1 implementation and is not a documented API.
- The capture loop in `send_video_stream` ends only when a frame read fails (as written in the source).
- Not in the official docs: the overview lists `Video (live avatars)`; an odd byte length makes `np.frombuffer` raise `ValueError`.
- Not in the official docs: `cap.read()` and the JPEG encoding block the event loop, so a slow camera delays audio and interruption handling; a real app should run them off the loop (for example `asyncio.to_thread`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source sets `"media_resolution": "low"`; google-genai 3.6.1 names the `MediaResolution` members `MEDIA_RESOLUTION_LOW` / `MEDIA_RESOLUTION_MEDIUM` / `MEDIA_RESOLUTION_HIGH`, and `LiveConnectConfig` turns `"low"` into an unknown member with the warning "low is not a valid MediaResolution", so the example uses `MEDIA_RESOLUTION_LOW`; the table quotes the source's short values and adds the SDK member names.
- Adapted from the official docs: the capture example calls `cap.release()` after the loop, so an exception or cancellation in `send_realtime_input` or `asyncio.sleep` leaves the webcam open; the loop is wrapped in `try` / `finally`. The source also discards the success flag of `cv2.imencode` (`_, buffer = ...`); the example raises `RuntimeError` when it is false.

## Related

- [start-manage-session.md](./start-manage-session.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
- [live-api-reference.md](./live-api-reference.md)
