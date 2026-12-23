---
source: https://firebase.google.com/docs/ai-logic/function-calling
---

# Function calling

Function calling (tool use) lets a model ask your app to call functions, for example an external API, and use the results in its answer. The model never calls a function itself: it returns structured arguments, your app runs the function and sends the result back, preferably through multi-turn chat.

## Signature / Usage

1. Write the function.

```javascript
// This function calls a hypothetical external API that returns
// a collection of weather information for a given location on a given date.
// `location` is an object of the form { city: string, state: string }
async function fetchWeather({ location, date }) {

  // TODO(developer): Write a standard function that would call to an external weather API.

  // For demo purposes, this hypothetical response is hardcoded here in the expected format.
  return {
    temperature: 38,
    chancePrecipitation: "56%",
    cloudConditions: "partlyCloudy",
  };
}
```

2. Describe it with a function declaration.

```ts
const fetchWeatherTool: FunctionDeclarationsTool = {
  functionDeclarations: [
   {
      name: "fetchWeather",
      description:
        "Get the weather conditions for a specific city on a specific date",
      parameters: Schema.object({
        properties: {
          location: Schema.object({
            description:
              "The name of the city and its state for which to get " +
              "the weather. Only cities in the USA are supported.",
            properties: {
              city: Schema.string({
                description: "The city of the location."
              }),
              state: Schema.string({
                description: "The US state of the location."
              }),
            },
          }),
          date: Schema.string({
            description:
              "The date for which to get the weather. Date must be in the" +
              " format: YYYY-MM-DD.",
          }),
        },
      }),
    },
  ],
};
```

3. Provide the declaration when you create the model.

Adapted (not in the official docs): `tools` is passed as an array.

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
const firebaseAI = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(firebaseAI, {
  model: "GEMINI_MODEL_NAME",
  // Provide the function declaration to the model.
  tools: [fetchWeatherTool]
});
```

4. Run the requested calls and send all their results back.

Adapted (not in the official docs): handle `undefined`, answer every parallel call, reject unknown names, allow follow-up calls up to a limit, and throw if calls remain at the limit.

```javascript
const chat = model.startChat();
const prompt = "What was the weather in Boston on October 17, 2024?";

// Send the user's question (the prompt) to the model using multi-turn chat.
let result = await chat.sendMessage(prompt);
let functionCalls = result.response.functionCalls();

for (let turn = 0; functionCalls?.length && turn < 5; turn++) {
  const functionResponses = [];
  for (const call of functionCalls) {
    if (call.name !== "fetchWeather") {
      throw new Error(`Unexpected function call: ${call.name}`);
    }
    // Forward the structured input data prepared by the model
    // to the hypothetical external API.
    functionResponses.push({
      type: "functionResponse",
      functionResponse: {
        id: call.id,
        name: call.name,
        response: await fetchWeather(call.args),
      },
    });
  }
  result = await chat.sendMessage(functionResponses);
  functionCalls = result.response.functionCalls();
}
if (functionCalls?.length) {
  throw new Error("Function calls still pending after 5 follow-up turns");
}
console.log(result.response.text());
```

## Options / Props

| Function calling mode (`toolConfig`) | Description |
| --- | --- |
| `AUTO` | Default. The model decides between a function call and a natural language response |
| `ANY` | The model must use function calls (forced function calling); limit them with `allowedFunctionNames`. The official page calls this the most useful mode |
| `NONE` | The model must not use function calls, as if there were no declarations |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/function-calling (retrieved 2026-12-23)
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`). Live API models also support it, but these samples are for general-use models.
- The declaration needs `import { Schema } from "firebase/ai";` and the `FunctionDeclarationsTool` type from the same package; its fence is marked `ts` because of the type annotation.
- Model-provided arguments are untrusted input. Validate them before you use them in queries or other side effects (this advice is not from the official page).
- Adapted: `tools` is typed as `Tool[]` in `@firebase/ai` 3.2.0, `functionCalls()` returns `FunctionCall[] | undefined`, and the official page says the app must accommodate additional and parallel calls and provide all responses back to the model. The official snippets pass an object, read `.length` directly, and keep only the last result.
- Adapted: each response returns the call `id`, which `@firebase/ai` 3.2.0 documents as "must be sent back in the associated FunctionResponse". The limit of 5 follow-up turns, and the error thrown when calls are still pending at that limit, are editorial safeguards, not from the official page.
- For the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.

### Schema rules

- Declarations use a schema compatible with the OpenAPI schema. Agent Platform supports only part of it: `type`, `nullable`, `required`, `format`, `description`, `properties`, `items`, `enum` are supported; `default`, `optional`, `maximum`, `oneOf` are not.
- In Firebase AI Logic SDKs all fields are required unless listed in `optionalProperties`, the opposite of the default in the Gemini API server SDKs and REST API.
- Describe the function and each parameter in as much detail as possible. You can provide up to 128 declarations.

## Related

- [Multi-turn chat](./chat.md)
- [Live API](./live-api.md)
