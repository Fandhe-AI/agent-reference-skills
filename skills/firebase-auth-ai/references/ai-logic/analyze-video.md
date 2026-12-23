---
source: https://firebase.google.com/docs/ai-logic/analyze-video
---

# Analyze video

Generate text from text and video, inline (base64) or via URL: caption and answer questions, analyze segments by timestamp, transcribe using the audio track and visual frames, and describe, segment, or extract information.

## Signature / Usage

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

Call `generateContentStream` instead. With the same initialization and `fileToGenerativePart`:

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

| Name | Description |
| --- | --- |
| Part `type: "inlineData"` | `inlineData.data` is the base64 string without the data URL prefix, `inlineData.mimeType` the file type |
| `generateContent` / `generateContentStream` | Single response / chunks as they arrive |
| Video MIME types | `video/x-flv`, `video/quicktime`, `video/mpeg`, `video/mpegps`, `video/mpg`, `video/mp4`, `video/webm`, `video/wmv`, `video/3gpp` |
| Limits | 10 video files per request; total request size 20 MB |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/analyze-video (retrieved 2026-12-23)
- **Important:** the total request size limit is 20 MB. Inline files are base64-encoded in transit, which increases the size; a request that is too large fails with HTTP 413. For large files see [Input file requirements](./input-file-requirements.md), which also covers providing a YouTube URL.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`). Older general-use Gemini 3.x Flash models also support it but are no longer recommended because of upcoming shutdown dates and/or automatic routing to newer models.
- Configuring the input media resolution is not yet supported (coming soon, per the official page).
- Sample file (`video/mp4`): `https://storage.googleapis.com/cloud-samples-data/video/animals.mp4`.
- To generate images from video, see [Image generation](./generate-images-gemini.md). To manage latency and cost, set a [thinking level](./thinking.md).
- The official page shows Gemini Developer API code. In the SDK, the Agent Platform Gemini API is selected with `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Input file requirements](./input-file-requirements.md)
- [Analyze audio](./analyze-audio.md)
- [Generate text](./generate-text.md)
- [Count tokens](./count-tokens.md)
