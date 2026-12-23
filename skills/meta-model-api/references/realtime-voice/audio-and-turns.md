---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Audio and turn-taking

Send 24 kHz PCM as base64 in `input_audio_buffer.append`; the server detects the end of a turn, replies with audio, and stops when the user interrupts.

## Signature / Usage

Send 40 ms chunks in real time, with silence when there is no speech:

```python
    async def stream_recording(self) -> None:
        """With --audio, play the recording in place of the microphone, in real time, then silence: a session
        the client sends nothing on is closed after a while, and a coding task can take minutes."""
        size = CHUNK * 2
        while True:
            chunk = bytes(self.recording[:size]).ljust(size, b"\x00")
            del self.recording[:size]
            await self.ws.send(
                event(
                    "input_audio_buffer.append", audio=base64.b64encode(chunk).decode()
                )
            )
            await asyncio.sleep(CHUNK / RATE)
```

Play the reply, and drop it when the user starts talking:

```python
            elif kind == "response.created":
                self.replying = True
                self.drop_audio = False
```

```python
            elif (
                kind == "response.output_audio.delta"
                and not self.drop_audio
                and not self.args.audio
            ):
                with self.lock:
                    self.playback.extend(base64.b64decode(message["delta"]))
```

```python
            elif kind == "input_audio_buffer.speech_started":
                # A new user turn. If the model is talking, the server stops it; drop what's buffered here too.
                self.turn += 1
                self.turn_text, self.turn_recorded = "", False
                self.unfinished.append(self.turn)
                self.user_speaking = True
                self.drop_audio = True
                with self.lock:
                    self.playback.clear()
```

Read a test recording in the format the API takes:

```python
def read_recording(path: Path) -> bytes:
    """The samples of a 24 kHz, mono, 16-bit WAV file: the format the API takes."""
    with wave.open(str(path), "rb") as wav:
        if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (RATE, 1, 2):
            raise SystemExit(
                f"{path} must be 24 kHz, mono, 16-bit: make it with make_test_audio.py"
            )
        return wav.readframes(wav.getnframes())
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `input_audio_buffer.append` | Client event with `audio`: base64 PCM, 16-bit mono, 24 kHz |
| `turn_detection.create_response` | `True`: a detected turn triggers a reply automatically |
| `turn_detection.vad_settings` | `{"type": "native_vad", "endpointing_delay_ms": 600}` |
| `response.create` | Client event that asks for a reply |
| `response.created`, `response.done` | Start and end of a reply; `response.id`, and `response.status` (`cancelled` when cut off) |
| `response.output_audio.delta` | Reply audio in `delta`, base64 PCM |
| `response.output_audio_transcript.done` | `transcript` of the reply, `response_id` |
| `input_audio_buffer.speech_started`, `input_audio_buffer.speech_stopped` | The user starts or stops talking |
| `conversation.item.input_audio_transcription.delta` | Part of the user's transcript in `delta` |
| `conversation.item.input_audio_transcription.completed` | Final `transcript` of the user's turn |

## Notes

- Hold microphone audio back until `session.created`; the relay discards what comes earlier. Otherwise the backlog goes out at once, and the server closes sessions fed far above real time. The closing is stated only in the recipe's `AGENTS.md`.
- Keep sending audio, or silence, for the whole session so that it does not close as idle.
- On an interruption the server ends its reply, but your client has to clear its own playback buffer.
- Use echo cancellation or headphones. Otherwise the model hears its own voice and answers it.
- The API takes no typed user messages. Use speech for the user's side, and [developer notes](./developer-notes.md) for text.
- While a reply runs, `response.create` is queued behind it. After the reply, it needs a new conversation item; without one it is rejected.
- The final transcript of a turn can arrive after the model has already replied or delegated.
- The recipe's `--audio` mode plays no reply audio, which is why the delta branch checks `self.args.audio`.
- `CHUNK` is 40 ms of samples (960) in `voice_coding_agent.py`, and each sample is 2 bytes. `event()` is on the [handshake page](./session-handshake.md). The class around the excerpts and the imports are omitted.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/check.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/voice_coding_agent.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/AGENTS.md (commit a734562; retrieved 2026-12-23)

## Related

- [Realtime Voice session and handshake](./session-handshake.md)
- [Developer notes](./developer-notes.md)
