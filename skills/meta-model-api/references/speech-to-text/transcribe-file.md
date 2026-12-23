---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/utils.py
---

# Transcribe a recording (HTTP)

`POST https://api.meta.ai/v1/asr/transcribe` uploads a whole WAV file and returns one JSON response.

## Signature / Usage

```python
    request: dict[str, Any] = {
        "mode": mode,
        "model": model,
        AUDIO_FORMAT_FIELD: AUDIO_FORMAT_VALUE,
    }
    if keywords:
        request["keywords"] = keywords
    if language_bias:
        request["languageBias"] = language_bias

    with open(path, "rb") as audio:
        response = requests.post(
            url or DEFAULT_TRANSCRIBE_URL,
            params={"sessionId": session_id} if session_id else None,
            headers={"Authorization": f"{AUTH_SCHEME} {token}"},
            files={
                # The params travel as a JSON part, not as form fields.
                "request": (None, json.dumps(request), "application/json"),
                "audio": (os.path.basename(path), audio),
            },
            timeout=timeout,
        )
```

Read the response:

```python
    # Read every field defensively: `turns` is absent outside the speech modes,
    # and `speaker` is present only in DIARIZATION.
    turns = result.get("turns")
    if turns:
        # Speech modes return the transcript split into turns, with timings.
        # Diarization adds a speaker label to each one.
        for turn in turns:
            who = f"{turn['speaker']}: " if turn.get("speaker") else ""
            start = (turn.get("startMs") or 0) / 1000
            print(f"[{start:7.2f}s] {who}{turn.get('transcript', '')}")
    else:
        print(result.get("transcript", ""))
```

Convert other formats first:

```bash
ffmpeg -i input.mp3 -ac 1 -ar 24000 -sample_fmt s16 sample.wav
```

Run the recipe's script:

```bash
python transcribe_file.py interview.wav --mode DIARIZATION
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `Authorization` | `Bearer` and the Model API key, as an HTTP header |
| `request` | Multipart part with JSON (`application/json`) |
| `request.mode` | `PUSH_TO_TALK` (default), `ENDPOINTING`, `DIARIZATION` |
| `request.model` | `"muse-voice-transcribe-1.0"` |
| `request.audioEncoding` | `"WAV"` |
| `request.keywords`, `request.languageBias` | Optional lists of strings |
| `audio` | Multipart part with the file |
| `sessionId` | Optional query parameter, a correlation id you choose |
| `transcript`, `audioDurationMs`, `sessionId` | Response fields |
| `turns[]` | `startMs`, `transcript`, and `speaker`; present only in what the source calls the speech modes, with `speaker` only in `DIARIZATION` |

## Notes

- The source does not say which modes count as speech modes, so handle a missing `turns` as the recipe does.
- The JSON parameters are one multipart part, not separate form fields.
- The limit is 10 minutes of audio or 32 MB, whichever comes first. The recipe checks the size before the upload.
- Hints that the recipe attaches to HTTP errors: 400 for audio over 10 minutes or a malformed request, 401 for a credential that was not accepted, 413 for a body over 32 MB, 429 for the rate limit, 500 when the server exceeds its processing budget.
- The upload is not paced, unlike the [WebSocket endpoint](./realtime-stream.md).
- The recipe's timeout is 300 seconds.
- `AUDIO_FORMAT_FIELD` is `"audioEncoding"`, `AUDIO_FORMAT_VALUE` is `"WAV"`, and `AUTH_SCHEME` is `"Bearer"`. `path`, `token`, `mode`, `model`, `session_id`, and `url` are parameters of `transcribe_recording()`, and `result` is its return value.
- `interview.wav` is a placeholder for your own recording.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/utils.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/06_muse_voice/01_voice_api_fundamentals/transcribe_file.py (commit a734562; retrieved 2026-12-23)

## Related

- [Transcription modes and limits](./modes-and-limits.md)
- [Realtime transcription (WebSocket)](./realtime-stream.md)
