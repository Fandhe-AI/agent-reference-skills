---
source: https://firebase.google.com/docs/remote-config/faq-and-troubleshooting
---

# Remote Config FAQ and troubleshooting

Answers to common questions about activation, fetch frequency, and latency.

## Signature / Usage

Fetched values take effect only after activation. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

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

## Options / Props

| Symptom | Cause and action |
| --- | --- |
| Fetched values do not change the app | `fetchConfig()` only stores values. Call `activate()`, or use `fetchAndActivate()`, and then read the values again |
| The latest values do not arrive during development | The minimum fetch interval (12 hours by default) serves the cache. Temporarily set a low `remoteConfig.settings.minimumFetchIntervalMillis` |
| Users stopped receiving new values on the Spark plan | Requests over the daily limit may be throttled; see [Pricing](./pricing.md) |
| How fast is a fetch? | Usually under a second. The service answers within milliseconds; the rest is network latency |

## Notes

- A low minimum fetch interval suits projects with up to 10 developers. In production it would probably exhaust the service-side quota.
- To make values take effect soon without a jarring change, call `fetchAndActivate()` whenever the app does a full screen refresh.
- The official page names Android APIs (`FirebaseRemoteConfigSettings`, `setMinimumFetchIntervalInSeconds`); the web equivalents are shown above.
- Source: https://firebase.google.com/docs/remote-config/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Loading strategies](./loading.md)
- [Quotas and limits](./quotas-limits.md)
