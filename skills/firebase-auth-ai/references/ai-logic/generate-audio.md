---
source: https://firebase.google.com/docs/ai-logic/generate-audio
---

# Generate audio

A Gemini model can produce audio output in two ways: text-to-speech (TTS), or bidirectionally streamed audio with the [Live API](./live-api.md).

## Signature / Usage

Live API (Preview): create a live model that responds with audio, then start the conversation (`startAudioConversation` is imported from `firebase/ai`).

Snippet excerpted from <https://firebase.google.com/docs/ai-logic/live-api>.

```javascript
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

For TTS, see [Generate speech](https://firebase.google.com/docs/ai-logic/generate-speech).

## Options / Props

| | Text-to-speech | Live API |
| --- | --- | --- |
| Interaction | Unidirectional request-response (text in, audio out) | Bidirectional real-time conversation (voice in, voice out) |
| Best for | Exact recitation with fine control of style and sound: narration, audiobooks, reading articles aloud | Dynamic conversations where the model decides what to say |

Both are low-latency speech-generating models with configurable voices and languages. The latest Live API models also accept video and image input.

## Notes

- Source: https://firebase.google.com/docs/ai-logic/generate-audio (retrieved 2026-12-23)
- `ai` in the snippet is a `getAI(...)` instance; see the [Live API](./live-api.md) page for the full setup.

## Related

- [Gemini Live API](./live-api.md)
- [Live API limits and specifications](./live-api-limits-and-specs.md)
