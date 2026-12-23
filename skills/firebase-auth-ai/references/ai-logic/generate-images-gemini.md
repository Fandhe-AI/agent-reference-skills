---
source: https://firebase.google.com/docs/ai-logic/generate-images-gemini
---

# Generate and edit images with Gemini (Nano Banana)

Gemini Nano Banana models (Preview) generate and edit images from text, text plus images, or text plus video, including interleaved text and images and multi-turn editing. Set the response modality to images only, or to text and images.

## Signature / Usage

Text-to-image:

Adapted (not in the official docs): `await` is added before `generateContent`.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, ResponseModality } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case
const model = getGenerativeModel(ai, {
  model: "gemini-nano-banana-3",
  // Configure the model to respond with images only.
  generationConfig: {
    responseModalities: [ResponseModality.IMAGE],
  },
});

// Provide a text prompt instructing the model to generate an image
const prompt = 'Generate an image of the Eiffel Tower with fireworks in the background.';

// To generate an image, call `generateContent` with the text input
const result = await model.generateContent(prompt);

// Handle the generated image
try {
  const inlineDataParts = result.response.inlineDataParts();
  if (inlineDataParts?.[0]) {
    const image = inlineDataParts[0].inlineData;
    console.log(image.mimeType, image.data);
  }
} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}
```

### Edit images and use video input

To edit, pass the images with the prompt. The initialization is the same as above.

```javascript
// Prepare an image for the model to edit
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

// Provide a text prompt instructing the model to edit the image
const prompt = "Edit this image to make it look like a cartoon";

const fileInputEl = document.querySelector("input[type=file]");
const imagePart = await fileToGenerativePart(fileInputEl.files[0]);

// To edit the image, call `generateContent` with the image and text input
const result = await model.generateContent([prompt, imagePart]);

// Handle the generated image
try {
  const inlineDataParts = result.response.inlineDataParts();
  if (inlineDataParts?.[0]) {
    const image = inlineDataParts[0].inlineData;
    console.log(image.mimeType, image.data);
  }
} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}
```

For video-to-image, use the same initialization; the helper converts any `File` to a part.

Adapted (not in the official docs): `type: "inlineData"` is added to the returned part.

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
  // Provide a text prompt instructing the model to generate an image.
  const prompt = "Generate a poster image that captures the key themes of this video.";

  const fileInputEl = document.querySelector("input[type=file]");
  const videoPart = await fileToGenerativePart(fileInputEl.files[0]);

  // Call generateContent with the video and text input.
  const result = await model.generateContent([prompt, videoPart]);

  // Handle the generated image.
  try {
    const inlineDataParts = result.response.inlineDataParts();
    if (inlineDataParts?.[0]) {
      const image = inlineDataParts[0].inlineData;
      console.log(image.mimeType, image.data);
    }
  } catch (err) {
    console.error('Prompt or candidate was blocked:', err);
  }
}

run();
```

### Interleaved text and images

Set both modalities; the rest of the initialization is the same.

```javascript
// Create a `GenerativeModel` instance with a model that supports your use case
const model = getGenerativeModel(ai, {
  model: "gemini-nano-banana-3",
  // Configure the model to respond with text and images.
  generationConfig: {
    responseModalities: [ResponseModality.TEXT, ResponseModality.IMAGE],
  },
});

// Provide a text prompt instructing the model to generate interleaved text and images
const prompt = 'Generate an illustrated recipe for a paella.\n.' +
  'Create images to go alongside the text as you generate the recipe';

// To generate interleaved text and images, call `generateContent` with the text input
const result = await model.generateContent(prompt);

// Handle the generated text and image
try {
  const response = result.response;
  if (response.candidates?.[0].content?.parts) {
    for (const part of response.candidates?.[0].content?.parts) {
      if (part.type === "text") {
        // Do something with the text
        console.log(part.text);
      }
      if (part.type === "inlineData") {
        // Do something with the image
        const image = part.inlineData;
        console.log(image.mimeType, image.data);
      }
    }
  }

} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}
```

### Iterate with multi-turn chat

Use `startChat()` and `sendMessage()`. With the same images-only initialization, `fileToGenerativePart`, `imagePart`, and `prompt` as in the editing example:

```javascript
// Initialize the chat
const chat = model.startChat();

// To generate an initial response, send a user message with the image and text prompt
const result = await chat.sendMessage([prompt, imagePart]);

// Request and inspect the generated image
try {
  const inlineDataParts = result.response.inlineDataParts();
  if (inlineDataParts?.[0]) {
    // Inspect the generated image
    const image = inlineDataParts[0].inlineData;
    console.log(image.mimeType, image.data);
  }
} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}

// Follow up requests do not need to specify the image again
const followUpResult = await chat.sendMessage("But make it old-school line drawing style");

// Request and inspect the returned image
try {
  const followUpInlineDataParts = followUpResult.response.inlineDataParts();
  if (followUpInlineDataParts?.[0]) {
    // Inspect the generated image
    const followUpImage = followUpInlineDataParts[0].inlineData;
    console.log(followUpImage.mimeType, followUpImage.data);
  }
} catch (err) {
  console.error('Prompt or candidate was blocked:', err);
}
```

### Aspect ratio and image size

Set `imageConfig` in `generationConfig`.

```javascript
import {
  getGenerativeModel,
  ResponseModality,
  ImageConfigAspectRatio,
  ImageConfigImageSize
} from "firebase/ai";

// ...

const generationConfig = {
  // Configure the model to respond with text (optional) and images (required).
  // Include the text modality only if you want interleaved text and images in the response.
  responseModalities: [ResponseModality.TEXT, ResponseModality.IMAGE],
  // Specify aspect ratio and image size (both optional) in an image config.
  imageConfig: {
    aspectRatio: ImageConfigAspectRatio.LANDSCAPE_16x9,
    imageSize: ImageConfigImageSize.SIZE_2K
  }
};

// Make sure you initialize your chosen Gemini API backend service
const model = getGenerativeModel(ai, {
  model: "gemini-nano-banana-3",
  generationConfig
});

// ...
```

## Options / Props

| Model | Image sizes (default `1K`) | Reference images per prompt | Video input | Grounding with Google Search | Structured output |
| --- | --- | --- | --- | --- | --- |
| `gemini-nano-banana-3` (Nano Banana 3) | `1K`, `2K`, `4K` | Up to 10 objects, 4 characters | Yes | Yes | Not listed |
| `gemini-nano-banana-2.1` (Nano Banana 2.1) | `1K`, `2K`, `4K` | Up to 10 objects, 4 characters | Yes | Yes | Not listed |
| `gemini-3.1-flash-image` (Nano Banana 2) | `512`, `1K`, `2K`, `4K` | Up to 10 objects, 4 characters | Yes | Yes | Not listed |
| `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite) | `512` (Gemini Developer API only), `1K` | Up to 10 objects, 4 characters | Yes | Not listed | Not listed |
| `gemini-3-pro-image` (Nano Banana Pro) | `1K`, `2K`, `4K` | Up to 6 objects, 5 characters, 3 style references | No | Yes | Yes |

| `imageConfig` field | Values |
| --- | --- |
| `aspectRatio` | `1:1`, `1:4`, `1:8`, `2:3`, `3:2`, `3:4`, `4:1`, `4:3`, `4:5`, `5:4`, `8:1`, `9:16`, `16:9`, `21:9` (`ImageConfigAspectRatio`). Default: `16:9` for `gemini-nano-banana-3` (or inferred from the prompt on text-to-image requests), `1:1` for earlier models |
| `imageSize` | `ImageConfigImageSize.SIZE_512`, `SIZE_1K`, `SIZE_2K`, `SIZE_4K`; 1K = 1024, 2K = 2048, 4K = 4096 |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/generate-images-gemini (retrieved 2026-12-23)
- **Preview**: not subject to any SLA or deprecation policy, and may change in backwards-incompatible ways.
- The Nano Banana models require the **pay-as-you-go Blaze pricing plan** regardless of Gemini API provider. See [billing setup and pricing](https://firebase.google.com/docs/ai-logic/pricing).
- General-use Gemini models (such as `gemini-4-hydrogen` and `gemini-3.8-flash`) do **not** support image generation.
- Size strings need an uppercase `K`; a lowercase `k` (for example `1k`) is rejected. `512` takes no suffix.
- Default output format: JPEG (`image/jpeg`) for `gemini-nano-banana-3`, PNG (`image/png`) for earlier models. Configuring the output format is not supported yet.
- No Nano Banana model accepts audio input. All accept image input.
- Keep all turns of a chat session on the same model: thought signatures from `gemini-nano-banana-3` aren't compatible with earlier Nano Banana models. If you are new to chat, read [Multi-turn chat](./chat.md) first.
- **Not yet** supported by the SDKs for Nano Banana 3: `8K` resolution, custom dimensions, direct upsampling, binary mask editing, native RGBA transparency and layer decomposition, editable layered SVGs, and Grounding with Google Image Search.
- Adapted: the official text-to-image snippet omits `await`, so `result.response` would be read from a `Promise`. `generateContent` returns `Promise<GenerateContentResult>`.
- Adapted: the official video snippet returns a part without `type`, which `InlineDataPart` requires in `@firebase/ai` 3.2.0 (the SDK fills it in at runtime).
- Setup: complete the [getting started guide](./get-started.md). The code uses the Gemini Developer API; for the Agent Platform Gemini API, use `AgentPlatformBackend`. Google AI Studio is recommended for iterating on prompts.

### People and safety

- All Nano Banana models support generating and editing images of people, and safety filters described as flexible and less restrictive.
- A potentially unsafe prompt may not be processed; the model may instead answer that it can't create unsafe images, with `FinishReason` `STOP`.

### Troubleshooting and best practices

- When an image must contain text, generate the text first, then ask for an image with that text.
- Text only, no image (often an ambiguous prompt): `FinishReason` is `NO_IMAGE`. Ask explicitly, for example "generate an image" or "update the image".
- The model may stop partway through: retry or change the prompt.
- Text may come back rendered as an image: ask for text output explicitly, for example "generate narrative text along with illustrations".

### Languages

Best performance: `ar-EG`, `de-DE`, `EN`, `es-MX`, `fr-FR`, `hi-IN`, `id-ID`, `it-IT`, `ja-JP`, `ko-KR`, `pt-BR`, `ru-RU`, `uk-UA`, `vi-VN`, `zh-CN` (for the prompt and for text in the image). To render another language, ask for it in the prompt.

## Related

- [Multi-turn chat](./chat.md)
- [Grounding with Google Search](./grounding-google-search.md)
- [Analyze images](./analyze-images.md)
- [Generate structured output](./generate-structured-output.md)
