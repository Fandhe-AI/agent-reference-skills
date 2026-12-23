---
source: https://firebase.google.com/docs/ai-logic/chat
---

# Multi-turn chat

`startChat()` keeps the conversation history, so unlike `generateContent()` you do not store it yourself. `sendMessage()` appends the user message and the response to the history.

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


async function run() {
  const chat = model.startChat({
    history: [
      {
        role: "user",
        parts: [{ type: "text", text: "Hello, I have 2 dogs in my house." }],
      },
      {
        role: "model",
        parts: [{ type: "text", text: "Great to meet you. What would you like to know?" }],
      },
    ],
    generationConfig: {
      maxOutputTokens: 100,
    },
  });

  const msg = "How many paws are in my house?";

  const result = await chat.sendMessage(msg);

  const text = result.response.text();
  console.log(text);
}

run();
```

### Stream the response

Use `sendMessageStream()` to handle partial results. With the initialization and `startChat()` call above:

```javascript
const msg = "How many paws are in my house?";
const result = await chat.sendMessageStream(msg);

let text = '';
for await (const chunk of result.stream) {
  const chunkText = chunk.text();
  console.log(chunkText);
  text += chunkText;
}
```

### Iterative image editing

A Gemini Nano Banana model can edit images over several turns. Set the response modality to `IMAGE`:

```javascript
const model = getGenerativeModel(ai, {
  model: "gemini-nano-banana-3",
  // Configure the model to respond with images only.
  generationConfig: {
    responseModalities: [ResponseModality.IMAGE],
  },
});
```

Send the image (an `inlineData` part, see [Analyze images](./analyze-images.md)) with the first prompt; follow-up messages do not need the image again.

```javascript
// Provide an initial text prompt instructing the model to edit the image
const prompt = "Edit this image to make it look like a cartoon";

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

## Options / Props

| Name | Description |
| --- | --- |
| `startChat({ history, generationConfig })` | Starts a chat session, optionally with prior turns |
| `sendMessage(parts)` | Sends a new `user` message and returns the response |
| `sendMessageStream(parts)` | Same, returning a `stream` of chunks |
| `role: "user"` | Provides prompts; usable in `history`. `sendMessage()` always sends this role and takes no role argument |
| `role: "model"` | Provides responses; usable in `history` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/chat (retrieved 2026-12-23)
- For `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.5-flash-lite`, and the `gemini-3.x-flash` models except `gemini-3.5-flash`, prefilling model turns is not supported: a request whose last non-empty turn is a `model` turn fails with a 400 error.
- Corrected: the official page says that `user` is the default role of `sendMessage()` and that it throws for another role. In `@firebase/ai` 3.2.0, `sendMessage(request, singleRequestOptions)` accepts a string or parts, has no role parameter, and sends all parts, including function responses, as `user`.
- Image output is supported by Nano Banana models (such as `gemini-nano-banana-3`), not by general-use Gemini models. Keep all turns of a chat on the same model; thought signatures of `gemini-nano-banana-3` are not compatible with earlier Nano Banana models.
- Code here uses the Gemini Developer API. For the Agent Platform Gemini API, the official page replaces `GoogleAIBackend` with `AgentPlatformBackend`.
- The image editing excerpt also needs `ResponseModality`, imported from `firebase/ai` together with `getAI`, `getGenerativeModel`, and `GoogleAIBackend`.
- The excerpts above reuse `model`, `chat`, `msg`, `prompt`, and `imagePart` from the surrounding code. Complete setup: [get started](https://firebase.google.com/docs/ai-logic/get-started).
- [Enforce App Check](./app-check.md) as early as possible.

## Related

- [Function calling](./function-calling.md)
- [Analyze images](./analyze-images.md)
- [Protect AI Logic with App Check](./app-check.md)
