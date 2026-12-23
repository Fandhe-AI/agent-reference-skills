---
source: https://firebase.google.com/docs/ai-logic/live-api/configuration
---

# Live API configuration

Optional settings for the Gemini Live API (**Preview**): response voice, response language, transcriptions, and voice activity detection (VAD). They are set in the model configuration (`generationConfig`) of `getLiveGenerativeModel`.

## Signature / Usage

### Response voice

Set a voice name or voice ID in `speechConfig`:

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_API_MODEL_NAME",
  // Configure the model to use a specific voice for its audio response.
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
    speechConfig: {
      voiceConfig: {
        prebuiltVoiceConfig: { voiceName: "VOICE_NAME" },
      },
    },
  },
});

// ...
```

With the Agent Platform Gemini API, the official examples on this page use `new AgentPlatformBackend("us-central1")` instead of `new GoogleAIBackend()`.

### Transcriptions of audio input and output

Add `inputAudioTranscription`, `outputAudioTranscription`, or both:

Adapted (not in the official docs): adds the missing `break` and moves the comment about other content out of the `else` branch.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const liveModel = getLiveGenerativeModel(ai, {
  model: 'GEMINI_LIVE_API_MODEL_NAME',
  // Configure the model to return transcriptions of the audio input and output.
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
    inputAudioTranscription: {},
    outputAudioTranscription: {},
  },
});

const liveSession = await liveModel.connect();

liveSession.sendAudioRealtime({ data, mimeType: "audio/pcm" });

const messages = liveSession.receive();
for await (const message of messages) {
  switch (message.type) {
    case 'serverContent':
      if (message.inputTranscription) {
        // Handle transcription text of the audio input.
        console.log(`Input transcription: ${message.inputTranscription.text}`);
      }
      if (message.outputTranscription) {
        // Handle transcription text of the audio output.
        console.log(`Output transcription: ${message.outputTranscription.text}`);
      }
      // Handle other content (modelTurn, turnComplete, interrupted).
      break;
    default:
      // Handle other message types (toolCall, toolCallCancellation).
  }
}

// ...
```

- Transcripts are streamed along with the audio, so collect them like text parts in each turn.
- The transcription language is inferred from the audio input and the model's audio response.

### Influence the response language

The models do **not** support setting a response language in the configuration; they choose it automatically. To steer it, use [system instructions](./system-instructions.md) such as:

```text
Listen to the speaker carefully. If you detect a non-English language, respond
in the language you hear from the speaker. You must respond unmistakably in the
speaker's language.
```

```text
RESPOND IN LANGUAGE. YOU MUST RESPOND UNMISTAKABLY IN LANGUAGE.
```

The supported languages are listed in [limits and specifications](./live-api-limits-and-specs.md).

## Options / Props

### Voice sources

| Source | Models | How to get the name or ID |
| --- | --- | --- |
| 30 core prebuilt voices | All Live API models | Names such as `Kore`, `Puck`, `Zephyr`, `Charon`, `Fenrir`; full list in [limits and specifications](./live-api-limits-and-specs.md) |
| Extended Voice Library, more than 2,000 curated preset voices | `gemini-4-live` only | [Google AI Studio](https://aistudio.google.com), or the Voices API `list` method (`ListVoices` with `type=prebuilt` and an optional `search` query); see the [Gemini Developer API documentation](https://ai.google.dev/gemini-api/docs/speech-generation#voice-library) |
| Custom voices by voice replication (Preview), ID `voice_...` | `gemini-4-live` only | [Google AI Studio](https://aistudio.google.com), or the [Voices API](https://ai.google.dev/gemini-api/docs/voice-replication) |

Without a voice setting, the default is `Fola` for `gemini-4-live` and `Puck` for `gemini-3.8-live`.

### Highly stylized Extended Voice Library voices

These 40 voices have human-friendly IDs; the other library voices have alphanumeric IDs. Each entry is description, pitch, gender (M = Masculine, F = Feminine).

| Category | Voices |
| --- | --- |
| Tutor | `Bodi` (Quiet and intimate, Low, M), `Lumi` (Warm and approachable, Low, F), `Sola` (Gentle and relaxed, Very high, F), `Varo` (Laid-back and chill, Low, M) |
| Commercial Voiceover | `Koda` (Direct and helpful, Medium-low, M), `Nika` (Warm and approachable, Medium, F), `Tavi` (Quiet and intimate, Medium-high, F), `Zeno` (Cool and confident, Medium-high, M) |
| Instructional | `Kira` (Cool and confident, Medium, F), `Ludo` (Confident and clear, Low, M), `Mako` (Energetic and colorful, Low, M), `Rina` (Gentle and relaxed, Medium, F) |
| Podcast | `Brio` (Quiet and intimate, Medium-low, M), `Jori` (Warm and approachable, Medium-low, F), `Rami` (Warm and approachable, Low, M), `Veda` (Warm and approachable, High, F) |
| Storyteller | `Enzo` (Crisp and eager, Low, M), `Riko` (Confident and clear, Deep, M), `Sami` (Cool and confident, Low, F), `Zali` (Warm and empathetic, Medium, F) |
| Digital Assistant | `Gero` (Clear and friendly, Low, M), `Neno` (Deep and velvety, Deep, M), `Olin` (Light and precise, Low, M), `Tari` (Confident and clear, Medium, F) |
| Call Center | `Daro` (Confident and clear, Low, M), `Fola` (Clear and friendly, Medium, F), `Hali` (Calm and comforting, Medium-high, F), `Milo` (Quiet and intimate, Low, M) |
| Concierge | `Arlo` (Confident and clear, Deep, M), `Cleo` (Warm and engaging, Medium-high, F), `Finn` (Warm and approachable, Low, M), `Lora` (Clear and friendly, Medium, F) |
| Tech Support | `Enya` (Direct and professional, Medium, F), `Jett` (Warm and empathetic, Deep, M), `Knox` (Warm and conversational, Low, M), `Nyla` (Direct and professional, Medium-high, F) |
| Professional | `Cruz` (Poised and professional, Deep, M), `Elio` (Calm and comforting, Medium, M), `Tova` (Resonant and soothing, Medium-low, F), `Zuri` (Natural and clear, Medium, F) |

### VAD settings

Configuration of VAD is **not yet supported for Web apps** (see Notes). The official table describes `realtimeInputConfig` as follows.

| Setting | Values | Description |
| --- | --- | --- |
| `startSensitivity` (in `automaticActivityDetection`) | `LOW` (default), `HIGH` | How readily the server detects that speech begins. `LOW` is less sensitive to faint sounds and helps ignore ambient noise; `HIGH` detects quiet speech quickly |
| `endSensitivity` (in `automaticActivityDetection`) | `LOW` (default), `HIGH` | How readily the server detects that speech stops. `LOW` accommodates trailing pauses; `HIGH` ends the turn promptly |
| `prefixPadding` (in `automaticActivityDetection`) | Milliseconds (default: None, 0 ms) | Audio kept before speech is detected. 0 can clip the beginning of words; 20-50 ms recommended |
| `silenceDuration` (in `automaticActivityDetection`) | Milliseconds (default: about 800 ms) | Silence before a turn ends. 500-800 ms recommended; below 200 ms splits utterances and can degrade transcription and response quality; above 2000 ms adds noticeable delay |
| `activityHandling` | `INTERRUPT` (default), `NO_INTERRUPT` | `INTERRUPT` cancels the current response on user activity; `NO_INTERRUPT` keeps generating |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/live-api/configuration (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and could change in backwards-incompatible ways.
- Adapted: in the official transcription example, `case 'serverContent'` has no `break`, so it falls through to `default`, and other content is handled only when there is no output transcription. One `serverContent` message can carry several of these fields (`LiveServerContent` in `@firebase/ai` 3.2.0).
- `GEMINI_LIVE_API_MODEL_NAME`, `VOICE_NAME`, `LANGUAGE`, and `data` (base64 audio) are placeholders or values from your app.
- `gemini-4-live` is not listed for the Agent Platform Gemini API (see [Gemini Live API](./live-api.md)), so the `gemini-4-live`-only voice sources do not apply there.
- Features not yet supported, such as input media resolution, are listed in [capabilities](./live-api-capabilities.md).

### Custom voices

- Creating and managing voices is an administrative or server-side operation: the client SDKs do not expose `CreateVoice`, `ListVoices`, or `DeleteVoice`. Create the voice once, then pass the `voice_<id>` string as the voice name in `speechConfig`.
- Voice replication (Preview) replicates a speaker from a reference recording and a spoken consent recording.
- Voice design (a voice generated from a text description) is **not** supported for `gemini-4-live`.
- Stored custom voices expire if unused for 1 year; each request resets the timer.

### Voice activity detection

- VAD is **enabled by default** and lets the user interrupt the model at any time.
- Web apps: customizing VAD, receiving server-side voice activity signals, and disabling automatic VAD are all marked "Not yet supported for Web apps". `LiveGenerationConfig` in `@firebase/ai` 3.2.0 has no `realtimeInputConfig` field, and `LiveSession` has no `sendStartActivityRealtime` or `sendStopActivityRealtime` method.
- On platforms that support disabling VAD, the app marks each turn itself: send activity start, stream audio or video, then send activity stop. The server then acts immediately, so an automated client-side detector should use at least 500 ms of silence before sending the stop.
- `turnCoverage` is not recommended, as later models will likely not support it.

### Handling interruptions

With `activityHandling` at `INTERRUPT`, speech detected during a response has these effects:

- Generation is canceled and pending tool calls are discarded.
- Only the content already sent to the app stays in the session context.
- The server sends an interruption signal (`interrupted` on `serverContent` messages on Web).

**Important**: if the app buffers streamed audio for playback, check for the interruption signal and immediately stop playback and clear queued buffers.

## Related

- [Gemini Live API](./live-api.md)
- [Live API session management](./live-api-sessions.md)
- [Live API limits and specifications](./live-api-limits-and-specs.md)
