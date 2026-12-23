---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/multi-turn-interactions
---

# Multi-turn interactions with server prompt templates

Chat (including iterative image editing) and function calling with server prompt templates (Preview). The Firebase AI Logic SDK manages the conversation state; the template needs a `{{history}}` tag.

## Signature / Usage

Workflow, compared with single-turn requests:

1. Create the template in the [Firebase console](https://console.firebase.google.com/project/_/ailogic/templates?useAutoProject=true) and add `{{history}}` where the conversation turns managed by the client SDK are injected.
2. Test it in the console. The console can only test the initial turn; test how later turns are handled in your actual app.
3. Get a `TemplateGenerativeModel` and use `startChat` and `sendMessage`.

### Chat

```text
---
model: 'gemini-4-hydrogen'
---

{{role "system"}}
You help customers with their invoices, including answering questions or providing their invoices to them.
If an invoice is requested, it must be a clearly structured invoice document that uses a tabular or clearly delineated list format for line items.

{{history}}
```

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(app, { backend: new GoogleAIBackend() });

// Create a `TemplateGenerativeModel` instance.
const model = getTemplateGenerativeModel(ai);

// Start a chat session with a template.
const chatSession = model.startChat({
  // Specify your template ID.
  templateId: 'my-chat-template-v1-0-0',
  templateVariables: {},
});

// Send messages.
// The template's system instructions and model config apply to every turn automatically.
// The SDK automatically manages the state of the conversation.
const result = await chatSession.sendMessage("I need a copy of my invoice.");

const text = result.response.text();
console.log(text);
```

### Function calling with the schema in the template

List every function in `tools` in the frontmatter, with `name` (required), `description` (optional) and schema.

```text
---
model: gemini-4-hydrogen
tools:
  - name: fetchWeather
    description: Get the weather conditions for a specific city on a specific date.
    input:
      schema:
        location(object, The name of the city and its state for which to get the weather. Only cities in the USA are supported.):
          city: string, The city of the location.
          state: string, The state of the location.
        date: string, The date for which to get the weather. Date must be in the format YYYY-MM-DD.

---

What was the weather like in Boston, Massachusetts on 10/17 in year 2024?

{{history}}
```

The client code checks for function calls, runs them and sends the results back. It uses the same initialization as the chat example.

Adapted (not in the official docs): handles `undefined`, sends all results back, rejects unknown names, and limits follow-up turns.

```javascript
// Start a chat session with a template that has functions listed as tools.
const chatSession = model.startChat({
  // Specify your template ID
  templateId: 'my-function-calling-template-v1-0-0',
  templateVariables: {},
});

// Send a message that might trigger a function call.
let result = await chatSession.sendMessage(userMessage);

// When the model responds with one or more function calls, invoke the function(s).
// Note that this is the same as when *not* using server prompt templates.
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
  result = await chatSession.sendMessage(functionResponses);
  functionCalls = result.response.functionCalls();
}
if (functionCalls?.length) {
  throw new Error("Function calls still pending after 5 follow-up turns");
}
console.log(result.response.text());
```

### Function calling with the schema in client code

The template still lists each function; the `name` must match the client declaration.

```text
---
model: gemini-4-hydrogen
tools:
  - name: fetchWeather
    description: Get the weather conditions for a specific city on a specific date.
---

What was the weather like in Boston, Massachusetts on 10/17 in year 2024, formatted in CELSIUS?

{{history}}
```

Provide the declaration in `startChat`, not at model initialization. The `...` lines are omissions in the official example (initialization and function handling are as above); `SchemaType` is exported by `firebase/ai`.

```javascript
// ...

// Initialize your desired Gemini API backend service.
...

// Create a `TemplateGenerativeModel` instance.
...

// Start a chat session with a template that has functions listed as tools.
const chatSessionWithSchemaOverride = model.startChat({
  // Specify your template ID.
  templateId: 'my-function-calling-template-with-no-function-schema-v1-0-0',
  templateVariables: {},
  // In `startChat`, provide the schema for any functions listed in your template.
  // This client-side schema will override any schema defined in the template.
  tools: [
    {
      functionDeclarations: [
        {
          name: "fetchWeather",
          parameters: {
            type: SchemaType.OBJECT,
            properties: {
              location: {
                type: SchemaType.OBJECT,
                description: "The name of the city and its state for which to get the weather. Only cities in the USA are supported.",
                properties: {
                  city: {
                    type: SchemaType.STRING,
                    description: "The city of the location."
                  },
                  state: {
                    type: SchemaType.STRING,
                    description: "The state of the location."
                  },
                  zipCode: {
                    type: SchemaType.INTEGER,
                    description: "Optional zip code of the location.",
                    nullable: true
                  },
                },
                required: ["city", "state"],
              },
              date: {
                type: SchemaType.STRING,
                description: "The date for which to get the weather. Date must be in the format: YYYY-MM-DD.",
              },
              unit: {
                type: SchemaType.STRING,
                description: "The temperature unit.",
                enum: ["CELSIUS", "FAHRENHEIT"],
                nullable: true,
              },
            },
            required: ["location", "date"],
          },
        },
      ],
    }
  ],
});

// Send a message that might trigger a function call.
...

// When the model responds with one or more function calls, invoke the function(s).
// Note that this is the same as when *not* using server prompt templates.
...
```

## Options / Props

| `startChat` field (`StartTemplateChatParams`) | Description |
| --- | --- |
| `templateId` | ID of the server prompt template (required) |
| `templateVariables` | Values for the template's input variables (required; `{}` if none) |
| `tools` | Optional `TemplateTool[]`; only function declarations are supported |

| `TemplateFunctionDeclaration` field | Description |
| --- | --- |
| `name` | Required. Starts with a letter or underscore; letters, digits, underscores and dashes; at most 64 characters |
| `parameters` | Optional `ObjectSchema` or `ObjectSchemaRequest`; can be unset for a function with no parameters |
| `functionReference` | Optional. A function to be called automatically when the model requests it |
| `description` | Not supported in client declarations (typed `never`) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/multi-turn-interactions (retrieved 2026-12-23)
- **Preview**: server prompt templates are not subject to any SLA or deprecation policy and may change in backwards-incompatible ways. The template classes are marked beta in `@firebase/ai` 3.2.0.
- Read [get started](./server-prompt-templates-get-started.md) first. The chat instructions apply to any Gemini model that supports chat, including the Gemini Nano Banana models for iterative image editing.
- **Important:** decide whether the function schema lives in the template (may be preferable for basic schemas) or in client code (may be easier for complex ones, and keeps the schema close to the function). Client schema **overrides** template schema.
- **Important:** a function not listed in the template is not available to the model. Do **not** list functions when you initialize the model in client code.
- **Important:** using [Remote Config with templates](./server-prompt-templates-versioning-with-remote-config.md) is strongly recommended, so that you can change the template ID and other request values more easily.
- The official pages contradict each other: the [context caching page](https://firebase.google.com/docs/ai-logic/context-caching) says that server prompt templates do not yet support function calling (or chat), while this page documents both.
- For the Agent Platform Gemini API, use `new AgentPlatformBackend()`; the examples are otherwise the same.
- Adapted: `functionCalls()` returns `FunctionCall[] | undefined` in `@firebase/ai` 3.2.0, so the official `functionCalls.length` check is unsafe. The official snippet also stores the result without sending it back, although its text says the app must send the result to the model.
- The call `id`, the 5-turn limit and the error at the limit follow [function calling](./function-calling.md); the limit is an editorial safeguard. Model-provided arguments are untrusted input: validate them before side effects (not from the official page).

## Related

- [Function calling](./function-calling.md)
- [Multi-turn chat](./chat.md)
- [Syntax and examples](./server-prompt-templates-syntax-and-examples.md)
