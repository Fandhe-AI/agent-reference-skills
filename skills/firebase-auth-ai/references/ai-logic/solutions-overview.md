---
source: https://firebase.google.com/docs/ai-logic/solutions/overview
---

# Solutions overview

Guides for use cases beyond the basics of Firebase AI Logic: protecting the app from unauthorized clients, changing values remotely, and handling files.

## Signature / Usage

Remote Config changes values such as the model name without a new app release. After setting in-app default values, fetch and activate:

Snippet taken from <https://firebase.google.com/docs/ai-logic/solutions/remote-config>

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

## Options / Props

| Need | Solution |
| --- | --- |
| Protect the Gemini API and project resources of mobile and web apps from abuse by unauthorized clients | [Firebase App Check](./app-check.md), which verifies that API calls come from your actual app |
| Change model name, system instructions, prompts, safety settings, or request input without a new release | [Remote Config solution](./solutions-remote-config.md) |
| Set configuration from runtime conditions, such as the model access location based on the end user's location | [Remote Config solution](./solutions-remote-config.md) |
| Manage files and include larger files in multimodal requests with a Cloud Storage for Firebase URL | [Cloud Storage for Firebase solution](https://firebase.google.com/docs/ai-logic/solutions/cloud-storage) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/solutions/overview (retrieved 2026-12-23)
- **Important:** implement App Check as early as possible, even during development, so every version of your app is protected from API abuse.
- **Important:** implement Remote Config to [change the model name remotely](./change-model-name-remotely.md) as new models are released or others shut down.

## Related

- [Use Remote Config](./solutions-remote-config.md)
- [Change the model name remotely](./change-model-name-remotely.md)
- [App Check](./app-check.md)
