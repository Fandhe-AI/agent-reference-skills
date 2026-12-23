---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Realtime Voice session and handshake

`wss://api.meta.ai/v1/voice/realtime` opens a speech-to-speech session with `muse-realtime-voice-1.0`; the first frame carries the key and the session settings.

## Signature / Usage

```python
def handshake(api_key: str, mode: str) -> dict:
    """The first frame on the upstream socket. The key goes in bare, with no "Bearer " prefix."""
    audio_format = {"type": "audio/pcm", "rate": RATE}
    session: dict = {
        "instructions": INSTRUCTIONS + (NOTES_INSTRUCTIONS if mode == "notes" else ""),
        "audio": {
            "input": {
                "format": audio_format,
                # The server detects the end of each turn and replies on its own.
                "turn_detection": {
                    "create_response": True,
                    "vad_settings": {"type": "native_vad", "endpointing_delay_ms": 600},
                },
            },
            "output": {"format": audio_format},
        },
    }
    if mode == "look":
        session["delegation"] = {
            "type": "RESPONSES",
            "responses": {
                "model": DELEGATION_MODEL,
                "instructions": LOOK_BACKEND_INSTRUCTIONS,
                "reasoning": {"effort": "low"},
                "tools": [LOOK_TOOL],
            },
        }
    return {
        "model": REALTIME_MODEL,
        "authorization": {"access_token": api_key},
        "session": session,
    }
```

```python
            voice = await websockets.connect(
                REALTIME_URL, max_size=None, open_timeout=30
            )
```

```python
            await voice.send(json.dumps(handshake(os.environ["MODEL_API_KEY"], mode)))
```

Every later frame is an envelope with the event under `message`:

```python
def event(event_type: str, **fields) -> str:
    return json.dumps(
        {
            "event_id": f"evt_{uuid.uuid4().hex}",
            "type": event_type,
            "message": {"type": event_type, **fields},
        }
    )
```

```python
def unwrap(raw: str | bytes) -> dict:
    """The event inside a frame, with its type set."""
    frame = json.loads(raw)
    message = frame.get("message") if isinstance(frame.get("message"), dict) else {}
    return {"type": message.get("type") or frame.get("type") or "", **message}
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-realtime-voice-1.0"` |
| `authorization.access_token` | The Model API key, without `Bearer` |
| `session.instructions` | Instructions for the voice model |
| `session.audio.input.format`, `session.audio.output.format` | `{"type": "audio/pcm", "rate": 24000}` |
| `session.audio.input.turn_detection` | `create_response` and `vad_settings`; see [audio and turns](./audio-and-turns.md) |
| `session.audio.output.voice` | Optional voice id, such as `rain` |
| `session.delegation` | `{"type": "RESPONSES", ...}` for [server-side](./server-delegation.md) or `{"type": "CLIENT"}` for [client-side](./client-delegation.md) delegation |
| `session.delegation_instructions` | Client-side delegation only |
| `event_id`, `type`, `message` | Envelope of every frame after the handshake |
| `session.created` | Event that says the session has started; reports its settings |
| `error` | Event with `error.message`; a refused handshake sends it before the socket closes |

## Notes

- The handshake has to arrive within 30 seconds after the socket opens. The recipe's `AGENTS.md` states this; the code does not show it. `open_timeout=30` in the example limits connecting, which is something else.
- The key opens the session, so whoever opens the socket holds the key. For browsers and mobile apps, use a [server-side relay](./server-side-relay.md).
- `session.created` includes the instructions and tools. Do not forward it as is to a browser.
- `make_test_audio.py` sends its envelopes without `event_id`, while the relay includes one.
- A session lasts up to 60 minutes and closes after 10 idle minutes.
- The team is billed for connected session time, silence included, so close sessions you no longer need.
- The full list of voices is not in the source. It says that an unknown voice id falls back to `jade` and that `session.created` reports the voice in use.
- Setting details that the recipes do not use are not covered here.
- `REALTIME_URL` is the URL above, `REALTIME_MODEL` the model, and `RATE` is 24000. `INSTRUCTIONS`, `NOTES_INSTRUCTIONS`, `DELEGATION_MODEL`, `LOOK_BACKEND_INSTRUCTIONS`, `LOOK_TOOL`, and the imports are omitted.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/make_test_audio.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Audio and turn-taking](./audio-and-turns.md)
- [Server-side relay](./server-side-relay.md)
- [Realtime transcription (WebSocket)](../speech-to-text/realtime-stream.md)
