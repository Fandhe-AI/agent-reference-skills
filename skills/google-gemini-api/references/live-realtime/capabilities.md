---
source: https://ai.google.dev/gemini-api/docs/live-api/capabilities
---

# Live API capabilities guide

Comprehensive guide to Live API capabilities and configuration: model comparison, audio formats, transcription, voice, thinking, affective dialog, proactive audio and video, VAD, token count, media resolution, limitations, and supported languages.

## Signature / Usage

Establish a connection (Python):

```python
import asyncio
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-live-1"
config = {"response_modalities": ["AUDIO"]}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started")
        # Send content...

if __name__ == "__main__":
    asyncio.run(main())
```

Incremental content updates (on `gemini-live-1` over `BidiGenerateContent`, `role: "model"` turns are rejected; see Notes):

```python
turns = [
    {"role": "user", "parts": [{"text": "What is the capital of France?"}]},
    {"role": "model", "parts": [{"text": "Paris"}]},
]

await session.send_client_content(turns=turns, turn_complete=False)

turns = [{"role": "user", "parts": [{"text": "What is the capital of Germany?"}]}]

await session.send_client_content(turns=turns, turn_complete=True)
```

```javascript
let inputTurns = [
  { "role": "user", "parts": [{ "text": "What is the capital of France?" }] },
  { "role": "model", "parts": [{ "text": "Paris" }] },
]

session.sendClientContent({ turns: inputTurns, turnComplete: false })

inputTurns = [{ "role": "user", "parts": [{ "text": "What is the capital of Germany?" }] }]

session.sendClientContent({ turns: inputTurns, turnComplete: true })
```

Audio transcription of the output (`output_audio_transcription`) and of the input (`input_audio_transcription`), Python:

```python
config = {
    "response_modalities": ["AUDIO"],
    "output_audio_transcription": {}
}
```

```python
config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {},
}
```

JavaScript:

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  outputAudioTranscription: {}
};
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {}
};
```

Custom vocabulary for input transcription:

```python
config = {
    "response_modalities": ["AUDIO"],
    "input_audio_transcription": {
        "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],
    },
}
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {
    customVocabulary: ['Gemini', 'Kubernetes', 'BigQuery'],
  },
};
```

Voice and language:

```python
config = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {"prebuilt_voice_config": {"voice_name": "Kore"}},
        "language_code": "en-GB",
    },
}
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  speechConfig: {
    voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } },
    languageCode: "en-GB",
  },
};
```

Thinking level:

```python
model = "gemini-live-1"

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="MEDIUM",
    )
)
```

```javascript
const model = 'gemini-live-1';
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'MEDIUM',
  },
};
```

Thought summaries (models that emit them, such as `gemini-4-live`):

```python
model = "gemini-4-live"

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="HIGH",
        include_thoughts=True
    )
)
```

```javascript
const model = 'gemini-4-live';
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'HIGH',
    includeThoughts: true,
  },
};
```

Affective dialog (Gemini 2.5 Flash Live only; requires `v1beta`):

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    enable_affective_dialog=True
)
```

```javascript
const ai = new GoogleGenAI({ httpOptions: {"apiVersion": "v1beta"} });

const config = {
  responseModalities: [Modality.AUDIO],
  enableAffectiveDialog: true
};
```

Proactive audio (requires `v1beta`; see Notes for model support):

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity={'proactive_audio': True}
)
```

```javascript
const ai = new GoogleGenAI({ httpOptions: {"apiVersion": "v1beta"} });

const config = {
  responseModalities: [Modality.AUDIO],
  proactivity: { proactiveAudio: true }
}
```

Proactive video (`gemini-live-1` and `gemini-4-live` over `BidiGenerateContent`; off by default):

```python
client = genai.Client(http_options={"api_version": "v1beta"})

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity=types.ProactivityConfig(
        proactive_audio=True,
        proactive_video=True,
    ),
)
```

```javascript
const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const config = {
  responseModalities: [Modality.AUDIO],
  proactivity: {
    proactiveAudio: true,
    proactiveVideo: true,
  },
};
```

Interruption handling:

Adapted (not in the official docs): added a `server_content` presence check and a `pass` placeholder.

```python
async for response in session.receive():
    if response.server_content and response.server_content.interrupted is True:
        # The generation was interrupted

        # If realtime playback is implemented in your application,
        # you should stop playing audio and clear queued playback here.
        pass
```

Automatic VAD configuration:

```python
from google.genai import types

config = {
    "response_modalities": ["AUDIO"],
    "realtime_input_config": {
        "automatic_activity_detection": {
            "disabled": False, # default
            "start_of_speech_sensitivity": types.StartSensitivity.START_SENSITIVITY_LOW,
            "end_of_speech_sensitivity": types.EndSensitivity.END_SENSITIVITY_LOW,
            "prefix_padding_ms": 20,
            "silence_duration_ms": 100,
        }
    }
}
```

```javascript
import { GoogleGenAI, Modality, StartSensitivity, EndSensitivity } from '@google/genai';

const config = {
  responseModalities: [Modality.AUDIO],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: false, // default
      startOfSpeechSensitivity: StartSensitivity.START_SENSITIVITY_LOW,
      endOfSpeechSensitivity: EndSensitivity.END_SENSITIVITY_LOW,
      prefixPaddingMs: 20,
      silenceDurationMs: 100,
    }
  }
};
```

Hybrid VAD:

```python
# Set up with automatic VAD enabled (default)
config = {
    "response_modalities": ["AUDIO"],
}

async with client.aio.live.connect(model=model, config=config) as session:
    # Send audio data normally
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )

    # When client-side VAD detects the end of speech, send:
    await session.send_realtime_input(audio_stream_end=True)
```

```javascript
// Set up with automatic VAD enabled (default)
const config = {
  responseModalities: [Modality.AUDIO],
};

// Send audio data normally
session.sendRealtimeInput({
  audio: {
    data: base64Audio,
    mimeType: "audio/pcm;rate=16000"
  }
});

// When client-side VAD detects the end of speech, send:
session.sendRealtimeInput({ audioStreamEnd: true });
```

Manual VAD:

```python
config = {
    "response_modalities": ["AUDIO"],
    "realtime_input_config": {"automatic_activity_detection": {"disabled": True}},
}

async with client.aio.live.connect(model=model, config=config) as session:
    # ...
    await session.send_realtime_input(activity_start=types.ActivityStart())
    await session.send_realtime_input(
        audio=types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
    )
    await session.send_realtime_input(activity_end=types.ActivityEnd())
    # ...
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  realtimeInputConfig: {
    automaticActivityDetection: {
      disabled: true,
    }
  }
};

session.sendRealtimeInput({ activityStart: {} })

session.sendRealtimeInput(
  {
    audio: {
      data: base64Audio,
      mimeType: "audio/pcm;rate=16000"
    }
  }

);

session.sendRealtimeInput({ activityEnd: {} })
```

Token count and media resolution:

```python
async for message in session.receive():
    # The server will periodically send messages that include UsageMetadata.
    if message.usage_metadata:
        usage = message.usage_metadata
        print(
            f"Used {usage.total_token_count} tokens in total. Response token breakdown:"
        )
        for detail in usage.response_tokens_details:
            match detail:
                case types.ModalityTokenCount(modality=modality, token_count=count):
                    print(f"{modality}: {count}")
```

```python
from google.genai import types

config = {
    "response_modalities": ["AUDIO"],
    "media_resolution": types.MediaResolution.MEDIA_RESOLUTION_LOW,
}
```

## Options / Props

Model comparison (cell text as in the source table; API-level differences per model):

| Feature | Gemini Live 1 | Gemini Live Duplex 1 | Gemini 4 Live | Gemini 3.8 Live | Gemini 3.8 Live Extended Thinking | Gemini 3.1 Flash Live Preview | Gemini 2.5 Flash Live Preview |
|---|---|---|---|---|---|---|---|
| **API surface and interaction style** | [Live Interactions API](./live-interactions.md) (WebRTC, WebSocket) and `BidiGenerateContent` (WebSocket). Turn-based dialogue with barge-in. Free and Paid tiers; `"store": false` required on Live Interactions. | [Live Interactions API](./live-interactions.md) only (WebRTC recommended, WebSocket supported). Full-duplex overlapping audio-visual stream (released on `v1beta`; Free and Paid tiers; `"store": false` required). | `BidiGenerateContent` (WebSocket) only. Turn-based dialogue with barge-in. Free and Paid tiers. | `BidiGenerateContent` (WebSocket) only. Turn-based dialogue with barge-in. | `BidiGenerateContent` (WebSocket) only. Turn-based dialogue with background reasoning. | `BidiGenerateContent` (WebSocket) only. Turn-based dialogue. | `BidiGenerateContent` (WebSocket) only. Turn-based dialogue. |
| **[Thinking](./thinking.md)** | Unified endpoint controlled by `thinking_level` (`minimal` default/omitted, `low`, `medium`, `high`). Spoken progress updates during background reasoning. `thinkingBudget` and `XHIGH` are rejected; `includeThoughts` is accepted and ignored. | Async background reasoning via `thinking_level` (`low`, `medium` default, `high`). `minimal` is rejected (`INVALID_ARGUMENT`). | Unified endpoint controlled by `thinkingLevel`. Omit or set `MINIMAL` for fast default responses; set `LOW`, `MEDIUM`, or `HIGH` for background reasoning and thought summaries (`includeThoughts`). `thinkingBudget` and `XHIGH` are not supported. | Supported (interleaved reasoning). `thinkingLevel` is not supported; omit from setup. | Supported (configurable background reasoning: `low`, `medium`, `high`; `minimal` is not supported). Supports thought summaries (`includeThoughts`). | Uses `thinkingLevel` (`minimal`, `low`, `medium`, `high`). Defaults to `minimal` to optimize for lowest latency. | Uses `thinkingBudget` to set thinking token budget. |
| **[Receiving response](https://aistudio.google.com/api-reference/live#BidiGenerateContentServerContent)** | On `BidiGenerateContent`, emits `server_content.turn_complete: true` on each Talker turn boundary alongside `server_content.interaction_status` (`IN_PROGRESS` versus `IDLE`), matching `gemini-4-live`. On Live Interactions API, handle `output.audio.stop`, `output.interrupted`, and `interaction.status_update`. | Continuous 24 kHz audio stream and rolling `output.transcript.*` keyed by `transcript_id`. Intentionally omits `output.interrupted` (keep WebSocket playback buffers near 250 ms). | A single server event can contain multiple content parts. When `thinkingLevel` is `LOW`, `MEDIUM`, or `HIGH`, check `server_content.interaction_status` (`IN_PROGRESS` versus `IDLE`) instead of relying solely on `turnComplete: true`. | A single server event can contain multiple content parts simultaneously (for example, `inlineData` and transcript). Ensure your code processes all parts in each event to avoid missing content. | A single server event can contain multiple content parts simultaneously. When asynchronous reasoning is active, `turnComplete: true` does not indicate an idle session; check `server_content.interaction_status` (`IN_PROGRESS` versus `IDLE`). | A single server event can contain multiple content parts simultaneously (for example, `inlineData` and transcript). Ensure your code processes all parts in each event to avoid missing content. | Each server event contains only one content part. Parts are delivered in separate events. |
| **Client content** | Supports text turns (`input` on Live Interactions; `send_client_content` with `role: "user"` and `send_realtime_input` on `BidiGenerateContent`), create-time silent history seeding on Live Interactions (`input` + `input_mode: "silent"`), and mid-session updates (`interaction.update` on API-key sessions; `send_context_update` on `BidiGenerateContent`; under `low`/`medium`/`high` thinking, declare at least one custom function at setup if updating tools mid-session). On `BidiGenerateContent`, `setup.history_config` (`initial_history_in_client_content`) and `role: "model"` turns in `client_content.turns` are rejected. | Streaming 16 kHz audio and 1 FPS video, plus create-time silent history seeding (`input` + `input_mode: "silent"`) and custom-function `tools`-only mid-session `interaction.update` on API-key sessions (`system_instruction` and `google_search` updates are rejected). No mid-session discrete text turns or static files. | `send_client_content` is supported throughout the session lifecycle with explicit roles (`user` or `model`). Also supports mid-session [`send_context_update`](./session-management.md) for `system_instruction` and `tools`. | `send_client_content` is supported throughout the entire session lifecycle with explicit roles (`user` or `model`). `turn_complete=true` unconditionally interrupts generation. | `send_client_content` is supported throughout the entire session lifecycle with explicit roles (`user` or `model`). `turn_complete=true` unconditionally interrupts generation. | `send_client_content` is supported throughout the entire session lifecycle with explicit roles (`user` or `model`). `turn_complete=true` unconditionally interrupts generation. | `send_client_content` is supported throughout the conversation for sending incremental content updates and establishing context. |
| **[Turn coverage](https://aistudio.google.com/api-reference/live#RealtimeInputConfig)** | Defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO` on `BidiGenerateContent`. | Not applicable (continuous full-duplex audio-visual stream). | Defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`. The model's turn includes detected audio activity and all video frames. | Defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`. The model's turn includes detected audio activity and all video frames. | Defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`. The model's turn includes detected audio activity and all video frames. | Defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`. The model's turn includes detected audio activity and all video frames. | Defaults to `TURN_INCLUDES_ONLY_ACTIVITY`. The model's turn includes only the detected activity. |
| **Custom VAD** (`activity_start`/`activity_end`) | Supported on WebSocket (`BidiGenerateContent` and Live Interactions `vad_mode: "manual"`). Rejected on WebRTC. | Not supported (full-duplex automatic turn-taking only). | Supported. Disable automatic VAD and send `activityStart` and `activityEnd` messages manually to control turn boundaries. | Supported. Disable automatic VAD and send `activityStart` and `activityEnd` messages manually to control turn boundaries. | Supported. Disable automatic VAD and send `activityStart` and `activityEnd` messages manually to control turn boundaries. | Supported. Disable automatic VAD and send `activityStart` and `activityEnd` messages manually to control turn boundaries. | Supported. Disable automatic VAD and send `activityStart` and `activityEnd` messages manually to control turn boundaries. |
| **Automatic VAD configuration** | Supported (including telephony VAD). On Live Interactions, configure `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, `silence_duration_ms`, and `activity_handling` (`start_of_activity_interrupts` or `no_interruption`). | Not supported (full-duplex automatic turn-taking with no custom VAD knobs). | Supported (with upgraded telephony VAD for noisy 8kHz audio). Configure `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, and `silence_duration_ms`. | Supported. Configure parameters such as `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, and `silence_duration_ms`. | Supported. Configure parameters such as `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, and `silence_duration_ms`. | Supported. Configure parameters such as `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, and `silence_duration_ms`. | Supported. Configure parameters such as `start_of_speech_sensitivity`, `end_of_speech_sensitivity`, `prefix_padding_ms`, and `silence_duration_ms`. |
| **[Asynchronous function calling](./tool-use.md)** (`behavior: NON_BLOCKING`) | Supported on both APIs (`NON_BLOCKING` default on Live Interactions and `BidiGenerateContent`; explicit `BLOCKING` is supported in default/`minimal` thinking mode on both APIs). | Supported (async `function_call` / `function_result` on Live Interactions API only). | In default/`MINIMAL` mode: supports both `NON_BLOCKING` (default) and `BLOCKING` tools, plus function response scheduling. In `LOW`/`MEDIUM`/`HIGH` mode: `NON_BLOCKING` only; scheduling is not supported. | Supported (default). Set `behavior: NON_BLOCKING` or use backward-compatible blocking mode (`behavior: BLOCKING`). Function scheduling (`SILENT`, `WHEN_IDLE`, `INTERRUPTED`) is supported. | Supported (Async only). Only `NON_BLOCKING` execution is supported. Blocking mode and function scheduling are not supported. | Not supported. Function calling is synchronous only. The model waits for the tool response before responding. | Supported (both synchronous and asynchronous). |
| **Proactive audio & Proactive video** | Proactive audio is permanently enabled (`proactive_audio: false` returns an error). Proactive video (`proactive_video: true`) is supported on both `BidiGenerateContent` and Live Interactions (`generation_config.proactivity_config`). For full-duplex continuous visual reactions, see [Duplex 1](./duplex.md). | Native full-duplex active listening and continuous 1 FPS live vision. | Proactive audio is permanently enabled. Proactive video (`proactive_video: true`) is supported. | Permanently enabled (`proactive_audio: false` returns an error). Proactive video not supported. | Permanently enabled (`proactive_audio: false` returns an error). Proactive video not supported. | Not supported | Proactive audio is configurable (`proactive_audio: true`). Proactive video not supported. |
| **Voices** | Extended voice library (over 2,000 preset voices) across 70+ languages and custom [voice replication](https://aistudio.google.com/docs/voice-replication) (Tier 3 projects). Designed voices are not supported. | Preset voices configured via `generation_config.speech_config` (flat object or one-element array; default `Fola`). Optimized for English; performance, consistency, and voice quality in other languages may vary. Voice replication and prompted voices are not supported. | Extended voice library (over 2,000 preset voices) and custom [voice replication](https://aistudio.google.com/docs/voice-replication) (Tier 3 projects). Designed voices are not supported. | 30 preset voices. | 30 preset voices. | 30 preset voices. | 30 preset voices. |
| **Affective dialogue** | Not supported (omit `enable_affective_dialog`). | Not applicable (native full-duplex prosody). | Not supported (removed; omit `enable_affective_dialog`). | Not supported (removed; omit `enable_affective_dialog`). | Not supported (removed; omit `enable_affective_dialog`). | Not supported | Supported. Set `enable_affective_dialog` to `true` in session config. |

VAD parameters:

| Name | Description |
|------|-------------|
| `disabled` | Disable automatic VAD (client sends `activityStart` / `activityEnd`); default `false` |
| `startOfSpeechSensitivity` / `endOfSpeechSensitivity` | `StartSensitivity` / `EndSensitivity` enums (e.g. `START_SENSITIVITY_LOW`) |
| `prefixPaddingMs` | Audio included before speech is detected; `0` may clip the beginning of words |
| `silenceDurationMs` | Silence the server waits through before ending a speech turn. Recommended 500ms–800ms (server default approximately 800ms); too low (100ms–200ms) fragments utterances; too high (2000ms+) increases latency |

Limitations (`BidiGenerateContent` sessions):

| Limit | Value |
|-------|-------|
| Response modalities | Native audio models only support the `AUDIO` response modality; use output audio transcription for text |
| Client authentication | Server-to-server by default; client-to-server requires ephemeral tokens |
| Session duration | Audio-only 15 minutes; audio plus video 2 minutes (extendable with session management techniques) |
| Context window | 128k tokens for native audio output models; 32k tokens for other Live API models |

## Notes

- Adapted: the interruption handler checks that `server_content` is present, because messages such as tool calls, GoAway, and session-resumption updates carry none, and has a `pass` placeholder so that the Python parses.
- Audio formats: Live API audio is always raw, little-endian, 16-bit PCM. Output is always 24kHz. Input is natively 16kHz but the API resamples if needed; set the Blob MIME type like `audio/pcm;rate=16000`.
- Video frames are sent as individual images at max 1 frame per second.
- `send_client_content`: on `gemini-live-1` over `BidiGenerateContent` it supports `role: "user"` turns only; `setup.history_config` (`initial_history_in_client_content`) and `role: "model"` turns are rejected, so the incremental-update example above does not apply there as written. For Gemini 3.8 and 3.1 models, set `initial_history_in_client_content` to `true` in `history_config` to seed the initial history before a realtime stream.
- Custom vocabulary: up to 1,000 terms, with best results typically at up to 100 terms.
- Voices: `gemini-live-1` and `gemini-4-live` support the extended voice library (over 2,000 preset voices; list them with `client.voices.list(type_=["prebuilt"])`) and, for Tier 3 projects, custom replicated voices (`voice_...` ID or `voicekey_...` in `speech_config.voice_config.voice`). Designed voices are not supported. With `generateContent` the set of voices is slightly different.
- Language: `language_code` (BCP-47, including regional English locales) can be set on `gemini-live-1`, `gemini-4-live`, `gemini-3.8-live`, and `gemini-3.8-live-extended-thinking`. Without `voice_config` the default voice (Zephyr) is used with the chosen locale; if `language_code` is omitted, prebuilt voices default to `en-US` conditioning, which can override accent instructions in the prompt. Legacy Gemini 2.5 native audio models select the language automatically and do not support `language_code`.
- Thinking: on `gemini-live-1` and `gemini-4-live`, omit `thinkingLevel` or set `MINIMAL` for the lowest latency; `LOW`, `MEDIUM`, or `HIGH` enables background reasoning. `gemini-3.8-live` does not support `thinkingLevel`. `includeThoughts` is accepted and ignored on `gemini-live-1`, which returns no thought summary parts.
- Affective dialog: supported on Gemini 2.5 Flash Live only; omit `enable_affective_dialog` on Gemini Live 1, Gemini 4 Live, and the Gemini 3.8 Live models. Not supported on Gemini 3.1 Flash Live Preview.
- Proactive audio: permanently enabled on Gemini Live 1, Gemini 4 Live, Gemini 3.8 Live, and Gemini 3.8 Live Extended Thinking (`proactive_audio: false` returns an error); configurable on Gemini 2.5 Flash Live; not supported on Gemini 3.1 Flash Live Preview.
- Proactive video: requires `proactive_audio` enabled (default on both supported models) and `turn_coverage` set to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO` (default) or `TURN_INCLUDES_ALL_INPUT`. Generation frequency scales with the video frame rate and increases token usage. On Live Interactions use `generation_config.proactivity_config`.
- The source comparison table spells the scheduling value `INTERRUPTED` (kept as is above); the official tools and thinking guides use `INTERRUPT`, which is the value to send.
- Interruptions: the ongoing generation is canceled and discarded, only information already sent to the client stays in the session history, and pending function calls are discarded (the server sends their IDs).
- Automatic VAD: when the audio stream is paused for more than a second, send `audioStreamEnd` to flush cached audio. Hybrid VAD keeps automatic VAD enabled and sends `audio_stream_end` from a client-side VAD for low-latency finalization; the server-side VAD is the fallback. With manual VAD, `audioStreamEnd` is not sent, the server adds no pre-speech buffer, and the end-of-speech silence threshold should be at least 500ms.
- With `send_realtime_input` the API responds to audio automatically based on VAD; `send_client_content` adds messages to context in order while `send_realtime_input` is optimized for responsiveness at the expense of deterministic ordering.
- `mediaResolution` adjusts the token allocation per frame for visual inputs; audio is tokenized at a fixed rate per second at every setting.
- Languages: `gemini-live-1`, `gemini-4-live`, and previous turn-based Live models support 70+ languages (99 entries including regional variants, e.g. `en`, `ja`, `zh-Hans`, `pt-BR`); see the official page for the full table. Native audio output models can switch languages naturally; restrict them through system instructions. Gemini Live Duplex 1 is optimized for English.
- Shutdown dates and recommended replacements for the older models in the table are in `references/migration/deprecations.md`.
- Availability: Live API is v1beta only. Distinct from the OpenAI Realtime API (see the openai-realtime-audio skill).
- Source: https://aistudio.google.com/docs/live-api/capabilities (fetched 2026-12-23).

## Related

- [Live API overview](./overview.md)
- [Tool use with Live API](./tool-use.md)
- [Session management with Live API](./session-management.md)
- [Thinking in the Live API](./thinking.md)
- [Live translation](./live-translate.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
