---
source: https://firebase.google.com/docs/ai-logic/solutions/remote-config
---

# Use Remote Config with Firebase AI Logic

Firebase Remote Config supplies request parameters (model name, model configuration, safety settings, system instructions, prompt data, location) that you can change on demand or conditionally without releasing a new app version.

## Signature / Usage

1. Create a Remote Config client template and its parameters in the console, then **Publish changes**.
2. Initialize Remote Config after the Firebase app is initialized for Firebase AI Logic.

```javascript
import { getRemoteConfig } from 'firebase/remote-config';
```

```javascript
  // Initialize Remote Config and get a reference to the service
  const remoteConfig = getRemoteConfig(app);
```

```javascript
remoteConfig.settings.minimumFetchIntervalMillis = 3600000;
```

3. Set in-app defaults, so the app behaves as expected even if it cannot fetch values.

```javascript
// Set default values for Remote Config parameters.
remoteConfig.defaultConfig = {
  model_name: 'gemini-4-hydrogen',
  system_instructions:
    'You are a helpful assistant who knows everything there is to know about Firebase!',
  prompt: 'I am a developer who wants to know more about Firebase!',
  agent_platform_location: 'global',
};
```

4. Fetch and activate. Put all code that depends on these values **after** this step.

```javascript
import { getValue, fetchAndActivate } from 'firebase/remote-config';
```

```javascript
// Fetch and activate Remote Config.
try {
  await fetchAndActivate(remoteConfig);
} catch(err) {
  console.error('Remote Config fetch failed', err);
}

console.log('Remote Config fetched.');

// Assign Remote Config values.
const modelName = getValue(remoteConfig, 'model_name').asString();
const systemInstructions = getValue(remoteConfig, 'system_instructions').asString();
const prompt = getValue(remoteConfig, 'prompt').asString();
const agentPlatformLocation = getValue(remoteConfig, 'agent_platform_location').asString();
```

5. Add a real-time listener so that template changes reach the client as soon as they are published.

Adapted (not in the official docs): imports the listener functions and reacts to `model_name` instead of the sample key `welcome_message`.

```javascript
import { onConfigUpdate, activate } from 'firebase/remote-config';

 // Add a real-time Remote Config listener
 onConfigUpdate(remoteConfig, {
   next: (configUpdate) => {
      console.log("Updated keys:", configUpdate.getUpdatedKeys());
      if (configUpdate.getUpdatedKeys().has("model_name")) {
         activate(remoteConfig).then(() => {
         console.log("New model name:", getValue(remoteConfig, "model_name").asString());
         });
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

6. Use the values in the Gemini API request.

Adapted (not in the official docs): passes the declared `systemInstructions` constant and calls `run()`.

```javascript
// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service
// The Gemini Developer API doesn't support setting the location of a model
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` and add system instructions into its config
// Both the model name and the system instructions will be sourced from Remote Config
const model = getGenerativeModel(ai, {
  model: modelName,
  systemInstruction: systemInstructions
});

// Wrap in an async function so you can use await
async function run() {
  // Provide a prompt that contains text
  // The text in the prompt will be sourced from Remote Config
  const userPrompt = prompt;

  // To generate text output, call `generateContent` with the text input
  const result = await model.generateContent(userPrompt);

  const response = result.response;
  const text = response.text();
  console.log(text);
}

run();
```

7. Run the app, change the configuration in the console, publish, and verify the result.

## Options / Props

| Parameter name (example) | Type | Default value | Description |
| --- | --- | --- | --- |
| `model_name` | String | `gemini-4-hydrogen` | [Model name](https://firebase.google.com/docs/ai-logic/models) |
| `system_instructions` | String | `You are a helpful assistant who knows everything there is to know about Firebase!` | [System instructions](./system-instructions.md) |
| `prompt` | String | `I am a developer who wants to know more about Firebase!` | Default prompt for the feature |
| `agent_platform_location` | String | `global` | Agent Platform Gemini API only: [location](https://firebase.google.com/docs/ai-logic/locations?api=vertex) used to access the model; can be conditioned on the client location detected by Google Analytics |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/solutions/remote-config (retrieved 2026-12-23)
- **Important:** don't store confidential data in Remote Config parameter keys or values. Data is encrypted in transit, but end users can access any default or fetched Remote Config or Firebase AI Logic parameter available to their app instance.
- **Important:** at minimum, use Remote Config to [change the model name remotely](./change-model-name-remotely.md); the other parameters are optional.
- Fetch interval: the example sets 3600 seconds, but the guide recommends a relatively low minimum fetch interval in code during development.
- Prerequisites: the [getting started guide](./get-started.md), and Google Analytics enabled with its SDK added (required for conditional targeting, such as setting the location from the device's location).
- Adapted (listener): the official snippet uses `onConfigUpdate` and `activate` without importing them and reacts only to `welcome_message` (calling `showWelcomeMessage()`), which is not a parameter of this guide. Both functions are exported by `@firebase/remote-config` 0.10.1. A model object already created received the old name; create it again to use the new one (editorial).
- Adapted (request): the official snippet passes `systemInstruction`, but the constant declared in step 4 is `systemInstructions`, and it defines `run()` without calling it.
- The initialization snippets use both `app` (step 2) and `firebaseApp` (step 6); use the variable that holds your initialized app, and initialize it before `getRemoteConfig`.
- The example uses a `GenerativeModel`; it also works with a `LiveModel`, as applicable.
- Agent Platform Gemini API: the location can be set, using `AgentPlatformBackend`, whose constructor takes an optional location (default `global`); pass `agentPlatformLocation` there.

### Use cases

| Use case | Detail |
| --- | --- |
| Upgrade the model without an app update | Move to newer stable versions before earlier ones shut down, drop to lower-cost or higher-performance models by user need, or target segments such as beta testers |
| Update system instructions and safety settings | Change them on demand if you find issues after deployment |
| Reduce risk and enforce AI safety | [Remote Config rollouts](https://firebase.google.com/docs/remote-config/rollouts) (iOS+ and Android users) |
| Location by client location | Remote Config conditions set where the model is accessed |
| Experiment with models and tune parameters | Different models per segment; system prompt, max output tokens, and so on |
| Configuration by client attributes | With [Google Analytics](https://firebase.google.com/docs/remote-config/config-analytics): attributes or custom audiences, for example platform-specific system instructions |
| Feature flags | Quickly expose or hide generative AI features |
| Control costs | Adjust which models are called, how often, and max output tokens by audience |
| A/B testing and personalization | [A/B Testing](https://firebase.google.com/docs/ab-testing) for mobile apps and games; [personalization](https://firebase.google.com/docs/remote-config/personalization) for mobile apps and games (iOS+, Android, and Unity only) |

## Related

- [Change the model name remotely](./change-model-name-remotely.md)
- [Solutions overview](./solutions-overview.md)
- [System instructions](./system-instructions.md)
