---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice
---

# Configure language, voice and voice activity detection

Configure synthesized speech responses (HD voices and languages, custom voices) and voice activity detection (VAD) settings that let users interrupt the model in Gemini Live API.

## Signature / Usage

### Set the language and voice

Live audio models like `gemini-3.8-live` can switch between languages naturally during conversation. You can restrict the languages by specifying it in the system instructions. Voice is configured in the `voice_name` field for all models.

The sample reads a `voice_name` variable that the official guide does not assign; set it to one of the voices listed under Voices supported below (for example `"Kore"`).

```python
from google.genai.types import LiveConnectConfig, SpeechConfig, VoiceConfig, PrebuiltVoiceConfig

config = LiveConnectConfig(
  response_modalities=["AUDIO"],
  speech_config=SpeechConfig(
    voice_config=VoiceConfig(
        prebuilt_voice_config=PrebuiltVoiceConfig(
            voice_name=voice_name,
        )
    ),
    language_code="en-US",
  ),
)
```

For best results when requiring a non-English response, include this in the system instructions:

> RESPOND IN LANGUAGE. YOU MUST RESPOND UNMISTAKABLY IN LANGUAGE.

Guide voice tone and accent with system instructions (for example, "English with a positive upbeat voice with a French accent.").

### Use a custom voice

Custom voices are only available to select customers. To request access, reach out to your Google Cloud account team. You are responsible for securing all consents and rights necessary for the processing of face and/or voice samples. When using this feature, you must comply with the [GenAI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy), the [Google Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805), and the agreement under which you access and use Google Cloud services, including Section 32 of the [Service Specific Terms](https://cloud.google.com/terms/service-terms).

Configure the custom voice in the initial `setup` payload sent over the WebSocket connection. Replace `/path/to/your/audio_sample.wav` with a 16-bit mono PCM WAV file of 10 to 20 seconds; the code rejects other sample widths, channel counts and durations, and builds `voice_sample_audio` and `mime_type` from the file.

Adapted (not in the official docs): the twin shows `"VOICE_MIME_TYPEaudio/pcm;rate=24000"` as the `mime_type` value, which contradicts the "Replace VOICE_MIME_TYPE" instruction. The example reads the PCM frames of the WAV file with `wave`, encodes them in base64 as `voice_sample_audio`, and sets `mime_type` from the file's sample rate; `model` is the full model name, and a sample that is not mono or is outside 10 to 20 seconds is rejected before its frames are read; a file shorter than its header says is rejected before encoding (Notes). It only builds `SETUP_MESSAGE`; send that as the first message on an authenticated connection (see the WebSockets note in [start-manage-session.md](./start-manage-session.md)).

```python
import base64
import json
import wave
import websockets

# Load custom voice audio (PCM s16le, e.g., 24kHz)
with wave.open("/path/to/your/audio_sample.wav", "rb") as w:
    if w.getsampwidth() != 2 or w.getnchannels() != 1:
        raise ValueError("expected 16-bit mono PCM")
    sample_rate = w.getframerate()
    if not 10 <= w.getnframes() / sample_rate <= 20:
        raise ValueError("the sample must be 10 to 20 seconds long")
    frames = w.readframes(w.getnframes())
    if len(frames) != w.getnframes() * w.getsampwidth() * w.getnchannels():
        raise ValueError("the WAV file is truncated")
    pcm_b64 = base64.b64encode(frames).decode("utf-8")

# Setup generation config with custom voice
GENERATION_CONFIG = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {
            "replicated_voice_config": {
                "voice_sample_audio": pcm_b64,
                "mime_type": f"audio/pcm;rate={sample_rate}",
            }
        }
    },
}

# Session setup message
SETUP_MESSAGE = {
    "setup": {
        "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.8-live",
        "generation_config": GENERATION_CONFIG,
        "system_instruction": {
            "parts": [{"text": "Your system instruction here"}]
        },
        "input_audio_transcription": {},
        "output_audio_transcription": {},
    }
}
```

### Configure voice activity detection

Adapted (not in the official docs): `"low"` is written as the enum values `START_SENSITIVITY_LOW` / `END_SENSITIVITY_LOW` (Notes).

```python
config = {
    "response_modalities": ["audio"],
    "realtime_input_config": {
        "automatic_activity_detection": {
            "disabled": False, # default
            "start_of_speech_sensitivity": "START_SENSITIVITY_LOW",
            "end_of_speech_sensitivity": "END_SENSITIVITY_LOW",
            "prefix_padding_ms": 20,
            "silence_duration_ms": 100,
        }
    }
}
```

## Options / Props

### Voices supported (`voice_name`, 30 options)

| Voice -- style | Voice -- style | Voice -- style |
|---|---|---|
| Zephyr -- *Bright* Kore -- *Firm* Orus -- *Firm* Autonoe -- *Bright* Umbriel -- *Easy-going* Erinome -- *Clear* Laomedeia -- *Upbeat* Schedar -- *Even* Achird -- *Friendly* Sadachbia -- *Lively* | Puck -- *Upbeat* Fenrir -- *Excitable* Aoede -- *Breezy* Enceladus -- *Breathy* Algieba -- *Smooth* Algenib -- *Gravelly* Achernar -- *Soft* Gacrux -- *Mature* Zubenelgenubi -- *Casual* Sadaltager -- *Knowledgeable* | Charon -- *Informative* Leda -- *Youthful* Callirrhoe -- *Easy-going* Iapetus -- *Clear* Despina -- *Smooth* Rasalgethi -- *Informative* Alnilam -- *Firm* Pulcherrima -- *Forward* Vindemiatrix -- *Gentle* Sulafat -- *Warm* |

### Languages supported

| Language | BCP-47 Code |
|---|---|
| Arabic (Egyptian) | ar-EG |
| Bengali (Bangladesh) | bn-BD |
| Dutch (Netherlands) | nl-NL |
| English (India) | en-IN |
| English (US) | en-US |
| French (France) | fr-FR |
| German (Germany) | de-DE |
| Hindi (India) | hi-IN |
| Indonesian (Indonesia) | id-ID |
| Italian (Italy) | it-IT |
| Japanese (Japan) | ja-JP |
| Korean (Korea) | ko-KR |
| Marathi (India) | mr-IN |
| Polish (Poland) | pl-PL |
| Portuguese (Brazil) | pt-BR |
| Romanian (Romania) | ro-RO |
| Russian (Russia) | ru-RU |
| Spanish (US) | es-US |
| Tamil (India) | ta-IN |
| Telugu (India) | te-IN |
| Thai (Thailand) | th-TH |
| Turkish (Turkey) | tr-TR |
| Ukrainian (Ukraine) | uk-UA |
| Vietnamese (Vietnam) | vi-VN |

## Notes

- Voices supported (`voice_name`, 30 options): The source table has no header row; the header is added for Markdown, and the voice list stays in the three cells of the source.
- Voice sample requirements (from the source): "**Audio format**: PCM audio `s16le` with variable sample rate, for example `audio/pcm;rate=24000`"; "**Duration**: 10 to 20 seconds." The example checks the duration (frames / sample rate) before reading the frames (not in the official docs). That count comes from the WAV header, so it also compares the bytes read with frames x sample width x channels.
- Custom voices (`replicated_voice_config` in `voice_config`) are configured per session, with nothing to upload or train in advance.
- Recording tips: speak naturally (no "radio voice"), limit background noise, smile slightly. Recommended scripts: a phonetic standard script (best overall quality) and a storyteller script (emotion and dynamic range); see the source page for the texts. A custom voice can be paired with a prebuilt or custom avatar (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars).
- Adapted from the official docs: `audio/pcm;rate=...` carries no channel count, so a stereo WAV (interleaved left and right samples) is rejected with `getnchannels() != 1`.
- Corrected from the official docs: `"mime_type": "VOICE_MIME_TYPEaudio/pcm;rate=24000"` mixes the placeholder with an example value. Adapted from the official docs: the source reads the whole WAV file into `wav_b64` but uses the `VOICE_SAMPLE` placeholder; the example uses the base64 of the PCM frames only (without the WAV header, which `wave` separates), with `mime_type` `audio/pcm;rate=` and the file's sample rate. The source's `VOICE_SAMPLE` / `VOICE_MIME_TYPE` steps do not apply here. Like the source, it stops at `SETUP_MESSAGE` and keeps the unused `json` and `websockets` imports.
- Corrected from the official docs: the BCP-47 cell for English (India) reads "en-IN \& hi-IN bundle", which is not one language tag, and `SpeechConfig.language_code` is a single string (google-genai 3.6.1), so the table gives `en-IN`. The source does not explain the bundle; Hindi has its own row (`hi-IN`). Source inconsistency: this table is headed "BCP-47 Code", while the SDK and REST `languageCode` field says "The language code (ISO 639-1) for the speech synthesis."; the page's `en-US` example and the table's tags are kept.
- When VAD detects an interruption, the ongoing generation is canceled and discarded; only information already sent to the client stays in the session history. The source says the server reports the interruption in a `BidiGenerateContentServerContent` message and then "sends a `BidiGenerateContentServerContent` message with the IDs of the canceled calls"; the Live API reference defines the canceled call IDs in `BidiGenerateContentToolCallCancellation` (the `toolCallCancellation` server message) and the interruption as `serverContent.interrupted`, so stop playback on `interrupted` and cancel tool calls on `toolCallCancellation` (not in the official docs for this page).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the VAD example sets both sensitivities to `"low"`. In google-genai 3.6.1, `StartSensitivity` and `EndSensitivity` have only `*_UNSPECIFIED`, `*_HIGH` and `*_LOW` values (`START_SENSITIVITY_LOW`, `END_SENSITIVITY_LOW`), and `LiveConnectConfig` turns `"low"` into an unknown member with the warning "low is not a valid StartSensitivity".
- Adapted from the official docs: the source's setup message sets `"model": "gemini-3.8-live"`; the Live API reference describes `BidiGenerateContentSetup.model` as "The fully qualified name of the publisher model. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*`", so the example uses that form.

## Related

- [start-manage-session.md](./start-manage-session.md)
- [send-audio-video-streams.md](./send-audio-video-streams.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
