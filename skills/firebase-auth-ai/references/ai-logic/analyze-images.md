---
source: https://firebase.google.com/docs/ai-logic/analyze-images
---

# Analyze images

Generate text from text and image input, inline (base64) or via URL.

## Signature / Usage

### Single image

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
  // Provide a text prompt to include with the image
  const prompt = "What do you see?";

  const fileInputEl = document.querySelector("input[type=file]");
  const imagePart = await fileToGenerativePart(fileInputEl.files[0]);

  // To generate text output, call generateContent with the text and image
  const result = await model.generateContent([prompt, imagePart]);

  const response = result.response;
  const text = response.text();
  console.log(text);
}

run();
```

### Multiple images

Initialization and `fileToGenerativePart` are the same as above; only the body of `run()` differs:

```javascript
// Provide a text prompt to include with the images
const prompt = "What's different between these pictures?";

// Prepare images for input
const fileInputEl = document.querySelector("input[type=file]");
const imageParts = await Promise.all(
  [...fileInputEl.files].map(fileToGenerativePart)
);

// To generate text output, call generateContent with the text and images
const result = await model.generateContent([prompt, ...imageParts]);

const response = result.response;
const text = response.text();
console.log(text);
```

### Stream the response

Call `generateContentStream` instead. With the same setup:

```javascript
// To stream generated text output, call generateContentStream with the text and image
const result = await model.generateContentStream([prompt, imagePart]);

for await (const chunk of result.stream) {
  const chunkText = chunk.text();
  console.log(chunkText);
}
```

### Detect objects (bounding boxes)

Ask for boxes in the prompt and set a JSON response schema (import `Schema` from `firebase/ai`):

```javascript
// Provide a JSON schema object for the bounding box detection response.
const jsonSchema = Schema.array({
  items: Schema.object({
    properties: {
      box_2d: Schema.array({ items: Schema.integer() }),
      label: Schema.string(),
    },
  }),
});

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, {
  model: "gemini-4-hydrogen",
  // In the generation config, set the `responseMimeType` to `application/json`
  // and pass the JSON schema object into `responseSchema`.
  generationConfig: {
    responseMimeType: "application/json",
    responseSchema: jsonSchema,
  },
});
```

With `fileToGenerativePart` from above:

```javascript
async function run() {
  const fileInputEl = document.querySelector("input[type=file]");
  const imagePart = await fileToGenerativePart(fileInputEl.files[0]);

  // Provide a text prompt instructing the model to
  // detect objects and return bounding boxes in [y_min, x_min, y_max, x_max] format.
  const prompt = "Detect all objects in this image and return bounding boxes in [y_min, x_min, y_max, x_max] format with labels.";

  // Call generateContent with the prompt and image.
  const result = await model.generateContent([prompt, imagePart]);

  const response = result.response;
  console.log(response.text());
}

run();
```

## Options / Props

| Name | Description |
| --- | --- |
| Part `type: "inlineData"` | `inlineData.data` is the base64 string without the data URL prefix, `inlineData.mimeType` the file type |
| `generationConfig.responseMimeType` / `responseSchema` | Return predictable JSON, for example for bounding boxes |
| MIME types | `image/png`, `image/jpeg`, `image/webp` |
| Limits | 3,000 images per request; 20 MB total request size; images are scaled to fit 3072x3072 |

### Bounding box coordinates

- Boxes are `[y_min, x_min, y_max, x_max]`, integers normalized from 0 to 1000 relative to the image height and width, with `[0, 0]` at the top left.
- Convert to pixels with `x_pixel = (x / 1000) * width` and `y_pixel = (y / 1000) * height`.

## Notes

- Source: https://firebase.google.com/docs/ai-logic/analyze-images (retrieved 2026-12-23)
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`). Configuring the input media resolution is not supported yet.
- A request that is too large fails with HTTP 413. For large files see [Input file requirements](./input-file-requirements.md).
- Sample image: `https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg` (`image/jpeg`).
- Code here uses the Gemini Developer API; for the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.
- Excerpts omit the initialization and helper code shown in the first example.

## Related

- [Input file requirements](./input-file-requirements.md)
- [Multi-turn chat](./chat.md)
