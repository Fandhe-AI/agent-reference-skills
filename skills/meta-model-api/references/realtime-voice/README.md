# realtime-voice

| Name | Description | Path |
| --- | --- | --- |
| Realtime Voice session and handshake | `wss://api.meta.ai/v1/voice/realtime` opens a speech-to-speech session with `muse-realtime-voice-1.0`; the first frame carries the key and the session settings. | [session-handshake.md](./session-handshake.md) |
| Audio and turn-taking | Send 24 kHz PCM as base64 in `input_audio_buffer.append`; the server detects the end of a turn, replies with audio, and stops when the user interrupts. | [audio-and-turns.md](./audio-and-turns.md) |
| Developer notes | A developer `instruction` item adds text to a running voice session, either as silent context or as something to act on now. | [developer-notes.md](./developer-notes.md) |
| Server-side delegation | With `"type": "RESPONSES"`, the voice model hands a request to a Muse model that the API runs; that model calls your function tools, and your server returns text. | [server-delegation.md](./server-delegation.md) |
| Client-side delegation | With `"type": "CLIENT"`, the voice model hands a request to your own code, which does the work and returns text for the model to speak. | [client-delegation.md](./client-delegation.md) |
| Server-side relay | A relay keeps the Model API key on your server: the browser connects to the relay, and only the relay opens the Realtime Voice session. | [server-side-relay.md](./server-side-relay.md) |
| LiveKit Agents | `RealtimeModel` from the LiveKit Meta plugin puts `muse-realtime-voice-1.0` in an `AgentSession`, with no separate speech-to-text, text-to-speech, or VAD. | [livekit.md](./livekit.md) |
| Pipecat | `MetaRealtimeLLMService` puts `muse-realtime-voice-1.0` in a Pipecat pipeline, with a hosted Muse model or your own worker for delegated requests. | [pipecat.md](./pipecat.md) |
