---
source: https://firebase.google.com/docs/remote-config/web/real-time
---

# Real-time Remote Config on web

Receive updated parameter keys and values as soon as a new template version is published.

## Signature / Usage

Adapted (not in the official docs): imports, a rejection handler, and the unsubscribe call are added. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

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

// Later, when updates are no longer needed:
unsubscribe();
```

## Options / Props

| Item | Description |
| --- | --- |
| `onConfigUpdate(remoteConfig, observer)` | First call opens the HTTP connection to the backend; later calls reuse it. Returns an unsubscribe function |
| `observer.next(configUpdate)` | Called when a new version was fetched automatically and it changes the active values |
| `observer.error(error)` | Called on a stream or fetch error |
| `configUpdate.getUpdatedKeys()` | `Set` of changed keys |

`getUpdatedKeys()` includes keys that were added or removed, and keys whose value, metadata (for example personalization information), or value source changed.

| Error code (web SDK) | Meaning |
| --- | --- |
| `remoteconfig/stream-error` | The stream could not connect to the backend |
| `remoteconfig/realtime-unavailable` | The real-time service is unavailable |
| `remoteconfig/update-message-invalid` | The invalidation message could not be parsed |
| `remoteconfig/update-not-fetched` | The latest config could not be fetched |

## Notes

- Requires Firebase JavaScript SDK 12.3.0 or later.
- How it works: the request carries the cached config version. If the server has a newer one it sends an invalidation message immediately, otherwise it keeps the connection open. The SDK then fetches the config, bypassing the cache and the minimum fetch interval, and calls `next`.
- Real-time updates complement fetches: fetch when the app starts, then listen during the session.
- `next` only tells you that new values were fetched. Call `activate()` to apply them, and check first whether the keys relevant to the current view changed.
- `next` is not called when a fetch brings no change for the client.
- Listening stops when the app goes to the background and restarts in the foreground, so removing listeners is often unnecessary. Removing the last listener closes the connection.
- Limit: 20 million concurrent open connections per project. Above it new connections may be rejected and the SDK falls back to standard fetches; the limit is suspended while a newly published template propagates.
- The official page names the field `updated_keys` and an `Unsubscribe` method. In `@firebase/remote-config` 0.10.1 they are `getUpdatedKeys()` and the function returned by `onConfigUpdate()`. The error codes come from the same SDK version.
- `showWelcomeMessage()` is your own function, as in the official example.
- Source: https://firebase.google.com/docs/remote-config/web/real-time (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [Real-time best practices](./real-time-best-practices.md)
- [Loading strategies](./loading.md)
