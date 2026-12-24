# Voice Mode

Enable hands-free voice interaction in the CLI using push-to-talk recording with STT and TTS providers.

```bash
# Install the voice extra through PM (CLI audio + local Faster-Whisper STT where supported)
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['voice'], explicit=True)"

# Install system audio dependencies (macOS)
brew install portaudio ffmpeg opus

# Install system audio dependencies (Linux)
sudo apt install portaudio19-dev ffmpeg libopus0
```

Adapted (not in the official docs): a shortened config (most keys omitted, the `silence_*` keys moved up) with `stt.provider` set to `groq` instead of `local`, and shortened or changed comments.

```yaml
# ~/.hermes/config.yaml
voice:
  record_key: "ctrl+b"         # Push-to-talk key
  silence_threshold: 200       # RMS level for speech detection
  silence_duration: 3.0        # Seconds of silence before auto-stop
  auto_tts: false              # Enable automatic spoken replies in gateway chats
  auto_tts_mode: "all"         # "all" (legacy default) | "voice_only"
  concise_responses: true      # Brief, speakable replies when the reply is heard (CLI, TUI, Desktop, messaging)

stt:
  provider: "groq"             # local | groq | openai | mistral | xai | elevenlabs | deepinfra | gemini

tts:
  provider: "edge"             # edge (free) | elevenlabs | openai | neutts | minimax | mistral | gemini | xai | deepinfra | kittentts | piper
  edge:
    voice: "en-US-AriaNeural"
```

```bash
# ~/.hermes/.env
GROQ_API_KEY=gsk_...
```

```
# In-session slash commands
/voice on        # Enable microphone input
/voice tts       # Toggle spoken replies
/voice status    # Show current voice state
/voice off       # Disable voice mode
```

## Notes

- Press `Ctrl+B` (configurable) to start recording; two beeps signal when recording stops after 3 seconds of silence.
- Python dependencies are installed through PM (`pm.sync_venv([...], explicit=True)`), not `pip install`. After a dependency change, reactivate the checkout and restart Hermes. Extras: `voice`, `messaging`, `tts-premium`; the `all` extra does not include these.
- Local Faster-Whisper is free; its speed depends on the CPU/GPU.
- Local Faster-Whisper is excluded on native Windows ARM64 and Intel macOS; use a cloud or command-based STT provider there.
- NeuTTS: the declared `neutts` dependency requires Python below 3.14 while the Hermes runtime requires Python 3.14, so requesting this extra does not install NeuTTS there; choose a compatible provider. KittenTTS is unavailable on Intel macOS and Windows ARM64 (no `onnxruntime` / PyTorch wheels); a Python 3.14 constraint for KittenTTS is not stated in the source docs.
- v1.0.0: `voice.auto_tts` now reads "enable automatic spoken replies in gateway chats" and `voice.auto_tts_mode` (`all` legacy default | `voice_only`) is new; `voice.beep_enabled: false` disables the record start/stop beeps; with `stt.enabled: true` the agent gets the quoted transcript followed by a `[User sent audio: <path>]` line so the recording stays reachable. When Desktop connects to a remote machine, it fetches the active agent's STT/TTS settings and calls the providers directly (`GET /api/audio/voice-config`); host-only providers (local whisper, `edge` TTS, command providers, plugins) fall back to the relay path.
- Edge TTS supports 322 voices across 74 languages and requires no API key.
- Discord voice channels require the Opus codec: `brew install opus` (macOS) or `sudo apt install libopus0` (Linux).
- v1.0.3: `voice.concise_responses` (default `true`) adds a short speakable-reply note to turns whose reply is heard; set `false` for typed-like dictation. `stt.provider` accepts `gemini` and `tts.provider` accepts `deepinfra`.
- Source: https://hermesagent.com/docs/user-guide/features/voice-mode (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
