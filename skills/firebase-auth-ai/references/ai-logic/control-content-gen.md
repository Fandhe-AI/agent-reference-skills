---
source: https://firebase.google.com/docs/ai-logic/control-content-gen
---

# Control content generation

You can control how responses are generated through prompt design, model configuration, safety settings, system instructions, and response schemas, depending on your use case and the level of control you need.

## Signature / Usage

A model configuration is one of these controls.

Snippet taken from <https://firebase.google.com/docs/ai-logic/model-parameters>

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Set parameter values in a `GenerationConfig`.
// IMPORTANT: Example values shown here. Make sure to update for your use case.
// For the latest Gemini models, the following parameters are unsupported:
// temperature, top-K, top-P, frequency penalty, presence penalty, and candidate count
// For the latest Nano Banana models, `maxOutputTokens` is also not supported.
// For Nano Banana and TTS models, `stopSequences` is not applicable.
const generationConfig = {
  maxOutputTokens: 200,
  stopSequences: ["red"],
};

// Specify the config as part of creating the `GenerativeModel` instance.
const model = getGenerativeModel(ai, { model: "GEMINI_MODEL_NAME",  generationConfig });

// ...
```

## Options / Props

| Control | What it does | Page |
| --- | --- | --- |
| Prompt design | Influences the output, for example by providing task information in a structured way | [Prompt design](#prompt-design) |
| Model configuration | Max output tokens, probability of repeated tokens, and so on; for multimodal output (Nano Banana, Live API) also the response type and voice; for thinking models the thinking level and thought summaries | [Model parameters](./model-parameters.md), [Thinking](./thinking.md) |
| Safety settings | Adjusts the likelihood of harmful responses (hate speech, harassment, sexual explicitness, dangerous content) | [Safety settings](./safety-settings.md) |
| System instructions | A "preamble" that steers the model's behavior, for example a persona or a response format | [System instructions](./system-instructions.md) |
| Response schema | Specifies the output schema; mostly for JSON output, also for classification | [Structured output](./generate-structured-output.md) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/control-content-gen (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/ai-logic/prompt-design (retrieved 2026-12-23)
- The available configuration options depend on the model and capability you use. Some parameters are unsupported by the latest models; see [Model parameters](./model-parameters.md).
- The snippet uses the Gemini Developer API. For the Agent Platform Gemini API, use `AgentPlatformBackend` instead of `GoogleAIBackend`.

### Prompt design

- A prompt is what you send with a request. Prompts for Gemini models can contain questions, instructions, contextual information, few-shot examples, and partial input for the model to complete or continue.
- The Gemini Developer API documentation covers [prompt design strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies) and [prompt samples](https://ai.google.dev/gemini-api/prompts).
- You can experiment with prompts and model configurations in [Google AI Studio](https://aistudio.google.com).

## Related

- [Model parameters](./model-parameters.md)
- [Safety settings](./safety-settings.md)
- [System instructions](./system-instructions.md)
