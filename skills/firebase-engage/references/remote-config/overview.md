---
source: https://firebase.google.com/docs/remote-config
---

# Firebase Remote Config overview

Change the behavior and appearance of a client app or server without publishing an update, by overriding in-app default values from the cloud.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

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

## Options / Props

| Capability | Description |
| --- | --- |
| Quick changes | Change default behavior and appearance by changing parameter values, for example a feature flag for a seasonal theme |
| Segments | Vary the experience by app version, language, Google Analytics audience, imported segment, or custom signal |
| Personalization | Machine learning picks the value per user to optimize engagement, ad clicks, revenue, or a custom Analytics event |
| Rollouts | Release a value gradually and compare Crashlytics and Analytics results with an equal-sized control group |
| A/B Testing | Validate improvements on part of the user base first |
| Server environments (Preview) | The Admin SDKs for Node.js, Python, Go, and Java evaluate server-specific templates |

| Implementation step | What to do |
| --- | --- |
| Instrument the app | Decide which aspects should be changeable and turn them into parameters |
| Set in-app defaults | On web, assign `remoteConfig.defaultConfig`; optionally download the template defaults |
| Fetch, activate, get | Fetch values, activate them when it suits the UI, and read them with the `get` methods; add a real-time listener for new versions |
| Update values | Override in-app defaults in the console or with the backend APIs, before or after launch |
| Keep defaults in sync | Refresh the in-app defaults whenever you update the app |
| Experiment | Use A/B Testing and personalization to find the best values |

## Notes

- The client library fetches and caches values, and you control when they are activated. The same `get` methods return in-app defaults and fetched values.
- Do not use Remote Config for app updates that should require the user's authorization, and do not use it to circumvent the requirements of the target platform.
- Do not store confidential data in parameter keys or values. Data is encrypted in transit, but end users can read any default or fetched parameter available to their app instance.
- Limits: 3,000 parameters per template type (client or server), up to 300 stored template versions per template type, and 24 running A/B experiments and rollouts combined. See [Quotas and limits](./quotas-limits.md).
- Server-specific templates are created and edited only in the Firebase console, according to the official page.
- The official page names `setDefaults()`, which is not a web API. In the web SDK (`@firebase/remote-config` 0.10.1) the defaults are the `defaultConfig` property.
- For other kinds of data use Cloud Firestore, Realtime Database, Firebase Hosting, or Cloud Storage.
- Source: https://firebase.google.com/docs/remote-config (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Parameters and conditions](./parameters.md)
- [Loading strategies](./loading.md)
- [Server environments](./server.md)
- [Use cases](./use-cases.md)
