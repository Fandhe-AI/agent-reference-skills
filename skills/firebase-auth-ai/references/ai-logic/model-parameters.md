---
source: https://firebase.google.com/docs/ai-logic/model-parameters
---

# Model parameters

A model configuration sent with each call controls how the model generates a response, and each model supports different options. Most Gemini models use `GenerationConfig`; Gemini Live API models use `LiveGenerationConfig`.

## Signature / Usage

Set a `GenerationConfig` when you create the `GenerativeModel` instance (general-use, Nano Banana, and TTS models). It applies for the lifetime of the instance; create another instance for another config.

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set parameter values in a `GenerationConfig`.
// IMPORTANT: Example values shown here. Make sure to update for your use case.
// For the latest Gemini models, the following parameters are unsupported:
// temperature, top-K, top-P, frequency penalty, presence penalty, and candidate count
// For the latest Nano Banana models, `maxOutputTokens` is also not supported.
// For Nano Banana and TTS models, `stopSequences` is not applicable.
const generationConfig = {
  maxOutputTokens: 200,
  stopSequences: ["red"],
};

// Specify the config as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, { model: "GEMINI_MODEL_NAME",  generationConfig });

// ...
```

### Live API models

Set a `LiveGenerationConfig` only for Gemini Live API models, when you create the `LiveGenerativeModel` instance. It also applies for the lifetime of the instance.

Adapted (not in the official docs): the config is passed in the `generationConfig` field.

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set parameter values in a `LiveGenerationConfig` (example values shown here).
const liveGenerationConfig = {
  maxOutputTokens: 200,
  responseModalities: [ResponseModality.AUDIO],
  speechConfig: {
    voiceConfig: {
      prebuiltVoiceConfig: { voiceName: "Fenrir" },
    },
  },
};

// Specify the config as part of creating the `LiveGenerativeModel` instance.
const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_MODEL_NAME",
  generationConfig: liveGenerationConfig,
});

// ...
```

## Options / Props

| Name | Description | Limitations | Default |
| --- | --- | --- | --- |
| `maxOutputTokens` | Maximum number of tokens generated in the response | Not supported for the latest Nano Banana models | — |
| `stopSequences` | Strings that make the model stop generating when encountered | Only for a `GenerativeModel` configuration. Not applicable for Nano Banana or TTS models | — |
| `thinkingConfig` | Thinking level and thought summaries ([Thinking](./thinking.md)) | Values depend on the model. Not applicable for TTS or Live API models | Depends on the model |
| `responseModalities` | Output type (text, audio, images) | Only applicable, and required, for Nano Banana, TTS, and Live API models | — |
| `imageConfig` | Aspect ratio and resolution of generated images ([Image generation](./generate-images-gemini.md)) | Nano Banana models only | Aspect ratio 16:9 (or prompt-inferred) for `gemini-nano-banana-3`, 1:1 for earlier models; 1K resolution |
| `speechConfig` | Voice of the audio output | TTS and Live API models only; required for TTS models | `Puck` |
| `realtimeInputConfig` | Voice activity detection (VAD) and interruption handling, or disabling automatic VAD ([VAD](https://firebase.google.com/docs/ai-logic/live-api/configuration#vad)). Not a field of the Web SDK 3.2.0 config types | Live API models only | VAD enabled |
| `responseMimeType`, `responseSchema` | Structured output ([Structured output](./generate-structured-output.md)) | General-use text models only (not Nano Banana, TTS, or Live API) | — |

### Unsupported for the latest models

| Name | Description | Limitations | Default |
| --- | --- | --- | --- |
| `candidateCount` | Number of response variations. You pay output tokens for all candidates, input tokens once | `1` to `8` inclusive. Only with `generateContent`; not with `generateContentStream`, Nano Banana, TTS, or Live API | `1` |
| `frequencyPenalty` | Positive values penalize tokens that appear repeatedly, reducing repetition | Not applicable for Nano Banana or TTS models | — |
| `presencePenalty` | Positive values penalize tokens already present, increasing diversity | Not applicable for Nano Banana or TTS models | — |
| `temperature` | Randomness: lower is more deterministic, higher more diverse or creative | — | Depends on the model |
| `topK` | Selects the next token from the `k` most probable tokens (`1` = the most probable) | — | Depends on the model |
| `topP` | Selects from the most to least probable tokens until their probabilities sum to the value | — | Depends on the model |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/model-parameters (retrieved 2026-12-23)
- **Warning:** for the latest Gemini models these parameters are unsupported; remove them from your code as applicable.
  - `temperature`, `topK`, `topP`: all general-use Gemini 4.x and 3.x models ignore them. For Gemini TTS models and the latest Gemini Nano Banana models, setting them can make the request fail with a 400 error.
  - `frequencyPenalty`, `presencePenalty`, `candidateCount`: for Gemini 4.x models, Gemini TTS models, `gemini-3.8-flash`, and `gemini-3.7-flash`, the request fails with a 400 error.
  - `maxOutputTokens`: unsupported for the latest Nano Banana models and can cause a 400 error. It is still supported for general-use models.
- The `@firebase/ai` 3.2.0 deprecation comments state the conditions differently: for "Gemini 3.x and later models" the model ignores `candidateCount`, `temperature`, `topP`, and `topK`, and requests with either penalty fail with a 400 error.
- `audioTimestamp` is not supported by Firebase AI Logic, and `responseFormat` is not yet supported.
- Adapted: the official Live API example passes `liveGenerationConfig` as a property name, but `LiveModelParams` in `@firebase/ai` 3.2.0 declares `generationConfig`.
- The snippets use the Gemini Developer API. For the Agent Platform Gemini API, use `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Thinking](./thinking.md)
- [Safety settings](./safety-settings.md)
- [System instructions](./system-instructions.md)
- [Control content generation](./control-content-gen.md)
