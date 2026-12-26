# Voice Mode

Hermes supports hands-free voice interaction in the CLI and through gateway platforms (Telegram, Discord). Both STT and TTS are pluggable with local or cloud providers.

## CLI Voice Interaction

Activate recording with **Ctrl+B** (configurable). A beep signals the start. The system uses a two-stage silence detection algorithm:

1. Confirm speech is above the noise threshold for 0.3 seconds.
2. Wait 3 seconds of silence before stopping.

Two beeps signal recording completion. The agent can reply with text or spoken audio.

**CLI commands:**

| Command | Description |
|---------|-------------|
| `/voice` | Toggle voice on/off |
| `/voice on` | Enable voice mode |
| `/voice off` | Disable voice mode |
| `/voice tts` | Toggle text-to-speech output |
| `/voice status` | Show current voice state |

In messaging chats (Telegram, Discord) the same commands choose when replies are spoken: `/voice on` only when you send a voice message, `/voice tts` for all messages, `/voice off` never (default). The setting persists across gateway restarts.

## Speech-to-Text (STT) Providers

| Provider | Model Options | Speed | Cost | API Key |
|----------|--------------|-------|------|---------|
| Local (faster-whisper) | base / small / large-v3 | Depends on CPU/GPU | Free | None |
| Groq | whisper-large-v3-turbo | ~0.5 s | Free tier | `GROQ_API_KEY` |
| OpenAI | whisper-1 / gpt-4o-mini-transcribe | ~1 s | Paid | `VOICE_TOOLS_OPENAI_KEY`, falling back to `OPENAI_API_KEY` |
| Mistral | voxtral-mini | — | Paid | Required |
| xAI | Grok STT | — | Paid | `XAI_API_KEY` |
| Gemini | Gemini Transcribe | — | Paid | `GEMINI_API_KEY` / `GOOGLE_API_KEY` |

Local processing uses Faster-Whisper, which PM prepares on supported targets (the `voice` extra; no STT API key needed; ~150 MB model download for `base`). It is excluded on native Windows ARM64 and Intel macOS, where a cloud or command-based STT provider is needed. Also available: ElevenLabs, DeepInfra, and `stt.streaming: true` live transcription (openai with `gpt-live-transcribe`, xai, elevenlabs; local whisper, Groq, Mistral, DeepInfra and Gemini keep using the file path). With no `stt.provider` selected, Hermes uses the Nous Subscription route when eligible, else local Whisper; a cloud API key alone never selects a paid provider (v1.0.8).

## Text-to-Speech (TTS) Providers

| Provider | Quality | Cost | Latency | API Key |
|----------|---------|------|---------|---------|
| Edge TTS | Good | Free | ~1 s | No |
| ElevenLabs | Excellent | Paid | ~2 s | Yes |
| OpenAI TTS | Good | Paid | ~1.5 s | Yes |
| NeuTTS | Good | Free | CPU-dependent | No |
| Minimax | Good | Paid | — | Yes |

Streaming TTS delivers responses sentence-by-sentence rather than waiting for full completion.

## Gateway Voice (Telegram & Discord Text)

Voice bubbles are sent inline with text responses. Commands (`/voice on`, `/voice tts`, etc.) persist across restarts. When a messaging chat's reply goes out as audio, `voice.concise_responses` applies.

## Discord Voice Channels

The bot joins voice channels for real-time conversation.

**Required permissions:** Connect + Speak on top of the text permissions (permissions integer `309240908864`; text only is `309237763136`)

**Gateway intents:** Message Content is required. Server Members is needed only when `DISCORD_ALLOWED_USERS` contains usernames instead of numeric IDs. The setup steps enable all three (Presence included)

**Opus codec:** `brew install opus` (macOS) or `sudo apt install libopus0` (Linux)

**Commands (issued in a text channel):**

| Command | Description |
|---------|-------------|
| `/voice join` | Bot enters your current voice channel |
| `/voice leave` | Bot disconnects from voice |
| `/voice status` | Show connection state |

**How it works:** The bot listens to each user independently, detects silence (1.5 s after 0.5 s of speech), transcribes via STT, processes through the agent pipeline, and replies via TTS. The listener is paused during TTS playback to prevent audio echo.

**Access control:** only users allowed by `DISCORD_ALLOWED_USERS` or `DISCORD_ALLOWED_ROLES` can interact via voice; a role is checked for the speaker each time they talk. Other users' audio is silently ignored.

With `voice.grok_live.discord: true`, `/voice join` puts Grok Voice in the call instead of the record, STT, agent, TTS loop; it hands real work to Hermes as turns in the bound text channel's session and needs an xAI credential on the gateway host. With two or more people in the channel, only an utterance that starts or ends with a wake name (`voice.grok_live.wake_names`, `require_wake_name: auto`) starts work.

## Configuration

```yaml
# ~/.hermes/config.yaml
voice:
  record_key: "ctrl+b"
  silence_threshold: 200   # RMS level
  silence_duration: 3.0    # seconds
  auto_tts: false                  # Enable automatic spoken replies in gateway chats
  auto_tts_mode: "all"             # "all" (legacy default) | "voice_only"
  concise_responses: true          # Brief, speakable replies when the reply is heard (CLI, TUI, Desktop, messaging)
  instructions: ""                 # Your own words for every voice conversation (spoken turns + every live engine)
stt:
  language: "en"           # global hint for every provider; set "" to auto-detect
  local:
    language: ""           # blank = stt.language, then HERMES_LOCAL_STT_LANGUAGE, then auto-detect
  groq:
    language: ""           # blank = stt.language, then HERMES_LOCAL_STT_LANGUAGE, then auto-detect
```

```bash
# ~/.hermes/.env
GROQ_API_KEY=...
ELEVENLABS_API_KEY=...
DISCORD_BOT_TOKEN=...
DISCORD_ALLOWED_USERS=user-id
DISCORD_REQUIRE_MENTION=false
DISCORD_FREE_RESPONSE_CHANNELS=123456789,987654321
```

## Requirements

Use `hermes tools` to configure voice providers. Missing built-in feature requirements go through PM, subject to `security.allow_lazy_installs`; restart Hermes if the dependency environment changes. A bundled app includes its supported engine dependencies; Docker includes a curated subset and disables on-demand installs. Do not use pip against a signed payload or system Python.

| Extra | Packages | Required For |
|-------|----------|--------------|
| `voice` | `sounddevice`, `numpy`, Faster-Whisper where supported | CLI audio and optional local STT |
| `messaging` | `discord.py[voice]`, `python-telegram-bot`, `aiohttp` | Discord and Telegram bots |
| `tts-premium` | `elevenlabs` | ElevenLabs TTS provider |

`audio-io` contains the microphone/playback dependencies without local STT. The `all` extra does not mean every voice or wake engine. NeuTTS is a separate optional runtime that downloads models on first use; NeuTTS needs Python below 3.14, so it does not install into the 3.14 managed runtime; KittenTTS is unavailable on Intel macOS and Windows ARM64. System packages: PortAudio, ffmpeg, Opus, espeak-ng (NeuTTS).

## Prerequisites

Hermes installed via the install script, an LLM provider configured (`hermes model`), and a working text chat. A paid Nous Portal subscription supplies the LLM and OpenAI TTS via the Tool Gateway (`hermes setup --portal`).

## Further features

- Say "stop" (strict whole-utterance match; `voice.stop_phrases`, `[]` disables) to end a voice chat; typing a bare stop phrase during a voice chat does the same.
- Barge-in: interrupt the agent at any point (`voice.barge_in`, `voice.barge_in_threshold_multiplier` default 3.0, `voice.barge_in_grace_seconds` default 0.5).
- Desktop: client-direct voice with a remote machine (`voice.client_direct: false` forces the relay; also **Settings → Voice → Conversation → Call Voice Providers Directly**) and live full-duplex voice engines (`voice.voice_chat_mode`: `auto` (new installs) \| `chained` \| `gpt-live` \| `grok-live` \| `gemini-live` \| `elevenlabs-live`). `auto` picks the first engine with a key, in the order GPT-Live, Grok Voice, Gemini Live, and falls back to chained; ElevenLabs Realtime is never picked by `auto`. GPT-Live and Grok Voice run on a consumer sign-in or an API key (`voice.gpt_live.auth`: `auto` \| `subscription` \| `api_key` \| `nous`; `voice.grok_live.auth`: `auto` \| `subscription` \| `api_key`); Gemini Live and ElevenLabs Realtime need an API key. Since v1.0.8 a paid Nous account can also run GPT-Live on its credits (not Grok Voice, Gemini Live or ElevenLabs Realtime). The CLI/TUI `/voice` keeps push-to-talk (chained) except `grok-live`, which opens a live Grok Voice call in the classic CLI.
- `auxiliary.voice_chat` runs spoken turns on a separate (usually faster) model. `reasoning_effort: none` is the default: reasoning is off on voice turns (also on `auto` with the session's model), and a model that cannot switch it off gets its lowest accepted level; a route that rejects the disable at runtime is remembered for the next voice turn. Set `""` to inherit the session's thinking (one Anthropic cache namespace, slower replies). Live voice engines ignore this slot, but their task delegations to Hermes take the same reasoning effort on the session's model.
- v1.0.3: voice turns default to reasoning off again (v1.0.2 inherited the live session's thinking by default; an existing saved `none` is explicit).
- v1.0.3: `voice.concise_responses` (default `true`) adds a short note to a message whose reply will be heard (spoken CLI/TUI/Desktop turns, messaging chats whose reply goes out as audio): one to three short sentences, no markdown or URLs read aloud. Set `false` to make dictation behave like typed input. `voice.instructions` adds your own words to every voice conversation and to each live engine's persona; it still applies with `concise_responses: false`.
- v1.0.3: `voice.input_device` / `voice.output_device` pick the microphone and speaker (device number or part of the name; `null` = system default; `/voice status` lists devices). The wake word has its own `wake_word.input_device`. On macOS playback uses `afplay`, so `output_device` applies to recording only.
- v1.0.3: Desktop Voice Chat streams STT by itself when the STT provider has a live wire (`voice.streaming_stt`: `auto` (default) \| `on` (also dictation) \| `off`); the end-of-turn hold is `voice.endpoint_ms` (default `600`) up to `voice.endpoint_max_ms` (default `1400`) while the transcript trails off. `voice.max_recording_seconds` applies to CLI, TUI and Desktop; `0` = no limit.
- Wake word ("hey hermes") is documented on the Wake Word feature page; TTS providers on the TTS feature page.

## Quality Features

- **Hallucination filter**: Removes 26 known phantom transcription phrases produced from silence.
- **Real-time level display**: Shows microphone input as `● [▁▂▃▅▇▇▅▂] ❯`
- **Continuous mode**: Recording auto-restarts after agent responses without requiring another key press.

## Notes

- STT language hint: blank provider language settings inherit the global `stt.language` (default `"en"`) before `HERMES_LOCAL_STT_LANGUAGE`; they do not select auto-detection (set `stt.language: ""` for that). Details: https://hermesagent.com/docs/user-guide/configuration (Speech-to-Text section).
- The Webapp (the desktop UI in a browser) always uses the relay path (`/api/audio/transcribe` and the speech WebSocket): a browser tab cannot call a provider that disallows cross-origin requests (such as Nous-managed audio), and its keys stay on the host. Desktop client-direct otherwise falls back to the relay for gateway-only providers (local whisper, `edge` TTS, command providers, plugins).
- v1.0.3: a TUI attached to the shared gateway reads a finished reply aloud (the classic CLI starts speaking on its first sentence); `/voice on` turns that on when `voice.auto_tts` is set, `/voice tts` toggles it, and the record key cuts a reply being read.
- v1.0.3: Gemini joins the STT providers (file path only; 70 MB upload cap). `stt.provider` accepts `"gemini"`, and `tts.provider` accepts `"deepinfra"` (`tts.deepinfra.model`, `tts.deepinfra.voice`). `tts.openai.voice` is now unset by default (`marin` on `gpt-*-tts`, `alloy` on `tts-1` / custom servers) with a new `tts.openai.instructions`.
- v1.1.1: a set `voice.gpt_live.model` (`gpt-live-1.2`, `gpt-live-1.1`, `gpt-live-1` deprecated) applies to both routes; a ChatGPT sign-in always runs `gpt-live-1.1-codex`.
- Source: https://hermesagent.com/docs/user-guide/features/voice-mode (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### v1.0.8 additions

- In every live engine, and in the CLI's `grok-live` call, the voice keeps only the conversation itself (greetings, thanks, "are you there?", how a running task is going); every question or request, facts and arithmetic included, is delegated to Hermes as a normal turn with its tools, approvals and memory.
- A side question while Hermes works does not stop or restart the running task: GPT-Live's joins it as a note; Grok Voice, Gemini Live and ElevenLabs Realtime ask it right after the task's result.
- Live full-duplex engines: GPT-Live (`voice.gpt_live.model` unset: `gpt-live-1.2` on Nous credits, `gpt-live-1.1` on an OpenAI key; on a ChatGPT sign-in runs as `gpt-live-1.1-codex`; `gpt-live-1` pins the deprecated model), Grok Voice, Gemini Live, ElevenLabs Realtime. `auto` picks GPT-Live, Grok Voice, Gemini Live in order, else the chained STT → TTS loop.
- `voice.gpt_live.auth`: `auto` (default: ChatGPT sign-in, then API key, then a paid Nous account), `subscription`, `api_key`, `nous`; with `auto`, when a credential cannot take the call it moves to the next with a notice (API key billed per minute, Nous credits per second). An explicit `subscription`, `api_key` or `nous` never moves: the call fails with the reason.
- GPT-Live on Nous credits needs a Nous account with paid access (a subscription or purchased credits; free accounts cannot use it) and is billed per second (gateway refusals: 402 out of credits, 403 no paid access, 429 too many calls). With `voice_chat_mode: auto` and `auth: auto`, signing in to such an account makes the call button start GPT-Live on Nous when you hold no ChatGPT sign-in or OpenAI key; a choice you made (`chained`, another engine, `subscription`, `api_key`) is not changed. The gateway settles a session whose close it did not confirm within about five minutes, and OpenAI ends any single session after 2 hours. The status route reports `credentials.nous` and `source: "Nous subscription"`, never the token. Vendor keys never leave the machine.
- Desktop shows your words live while you speak in Voice Chat, live calls and dictation (display only; the transcript the agent gets is unchanged). For an STT provider with no live wire the host re-transcribes about every 0.7 s: on for local Whisper (CPU cost only) unless `voice.streaming_stt` is `off`; a paid batch API re-bills the audio on every pass, so it runs there only after you opt in (`voice.streaming_stt: on`, or `stt.streaming: true` for dictation).

## Related

- [Personality](./personality.md)
- [Tools](./tools.md)
