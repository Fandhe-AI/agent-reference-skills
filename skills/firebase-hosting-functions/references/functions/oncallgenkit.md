---
source: https://firebase.google.com/docs/functions/oncallgenkit
---

# Invoke Genkit flows from your app

`onCallGenkit` creates a [callable function](./callable.md) from a Genkit flow. Clients call it with `genkit/beta/client` or a Cloud Functions for Firebase client SDK, which adds auth information automatically.

## Signature / Usage

### Before you begin

You should be familiar with [Genkit flows](https://genkit.dev/docs/flows/). Cloud Functions production deployment requires a project on the [Blaze pricing plan](https://firebase.google.com/pricing) and the [Firebase CLI](https://firebase.google.com/docs/cli).

```bash
firebase login
firebase login --reauth # alternative, if necessary
firebase login --no-localhost # if running in a remote shell
```

Adapted (not in the official docs): the directory variable is quoted.
```bash
export PROJECT_ROOT=~/tmp/genkit-firebase-project1
mkdir -p "$PROJECT_ROOT"
cd "$PROJECT_ROOT"
firebase init functions
```

### Make API credentials available to deployed flows

For the Gemini Developer API, [generate an API key](https://aistudio.google.com/app/apikey) and store it in Google Cloud Secret Manager:

```bash
firebase functions:secrets:set GOOGLE_GENAI_API_KEY
```

This prevents accidentally leaking your API key, which grants access to a potentially metered service. See [Store and access sensitive configuration information](./config-env.md). Then declare that the function needs the secret with `secrets: [apiKey]`.

For Vertex AI, enable the [Vertex AI API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com) and grant the **Vertex AI User** role to the default compute service account.

### Complete example

Adapted (not in the official docs): the deprecated `@genkit-ai/googleai` package is replaced with `@genkit-ai/google-genai`, the input is length limited and `null` is handled, unauthenticated callers are rejected, and the CORS origin has a scheme.
```javascript
const {onCallGenkit, HttpsError} = require("firebase-functions/https");
const {defineSecret} = require("firebase-functions/params");

// Dependencies for Genkit.
const {googleAI} = require("@genkit-ai/google-genai");
const {genkit, z} = require("genkit");

// Store the Gemini API key in Cloud Secret Manager.
const apiKey = defineSecret("GOOGLE_GENAI_API_KEY");

const ai = genkit({
  plugins: [googleAI()],
  model: googleAI.model("gemini-flash-latest"),
});

const jokeTeller = ai.defineFlow(
  {
    name: "jokeTeller",
    inputSchema: z.string().max(100).nullable(),
    outputSchema: z.string(),
    streamSchema: z.string(),
  },
  async (jokeType, {sendChunk, context}) => {
    if (!context?.auth) {
      throw new HttpsError("unauthenticated", "Sign in to call this function.");
    }
    const prompt = `Tell me a ${jokeType ?? "knock-knock"} joke.`;

    // Call the `generateStream()` method to
    // receive the `stream` async iterable.
    const {stream, response: aiResponse} = ai.generateStream(prompt);

    // Send new words of the generative AI response
    // to the client as they are generated.
    for await (const chunk of stream) {
      sendChunk(chunk.text);
    }

    // Return the full generative AI response
    // to clients that may not support streaming.
    return (await aiResponse).text;
  },
);

exports.tellJoke = onCallGenkit(
  {
    // Bind the Gemini API key secret parameter to the function.
    secrets: [apiKey],
    cors: "https://mydomain.com",
  },
  // Pass in the genkit flow.
  jokeTeller,
);
```

`onCallGenkit` has all the features of callable functions and supports both streaming and JSON responses.

### Add Firebase App Check enforcement (optional)

[Firebase App Check](https://firebase.google.com/docs/app-check) verifies that the API is only being called by your application:

```typescript
export const generatePoem = onCallGenkit({
  enforceAppCheck: true,
  // Optional. Makes App Check tokens only usable once. This adds extra security
  // at the expense of slowing down your app to generate a token for every API
  // call
  consumeAppCheckToken: true,
}, generatePoemFlow);
```

### Configure CORS

By default, callable functions allow requests from all origins. To allow only some, pass a list of specific domains or regular expressions in `cors`, as in the complete example.

### Deploy flows to Firebase

Adapted (not in the official docs): the directory variable is quoted.
```bash
cd "$PROJECT_ROOT"
firebase deploy --only functions
```

## Notes

- A callable function can be invoked by anyone who knows its URL. CORS is not authentication, and App Check does not identify the user; check `context.auth` (or your own claims) in the flow, and limit usage and `maxInstances`, because every call can incur model costs.
- Adapted: `gemini-flash-latest` is the alias used by the [Genkit Google AI plugin documentation](https://genkit.dev/docs/integrations/google-genai/); it can point to a different model over time, so pin a model ID for production behavior.
- Adapted: the official CORS value `'mydomain.com'` has no scheme and does not match a browser `Origin` header.
- `GOOGLE_GENAI_API_KEY` is the name of a secret, not a value. For model APIs, see the `google-gemini-api` skill.
- Source: https://firebase.google.com/docs/functions/oncallgenkit (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Call functions from your app](./callable.md)
- [Configure your environment](./config-env.md)
- [Manage functions](./manage-functions.md)
