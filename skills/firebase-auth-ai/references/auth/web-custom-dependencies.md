---
source: https://firebase.google.com/docs/auth/web/custom-dependencies
---

# Custom Auth Dependencies (Web)

Initialize Auth with `initializeAuth()` and a map of only the dependencies you need, to reduce bundle size or to run in environments without a DOM.

## Signature / Usage

`getAuth()` calls `initializeAuth()` with all dependencies. This is the equivalent of `getAuth()` in browser environments:

```javascript
import {initializeAuth, browserLocalPersistence, browserPopupRedirectResolver, browserSessionPersistence, indexedDBLocalPersistence} from "firebase/auth";
import {initializeApp} from "firebase/app";

const app = initializeApp({/** Your app config */});
const auth = initializeAuth(app, {
  persistence: [indexedDBLocalPersistence, browserLocalPersistence, browserSessionPersistence],
  popupRedirectResolver: browserPopupRedirectResolver,
});
```

For example, for email link authentication only, with `localStorage` persistence:

```javascript
import {initializeAuth, browserLocalPersistence} from "firebase/auth";
import {initializeApp} from "firebase/app";

const app = initializeApp({/** Your app config */});
const auth = initializeAuth(app, {
  persistence: browserLocalPersistence,
  // No popupRedirectResolver defined
});
```

For web workers and service workers, where the default `getAuth()` fails because it reads from `window`:

```javascript
import {initializeAuth, indexedDBLocalPersistence} from "firebase/auth";
import {initializeApp} from "firebase/app";

const app = initializeApp({/** Your app config */});
const auth = initializeAuth(app, {
  persistence: indexedDBLocalPersistence,
  // No popupRedirectResolver defined
});
```

To avoid the iframe that is opened preemptively on mobile browsers, pass `browserPopupRedirectResolver` to the functions that need it instead of to `initializeAuth()`:

```javascript
import {initializeAuth, browserLocalPersistence, browserPopupRedirectResolver, indexedDBLocalPersistence, signInWithRedirect, GoogleAuthProvider} from "firebase/auth";
import {initializeApp} from "firebase/app";

const app = initializeApp({/** Your app config */});
const auth = initializeAuth(app, {
  persistence: [indexedDBLocalPersistence, browserLocalPersistence],
});

// Later
signInWithRedirect(auth, new GoogleAuthProvider(), browserPopupRedirectResolver);
```

## Options / Props

| Dependency | Description |
| --- | --- |
| `persistence` | One persistence or an ordered list, such as `indexedDBLocalPersistence`, `browserLocalPersistence`, `browserSessionPersistence` |
| `popupRedirectResolver` | Needed by the `signInWithPopup` / `signInWithRedirect` family. It assumes a DOM context |

## Notes

- Source: https://firebase.google.com/docs/auth/web/custom-dependencies (retrieved 2026-12-23)
- The default `getAuth()` of the Cordova entry point assumes a Cordova environment.
- If `browserPopupRedirectResolver` is given to `initializeAuth()`, the third argument of `signInWithRedirect()` is not needed.
- `getAuth()` is enough for most apps. Use custom initialization when bundle size and load time matter, or in non-DOM contexts.

## Related

- [Auth state persistence](./web-auth-state-persistence.md)
- [Service worker sessions](./web-service-worker-sessions.md)
