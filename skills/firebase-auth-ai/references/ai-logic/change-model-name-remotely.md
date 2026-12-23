---
source: https://firebase.google.com/docs/ai-logic/change-model-name-remotely
---

# Change the model name remotely

This page is the minimal setup for controlling only the model name with Remote Config, while [the Remote Config solution](./solutions-remote-config.md) covers conditional control of other request parameters too. Models are frequently released and shut down, and not all users update your app, so the name should not be hard-coded.

## Signature / Usage

1. In the console (**DevOps & Engagement** > **Remote Config**), select **Client**, click **Create Configuration** (or **Add parameter**), add `model_name`, and **Publish changes**.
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

3. Set the in-app default, so the app behaves as expected even if it cannot fetch values.

```javascript
// Set default values for Remote Config parameters.
remoteConfig.defaultConfig = {
  model_name: 'gemini-4-hydrogen',
};
```

4. Fetch and activate. Put all code that depends on the value **after** this step.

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

6. Create the model with the fetched name.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// When creating a `GenerativeModel` instance, source the model name value from Remote Config
const model = getGenerativeModel(ai, {
  model: modelName
});

// ...
```

7. Run the app, change the value in the console, publish, and verify the result.

## Options / Props

| Parameter name | Type | Default value | Description |
| --- | --- | --- | --- |
| `model_name` | String | `gemini-4-hydrogen` | [Model name](./models.md) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/change-model-name-remotely (retrieved 2026-12-23)
- The snippets use both `app` (step 2) and `firebaseApp` (step 6); use the variable that holds your initialized app, and initialize it before `getRemoteConfig`.
- **Caution:** implement Remote Config as early as possible, even during development, so that you can update the model name remotely in every version of your app.
- Fetch interval: the example sets 3600 seconds, but the guide recommends a relatively low minimum fetch interval in code during development.
- Don't store confidential data in Remote Config; see the warning in [the Remote Config solution](./solutions-remote-config.md).
- Adapted: the official listener uses `onConfigUpdate` and `activate` without importing them and reacts only to `welcome_message` (calling `showWelcomeMessage()`), which is not a parameter of this guide. Both functions are exported by `@firebase/remote-config` 0.10.1. A model object already created received the old name; create it again to use the new one (editorial).
- The example uses a `GenerativeModel`; it also works with a `LiveModel`, as applicable.
- Agent Platform Gemini API: use `AgentPlatformBackend` instead of `GoogleAIBackend`.
- For mobile apps and games, you can also use [A/B Testing](https://firebase.google.com/docs/ab-testing/abtest-config), [rollouts](https://firebase.google.com/docs/remote-config/rollouts) (iOS+ and Android only), and [personalization](https://firebase.google.com/docs/remote-config/personalization) (iOS+, Android, and Unity only).

## Related

- [Use Remote Config with Firebase AI Logic](./solutions-remote-config.md)
- [Get started](./get-started.md)
