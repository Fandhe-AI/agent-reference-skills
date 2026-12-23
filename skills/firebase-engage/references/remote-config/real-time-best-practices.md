---
source: https://firebase.google.com/docs/remote-config/real-time-best-practices
---

# Real-time Remote Config best practices

Use real-time listeners only where instant updates matter, and remove them when they are not needed.

## Signature / Usage

Adapted (not in the official docs): the listener is wrapped so that a view can add it and remove it. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

```javascript
import { activate, onConfigUpdate } from "firebase/remote-config";

function listenForWelcomeMessage(remoteConfig) {
  // Returns a function that removes the listener.
  return onConfigUpdate(remoteConfig, {
    next: (configUpdate) => {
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
}
```

## Options / Props

| Consideration | Guidance |
| --- | --- |
| Where to listen | Areas that need instant updates, such as feature flags or flash sales |
| Other parameters | Use a longer fetch interval and combine it with listeners for the critical ones |
| Fetch limits | Every published change signals listening clients, and the resulting fetches count toward your limits |
| Battery | The open HTTP connection increases battery usage |

## Notes

- All listeners share one HTTP connection. To close it, remove every listener.
- The official page uses the Android names `addOnConfigUpdateListener`, `ConfigUpdateListenerRegistration`, and `remove`. On web, call `onConfigUpdate()` and then the function it returns.
- `showWelcomeMessage()` is your own function, as in the official example.
- Source: https://firebase.google.com/docs/remote-config/real-time-best-practices (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Real-time updates on web](./web-real-time.md)
- [Fetch optimization](./optimization-best-practices.md)
- [Pricing](./pricing.md)
