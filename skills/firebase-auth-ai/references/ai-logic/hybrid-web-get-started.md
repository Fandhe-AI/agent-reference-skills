---
source: https://firebase.google.com/docs/ai-logic/hybrid/web/get-started
---

# Hybrid and on-device inference (Web)

Hybrid inference uses on-device models when available and falls back to cloud-hosted models, or the reverse. On-device inference uses Chrome's [Prompt API](https://developer.chrome.com/docs/ai/prompt-api) and needs Firebase AI Logic SDK 12.5.0+ and Chrome on Desktop 139 or higher.

## Signature / Usage

### 1. Set up Chrome

Update Chrome, set `chrome://flags/#prompt-api-for-gemini-nano-multimodal-input` to **Enabled**, and restart. The on-device model is downloaded on the first request, which can take minutes. To download it beforehand, run these in the DevTools console: check the availability (`available`, `downloading`, or `downloadable`), and if it is `downloadable`, start the download.

```javascript
await LanguageModel.availability();
```

```javascript
await LanguageModel.create();
```

### 2. Set up Firebase

In the Firebase console, open **AI Services** > **AI Logic** > **Get started** and choose a Gemini API provider (the Gemini Developer API is recommended to start at no cost). The workflow enforces App Check for AI Logic. Install the SDK:

```bash
npm install firebase
```

For localhost development, enable the App Check [debug provider](../app-check/web-debug-provider.md) before App Check initialization, then register the printed token in the console:

```javascript
self.FIREBASE_APPCHECK_DEBUG_TOKEN = true;
initializeAppCheck(firebaseApp, { /* App Check options */ });
```

### 3. Create the model and initialize the on-device model

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, InferenceMode } from "firebase/ai";

// TODO(developer) Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance
// Set the mode (for example, use the on-device model if it's available)
const model = getGenerativeModel(ai, { mode: InferenceMode.PREFER_ON_DEVICE });

// `initializeDeviceModel` must be called:
// (1) after or on an end-user page interaction such as a button click
// and
// (2) before any queries to the model (such as `generateContent()`)
// You may want to `await` this promise if using `ONLY_ON_DEVICE` (see note below).
model.initializeDeviceModel((val) =>
  // Example: "Download progress: 72.62%""
  console.log(`Download progress: ${Math.round(val*10000) / 100}%`)
);
```

Call `initializeDeviceModel()` after or on a user interaction such as a button click, and before the first request.

### 4. Send requests

Text input:

```javascript
// Imports + initialization of FirebaseApp and backend service + creation of model instance

// Wrap in an async function so you can use await
async function run() {
  // Provide a prompt that contains text
  const prompt = "Write a story about a magic backpack."

  // To generate text output, call `generateContent` with the text input
  const result = await model.generateContent(prompt);

  const response = result.response;
  const text = response.text();
  console.log(text);
}

run();
```

Text and image input (on-device inference accepts PNG and JPEG):

```javascript
// Imports + initialization of FirebaseApp and backend service + creation of model instance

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
  // Provide a text prompt to include with the image
  const prompt = "Write a poem about this picture:";

  const fileInputEl = document.querySelector("input[type=file]");
  const imagePart = await fileToGenerativePart(fileInputEl.files[0]);

  // To generate text output, call `generateContent` with the text and image
  const result = await model.generateContent([prompt, imagePart]);

  const response = result.response;
  const text = response.text();
  console.log(text);
}

run();
```

`generateContentStream` is supported in both cases.

## Options / Props

| Inference mode (`mode`) | Behavior |
| --- | --- |
| `PREFER_ON_DEVICE` | On-device model if available, otherwise the cloud-hosted model |
| `ONLY_ON_DEVICE` | On-device model if available, otherwise throws |
| `PREFER_IN_CLOUD` | Cloud-hosted model if available, otherwise the on-device model if it is ready |
| `ONLY_IN_CLOUD` | Cloud-hosted model if available, otherwise throws |

### Behavior while the on-device model downloads

| Mode | Requests sent before the download completes |
| --- | --- |
| `ONLY_ON_DEVICE` | Wait for the download, then run on device (may take minutes). Throws if `initializeDeviceModel()` was not called |
| `PREFER_IN_CLOUD`, `PREFER_ON_DEVICE` | Do not wait; fall back to the cloud-hosted model |
| `ONLY_IN_CLOUD` | Use the cloud-hosted model, as always |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/hybrid/web/get-started (retrieved 2026-12-23)
- On-device inference supports only single-turn text generation (not chat): text, or text and images, including structured output. It has a maximum of 9216 tokens and needs free storage for the model.
- Benefits of on-device inference: privacy, local context, no inference cost, offline use.
- The "if it is ready" and "throws" conditions are from the source of `@firebase/ai` 3.2.0. `PREFER_IN_CLOUD` falls back only after network errors, general request errors, or a disabled API, not after every failure.
- The default cloud-hosted model is `gemini-3.5-flash-lite`.
- Do not add `localhost` to the reCAPTCHA allowed domains. Do not commit the debug token or ship it or a debug build in production; register a production attestation provider before release (see [Protect AI Logic with App Check](./app-check.md)).
- `firebaseApp` in the debug snippet comes from `initializeApp`; `initializeAppCheck` is imported from `firebase/app-check`.
- Code here uses the Gemini Developer API; for the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.

### Not yet supported

- Hybrid (neither on device nor through cloud fallback): Gemini Live API, server prompt templates, and count tokens (counts differ between models, so do not rely on them).
- On device only (cloud models support them): image generation with Nano Banana models, image types other than JPEG and PNG, audio, video, and PDF input, files by URL (use inline data), multi-turn chat, tools (function calling, code execution, URL context, Grounding), and AI monitoring of on-device requests. With `PREFER_ON_DEVICE`, many of these fall back to the cloud; `ONLY_ON_DEVICE` throws.

## Related

- [Structured output with hybrid inference](./hybrid-web-generate-structured-output.md)
- [Protect AI Logic with App Check](./app-check.md)
