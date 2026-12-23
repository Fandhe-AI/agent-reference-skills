---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/versioning-with-remote-config
---

# Version server prompt templates with Remote Config

Use Firebase Remote Config to control which template ID your app requests, so that you can make substantial or gradual changes without editing the template used by production code and without releasing a new app version.

## Signature / Usage

1. In the Firebase console, go to **DevOps & Engagement** > [**Remote Config**](https://console.firebase.google.com/project/_/config), select **Client** in the **Client/Server** selector, click **Create Configuration** (or **Add parameter** if you have used client templates before), define `template_id`, and click **Publish changes** (if the Remote Config template is not new, review the changes and click **Publish changes** again).
2. Add the Remote Config library and initialize it after the Firebase app is initialized for Firebase AI Logic (`getRemoteConfig`, `minimumFetchIntervalMillis`); the code is on the [Remote Config solutions page](./solutions-remote-config.md).
3. Set an in-app default so the app behaves as expected even if it cannot fetch values.

```javascript
// Set default values for Remote Config parameters.
remoteConfig.defaultConfig = {
  template_id: 'my-first-template-v1-0-0',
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
const templateID = getValue(remoteConfig, 'template_id').asString();
```

5. Add a real-time listener so that published changes reach the client as soon as they are updated.

Adapted (not in the official docs): imports the listener functions and reacts to `template_id` instead of the sample key `welcome_message`.

```javascript
import { onConfigUpdate, activate } from 'firebase/remote-config';

 // Add a real-time Remote Config listener
 onConfigUpdate(remoteConfig, {
   next: (configUpdate) => {
      console.log("Updated keys:", configUpdate.getUpdatedKeys());
      if (configUpdate.getUpdatedKeys().has("template_id")) {
         activate(remoteConfig).then(() => {
         console.log("New template ID:", getValue(remoteConfig, "template_id").asString());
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

6. Source the template ID from Remote Config in the request.

```javascript
// ...

const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

const model = getTemplateGenerativeModel(ai);
const templateID = getValue(remoteConfig, 'template_id').asString();
const customerName = 'Jane';

// When making the `generateContent` call, source the template ID value from Remote Config
const result = await model.generateContent({
  templateId: templateID,
  // Provide the values for any input variables required by your template
  templateVariables: {
    customerName: customerName,
  },
});

// ...
```

7. Run the app, change the value in the console, publish, and verify the result.

## Options / Props

| Parameter name | Description | Type | Default value |
| --- | --- | --- | --- |
| `template_id` | Template ID | String | `my-first-template-v1-0-0` |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/versioning-with-remote-config (retrieved 2026-12-23)
- **Preview**: server prompt templates are not subject to any SLA or deprecation policy and may change in backwards-incompatible ways.
- Changes to a template are used by requests from your app nearly immediately, so be cautious about edits that could break the app or change its behavior.
- **Caution:** implementing Remote Config as early as possible, even during development, is strongly recommended, so that you can update the template ID remotely in every version of your app.
- The initialization code on the [Remote Config solutions page](./solutions-remote-config.md) sets a fetch interval of 3600 seconds, but a relatively low minimum fetch interval is recommended in code during development.
- Adapted: the official listener uses `onConfigUpdate` and `activate` without importing them, and reacts only to `welcome_message` (calling `showWelcomeMessage()`), which is not a parameter of this guide. The official page also links the listener to the iOS real-time guide.
- The official snippets use both `app` (initialization) and `firebaseApp` (request); use the variable that holds your initialized app.
- For the Agent Platform Gemini API, use `new AgentPlatformBackend()` in step 6.
- For mobile apps and games: test template changes with [Remote Config and A/B Testing](https://firebase.google.com/docs/ab-testing/abtest-config), release gradually with [rollouts](https://firebase.google.com/docs/remote-config/rollouts) (iOS+ and Android only), or use [personalization](https://firebase.google.com/docs/remote-config/personalization) (iOS+, Android, and Unity only).

## Related

- [Use Remote Config with Firebase AI Logic](./solutions-remote-config.md)
- [Manage templates](./server-prompt-templates-manage-templates.md)
- [Best practices and considerations](./server-prompt-templates-best-practices-and-considerations.md)
