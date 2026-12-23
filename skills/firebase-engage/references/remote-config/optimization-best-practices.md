---
source: https://firebase.google.com/docs/remote-config/optimization-best-practices
---

# Remote Config fetch optimization

Reduce fetch volume and startup latency by separating activation from fetching.

## Signature / Usage

Fetch for the next session.

Adapted (not in the official docs): the steps run in order inside one function, with error handling.

```javascript
import { getRemoteConfig, ensureInitialized, fetchConfig, activate } from "firebase/remote-config";

async function loadRemoteConfig(app) {
  const remoteConfig = getRemoteConfig(app);

  // Set a 24-hour minimum fetch interval (86,400,000 ms)
  remoteConfig.settings.minimumFetchIntervalMillis = 86400000;

  // 1. Activate values cached from the LAST session
  try {
    await ensureInitialized(remoteConfig);
    await activate(remoteConfig);
  } catch (err) {
    console.error("Failed to activate cached values", err);
  }
  applyAppConfigurations();

  // 2. Fetch new values in the background for the NEXT session
  try {
    await fetchConfig(remoteConfig);
  } catch (err) {
    console.error("Failed to fetch new values", err);
  }
}
```

## Options / Props

| Pattern | Effect |
| --- | --- |
| `fetchAndActivate()` on every launch with a short cache (15 minutes to an hour) | High fetch volume; avoid unless an immediate update is needed |
| Activate on launch, fetch in the background with a long interval (12 to 24 hours or more) | Instant start from the cache; with a 24-hour interval, 5 to 10 launches a day cause one network request |
| Conditional "smart" fetching | Fetch on explicit actions, such as sign-in or entering a checkout funnel or a new game level |

## Notes

- `fetchAndActivate()` with a long interval also uses the cache, but separate calls avoid applying values mid-session.
- Choose an interval that fits your use case; 24 hours is only an example.
- With conditional fetching, do not fetch when the app opens, when it moves between background and foreground, or on every screen load, tab switch, or focus change.
- Official example correction: `activate()` and `fetchConfig()` are started at the same time without `catch`, and `app` is not defined. If the fetch finishes first, `activate()` applies the new values in the current session.
- `applyAppConfigurations()` is your own function, as in the official example. Set `remoteConfig.defaultConfig` as well, because the first session has no cached values.
- Source: https://firebase.google.com/docs/remote-config/optimization-best-practices (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Loading strategies](./loading.md)
- [Real-time best practices](./real-time-best-practices.md)
- [Pricing](./pricing.md)
