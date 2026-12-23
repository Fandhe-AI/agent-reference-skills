---
source: https://firebase.google.com/docs/ai-logic/generate-structured-output
---

# Generate structured output

Request JSON or enum output that adheres to a response schema, instead of the default unstructured text ("JSON mode" or "controlled generation"). This works with text-only and multimodal (image, video, audio) input.

## Signature / Usage

Set `responseMimeType` and `responseSchema` in `generationConfig` when you create the model.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend, Schema } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Provide a JSON schema object using a standard format.
// Later, pass this schema object into `responseSchema` in the generation config.
const jsonSchema = Schema.object({
 properties: {
    characters: Schema.array({
      items: Schema.object({
        properties: {
          name: Schema.string(),
          accessory: Schema.string(),
          age: Schema.number(),
          species: Schema.string(),
        },
        optionalProperties: ["accessory"],
      }),
    }),
  }
});

// Create a `GenerativeModel` instance with a model that supports your use case
const model = getGenerativeModel(ai, {
  model: "GEMINI_MODEL_NAME",
  // In the generation config, set the `responseMimeType` to `application/json`
  // and pass the JSON schema object into `responseSchema`.
  generationConfig: {
    responseMimeType: "application/json",
    responseSchema: jsonSchema
  },
});

let prompt = "For use in a children's card game, generate 10 animal-based characters.";

let result = await model.generateContent(prompt)
console.log(result.response.text());
```

### Enum output

For classification tasks, use `text/x.enum`; the output is one plain-text value from the list. With the same initialization:

```javascript
// Provide an enum schema object using a standard format.
// Later, pass this schema object into `responseSchema` in the generation config.
const enumSchema = Schema.enumString({
  enum: ["drama", "comedy", "documentary"],
});

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, {
  model: "GEMINI_MODEL_NAME",
  // In the generation config, set the `responseMimeType` to `text/x.enum`
  // and pass the JSON schema object into `responseSchema`.
  generationConfig: {
    responseMimeType: "text/x.enum",
    responseSchema: enumSchema,
  },
});

let prompt = `The film aims to educate and inform viewers about real-life
subjects, events, or people. It offers a factual record of a particular topic
by combining interviews, historical footage, and narration. The primary purpose
of a film is to present information and provide insights into various aspects
of reality.`;

let result = await model.generateContent(prompt);
console.log(result.response.text());
```

## Options / Props

| Name | Description |
| --- | --- |
| `generationConfig.responseMimeType` | `application/json` (JSON as defined by the schema) or `text/x.enum` (an enum value from the schema) |
| `generationConfig.responseSchema` | Blueprint of the output, built with `Schema` |
| `optionalProperties` | Fields the model may fill or skip; all other fields are required |
| Supported schema fields | `enum`, `items`, `maxItems`, `nullable`, `properties`, `required` (a subset of the OpenAPI 3.0 schema object); unsupported fields are ignored |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/generate-structured-output (retrieved 2026-12-23)
- By default, Firebase AI Logic SDKs treat all schema fields as required. This is the opposite of the default in both providers' server SDKs and direct APIs.
- The size of the response schema counts towards the input token limit.
- The model uses field names and prompt context, so use a clear structure, unambiguous names, and descriptions where needed.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`). Older general-use Gemini 3.x Flash models also support it but are no longer recommended because of upcoming shutdown dates and/or automatic routing to newer models.
- Replace `GEMINI_MODEL_NAME` with a supported [model](https://firebase.google.com/docs/ai-logic/models). To manage latency and cost, set a [thinking level](./thinking.md).
- The official page shows Gemini Developer API code. In the SDK, the Agent Platform Gemini API is selected with `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Generate text](./generate-text.md)
- [Function calling](./function-calling.md)
- [Structured output with hybrid inference](./hybrid-web-generate-structured-output.md)
- [System instructions](./system-instructions.md)
