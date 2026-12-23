---
source: https://firebase.google.com/docs/ai-logic/system-instructions
---

# System instructions

System instructions are a "preamble" added before the model sees any instructions from the end user. They steer the model's behavior: product-level behavior (role or persona, context, formatting) specified separately from end-user prompts.

## Signature / Usage

For most Gemini models, set `systemInstruction` when you create the `GenerativeModel` instance.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Specify the system instructions as part of creating the `GenerativeModel` instance
const model = getGenerativeModel(ai, {
  model: "GEMINI_MODEL_NAME",
  systemInstruction: "You are a cat. Your name is Neko."
});
```

### Live API

For the Gemini Live API, set it when you create the `LiveGenerativeModel` instance.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Specify the system instructions as part of creating the `LiveGenerativeModel` instance.
const liveModel = getLiveGenerativeModel(ai, {
  model: "GEMINI_LIVE_MODEL_NAME",
  systemInstruction: "You are a cat. Your name is Neko.",
  // ...
});

// ...
```

## Notes

- Source: https://firebase.google.com/docs/ai-logic/system-instructions (retrieved 2026-12-23)
- Supported by all Gemini models except [Gemini TTS models](https://firebase.google.com/docs/ai-logic/generate-speech#control-speech-output).
- A system instruction applies to the entire request and works across multiple user and model turns when included in the prompt. It is still part of your overall prompt and therefore subject to standard data use policies.
- **Note:** system instructions help guide the model but do not fully prevent jailbreaks or leaks. Be cautious about putting sensitive information in them.
- The snippets use the Gemini Developer API. For the Agent Platform Gemini API, use `AgentPlatformBackend` instead of `GoogleAIBackend`.

### What to use them for

- A persona or role (for example, for a chatbot)
- Output format (Markdown, YAML, and so on)
- Output style and tone (verbosity, formality, target reading level)
- Goals or rules for the task (for example, return a code snippet without further explanation)
- Additional context (for example, a knowledge cutoff)

### Example instructions

- Code generation: a coding expert for frontend interfaces that returns the HTML and CSS for a described component, gives no explanation of the code, and offers UI design suggestions.
- Music chatbot: a music historian with an upbeat tone that answers unrelated questions with "That is beyond my knowledge."
- Formatted data: a home-cook assistant that returns a JSON object with 3 recipes (`name`, `usedIngredients`, `otherIngredients`, `description`), listing recipes that need no extra ingredients first. For more control and consistency with JSON output, provide a `responseSchema` instead; see [Structured output](./generate-structured-output.md).

## Related

- [Model parameters](./model-parameters.md)
- [Safety settings](./safety-settings.md)
- [Structured output](./generate-structured-output.md)
