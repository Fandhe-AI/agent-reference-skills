---
source: https://firebase.google.com/docs/remote-config/server
---

# Remote Config in server environments

Load a server template with the Admin SDK for Node.js and evaluate it per request. This feature is in Preview: no SLA or deprecation policy applies, and it can change incompatibly.

## Signature / Usage

Initialize:

```javascript
import { initializeApp } from "firebase-admin/app";
import { getRemoteConfig } from "firebase-admin/remote-config";

// Initialize Firebase
const firebaseApp = initializeApp();
```

Set in-app defaults and load the template.

Adapted (not in the official docs): a failed load falls back to an empty template, because `evaluate()` throws while no template is cached.

```javascript
// Initialize server-side Remote Config
const rc = getRemoteConfig(firebaseApp);
const template = rc.initServerTemplate({
  defaultConfig: {
    model_name: "gemini-4-hydrogen",
    generation_config: '{"stopSequences": [], "maxOutputTokens": 512}',
    preamble_prompt: "I'm a developer who wants to learn about Firebase and you are a helpful assistant who knows everything there is to know about Firebase!"
  },
  // Used until load() succeeds, so that evaluate() returns the defaults above
  template: '{"etag": "in-app-defaults"}',
});

// Load Remote Config
try {
  await template.load();
} catch (err) {
  console.error("Failed to load the Remote Config template, using defaults", err);
}
```

In Cloud Functions, initialize and load in one step. The call rejects if the template cannot be loaded:

```javascript
// Initialize server-side Remote Config
const rc = getRemoteConfig(firebaseApp);
const template = await rc.getServerTemplate();
```

Evaluate the template for a request:

```javascript
// Add template parameters to `config`. Evaluates the
// template and returns the parameter value assigned to
// the group assigned to the {randomizationId} and version.
const config = template.evaluate({
  randomizationId: "2ac93c28-c459-4760-963d-a3974ec26c04",
  version: "1.0",
  platform: "Android"
});
```

Read the values (`req` is the incoming HTTP request):

```javascript
// Replace defaults with values from Remote Config.
const generationConfig =
  JSON.parse(
    config.getString('generation_config'));

const is_ai_enabled = config.getBoolean('is_ai_enabled');

const model = config.getString('model_name');

// Generates a prompt comprised of the Remote Config
// parameter and prepends it to the user prompt
const prompt = `${config.getString('preamble_prompt')} ${req.query.prompt}`;
```

Reload the template in a long-running server.

Adapted (not in the official docs): the page recommends `setInterval` without an example; the interval of one hour is an example value.

```javascript
setInterval(() => {
  template.load().catch((err) => {
    console.error("Failed to reload the Remote Config template", err);
  });
}, 60 * 60 * 1000);
```

## Options / Props

| API | Description |
| --- | --- |
| `initServerTemplate({ defaultConfig, template })` | Creates a template synchronously. `template` is previously saved template data or its JSON string |
| `getServerTemplate({ defaultConfig })` | Creates and loads a template |
| `template.load()` | Fetches the active server template and caches it |
| `template.set(data)` | Caches template data or a JSON string |
| `template.toJSON()` | Returns the cached template, for saving it |
| `template.evaluate(context?)` | Returns a config. The context holds `randomizationId` and custom signals (strings or numbers) |
| `config.getString`, `getNumber`, `getBoolean`, `getValue`, `getAll` | Read values |

| Condition | Context to pass |
| --- | --- |
| Percentage | `randomizationId`, unique and stable per user, for example a user ID or Firebase installation ID |
| Custom signal | Your own keys, such as `version` and `platform` |

| Deployment | Notes |
| --- | --- |
| Cloud Functions for Firebase | Lightweight, event-driven code; see [Server solution](./solution-server.md) |
| Firebase App Hosting | Server-rendered web apps |
| Cloud Run | Other services |

## Notes

- Unlike client SDKs, the server downloads the complete template and evaluates it locally with very low latency.
- Needs `firebase-admin` 12.1.0 or later; custom signals need 12.5.0 or later. Functions, App Hosting, and Cloud Run need a billing account.
- Console: Remote Config, Parameters page, Client/Server selector, Server. Use the same names and data types as in `defaultConfig`, then Publish changes.
- Without a randomization ID or custom signal, conditional values that need them are not used and the template default applies.
- Use a different `randomizationId` for each user. The fixed ID above puts every request in the same group.
- Values are stored as strings. Pass JSON defaults as strings, as shown: `defaultConfig` values are converted with `String()`, which turns an object into `[object Object]`.
- `JSON.parse()` throws if the parameter is empty or not valid JSON, so handle that error in production code. A parameter that has no value and no default gives an empty string, `0`, or `false`.
- Official text corrections (Admin SDK 14.7.0): defaults alone do not keep the server running when the backend is unreachable, because `evaluate()` throws `remote-config/failed-precondition` until a template is loaded or set; the page says that options are read from `GOOGLE_APPLICATION_CREDENTIALS`, but that variable names the credential file, and options come from `FIREBASE_CONFIG` (see [Modify templates programmatically](./automate-rc.md)).
- Omitted: the Python, Java, and Go examples.
- Conditions in server templates: [Parameters and conditions in server templates](https://firebase.google.com/docs/remote-config/parameters/server).
- Source: https://firebase.google.com/docs/remote-config/server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Server solution with Cloud Functions and Gemini](./solution-server.md)
- [Parameters overview](./parameters.md)
- [Modify templates programmatically](./automate-rc.md)
