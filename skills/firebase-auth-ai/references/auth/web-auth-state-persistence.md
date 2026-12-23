---
source: https://firebase.google.com/docs/auth/web/auth-state-persistence
---

# Auth State Persistence

Control whether a signed-in user stays signed in until explicit sign-out, until the tab closes, or only until the page reloads.

## Signature / Usage

```javascript
import { getAuth, setPersistence, signInWithEmailAndPassword, browserSessionPersistence } from "firebase/auth";

const auth = getAuth();
setPersistence(auth, browserSessionPersistence)
  .then(() => {
    // Existing and future Auth states are now persisted in the current
    // session only. Closing the window would clear any existing state even
    // if a user forgets to sign out.
    // ...
    // New sign-in will be persisted with session persistence.
    return signInWithEmailAndPassword(auth, email, password);
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
  });
```

The change applies to the current Auth session and to later sign-ins, including sign-in with redirect. `setPersistence` resolves once the state has been copied to the new storage, and later sign-in calls wait for it.

```javascript
import { getAuth, setPersistence, signInWithRedirect, inMemoryPersistence, GoogleAuthProvider } from "firebase/auth";

const auth = getAuth();
setPersistence(auth, inMemoryPersistence)
  .then(() => {
    const provider = new GoogleAuthProvider();
    // In memory persistence will be applied to the signed in Google user
    // even though the persistence was set to 'none' and a page redirect
    // occurred.
    return signInWithRedirect(auth, provider);
  })
  .catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
  });
```

## Options / Props

| Persistence | Description |
| --- | --- |
| `browserLocalPersistence` (`local`) | Persists after the browser is closed until explicit sign-out. Sessions are single-host origin |
| `browserSessionPersistence` (`session`) | Only the current tab or window. Web only |
| `inMemoryPersistence` (`none`) | Memory only; cleared when the window or activity is refreshed |

Behavior:

| Situation | Result |
| --- | --- |
| A user already exists and `setPersistence` is not called | That user's persistence type applies to later sign-ins |
| No user and nothing specified | Default applies (`local` in browsers) |
| No user, new type set | Later sign-ins use it |
| Signed-in user, type changed | The user moves to the new type, as do later sign-ins |
| `signInWithRedirect` | The current type is retained through the OAuth flow, even `none`, unless the new page sets one explicitly |
| Multiple tabs | `session` / `none` tabs are independent; a `local` sign-in syncs to all tabs and clears their other state; switching one tab from `local` to `none` / `session` signs the other tabs out |

## Notes

- Source: https://firebase.google.com/docs/auth/web/auth-state-persistence (retrieved 2026-12-23)
- The default is `local` for web browsers (when the browser supports it) and React Native, and `none` for Node.js backends.
- Use `session` for sensitive data or shared devices, or offer a "Remember me" choice.
- The official page names the values with the namespaced `firebase.auth.Auth.Persistence.*` enum; the modular constants above are used by its code examples.
- This is unrelated to Cloud Firestore offline data persistence.

## Related

- [Service worker sessions](./web-service-worker-sessions.md)
- [Session cookies](./admin-manage-cookies.md)
