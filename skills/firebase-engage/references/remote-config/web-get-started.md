---
source: https://firebase.google.com/docs/remote-config/web/get-started
---

# Get started with Remote Config on web

Add the Remote Config JavaScript SDK, set in-app defaults, read values, and fetch, activate, and listen for updates.

## Signature / Usage

Initialize (modular API; the compat namespaced variant is not copied):

```javascript
import { initializeApp } from "firebase/app";
import { getRemoteConfig } from "firebase/remote-config";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Remote Config and get a reference to the service
const remoteConfig = getRemoteConfig(app);
```

Set a low minimum fetch interval during development only.

Adapted (not in the official docs): the comment states the interval that the value really sets.

```javascript
// One hour, for development. The default and recommended production interval is 12 hours.
remoteConfig.settings.minimumFetchIntervalMillis = 3600000;
```

Set in-app default values:

```javascript
remoteConfig.defaultConfig = {
  "welcome_message": "Welcome"
};
```

Download the backend default values as a JSON file.

Adapted (not in the official docs): the URL is quoted, HTTP errors make the command fail, and the access token comes from the gcloud CLI.

```bash
curl --fail --compressed -D headers \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -X GET "https://firebaseremoteconfig.googleapis.com/v1/projects/my-project-id/remoteConfig:downloadDefaults?format=JSON" \
  -o remote_config_defaults.json
```

Load that file at run time.

Adapted (not in the official docs): the HTTP status is checked before the body is used.

```javascript
const rcDefaultsFile = await fetch('remote_config_defaults.json');
if (!rcDefaultsFile.ok) {
  throw new Error(`Failed to load Remote Config defaults: ${rcDefaultsFile.status}`);
}
const rcDefaultsJson = await rcDefaultsFile.json();
remoteConfig.defaultConfig = rcDefaultsJson;
```

Or compile it into the app with a bundler that supports `require`:

```javascript
let rcDefaults = require('./remote_config_defaults.json');
remoteConfig.defaultConfig = rcDefaults;
```

Read a value.

Adapted (not in the official docs): the key matches the one in `defaultConfig`, and the value is read as a string.

```javascript
import { getValue } from "firebase/remote-config";

const val = getValue(remoteConfig, "welcome_message").asString();
```

Set custom signals before fetching, if your template has custom signal conditions.

Adapted (not in the official docs): the import is added, the `remoteConfig` instance is passed, and the promise is awaited.

```javascript
import { setCustomSignals } from "firebase/remote-config";

let customSignals = {
  "city": "Tokyo",
  "preferred_event_category": "sports"
};

await setCustomSignals(remoteConfig, customSignals);
```

Fetch and activate in one call:

```javascript
import { fetchAndActivate } from "firebase/remote-config";

fetchAndActivate(remoteConfig)
  .then(() => {
    // ...
  })
  .catch((err) => {
    // ...
  });
```

Listen for updates in real time.

Adapted (not in the official docs): the imports and a rejection handler are added, and the return value is kept so that the listener can be removed.

```javascript
import { activate, onConfigUpdate } from "firebase/remote-config";

const unsubscribe = onConfigUpdate(remoteConfig, {
  next: (configUpdate) => {
    console.log("Updated keys:", configUpdate.getUpdatedKeys());
    if (configUpdate.getUpdatedKeys().has("welcome_message")) {
      activate(remoteConfig)
        .then(() => {
          showWelcomeMessage();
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

| Item | Description |
| --- | --- |
| `getRemoteConfig(app?)` | Returns the service. Browser only; `isSupported()` tells whether IndexedDB can be used |
| `settings.minimumFetchIntervalMillis` | Maximum cache age before a fetch goes to the network. Default 43200000 (12 hours) |
| `settings.fetchTimeoutMillis` | How long a fetch may take. Default 60000 (one minute) |
| `defaultConfig` | In-app default values: strings, numbers, booleans |
| `getValue(rc, key)` | Returns a `Value` with `asString()`, `asBoolean()`, `asNumber()`, and `getSource()` (`static`, `default`, or `remote`) |
| `getString` / `getBoolean` / `getNumber` / `getAll` | Shortcuts for reading values |
| `fetchConfig(rc)` | Fetches and caches values without applying them |
| `activate(rc)` | Applies the last fetched values. Resolves to `false` if there was nothing new to activate |
| `fetchAndActivate(rc)` | `fetchConfig()` followed by `activate()` |
| `ensureInitialized(rc)` | Resolves when values activated in an earlier session are available to the getters |
| `setCustomSignals(rc, signals)` | Sets signals for custom signal conditions; `null` unsets one |
| `onConfigUpdate(rc, observer)` | Opens the real-time connection and returns an unsubscribe function (SDK 12.3.0 or later) |

## Notes

- Analytics is required for conditions based on user properties and audiences.
- Do not store confidential data in parameter keys or values; end users can read them.
- Console alternative for the defaults file: Remote Config, Parameters page, Menu, Download default values, .json for web.
- To override the defaults, create parameters with the same names in the console (Remote Config, Parameters page) or through the backend APIs, with default and conditional values.
- Activate at a time that gives a smooth experience, such as the next app start; see [Loading strategies](./loading.md).
- Real-time updates also need the Firebase Remote Config Realtime API, which should already be enabled; verify it in the Google Cloud console.
- Throttling: too many fetches in a short time fail with the error code `remoteconfig/fetch-throttle` (the official page calls it `FETCH_THROTTLE`), and `remoteConfig.lastFetchStatus` becomes `throttle`. Retry with exponential backoff.
- A very low minimum fetch interval is for development only; thousands of users with it would probably hit the service-side quota.
- Official example corrections: `getValue()` is called with the misspelled key `welcome_messsage`, which returns an empty static value; `setCustomSignals(config, ...)` uses an undefined `config`; the comment next to `3600000` says 12 hours although the value is one hour.
- `setCustomSignals()` does not reject when a limit is exceeded. In `@firebase/remote-config` 0.10.1 it logs an error and sets none of the signals. See the limits in [Client parameters](./parameters-client.md).
- The `complete` callback is required by the observer type but is never called, according to the SDK type definitions.
- `showWelcomeMessage()` is your own function, as in the official example.
- Source: https://firebase.google.com/docs/remote-config/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Real-time updates on web](./web-real-time.md)
- [Loading strategies](./loading.md)
- [Client parameters and conditions](./parameters-client.md)
- [Fetch optimization](./optimization-best-practices.md)
