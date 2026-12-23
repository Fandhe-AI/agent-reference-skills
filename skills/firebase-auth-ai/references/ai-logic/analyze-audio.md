---
source: https://firebase.google.com/docs/ai-logic/analyze-audio
---

# Analyze audio

Generate text from text and a single audio file, inline (base64) or via URL. Describe, summarize, or answer questions about audio, transcribe it, or analyze segments using timestamps.

## Signature / Usage

Adapted (not in the official docs): take the base64 part with `split(',')[1]` and the first file with `files[0]`.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, { model: "gemini-4-hydrogen" });


// Converts a File object to a Part object.
async function fileToGenerativePart(file) {
  const base64EncodedDataPromise = new Promise((resolve) => {
    const reader = new FileReader();
    reader.onloadend = () => resolve(reader.result.split(',')[1]);
    reader.readAsDataURL(file);
  });
  return {
    type: "inlineData",
    inlineData: { data: await base64EncodedDataPromise, mimeType: file.type },
  };
}

async function run() {
  // Provide a text prompt to include with the audio
  const prompt = "Transcribe what's said in this audio recording.";

  // Prepare audio for input
  const fileInputEl = document.querySelector("input[type=file]");
  const audioPart = await fileToGenerativePart(fileInputEl.files[0]);

  // To generate text output, call `generateContent` with the text and audio
  const result = await model.generateContent([prompt, audioPart]);

  // Log the generated text, handling the case where it might be undefined
  console.log(result.response.text() ?? "No text in response.");
}

run();
```

### Stream the response

Call `generateContentStream` instead. With the same initialization, `fileToGenerativePart`, `prompt`, and `audioPart`:

```javascript
// To stream generated text output, call `generateContentStream` with the text and audio
const result = await model.generateContentStream([prompt, audioPart]);

// Log the generated text
for await (const chunk of result.stream) {
  const chunkText = chunk.text();
  console.log(chunkText);
}
```

## Options / Props

| Name | Description |
| --- | --- |
| Part `type: "inlineData"` | `inlineData.data` is the base64 string without the data URL prefix, `inlineData.mimeType` the file type |
| `generateContent` / `generateContentStream` | Single response / chunks as they arrive |
| Limits | MIME types `audio/aac`, `audio/flac`, `audio/mp3`, `audio/m4a`, `audio/mpeg`, `audio/mpga`, `audio/mp4`, `audio/opus`, `audio/pcm`, `audio/wav`, `audio/webm`; 1 audio file per request. Total request size 20 MB |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/analyze-audio (retrieved 2026-12-23)
- Adapted: the official snippet passes the whole result of `split(',')` (an array) as `data` and passes the `FileList` itself to the helper. The official [image analysis guide](https://firebase.google.com/docs/ai-logic/analyze-images) uses `split(',')[1]` and `files[0]`.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`).
- A request that is too large fails with HTTP 413. For large files see [Input file requirements](./input-file-requirements.md).
- Sample file: `https://storage.googleapis.com/cloud-samples-data/generative-ai/audio/pixel.mp3` (`audio/mp3`).
- Code here uses the Gemini Developer API; for the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Input file requirements](./input-file-requirements.md)
- [Analyze images](./analyze-images.md)
