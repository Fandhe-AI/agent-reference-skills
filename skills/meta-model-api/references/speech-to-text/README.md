# speech-to-text

| Name | Description | Path |
| --- | --- | --- |
| Realtime transcription (WebSocket) | `wss://api.meta.ai/v1/asr/realtime` takes raw PCM while the speaker is still talking and returns transcript events from `muse-voice-transcribe-1.0`. | [realtime-stream.md](./realtime-stream.md) |
| Transcribe a recording (HTTP) | `POST https://api.meta.ai/v1/asr/transcribe` uploads a whole WAV file and returns one JSON response. | [transcribe-file.md](./transcribe-file.md) |
| Transcription modes and limits | Modes, audio formats, biasing, and cutoffs shared by the two `muse-voice-transcribe-1.0` endpoints. | [modes-and-limits.md](./modes-and-limits.md) |
