---
source: https://firebase.google.com/docs/perf-mon/get-started-web
---

# Get started with Performance Monitoring on web

Add the SDK, create the first events, and check that they are sent.

## Signature / Usage

```javascript
import { initializeApp } from "firebase/app";
import { getPerformance } from "firebase/performance";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Performance Monitoring and get a reference to the service
const perf = getPerformance(app);
```

## Options / Props

| Step | Check |
| --- | --- |
| 1. Load pages and trigger requests | Keep the tab open for at least 10 seconds |
| 2. Browser network panel | A request to `firebaselogging.googleapis.com` |
| 3. **Performance** dashboard | First data after a few minutes |

| Function (`firebase/performance`) | Purpose |
| --- | --- |
| `getPerformance(app?)` | Get the instance |
| `initializePerformance(app, settings?)` | Get the instance with `dataCollectionEnabled` or `instrumentationEnabled` set |
| `trace(performance, name)` | Create a custom code trace |

## Notes

- The config object must contain `appId`, `projectId`, and `apiKey`; the SDK reports an error if one is missing.
- The SDK sends events in batches about every 10 seconds.
- Core Web Vitals are recorded automatically.
- The web SDK is a beta release. The function table comes from `@firebase/performance` 0.7.15.
- Source: https://firebase.google.com/docs/perf-mon/get-started-web (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom code traces](./custom-code-traces.md)
- [Disable the SDK](./disable-sdk.md)
- [Troubleshooting](./troubleshooting.md)
