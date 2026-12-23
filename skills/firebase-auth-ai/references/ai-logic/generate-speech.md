---
source: https://firebase.google.com/docs/ai-logic/generate-speech
---

# Generate speech (text-to-speech)

A Gemini TTS model (`gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts`) speaks the exact text you provide, with delivery guided by `speechMetadata` and inline tags. This feature of Firebase AI Logic is in **Preview**.

## Signature / Usage

Set `responseModalities` to `AUDIO`, give a voice (required) and optionally a language code in `speechConfig`, and send the verbatim transcript as text parts.

### Single speaker

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, ResponseModality } from "firebase/ai";

// TODO(developer): Replace with your app's Firebase configuration
const firebaseConfig = { /* ... */ };
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set `responseModalities` to include `AUDIO`.
// Configure a `SpeechConfig` with your chosen voice name (and optionally a language code).
const generationConfig = {
  responseModalities: [ResponseModality.AUDIO],
  speechConfig: {
    voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } },
    languageCode: "en-US"
  }
};

// Create a `GenerativeModel` instance with a model that supports speech generation.
const model = getGenerativeModel(ai, {
  model: "gemini-3.8-flash-tts",
  generationConfig
});

// Provide the verbatim text to synthesize as speech.
// Optionally provide turn-level style metadata.
const prompt = [
  {
    type: "text",
    text: "Have a wonderful day!",
    speechMetadata: { style: "cheerful and friendly" }
  }
];

// Call `generateContent` to generate the speech output.
const result = await model.generateContent(prompt);
const inlineDataParts = result.response.inlineDataParts();

// Extract the WAV audio data and handle it for downstream use. For example:
if (inlineDataParts?.[0]) {
  const wavBase64 = inlineDataParts[0].inlineData.data;  // WAV audio bytes (24kHz, 1 channel, 16-bit PCM)
  // Decode base64 to ArrayBuffer
  const wavBuffer = Uint8Array.from(atob(wavBase64), c => c.charCodeAt(0)).buffer;

  // The response is a complete WAV file, so the Web Audio API can decode and play it directly.
  const audioCtx = new AudioContext();
  const audioBuffer = await audioCtx.decodeAudioData(wavBuffer);
  const source = audioCtx.createBufferSource();
  source.buffer = audioBuffer;
  source.connect(audioCtx.destination);
  source.start();
}
```

With the Agent Platform Gemini API, import `AgentPlatformBackend` and use `getAI(firebaseApp, { backend: new AgentPlatformBackend() })`.

### Two speakers

Same initialization as above. Map speaker names to voices, send one text part per dialogue turn, and set `speechMetadata.speaker` on every part.

```javascript
// Set `responseModalities` to include `AUDIO`.
// Configure a `SpeechConfig` for multiple speakers, assigning a voice to each speaker.
const generationConfig = {
  responseModalities: [ResponseModality.AUDIO],
  speechConfig: {
    multiSpeakerVoiceConfig: {
      speakerVoiceConfigs: [
        { speaker: "Joe", voiceConfig: { prebuiltVoiceConfig: { voiceName: "Puck" } } },
        { speaker: "Jane", voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } } }
      ]
    },
    languageCode: "en-US"
  }
};

// Create a `GenerativeModel` instance with a model that supports speech generation.
const model = getGenerativeModel(ai, {
  model: "gemini-3.8-flash-tts",
  generationConfig
});

// Provide one `TextPart` per dialogue turn, specifying the speaker and optional style in `speechMetadata`.
const prompt = [
  {
    type: "text",
    text: "How's it going today, Jane?",
    speechMetadata: { speaker: "Joe", style: "cheerful and friendly" }
  },
  {
    type: "text",
    text: "Not too bad, how about you?",
    speechMetadata: { speaker: "Jane", style: "calm and relaxed" }
  }
];

// Call `generateContent` to generate the multi-speaker speech output.
const result = await model.generateContent(prompt);
const inlineDataParts = result.response.inlineDataParts();

// Extract the WAV audio data and handle it for downstream use. For example:
if (inlineDataParts?.[0]) {
  const wavBase64 = inlineDataParts[0].inlineData.data;  // WAV audio bytes (24kHz, 1 channel, 16-bit PCM)
  // Decode base64 to ArrayBuffer
  const wavBuffer = Uint8Array.from(atob(wavBase64), c => c.charCodeAt(0)).buffer;

  // The response is a complete WAV file, so the Web Audio API can decode and play it directly.
  const audioCtx = new AudioContext();
  const audioBuffer = await audioCtx.decodeAudioData(wavBuffer);
  const source = audioCtx.createBufferSource();
  source.buffer = audioBuffer;
  source.connect(audioCtx.destination);
  source.start();
}
```

### Stream the response

Call `generateContentStream` for a lower time to first audio. The chunks are headerless raw PCM, not WAV. Same initialization as above.

```javascript
// Set `responseModalities` to include `AUDIO`.
// Configure a `SpeechConfig` with your chosen voice name (and optionally a language code).
const generationConfig = {
  responseModalities: [ResponseModality.AUDIO],
  speechConfig: {
    voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } }
  }
};

// Create a `GenerativeModel` instance with a model that supports speech generation.
const model = getGenerativeModel(ai, {
  model: "gemini-3.8-flash-tts",
  generationConfig
});

// Provide the verbatim text to synthesize as speech.
// Optionally provide turn-level style metadata.
const prompt = [
  {
    type: "text",
    text: "Tell me a story about a brave knight.",
    speechMetadata: { style: "warm, engaging audiobook narrator" }
  }
];

// Call `generateContentStream` to stream the speech output as it is generated.
const result = await model.generateContentStream(prompt);

// Extract the raw PCM audio chunks and queue them for playback:
const playbackQueue = [];
for await (const chunk of result.stream) {
  const inlineDataParts = chunk.inlineDataParts();
  if (inlineDataParts?.[0]) {
    const pcmBase64 = inlineDataParts[0].inlineData.data;  // Headerless raw PCM bytes (24kHz, 1 channel, 16-bit)
    const pcmBuffer = Uint8Array.from(atob(pcmBase64), c => c.charCodeAt(0)).buffer;

    // Append the audio chunk to your audio queue/buffer for playback.
    // In a real app, start playing chunks as they arrive (rather than waiting for
    // the whole stream to finish) to get the low-latency benefit of streaming.
    playbackQueue.push(pcmBuffer);
  }
}

// To play back an array of PCM buffers in sequence, pass them to your playback helper (which you'll need to write).
processPlaybackQueue(playbackQueue);
```

## Options / Props

### Models

| Item | `gemini-3.8-flash-tts` | `gemini-3.8-flash-lite-tts` |
| --- | --- | --- |
| Strength | Studio-grade voice fidelity, acting nuance, broad dialect coverage | High throughput, low latency, cost efficiency |
| Use cases | Audiobooks, studio narration, complex multi-speaker dialogue, frequent vocal-burst tags, difficult pronunciation, regional dialects | High-volume production, real-time voice agent cascades, read-aloud UI, everyday single-speaker speech |
| Languages | 132 | 103 |

### Output audio

| Request | MIME type | Format |
| --- | --- | --- |
| `generateContent` | `audio/wav` | Complete WAV file, 16-bit linear PCM, 24 kHz, mono, little-endian, 44-byte RIFF header |
| `generateContentStream` | `audio/l16` | Headerless raw 16-bit signed little-endian PCM chunks, 24 kHz, mono |

The SDKs do not yet support `responseFormat` in `GenerationConfig`, so these encodings cannot be changed.

### Where to put performance directions

| Scope | Place | Controls | Examples |
| --- | --- | --- | --- |
| Whole turn | `speechMetadata.style` | Emotion, persona, tone, inflection, pitch, speaking rate | `"cheerful and friendly"`, `"whispered, nervous"`, `"speaking rapidly"` |
| A moment | Inline `<...>` tag in `text` | Non-speech vocal sounds, breaths, pauses, momentary shifts | `"Wait... <short pause> did you hear that? <gasp> Someone's at the door."` |

### Migrate from `gemini-3.1-flash-tts-preview`

**Warning**: `gemini-3.1-flash-tts-preview` will shut down on **November 17, 2026** (the official wording; the date is before the retrieval date). Migrate to one of the 3.8 models.

| Area | 3.1 preview | 3.8 models |
| --- | --- | --- |
| Style direction | In the prompt text (`"Say cheerfully: ..."`, `[Audio Profile]`, `[Scene]`, `[Director's Notes]`) | `speechMetadata.style`; `text` holds only the spoken transcript |
| Multi-speaker | One string with `"Speaker: ..."` prefixes | One text part per turn with `speechMetadata.speaker` |
| Inline vocal tags | `[sigh]`, `[laughs]`, `[whispers]` | `<sigh>`, `<laugh>`, `<whispers>`, `<short pause>`; write disfluencies such as `"uhm"` in the text |
| Unary audio | Headerless PCM (`audio/pcm`) | WAV: remove code that prepends a WAV header (or skip the 44 bytes when feeding raw samples to a low-level buffer) |
| System instruction, temperature, top-P, top-K | Ignored | Rejected with `400 INVALID_ARGUMENT`; remove them |

Also upgrade to the latest Firebase AI Logic SDK.

## Notes

- Source: https://firebase.google.com/docs/ai-logic/generate-speech (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and could change in backwards-incompatible ways. `SpeechConfig` and `speechMetadata` are marked beta in `@firebase/ai` 3.2.0.
- TTS is one-way (text in, audio out) for exact recitation. For two-way voice conversation use the [Live API](./live-api.md).
- Setup follows the [getting started guide](./get-started.md). To test prompts, the page recommends [Google AI Studio](https://aistudio.google.com) (Gemini Developer API) or [Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart) (Agent Platform).
- `processPlaybackQueue` is a helper you write.

### Limitations and requirements

- Input is text only and output audio only; `responseModalities` must be `AUDIO`. The model recites the transcript and does not reply conversationally.
- At most 8,192 input tokens and 16,384 output tokens per request.
- Multi-speaker requires exactly 2 speakers with core prebuilt voices, and every text part needs a matching `speechMetadata.speaker`. For more speakers, or library or custom voices, synthesize each turn as a separate single-speaker request.
- `systemInstruction`, `temperature`, `topP`, `topK`, `candidateCount`, `presencePenalty`, and `frequencyPenalty` are not supported and fail with `400 INVALID_ARGUMENT`.
- `countTokens` is not supported; token counts are in `usageMetadata` of the response (`result.response.usageMetadata`).

### Write the transcript

- Do not put instructions such as `"Say cheerfully:"` in `text`; they may be read aloud.
- Use commas, `--`, and `...` for phrasing, `<short pause>` or `<long pause>` for pauses, and capitals to stress a word. If emotion or pace changes mid-monologue, split it into parts with their own `style`.
- Recommended tags: `<argh>`, `<breath>`, `<cackle>`, `<cheer>`, `<chuckle>` / `<chuckles>`, `<cough>`, `<cry>`, `<exhales>`, `<gasp>`, `<giggle>`, `<groan>`, `<growl>`, `<grr>`, `<grunt>`, `<heavy breath>`, `<hiss>`, `<laugh>` / `<laughter>`, `<long pause>`, `<moan>`, `<pant>`, `<pff>` / `<phew>`, `<scream>`, `<short pause>`, `<shout>`, `<shriek>`, `<sigh>` / `<sighs>`, `<snicker>`, `<sneeze>`, `<snort>`, `<sob>`, `<throat-clearing>`, `<tsk>`, `<whimper>`, `<whispers>` / `<whispering>`, `<yawn>`. Keep them in English even for other transcript languages.
- In two-speaker dialogue, `|reaction|` inside a turn makes the other speaker interject, for example `"So the launch is Thursday |oh hmm| Are we actually ready?"`. Several segments simulate overlapping speech (works best with `gemini-3.8-flash-tts`).
- Try an empty `style` first, then add a short phrase and reuse the same string for consistency. Avoid long persona blocks and instructions like `"maintain identical timbre"` (they increase voice drift), and do not use `style` to change age, gender, or accent; pick another voice.

### Voices

- All voices are multilingual. Library and custom voices are anchored to a primary locale and sound most authentic there.
- **Core prebuilt**: 30 voices such as `Kore`, `Puck`, `Zephyr`, `Charon`, `Fenrir`; the names and descriptions match the table in [Live API limits](./live-api-limits-and-specs.md).
- **Extended Voice Library**: more than 2,000 preset voices. Get the `id` from [Google AI Studio](https://aistudio.google.com) or [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.8-flash-tts), or the Voices API `ListVoices` with `type=prebuilt` and an optional `search` ([Gemini Developer API](https://ai.google.dev/gemini-api/docs/speech-generation), [Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview#voice-library)).
- **Custom voices**: voice design (Preview, from a text description; returns `voice_...`) and voice replication (Preview, from a reference recording and a spoken consent recording; returns a stored `voice_...` or an app-managed `voicekey_...`). Create them with AI Studio, Agent Studio, or the Voices API (Agent Platform: [voice design](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-design), [voice replication](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/voice-replication)); the client SDKs do not expose those endpoints. Pass the ID as the voice name.
- Stored `voice_...` voices expire after 1 year unused (each synthesis resets the timer). `voicekey_...` keys expire 7 days after creation.
- With the Agent Platform Gemini API, custom voices work only in the `global` [location](./locations.md), which is the default.

### Languages

- The language is detected automatically, including switches between turns. When one request mixes languages, **do not** set `languageCode`.
- Flash-Lite lacks these 29 languages that Flash has: Banjar (Arab script), Bashkir, Bemba, Burmese, Crimean Tatar, Dyula, Dzongkha, Finnish, Guarani, Igbo, Kabyle, Latgalian, Lithuanian, Luxembourgish, Minangkabau (Latn script), Occitan, Pangasinan, Sindhi, Slovenian, Somali, Southern Sotho, Swahili, Swati, Swedish, Tajik, Thai, Tigrinya, Tosk Albanian, Uyghur. The full list is on the [official page](https://firebase.google.com/docs/ai-logic/generate-speech#supported-languages).
- Common `languageCode` values (others are allowed): `ar-XA`, `bn-IN`, `cmn-CN`, `nl-NL`, `en-US`, `en-GB`, `en-AU`, `en-IN`, `fr-FR`, `fr-CA`, `de-DE`, `gu-IN`, `hi-IN`, `id-ID`, `it-IT`, `ja-JP`, `kn-IN`, `ko-KR`, `ml-IN`, `mr-IN`, `pl-PL`, `pt-BR`, `ru-RU`, `es-US`, `es-ES`, `ta-IN`, `te-IN`, `th-TH` (`gemini-3.8-flash-tts` only), `tr-TR`, `vi-VN`.

## Related

- [Generate audio](./generate-audio.md)
- [Gemini Live API](./live-api.md)
- [Protect AI Logic with App Check](./app-check.md)
- [Production checklist](./production-checklist.md)
