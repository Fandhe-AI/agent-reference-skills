---
source: https://firebase.google.com/docs/ai-logic/imagen-models-migration
---

# Migrate from Imagen to Gemini Nano Banana

**All Imagen models shut down on August 17, 2026**, for both the Gemini Developer API and the Agent Platform Gemini API. Migrate image generation and editing to Gemini Nano Banana models.

## Signature / Usage

Create a `GenerativeModel` instead of an `ImagenModel`, set the response modality to `IMAGE`, and update the configuration.

### Before (old code that no longer works)

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, getImagenModel, GoogleAIBackend } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create an `ImagenModel` instance with an Imagen model that supports your use case.
const model = getImagenModel(ai, { model: "IMAGEN_MODEL_NAME" });

// Provide an image generation prompt.
const prompt = "An astronaut riding a horse.";

// To generate an image, call `generateImages` with the text prompt.
const response = await model.generateImages(prompt)

// If fewer images were generated than were requested,
// then `filteredReason` will describe the reason they were filtered out.
if (response.filteredReason) {
  console.log(response.filteredReason);
}

if (response.images.length == 0) {
  throw new Error("No images in the response.")
}

const image = response.images[0];
```

### After

```javascript
import { initializeApp } from "firebase/app";
import {
  getAI,
  getGenerativeModel,
  GoogleAIBackend,
  ResponseModality,
  ImageConfigAspectRatio,
  FinishReason
} from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, {
  model: "GEMINI_NANOBANANA_MODEL_NAME",
  generationConfig: {
    responseModalities: [ResponseModality.IMAGE],
    imageConfig: {
      aspectRatio: ImageConfigAspectRatio.LANDSCAPE_4x3
    }
  },
});

// Provide an image generation prompt.
const prompt = "An astronaut riding a horse.";

// To generate an image, call `generateContent` with the text prompt.
const result = await model.generateContent(prompt);

// Handle the generated image.
try {
  const response = result.response;
  if (response.candidates?.[0].finishReason == FinishReason.NO_IMAGE) {
    // Handle the case where no images were generated.
  }
  const inlineDataParts = response.inlineDataParts();
  if (inlineDataParts?.[0]) {
    const image = inlineDataParts[0].inlineData;
    // Use this mimeType and base64 data to display the image using your preferred tooling.
    console.log(image.mimeType, image.data);
  }
} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}
```

## Options / Props

| Imagen model | Replacement |
| --- | --- |
| `imagen-4.0-fast-generate-001` | `gemini-nano-banana-3` (thinking level `MINIMAL`) |
| `imagen-4.0-generate-001` | `gemini-nano-banana-3` (thinking level `HIGH`) |
| `imagen-4.0-ultra-generate-001` | `gemini-3-pro-image` |
| `imagen-3.0-capability-001` | `gemini-nano-banana-3` |

| Imagen parameter | Nano Banana |
| --- | --- |
| `ImagenSafetySettings` | `SafetySetting` |
| `ImagenGenerationConfig` | `GenerationConfig`, optionally with a nested `ImageConfig` |
| `aspectRatio` | `ImageConfig.aspectRatio`. `gemini-nano-banana-3` defaults to 16:9 (or infers it from the prompt), not 1:1, so set it if you need 1:1 |
| `addWatermark` | Not supported; images always carry a SynthID watermark |
| `imageFormat` | Not supported; `gemini-nano-banana-3` returns JPEG, older Nano Banana models PNG |
| `negativePrompt` | Not supported (a legacy feature) |
| `numberOfImages` | Not supported; one image is returned. Generate in a loop (candidate count is not a replacement) |
| `personGeneration` | Not supported; images of people are allowed by default |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/imagen-models-migration (retrieved 2026-12-23)
- The "Before" code is shown only to help you find old code: `getImagenModel` is not exported by `@firebase/ai` 3.2.0 (`firebase` 13.5.1), so it does not run there.
- `IMAGEN_MODEL_NAME` and `GEMINI_NANOBANANA_MODEL_NAME` are placeholders.
- Code here uses the Gemini Developer API; the official page has a separate Agent Platform Gemini API view.
- The `ImageConfig` option is available from the early May 2026 SDK versions.

## Related

- [Analyze images](./analyze-images.md)
- [Multi-turn chat](./chat.md)
