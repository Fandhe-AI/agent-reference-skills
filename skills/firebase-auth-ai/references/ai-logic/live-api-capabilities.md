---
source: https://firebase.google.com/docs/ai-logic/live-api/capabilities
---

# Live API capabilities

What the Gemini Live API (**Preview**) can take as input and return when used through Firebase AI Logic, and which features are not supported. Native audio models always require audio input (text or video input is optional and additional) and always respond with audio output.

## Signature / Usage

### Input modalities

| Modality | Web status |
| --- | --- |
| Audio input, audio output | Supported; see the full snippet in [Gemini Live API](./live-api.md) |
| Text + audio input, audio output | Supported; snippet below |
| Video + audio input, audio output | More advanced; the official page says a Web sample app is coming soon |
| Image + audio input | Supported |

### Stream text + audio input

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getLiveGenerativeModel, GoogleAIBackend, ResponseModality } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `LiveGenerativeModel` instance with a model that supports the Live API.
const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_API_MODEL_NAME",
  // Configure the model to respond with audio
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
  },
});

const session = await liveModel.connect();

// Provide a text prompt.
const prompt = "tell a short story";
session.send(prompt);

// Handle the model's audio output.
const messages = session.receive();
for await (const message of messages) {
  switch (message.type) {
    case "serverContent":
      if (message.turnComplete) {
        // TODO(developer): Handle turn completion
      } else if (message.interrupted) {
        // TODO(developer): Handle the interruption
        break;
      } else if (message.modelTurn) {
        const parts = message.modelTurn?.parts;
        parts?.forEach((part) => {
          if (part.type === "inlineData") {
            // TODO(developer): Play the audio chunk
          }
        });
      }
      break;
    case "toolCall":
      // Ignore
    case "toolCallCancellation":
      // Ignore
  }
}
```

### Agent Platform backend

With the Agent Platform Gemini API, import `AgentPlatformBackend` instead of `GoogleAIBackend` and set a location:

```javascript
// Initialize the Agent Platform Gemini API backend service (formerly Vertex AI).
// Set where to access the model to a location other than `global`.
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend("LOCATION") });
```

## Options / Props

### Audio and video formats

| Media | Specification |
| --- | --- |
| Audio input | Raw 16-bit PCM, 16 kHz, little-endian |
| Audio output | Raw 16-bit PCM, 24 kHz, little-endian |
| Audio MIME types | `audio/x-aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/ogg`, `audio/pcm`, `audio/wav`, `audio/webm` |
| Sample rate | Set the MIME type of each audio Blob to a value such as `audio/pcm;rate=16000` |
| Video input | A sequence of discrete image frames at 1 FPS; recommended native 768x768 |
| Video MIME types | `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegs`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp` |

### Sending methods on `LiveSession` (`@firebase/ai` 3.2.0)

| Method | Sends |
| --- | --- |
| `send(request, turnComplete?)` | Content as a string or an array of strings and parts |
| `sendTextRealtime(text)` | Realtime text |
| `sendAudioRealtime(blob)` | Base64-encoded 16-bit PCM at 16 kHz little-endian |
| `sendVideoRealtime(blob)` | Individual base64-encoded video frames at 1 FPS; `image/jpeg` is recommended |
| `sendFunctionResponses(functionResponses)` | Function call results |

### Features not supported

| Feature | Status |
| --- | --- |
| Setting input media resolution | Not yet supported (coming soon) |
| Receiving `UsageMetadata` in the response | Not yet supported (coming soon) |
| Server prompt templates | Not supported, unplanned |
| Hybrid or on-device inference | Not supported, unplanned |
| AI monitoring in the Firebase console | Not supported, unplanned |
| Speech-to-speech (S2S) models, Lyria models | Not yet supported |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/live-api/capabilities (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and could change in backwards-incompatible ways. `LiveSession` is marked beta in `@firebase/ai` 3.2.0.
- `GEMINI_LIVE_API_MODEL_NAME` and `LOCATION` are placeholders. Model availability per provider is listed in [Gemini Live API](./live-api.md).
- The text + audio snippet calls `send` without `turnComplete`. The `@firebase/ai` 3.2.0 implementation defaults it to `true`, although the doc comment in `ai-public.d.ts` says `false`; pass the argument explicitly if you depend on it.
- Text can also be sent as [incremental content updates](./live-api-sessions.md) during a session.
- Tools such as function calling and Grounding with Google Search can be given to the model; the official page says the documentation for using tools with the Live API is coming soon.

## Related

- [Gemini Live API](./live-api.md)
- [Live API configuration](./live-api-configuration.md)
- [Live API session management](./live-api-sessions.md)
- [Live API limits and specifications](./live-api-limits-and-specs.md)
