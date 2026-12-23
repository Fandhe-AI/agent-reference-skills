---
source: https://firebase.google.com/docs/remote-config/solution-server
---

# Server-side Remote Config with Cloud Functions and Gemini

A 2nd gen HTTP function that reads the Gemini model, prompt, and settings from a server template (Preview) and streams the answer.

## Signature / Usage

Set up the project:

```bash
firebase login
firebase init functions
```

Install the dependencies in `functions`.

Adapted (not in the official docs): `@google/genai` replaces `@google-cloud/vertexai`.

```bash
cd functions
npm install firebase-functions@latest firebase-admin@latest @google/genai --save
```

`functions/index.js`.

Adapted (not in the official docs): the snippets are combined and corrected as described in Notes, and the function is private.

```javascript
const {onRequest} = require("firebase-functions/https");
const {requiresRole, requiresAPI} = require("firebase-functions");
const logger = require("firebase-functions/logger");

const {initializeApp} = require("firebase-admin/app");
const {getRemoteConfig} = require("firebase-admin/remote-config");
const {GoogleGenAI} = require("@google/genai");

requiresRole("roles/aiplatform.user");
requiresRole("roles/cloudconfig.viewer");
requiresAPI(
  "aiplatform.googleapis.com",
  "Needed to query Vertex AI Gemini models",
);
requiresAPI(
  "firebaseremoteconfig.googleapis.com",
  "Needed to fetch server-side Remote Config templates",
);

const project = process.env.GCLOUD_PROJECT;

// Initialize Firebase.
const app = initializeApp();

// Define default (fallback) parameter values for Remote Config.
const defaultConfig = {
  model_name: "gemini-4-hydrogen",
  generation_config: JSON.stringify({
    stopSequences: [],
    temperature: 0.7,
    maxOutputTokens: 64,
    topP: 0.1,
    topK: 20,
  }),
  prompt:
    "I'm a developer who wants to learn about Firebase and you are a " +
    "helpful assistant who knows everything there is to know about Firebase!",
  safety_settings: JSON.stringify([
    {
      category: "HARM_CATEGORY_DANGEROUS_CONTENT",
      threshold: "BLOCK_MEDIUM_AND_ABOVE",
    },
  ]),
  location: "global",

  // Disable Gemini API access for testing.
  is_vertex_enabled: false,
};

// Export the function. Only callers with the Cloud Run Invoker role can call it.
exports.generateWithVertex = onRequest({invoker: "private"}, async (request, response) => {
  try {
    // Get the Remote Config template and assign default values.
    const template = await getRemoteConfig(app).getServerTemplate({defaultConfig});
    const config = template.evaluate();

    // If Gemini isn't enabled, do not send queries.
    if (!config.getBoolean("is_vertex_enabled")) {
      response.status(200).send({
        message: "Vertex AI call skipped. Vertex is not enabled.",
      });
      return;
    }

    const model = config.getString("model_name");
    const generationConfig = JSON.parse(config.getString("generation_config"));
    const safetySettings = JSON.parse(config.getString("safety_settings"));

    // Combine prompt from Remote Config with optional user input.
    const userInput = request.query.prompt || "";
    const contents = config.getString("prompt") + " " + userInput;

    const ai = new GoogleGenAI({
      enterprise: true,
      project,
      location: config.getString("location"),
    });

    logger.log("Running with model", model);
    const stream = await ai.models.generateContentStream({
      model,
      contents,
      config: {...generationConfig, safetySettings},
    });

    response.writeHead(200, {"Content-Type": "text/plain"});
    for await (const chunk of stream) {
      if (chunk.text) response.write(chunk.text);
    }
    response.end();
  } catch (error) {
    logger.error(error);
    if (response.headersSent) {
      // Part of the answer was already sent: abort the connection.
      response.destroy();
    } else {
      response.status(500).send("Internal server error");
    }
  }
});
```

Run it in the emulator, from the parent directory of `functions`:

```bash
firebase emulators:start --project PROJECT_ID --only functions
```

Call the emulated function.

Adapted (not in the official docs): the URL is quoted, so that the shell does not interpret `?`.

```bash
curl "http://localhost:5001/PROJECT_ID/LOCATION/generateWithVertex?prompt=Tell%20me%20everything%20you%20know%20about%20cats"
```

Deploy:

```bash
firebase deploy --only functions
```

Call the deployed function with an identity token.

Adapted (not in the official docs): the URL is quoted.

```bash
curl -X POST "https://LOCATION-PROJECT_ID.cloudfunctions.net/generateWithVertex?prompt=Tell%20me%20everything%20you%20know%20about%20dogs" \
  -H "Authorization: bearer $(gcloud auth print-identity-token)" \
  -H "Content-Type: application/json"
```

## Options / Props

Server template parameters:

| Parameter | Type | Example value |
| --- | --- | --- |
| `model_name` | String | `gemini-4-hydrogen` |
| `prompt` | String | Text prepended to the user's query |
| `generation_config` | JSON | `{"stopSequences": ["I hope this helps"], "maxOutputTokens": 512}` |
| `safety_settings` | JSON | `[{"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_LOW_AND_ABOVE"}]` |
| `location` | String | `global` |
| `is_vertex_enabled` | Boolean | `true` |

| Step | What to do |
| --- | --- |
| APIs | Enable the recommended Agent Platform APIs in the Google Cloud console; billing is required |
| Local credentials | The official guide exports a key of the Admin SDK service account as `GOOGLE_APPLICATION_CREDENTIALS`. The account needs the Remote Config Viewer and Agent Platform User roles |
| Template | Console, Remote Config, Client/Server selector, Server: add the parameters above and publish |
| Callers | Grant the Cloud Run Invoker role to the accounts that call the deployed function |

## Notes

- Calls to Gemini are charged even from the emulator, and function invocations can incur costs.
- Official example corrections:
  - The README of `@google-cloud/vertexai` 1.12.0 says that the `VertexAI` class is deprecated and was to be removed on June 24, 2026, and points to `@google/genai`. The code uses `@google/genai` 3.12.0 with `enterprise: true`, which selects the Gemini platform (formerly Vertex AI).
  - `safety_settings` and `generation_config` are not options of `getGenerativeModel()` (it takes `safetySettings` and `generationConfig`), and the JSON strings are never parsed, so the settings had no effect.
  - The default uses the key `vertex_enabled`, but the code reads `is_vertex_enabled`; `|| defaultConfig...` also made it impossible to override a default with `false` or an empty value.
  - Object defaults become `[object Object]`, because the Admin SDK converts defaults with `String()`.
  - Values such as `HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT` are code expressions, not enum values, and `generation_config` is an object, not an array.
  - `res` is not defined, and the check for an empty prompt can never be true.
  - The fallback model `gemini-1.5-flash-002` is replaced by the model that the same page uses in the template.
- If the template cannot be loaded, `getServerTemplate()` rejects and the function answers 500. See [Server environments](./server.md) for a fallback to in-app defaults.
- The official guide deploys a public function and then requires authentication in the Cloud Run console. `invoker: "private"` does this at deployment. For app clients the page recommends App Check.
- With `requiresRole()` (`firebase-functions` 7.4.1), the Firebase CLI creates a managed service account with these roles and attaches it to all functions of the codebase. The official step of switching the runtime service account to the Admin SDK account is therefore not copied.
- Keep service account keys out of source control and delete them when they are no longer needed.
- Set `engines.node` in `functions/package.json` to the version you run; the page recommends Node.js 20 or later.
- The combined function was checked against the type definitions but not run.
- Source: https://firebase.google.com/docs/remote-config/solution-server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Server environments](./server.md)
- [Remote Config for Firebase AI Logic](./solutions-rc-for-ai-logic.md)
- [Parameters overview](./parameters.md)
