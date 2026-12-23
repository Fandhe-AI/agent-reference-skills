---
source: https://firebase.google.com/docs/remote-config/loading
---

# Remote Config loading strategies

When to fetch and activate values so that configuration changes do not disturb the user.

## Signature / Usage

Strategies 1 and 2, fetch and activate at startup. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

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

Strategy 3, load new values for the next startup.

Adapted (not in the official docs): the steps run in order inside one function, with error handling. Snippet taken from https://firebase.google.com/docs/remote-config/optimization-best-practices

```javascript
import { getRemoteConfig, ensureInitialized, fetchConfig, activate } from "firebase/remote-config";

async function loadRemoteConfig(app) {
  const remoteConfig = getRemoteConfig(app);

  // 1. Activate values cached from the last session
  try {
    await ensureInitialized(remoteConfig);
    await activate(remoteConfig);
  } catch (err) {
    console.error("Failed to activate cached values", err);
  }
  applyAppConfigurations();

  // 2. Fetch new values in the background for the next session
  try {
    await fetchConfig(remoteConfig);
  } catch (err) {
    console.error("Failed to fetch new values", err);
  }
}
```

## Options / Props

| Strategy | How | When |
| --- | --- | --- |
| 1. Fetch and activate on load | Call `fetchAndActivate()` at startup, then listen with `onConfigUpdate()` | Changes that cause no dramatic visual change. Avoid it if the UI could change noticeably during use |
| 2. Activate behind a loading screen | Show a loading screen, call `fetchAndActivate()`, dismiss the screen when it settles | UI-affecting values; strongly recommended for A/B Testing experiments |
| 3. Load for the next startup | Activate previously fetched values immediately, then fetch asynchronously and leave the result unactivated | Minimal waiting time |

## Notes

- Strategy 2: add a timeout to the loading screen. The one-minute default may be too long; on web it is `remoteConfig.settings.fetchTimeoutMillis`. Dismiss the screen on failure too, because in-app defaults are available.
- Strategies 1 and 2 can add a real-time listener; call `activate()` where the change is not disruptive.
- Real-time updates bypass the minimum fetch interval. Call fetch once per app launch and listen for the rest.
- Do not change the UI while the user is viewing or interacting with it, unless you have a strong reason such as removing an ended promotion.
- Do not send mass numbers of simultaneous fetch requests; the server may throttle the app.
- Do not rely on connectivity: set in-app defaults and keep them in sync with the backend.
- The official page uses the Android name `addOnConfigUpdateListener`; the web equivalent is `onConfigUpdate()`.
- Official example correction (strategy 3): the source snippet starts `activate()` and `fetchConfig()` at the same time, so new values can be applied in the current session. `ensureInitialized()` is added because the getters otherwise may not yet see values activated in an earlier session.
- `applyAppConfigurations()` is your own function, as in the official example.
- Source: https://firebase.google.com/docs/remote-config/loading (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Fetch optimization](./optimization-best-practices.md)
- [Real-time updates on web](./web-real-time.md)
- [Get started on web](./web-get-started.md)
