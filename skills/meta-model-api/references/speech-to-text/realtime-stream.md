---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/utils.py
---

# Realtime transcription (WebSocket)

`wss://api.meta.ai/v1/asr/realtime` takes raw PCM while the speaker is still talking and returns transcript events from `muse-voice-transcribe-1.0`.

## Signature / Usage

The first frame is the handshake, with the credential inside the JSON:

```python
    handshake = {
        "mode": mode,
        # The credential rides inside the handshake JSON rather than in an HTTP
        # `Authorization` header, because a browser cannot set headers on a
        # WebSocket. An unrecognised token is rejected here, before any audio.
        "authorization": {"accessToken": token},
        # Enum fields travel as their NAME string, never a number.
        "audioEncoding": encoding,
        "model": model,
        # Each partial replaces the last, which is what the CLIs render in
        # place. `DELTA` is also accepted, but this recipe does not use it.
        "partialMode": "CUMULATIVE",
        "emitAudioProgress": False,
    }
```

Connect, read the answer to the handshake, then send audio:

```python
    async with websockets.connect(resolved_url, max_size=None) as ws:
        await ws.send(json.dumps(handshake))

        # Read the handshake response before sending any audio. The server
        # always answers the handshake first, so a rejected one (unknown model,
        # unsupported mode, bad credential) surfaces here as a clean error
        # rather than as a closed socket midway through the upload.
        try:
            ack = _normalize(json.loads(await ws.recv()))
        except websockets.exceptions.ConnectionClosed as exc:
            raise (
                _closed(exc) or StreamError("closed before the handshake response")
            ) from exc
        if ack["type"] == "error":
            raise StreamError(ack.get("message", "handshake rejected"))
        yield ack
```

Send binary frames at real time, then close the input with `endStream`:

```python
async def _send_audio(
    ws: Any, chunks: Any, *, pace: bool, encoding: str, end_frame: str
) -> None:
    """Stream audio, then half-close the input.

    Runs as a background task so the caller can read events while this uploads.
    """
    # Derive elapsed audio from the bytes actually sent rather than assuming
    # every chunk is full-sized: the last chunk of a file usually is not, and a
    # caller may hand us variable-sized ones.
    bytes_per_second = SAMPLE_RATES[encoding] * 2
    started = time.monotonic()
    elapsed_audio = 0.0
    async for chunk in _as_async(chunks):
        await ws.send(chunk)  # binary frame
        elapsed_audio += len(chunk) / bytes_per_second
        if pace:
            # Pace against an absolute schedule rather than sleeping a fixed
            # amount per chunk: that way slow sends catch up instead of
            # drifting further behind and tripping the real-time monitor.
            behind = started + elapsed_audio - time.monotonic()
            if behind > 0:
                await asyncio.sleep(behind)

    # Pausing is not enough: this half-closes the audio input while leaving the
    # socket open for the events still in flight.
    await ws.send(end_frame)
```

```python
        sender = asyncio.create_task(
            _send_audio(
                ws,
                chunks,
                pace=pace,
                encoding=encoding,
                end_frame=json.dumps({"type": "endStream"}),
            )
        )
```

Read the events:

```python
            if kind == "session":
                print(f"session {event['sessionId']}", file=sys.stderr)

            elif kind == "transcript":
                # Partials are cumulative: each one replaces the last, so
                # rewrite the line rather than appending to it. Truncate a
                # partial to the terminal width as well as padding to it -- one
                # that is longer wraps onto a second row, and the carriage
                # return then only rewinds that row, so partials would stack
                # instead of overwriting. The final transcript is the result
                # rather than a progress line, so it is printed whole.
                if event["final"]:
                    _clear_line(width)
                    print(event["transcript"])
                else:
                    print(
                        f"{event['transcript'][:width]:<{width}}", end="\r", flush=True
                    )

            elif kind == "speaker":
                # Labels the span of speech that preceded this event. Labels are
                # bare letters -- `A`, `B` -- on both endpoints.
                if event["label"] != speaker:
                    speaker = event["label"]
                    _clear_line(width)
                    print(f"[{speaker}]", flush=True)

            elif kind == "speechComplete":
                # The whole-turn transcript. It arrives asynchronously, so
                # correlate turns by matching turnId, not by arrival order and
                # not by assuming the numbering starts anywhere in particular.
                _clear_line(width)
                print(f"turn {event['turnId']}: {event['transcript'].strip()}")
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `mode` | `PUSH_TO_TALK` (default), `ENDPOINTING`, `DIARIZATION`; see [modes and limits](./modes-and-limits.md) |
| `authorization.accessToken` | The Model API key, without `Bearer` |
| `audioEncoding` | `PCM_24KHZ` or `PCM_16KHZ`, sent as the name string |
| `model` | `"muse-voice-transcribe-1.0"` |
| `partialMode` | `"CUMULATIVE"`; `"DELTA"` is accepted but not used by the recipe |
| `emitAudioProgress` | `False` in the recipe |
| `keywords`, `languageBias` | Optional lists of strings that bias recognition |
| `{"type": "endStream"}` | Text frame that ends the audio input and keeps the socket open for remaining events |
| `sessionId` | In the answer to the handshake, which has no `type` |
| `transcript` | Event with `transcript` and `final` |
| `speaker` | Event with `label` (`A`, `B`); labels the speech before it |
| `speechComplete` | Event with `turnId` and `transcript` for a whole turn |
| `error` | Event with `message` |

## Notes

- The key travels in the handshake because a browser cannot set headers on a WebSocket. That does not make it safe in a browser: anyone who loads the page could read it. Keep the key on a server.
- The field is `accessToken` here and `access_token` in [Realtime Voice](../realtime-voice/session-handshake.md).
- Unrecognized handshake fields are ignored without an error, so a misspelled field looks like a working one.
- Partials are cumulative: each one replaces the last. `final: true` marks the finished transcript.
- In `DIARIZATION`, the README gives the turn order `speechStart`, partials, `speaker`, `speechEnd`, `speechComplete`. `speechComplete` arrives asynchronously, so match turns by `turnId`.
- The audio is mono 16-bit PCM without a WAV header. The recipe sends 80 ms chunks; the server does not require that size.
- Do not pace microphone input: it is already real time.
- The `ws`, `model`, `mode`, `encoding`, `token`, `chunks`, `pace`, and `url` names are parameters of `transcribe_stream()`. `_normalize()` gives the untyped answer the type `session`, `_as_async()` accepts plain and async iterables, and `_closed()` turns close codes into errors. They and the imports are omitted.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/utils.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/transcribe_stream.py (commit a734562; retrieved 2026-12-23)

## Related

- [Transcription modes and limits](./modes-and-limits.md)
- [Transcribe a recording (HTTP)](./transcribe-file.md)
