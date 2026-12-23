---
source: https://firebase.google.com/docs/ai-logic/generate-text
---

# Generate text

Generate text from a text-only prompt or a multimodal prompt (text with images, PDFs, plain-text files, audio, or video), directly from your app, optionally streaming the response.

## Signature / Usage

Complete [Get started](./get-started.md) first. Text-only input:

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

// Wrap in an async function so you can use await
async function run() {
// Provide a prompt that contains text
const prompt = "Write a story about a magic backpack."
// To generate text output, call generateContent with the text input
const result = await model.generateContent(prompt);
const response = result.response;
const text = response.text();
console.log(text);
}
run();
```

### Text and file (multimodal) input

Provide each file's `mimeType` and data. The example sends a single video inline (base64); with the same initialization:

```javascript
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
  // Provide a text prompt to include with the video
  const prompt = "What do you see?";
  const fileInputEl = document.querySelector("input[type=file]");
  const videoPart = await fileToGenerativePart(fileInputEl.files[0]);
  // To generate text output, call generateContent with the text and video
  const result = await model.generateContent([prompt, videoPart]);
  const response = result.response;
  const text = response.text();
  console.log(text);
}
run();
```

### Stream the response

Call `generateContentStream` to handle partial results instead of waiting for the whole response. Text-only input, with the same initialization:

```javascript
// Wrap in an async function so you can use await
async function run() {
// Provide a prompt that contains text
const prompt = "Write a story about a magic backpack."
// To stream generated text output, call generateContentStream with the text input
const result = await model.generateContentStream(prompt);
for await (const chunk of result.stream) {
const chunkText = chunk.text();
console.log(chunkText);
}
console.log('aggregated response: ', await result.response);
}
run();
```

For multimodal input, with the same initialization and `fileToGenerativePart`:

```javascript
async function run() {
  // Provide a text prompt to include with the video
  const prompt = "What do you see?";
  const fileInputEl = document.querySelector("input[type=file]");
  const videoPart = await fileToGenerativePart(fileInputEl.files[0]);
  // To stream generated text output, call generateContentStream with the text and video
  const result = await model.generateContentStream([prompt, videoPart]);
  for await (const chunk of result.stream) {
    const chunkText = chunk.text();
    console.log(chunkText);
  }
}
run();
```

## Options / Props

| Method / result | Description |
| --- | --- |
| `generateContent(request)` | Resolves to `{ response }`; `response.text()` returns the text |
| `generateContentStream(request)` | Resolves to `{ stream, response }`: chunks as they arrive, and a promise of the aggregated response |
| Inline file part | `type: "inlineData"`, `inlineData.data` (base64) and `inlineData.mimeType` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/generate-text (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/stream-responses (retrieved 2026-12-23; streaming overview)
- Basic text streaming uses `generateContentStream`, or `sendMessageStream` for [chat](./chat.md). It also works for [images](./analyze-images.md), [video](./analyze-video.md), [audio](./analyze-audio.md), and [documents](./analyze-documents.md). For low-latency bidirectional streaming with audio responses, use the [Live API](./live-api.md).
- **Important:** the total request size limit is 20 MB. Inline files are base64-encoded in transit, which increases the size; a request that is too large fails with HTTP 413. For larger files see [Input file requirements](./input-file-requirements.md).
- Files can also be provided by URL or URI, including a YouTube URL; see [Input file requirements](./input-file-requirements.md) for supported types, MIME types, and best practices.
- Sample video (`video/mp4`): `https://storage.googleapis.com/cloud-samples-data/video/animals.mp4`.
- The docs assume the latest SDK version. Pick a [model](./models.md) for your use case, and to manage latency and cost set a [thinking level](./thinking.md). Use [Google AI Studio](https://aistudio.google.com) to iterate on prompts.
- Count tokens before sending long prompts: [Count tokens](./count-tokens.md). For large files, consider [Cloud Storage for Firebase](./solutions-cloud-storage.md).
- For production (see the [production checklist](./production-checklist.md)): enforce [App Check](./app-check.md) as early as possible, and use [Remote Config](./change-model-name-remotely.md) or [server prompt templates](./server-prompt-templates-get-started.md) to change settings such as the model name without a new app release.
- The official page shows Gemini Developer API code. In the SDK, the Agent Platform Gemini API is selected with `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Generate structured output](./generate-structured-output.md)
- [Multi-turn chat](./chat.md)
- [Analyze video](./analyze-video.md)
- [Model parameters](./model-parameters.md)
