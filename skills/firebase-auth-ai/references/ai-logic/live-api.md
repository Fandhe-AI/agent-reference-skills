---
source: https://firebase.google.com/docs/ai-logic/live-api
---

# Gemini Live API

**Preview**: using the Firebase AI Logic SDKs with the Gemini Live API is not covered by an SLA or deprecation policy and could change in backwards-incompatible ways.

The Live API provides low-latency, bidirectional, real-time voice and video interaction. It processes streams of audio, video, or text and answers with spoken audio over a stateful WebSocket *session*. For streamed **text** responses, use `generateContentStream` or `sendMessageStream` instead.

## Signature / Usage

Stream audio input and output:

Adapted (not in the official docs): import `startAudioConversation` from `firebase/ai`.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getLiveGenerativeModel, GoogleAIBackend, ResponseModality, startAudioConversation } from "firebase/ai";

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
  // Configure the model to respond with audio.
  generationConfig: {
    responseModalities: [ResponseModality.AUDIO],
  },
});

const session = await liveModel.connect();

// Start the audio conversation.
const audioConversationController = await startAudioConversation(session);

// ... Later, to stop the audio conversation
// await audioConversationController.stop()
```

## Options / Props

| Name | Description |
| --- | --- |
| `getLiveGenerativeModel(ai, { model, generationConfig })` | Creates a `LiveGenerativeModel` |
| `generationConfig.responseModalities` | `[ResponseModality.AUDIO]` for spoken responses |
| `liveModel.connect()` | Opens a live session |
| `startAudioConversation(session)` | Streams microphone audio and plays responses; the returned controller has `stop()` |

### Models

| Gemini API provider | Models |
| --- | --- |
| Gemini Developer API | `gemini-4-live`, `gemini-3.8-live` |
| Agent Platform Gemini API | `gemini-3.8-live` |

With the Agent Platform Gemini API, `gemini-3.8-live` is not available in the `global` location, so set a supported location explicitly (the official page passes it to `new AgentPlatformBackend("LOCATION")`). Older Live API models are also supported.

## Notes

- Source: https://firebase.google.com/docs/ai-logic/live-api (retrieved 2026-12-23)
- Adapted: the official snippet calls `startAudioConversation` without importing it; `@firebase/ai` 3.2.0 exports it.
- `startAudioConversation` must be called in response to a user gesture such as a button click (browser autoplay policy, documented in `@firebase/ai` 3.2.0).
- `GEMINI_LIVE_API_MODEL_NAME` is a placeholder.
- The Count Tokens API is not supported, and Firebase AI Logic does not yet return `UsageMetadata`.
- More topics: [capabilities](https://firebase.google.com/docs/ai-logic/live-api/capabilities), [configuration](https://firebase.google.com/docs/ai-logic/live-api/configuration), [session management](https://firebase.google.com/docs/ai-logic/live-api/sessions).

## Related

- [Limits and specifications](./live-api-limits-and-specs.md)
- [Generate audio](./generate-audio.md)
- [Protect AI Logic with App Check](./app-check.md)
