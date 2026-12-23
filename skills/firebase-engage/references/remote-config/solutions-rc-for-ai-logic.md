---
source: https://firebase.google.com/docs/remote-config/solutions/rc-for-ai-logic
---

# Remote Config for Firebase AI Logic apps

Control the Gemini model name, system instructions, prompt, and location of a Firebase AI Logic web app with Remote Config.

## Signature / Usage

Initialize and set in-app defaults:

```javascript
import { getRemoteConfig } from 'firebase/remote-config';

// Initialize Remote Config and get a reference to the service
const remoteConfig = getRemoteConfig(app);
remoteConfig.settings.minimumFetchIntervalMillis = 3600000;

// Set default values for Remote Config parameters.
remoteConfig.defaultConfig = {
  model_name: 'gemini-4-hydrogen',
  system_instructions:
    'You are a helpful assistant who knows everything there is to know about Firebase!',
  prompt: 'I am a developer who wants to know more about Firebase!',
  agent_platform_location: 'global',
};
```

Fetch, activate, and read the values.

Adapted (not in the official docs): success is logged only after a successful fetch.

```javascript
import { getValue, fetchAndActivate } from 'firebase/remote-config';

// Fetch and activate Remote Config.
try {
  await fetchAndActivate(remoteConfig);
  console.log('Remote Config fetched.');
} catch (err) {
  // The in-app defaults or previously activated values are used.
  console.error('Remote Config fetch failed', err);
}

// Assign Remote Config values.
const modelName = getValue(remoteConfig, 'model_name').asString();
const systemInstructions = getValue(remoteConfig, 'system_instructions').asString();
const prompt = getValue(remoteConfig, 'prompt').asString();
const agentPlatformLocation = getValue(remoteConfig, 'agent_platform_location').asString();
```

Use the values with the Gemini Developer API.

Adapted (not in the official docs): the imports are added, the app that is already initialized is reused, `systemInstructions` is spelled as declared above, and `run()` is called with error handling.

```javascript
import { getAI, getGenerativeModel, GoogleAIBackend } from 'firebase/ai';

// Initialize the Gemini Developer API backend service
// The Gemini Developer API doesn't support setting the location of a model
const ai = getAI(app, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` and add system instructions into its config
// Both the model name and the system instructions will be sourced from Remote Config
const model = getGenerativeModel(ai, {
  model: modelName,
  systemInstruction: systemInstructions
});

// Wrap in an async function so you can use await
async function run() {
  // To generate text output, call `generateContent` with the text input
  const result = await model.generateContent(prompt);

  const response = result.response;
  const text = response.text();
  console.log(text);
}

run().catch((err) => console.error('Gemini request failed', err));
```

Activate new values in real time.

Adapted (not in the official docs): the imports are added, the keys match the parameters of this guide, and rejections are handled.

```javascript
import { activate, onConfigUpdate } from 'firebase/remote-config';

// Add a real-time Remote Config listener
onConfigUpdate(remoteConfig, {
  next: (configUpdate) => {
    console.log("Updated keys:", configUpdate.getUpdatedKeys());
    if (configUpdate.getUpdatedKeys().has("model_name")) {
      activate(remoteConfig)
        .then(() => {
          // Read the values again and create a new GenerativeModel here.
        })
        .catch((err) => console.error("Failed to activate Remote Config", err));
    }
  },
  error: (error) => {
    console.log("Config update error:", error);
  },
  complete: () => {
    console.log("Listening stopped.");
  }
});
```

## Options / Props

| Parameter (client template, String) | Description |
| --- | --- |
| `model_name` | Model name |
| `system_instructions` | Instructions given to the model before the user's input |
| `prompt` | Default prompt |
| `agent_platform_location` | Location of the model; only for the Agent Platform Gemini API (formerly Vertex AI) |

| Use case | Feature |
| --- | --- |
| Switch the model without an app update | Parameter values (strongly recommended, at least for the model name) |
| Change system instructions or safety settings | Parameter values |
| Choose the location, model, or prompt by client attributes | Conditions |
| Release AI changes gradually | Rollouts (iOS and Android) |
| Choose settings per user | Personalization (iOS, Android, Unity) |
| Compare prompts or models | A/B Testing |
| Control costs | Model choice, maximum output tokens, and call frequency per audience |

## Notes

- Create the model object after fetching and activating. An existing `GenerativeModel` keeps its old model name and instructions.
- For the Agent Platform Gemini API, use `new AgentPlatformBackend(agentPlatformLocation)` from `firebase/ai` as the backend. The class comes from the `@firebase/ai` 3.2.0 type definitions; the default location is `global`.
- Do not store confidential data in parameters: end users can read Remote Config and AI Logic parameters.
- Analytics is needed for conditional targeting such as location by country.
- One hour is an example interval. Use a lower one during development; the production default is 12 hours.
- Official example corrections: the page logs "Remote Config fetched." even after a failed fetch, passes the undefined variable `systemInstruction`, and copies a listener that watches `welcome_message`, which is not a parameter of this guide.
- Source: https://firebase.google.com/docs/remote-config/solutions/rc-for-ai-logic (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Server solution](./solution-server.md)
- [Rollouts](./rollouts.md)
