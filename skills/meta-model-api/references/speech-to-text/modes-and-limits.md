---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md
---

# Transcription modes and limits

Modes, audio formats, biasing, and cutoffs shared by the two `muse-voice-transcribe-1.0` endpoints.

## Signature / Usage

```python
SAMPLE_RATES: dict[str, int] = {"PCM_16KHZ": 16000, "PCM_24KHZ": 24000}
```

```python
MODES = ("PUSH_TO_TALK", "ENDPOINTING", "DIARIZATION")
DEFAULT_MODE = MODES[0]
```

What each close code of the WebSocket endpoint means:

```python
    code = getattr(exc, "code", None)
    if code == 1000:
        return None
    reason = (getattr(exc, "reason", "") or "").strip()
    advice = {
        1008: "bad request, or audio was paced too slowly or too fast",
        1011: "server error, or the maximum session duration was reached",
        1013: "rate limited; back off and reconnect",
    }.get(code, "connection closed unexpectedly")
    detail = f": {reason}" if reason else ""
    return StreamError(f"[{code}] {advice}{detail}")
```

Bias the transcription (repeat a flag for several values):

```bash
python transcribe_stream.py standup.wav --keywords Anaya --keywords Kolkata
python transcribe_file.py interview.wav --language-bias english
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

### Modes

| Name | Description |
| --- | --- |
| `PUSH_TO_TALK` | You end the turn: push-to-talk, or a file |
| `ENDPOINTING` | The model detects where speech starts and ends: dictation, voice agents |
| `DIARIZATION` | The model detects turns and adds speaker labels: meetings, interviews, calls |

### Biasing

| Name | Description |
| --- | --- |
| `keywords` | Names, jargon, and product words; `--keywords` in the scripts |
| `languageBias` | Expected language, such as `english`; `--language-bias` in the scripts |

### Cutoffs

| Condition | Result |
| --- | --- |
| No handshake within 10 seconds | Close code 1008 |
| More than 5 seconds of audio backlog | Close code 1008 |
| Audio below real time for 10 seconds | Close code 1008; send silence during gaps |
| Streaming session longer than 60 minutes | Close code 1011 |
| Rate limited | Close code 1013 |
| One-shot request over 10 minutes of audio | HTTP 400 |
| One-shot request over 32 MB | HTTP 413 |

## Notes

- Mode is fixed at the handshake and cannot change during a session.
- Two different cases: the README says a mode that the model does not serve is rejected before any audio is accepted, while a comment in `utils.py` says a mode name the server does not recognize is ignored. Check the spelling yourself.
- Biasing nudges the model and guarantees no exact spelling.
- Input is mono 16-bit audio at 24 kHz (native) or 16 kHz (resampled by the server).
- The README states 25 languages and lists none of them.
- Diarization covers speech that does not overlap. Labels are bare letters such as `A`.
- Pace against an absolute schedule, as [`_send_audio`](./realtime-stream.md) does. A fixed sleep per chunk adds up until the session is closed.
- The close-code excerpt is the body of `_closed(exc)`; a clean close (1000) returns `None`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/utils.py (commit a734562; retrieved 2026-12-23)

## Related

- [Realtime transcription (WebSocket)](./realtime-stream.md)
- [Transcribe a recording (HTTP)](./transcribe-file.md)
