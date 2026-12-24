---
source: https://firebase.google.com/docs/analytics/web/get-started
---

# Get started with Analytics on web

Add the Analytics SDK to a web app, also next to an existing `gtag.js` tag.

## Signature / Usage

```javascript
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
    // ...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Analytics and get a reference to the service
const analytics = getAnalytics(app);
```

## Options / Props

| Function (`firebase/analytics`) | Purpose |
| --- | --- |
| `getAnalytics(app?)` | Get the instance |
| `initializeAnalytics(app, options?)` | Get the instance with `config` settings such as `send_page_view` |
| `isSupported()` | Resolve to `false` where the SDK cannot run |
| `logEvent(analytics, name, params?)` | Log an event |
| `setUserId(analytics, id)` | Set or, with `null`, clear the user ID |
| `setUserProperties(analytics, properties)` | Set user properties |
| `setDefaultEventParameters(params)` | Add parameters to every later event |
| `setConsent(settings)` | Set the consent state for all `gtag` references on the page |
| `setAnalyticsCollectionEnabled(analytics, enabled)` | Turn collection for this app on or off on the device |
| `settings({gtagName, dataLayerName})` | Use custom global names; call it before `getAnalytics()` |

## Notes

- Enable Google Analytics for the project under **Settings > Integrations** first. Data collection starts when Analytics is initialized.
- `measurementId` in the config object is optional since SDK 7.20.0. The SDK fetches it, and the value in the config is only a fallback.
- The SDK does not work in Node.js. In server-rendered apps, initialize it in the browser and check `isSupported()` first.
- With an existing `gtag.js` snippet and the same measurement ID, remove its `gtag('config', ...)` line for that ID and call `getAnalytics()` before the first `gtag()` event. Otherwise Firebase services cannot use those events.
- Consent types are `granted` by default. If you need consent first, call `setConsent()` before `getAnalytics()`.
- The function table comes from the `@firebase/analytics` 0.10.27 type definitions.
- Source: https://firebase.google.com/docs/analytics/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Log events](./web-events.md)
- [User properties](./web-user-properties.md)
- [DebugView](./debugview.md)
