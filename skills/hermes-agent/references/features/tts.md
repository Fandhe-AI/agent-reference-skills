# Text-to-Speech

Text-to-speech output and voice message transcription (STT) across all messaging platforms, with eleven TTS providers, custom command providers and Python plugin providers.

## Signature / Usage

```yaml
# ~/.hermes/config.yaml
tts:
  provider: "edge"              # edge | elevenlabs | openai | minimax | mistral | gemini | xai | deepinfra | neutts | kittentts | piper | nous
  speed: 1.0                    # global multiplier; provider-specific speed overrides
  edge:
    voice: "en-US-AriaNeural"
  openai:
    model: "gpt-4o-mini-tts"
    voice: ""                   # unset: marin for gpt-*-tts on OpenAI or Nous, alloy for tts-1/tts-1-hd and a custom base_url. gpt-4o-mini-tts: marin, cedar, alloy, ash, ballad, coral, echo, fable, nova, onyx, sage, shimmer, verse (tts-1 has no marin/cedar)
    instructions: "Speak warmly and conversationally, at a natural, relaxed pace."  # Delivery direction for gpt-*-tts models only; "" sends nothing
    speed: 1.0                  # 0.25 - 4.0
stt:
  provider: "local"             # local | groq | openai | mistral | xai | elevenlabs | deepinfra | gemini | local_command
  local:
    model: "base"
```

## TTS providers

| Provider | Quality | Cost | API Key |
|----------|---------|------|---------|
| Edge TTS (default) | Good | Free | None |
| ElevenLabs | Excellent | Paid | `ELEVENLABS_API_KEY` |
| OpenAI TTS | Good | Paid | `VOICE_TOOLS_OPENAI_KEY` |
| MiniMax TTS | Excellent | Paid | `MINIMAX_API_KEY` or `MINIMAX_CN_API_KEY` |
| Mistral (Voxtral TTS) | Excellent | Paid | `MISTRAL_API_KEY` |
| Google Gemini TTS | Excellent | Free tier | `GEMINI_API_KEY` |
| xAI TTS | Excellent | Paid | `XAI_API_KEY` |
| DeepInfra TTS | Good | Paid | `DEEPINFRA_API_KEY` |
| NeuTTS / KittenTTS / Piper | Good | Free (local) | None |

## Platform delivery

| Platform | Delivery | Format |
|----------|----------|--------|
| Telegram | Voice bubble | Opus `.ogg` |
| Discord | Voice bubble, falls back to file | Opus/MP3 |
| WhatsApp | Audio attachment | MP3 |
| CLI | Saved to `~/.hermes/audio_cache/` | MP3 |

## Custom command providers

```yaml
tts:
  provider: voxcpm
  providers:
    voxcpm:
      type: command
      command: "voxcpm --ref ~/voice.wav --text-file {input_path} --out {output_path}"
      output_format: mp3
      timeout: 180
      voice_compatible: true
```

| Placeholder | Meaning |
|---|---|
| `{input_path}` / `{text_path}` | Temp UTF-8 text file |
| `{output_path}` | Path the command writes audio to |
| `{format}` | Output format |
| `{voice}` / `{model}` / `{speed}` | Provider values |

STT command providers use `stt.providers.<name>` with `type: command` and placeholders `{input_path}`, `{output_path}`, `{output_dir}`, `{format}` (`txt`/`json`/`srt`/`vtt`), `{language}`, `{model}`.

## Python plugin providers

```python
from agent.tts_provider import TTSProvider

class MyTTSProvider(TTSProvider):
    @property
    def name(self) -> str:
        return "my-tts"
    @property
    def display_name(self) -> str:
        return "My Custom TTS"
    def is_available(self) -> bool:
        # Return False when credentials/deps are missing. Read secrets with
        # agent.secret_scope.get_secret, never os.environ: one Hermes process
        # serves several profiles, and the picker and dispatcher call this
        # inside the target profile's scope, where os.environ still holds
        # the launch profile's values.
        from agent.secret_scope import get_secret
        return bool(get_secret("MY_TTS_API_KEY"))
    def synthesize(self, text, output_path, *, voice=None, model=None,
                   speed=None, format="mp3", **extra) -> str:
        ...
        return output_path

def register(ctx):
    ctx.register_tts_provider(MyTTSProvider())
```

Optional hooks: `list_voices()`, `list_models()`, `get_setup_schema()`, `stream()` with `streams_pcm` and `stream_sample_rate`, `voice_compatible`, `warm()` / `release()`. STT equivalent: subclass `TranscriptionProvider` in `agent.transcription_provider`, register with `ctx.register_transcription_provider()`, `transcribe()` returns `{"success", "transcript", "provider", "error"}`.

## Options / Props

Selected provider config keys under `tts.*`:

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `elevenlabs.voice_id` / `elevenlabs.model_id` | string | — | ElevenLabs voice and model |
| `openai.voice` | string | `""` | v1.0.3: unset = `marin` for `gpt-*-tts` on OpenAI or Nous, `alloy` for `tts-1` / `tts-1-hd` and a custom `base_url` (`tts-1` has no `marin` / `cedar`) |
| `openai.instructions` | string | `"Speak warmly and conversationally, at a natural, relaxed pace."` | v1.0.3: delivery direction for `gpt-*-tts` models only; `""` sends nothing |
| `openai.base_url` | string | — | Override for OpenAI-compatible TTS endpoints |
| `openai.pcm_sample_rate` | number | — | Streaming PCM rate expected from the endpoint |
| `openai.language` | string | — | Sent as `lang_code`; only for compatible servers such as Kokoro |
| `openai.consent_attestation` | string | — | Required by some OpenAI-compatible servers for cloned voices |
| `minimax.region` | string | — | `global` or `cn` |
| `minimax.model` | string | — | `speech-02-hd`, `speech-02-turbo` |
| `minimax.voice_id` / `speed` / `vol` / `pitch` | string / number | — | Voice and prosody settings |
| `mistral.model` | string | — | `voxtral-mini-tts-2603` |
| `gemini.model` | string | — | `gemini-2.5-flash-preview-tts` or `gemini-3.1-flash-tts-preview` |
| `gemini.voice` / `audio_tags` / `persona_prompt_file` | string / boolean | — | Voice, audio-tag insertion, persona direction file |
| `xai.voice_id` / `language` / `auto_speech_tags` / `text_normalization` / `sample_rate` | mixed | — | xAI voice settings |
| `xai.speed` | number | — | 0.7-1.5 |
| `kittentts.model` / `voice` / `speed` | string / number | — | KittenTTS settings |
| `piper.voice` | string | — | Voice name or absolute `.onnx` path |
| `piper.voices_dir` / `use_cuda` / `length_scale` / `noise_scale` / `noise_w_scale` / `volume` / `normalize_audio` | mixed | — | Piper advanced knobs |
| `streaming.min_len` | number | `20` | Streaming TTS: shortest first sentence (chars) spoken on its own |
| `keep_warm_seconds` | number | `60` | Warm-engine retention |
| `<provider>.max_text_length` | number | — | Per-provider input cap |

Command providers (`tts.providers.<name>`, `type: command`) optional keys:

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `timeout` | number | `120` | Idle seconds |
| `output_format` | string | `mp3` | Also `wav`, `ogg`, `flac`, `m4a`, `aac`, `amr`, `opus` |
| `voice_compatible` | boolean | `false` | Convert to Opus/OGG for Telegram voice bubble |
| `max_text_length` | number | `5000` | Max input characters per invocation |
| `voice` / `model` | string | — | Passed as placeholder values only |
| `env_passthrough` | list | — | Environment passthrough |
| `warm_command` / `release_command` | string | — | Run when speech output is toggled on / last lease released |

STT command providers (`stt.providers.<name>`, `type: command`) keys:

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `timeout` | number | `300` | Seconds; the process tree is killed on expiry |
| `format` | string | `txt` | `txt` / `json` / `srt` / `vtt` |
| `language` / `model` / `normalize` | — | — | Passed through to the command |

## Notes

- Long replies are split into sentence-aware chunks per provider cap (Edge 5000, OpenAI 4096, xAI 15000, MiniMax 10000, Mistral 4000, Gemini 32000, NeuTTS/KittenTTS 2000, Piper 5000; ElevenLabs by model, e.g. `eleven_flash_v2_5` 40000, `eleven_multilingual_v2` 10000, `eleven_v3` 5000).
- Telegram voice bubbles need Opus/OGG: OpenAI, ElevenLabs and Mistral produce Opus natively; Edge, MiniMax, Gemini, xAI, NeuTTS, KittenTTS and Piper need ffmpeg.
- MiniMax region selects endpoint and credential together; a region never borrows the other region's key. KittenTTS is unavailable on Intel macOS and Windows ARM64.
- Built-in provider names always win over `tts.providers.<name>`; command providers win over same-name plugins. Command providers run with Hermes secrets scrubbed from the child environment; the command template is trusted local input. Hermes-managed provider keys such as `OPENAI_API_KEY` are refused in `env_passthrough` (dropped with a log warning), so give the command's key its own variable name. Hermes never puts a caller-chosen output path into the command: `{output_path}` is a Hermes-named temp file moved to the requested location afterwards.
- OpenAI-compatible servers without Opus (Speaches/Kokoro, OpenRouter's speech route): when the server rejects `response_format: opus` with a 400/422, Hermes asks once more for MP3 and converts it with ffmpeg.
- Desktop **Read replies aloud** (composer button, or Settings -> Voice) is a desktop preference every open Desktop window follows; turning it off also stops a reply being read. **Read Responses Aloud** in Settings -> Voice is `voice.auto_tts` for messaging and the CLI of the agent being edited; it migrates into the desktop toggle once and later changes do not override it.
- Speech toggles (`/voice tts`, Desktop **Read replies aloud**) hold leases that warm and later unload local engines (Piper, KittenTTS); Desktop uses `POST /api/audio/tts-lease` with `{"lease": "<name>", "active": true|false}`.
- STT: local Whisper (default without a Nous Portal sign-in; models `tiny`/`base`/`small`/`medium`/`large-v3`/`turbo`), Groq (`GROQ_API_KEY`), OpenAI (`VOICE_TOOLS_OPENAI_KEY` or `OPENAI_API_KEY`; `whisper-1`, `gpt-4o-mini-transcribe`, `gpt-4o-transcribe`, `gpt-transcribe`), Mistral (`voxtral-mini-latest`), xAI (default `grok-voice-transcribe-2.0`), Gemini (`gemini-transcribe-1`; `GEMINI_API_KEY` or `GOOGLE_API_KEY`; `stt.gemini.mode: smart` drops filler words and applies spoken self-corrections, default `verbatim`; `stt.gemini.language` wins over `stt.language`). `HERMES_LOCAL_STT_COMMAND` runs a local CLI tokenized into argv without a shell. An explicit `stt.provider` is honored strictly (no silent fallback); with none selected, Hermes uses the Nous Subscription route (billed to your plan) when signed in with a plan that includes speech-to-text, else local Whisper, then a local `whisper` CLI or `HERMES_LOCAL_STT_COMMAND`. A cloud API key or an xAI sign-in alone never selects a paid provider: earlier releases fell back to those keys when Local Whisper was missing, so set `stt.provider` to keep that behaviour.
- Local Whisper: if `faster-whisper` is missing, Hermes installs it into its own environment on the first transcription and downloads the model once. It uses the GPU when the NVIDIA CUDA runtime (cuBLAS/cuDNN) loads, otherwise the CPU; if loading or the first transcription fails on a missing CUDA library, Hermes switches to CPU (`int8`) for the rest of the process and logs it once. Pin a device with `stt.local.device` / `stt.local.compute_type`.
- Voice messages on Telegram, Discord, WhatsApp, Slack and Signal are transcribed automatically and injected as text.
- STT language resolution (changed in v0.23): `stt.language` is a global hint (default `"en"`; set `""` to auto-detect). A blank `stt.<provider>.language` (local / groq / xai) inherits `stt.language`, then `HERMES_LOCAL_STT_LANGUAGE`; blank provider settings do not select auto-detection. Groq Whisper auto-detects only when no hint remains after resolution. Command STT providers' `language` follows the same resolution with a final `en` fallback. Plugin `transcribe()` receives `model` (public `model=` arg, else `stt.<provider>.model`) and the resolved `language` hint; other plugin-specific keys are read by the plugin itself. Details: https://hermesagent.com/docs/user-guide/configuration (Speech-to-Text section).
- A TUI attached to the shared gateway turns speech output on for itself only: it reads each finished reply aloud through the gateway's speaker on the same machine, without a warm-up lease. v1.0.3: v1.0.2 said such a TUI refuses `/voice tts`.
- v1.0.3: plugin `is_available()` should read secrets with `agent.secret_scope.get_secret`, not `os.environ`, because one Hermes process serves several profiles. For STT plugins, `get_setup_schema()` powers the plugin's row in the Speech-to-Text picker (`hermes tools`, and the agent's Voice settings in the desktop app); readiness is `is_available()` (after any declared `env_vars` are set), so keep it cheap and offline.
- v1.0.3: the Desktop's client-direct speech honours the `X-Audio-Sample-Rate` header and `tts.openai.pcm_sample_rate`.
- Source: https://hermesagent.com/docs/user-guide/features/tts (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### ElevenLabs: agent-selected voices

With `tts.provider: elevenlabs` and `ELEVENLABS_API_KEY` set, the agent can pick a voice per `text_to_speech` call (e.g. one voice per character). Only the ElevenLabs version of `text_to_speech` has the two extra fields; other providers keep the configured voice.

- `voice_id`: voice for this call; omitted = `tts.elevenlabs.voice_id` (config never rewritten).
- `find_voices`: search instead of speaking; 20 voices per page by default (up to 100), `next_page` for more. `source: library` (default) searches the public Voice Library (most-used first; usable directly by `voice_id`; API use needs a paid ElevenLabs plan; some carry a higher `credit_rate`); `source: account` lists premade plus saved / cloned / designed voices. Filters: `query`, `gender`, `age`, `accent`, `language` (ISO code like `en`), and for the library `use_case` (e.g. `characters_animation`) and `sort` (`usage_character_count_1y`, `trending`, `cloned_by_count`, `created_date`).
- Library search matches words in names and descriptions literally ("orc" finds orc voices, "dwarf" finds none), so describe the sound instead. Every result carries a `preview_url`; the agent cannot listen.
- The API key needs the **Text to Speech** permission to speak and **Voices: Read** to search.

## Related

- [Voice Mode](./voice-mode.md)
- [Wake Word](./wake-word.md)
- [Tool Gateway](./tool-gateway.md)
