---
source: https://firebase.google.com/docs/web/pwa
---

# Progressive web apps

Firebase services that help a progressive web app (PWA) to be secure, fast, and usable offline.

## Signature / Usage

The official examples use the namespaced API of version 8. These examples use the modular API.

### Load a service only when it is needed

Adapted (not in the official docs): modular API.

```javascript
import { initializeApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';

// Load Firebase project configuration.
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

async function loadFirestore() {
  const { getFirestore } = await import('firebase/firestore');
  return getFirestore(app);
}
```

### Keep Firestore data offline

Adapted (not in the official docs): `persistentLocalCache` instead of `enablePersistence()`.

```javascript
import { initializeFirestore, persistentLocalCache } from 'firebase/firestore';

const db = initializeFirestore(app, { localCache: persistentLocalCache() });
```

Call `initializeFirestore` before any `getFirestore(app)`, so do not combine it with `loadFirestore` above.

### Cache dynamic content on the CDN

In a function behind [Hosting](../hosting/functions.md):

```javascript
res.set('Cache-Control', 'public, max-age=300, s-maxage=600');
```

Use `public` only for responses that are the same for all users.

## Options / Props

| Goal | Firebase service |
| --- | --- |
| HTTPS | Hosting, with a certificate for the default and custom domains |
| Sign-in | Authentication; FirebaseUI provides a user interface |
| Fast loading | Hosting CDN with HTTP/2; partial and dynamic imports of the SDK |
| Offline data | Firestore with a persistent cache |
| Offline sign-in state | Authentication keeps the signed-in user |
| Push messages | Cloud Messaging |
| Messages for an event | [Cloud Functions](../functions/firestore-events.md) with Cloud Messaging |

## Notes

- To work offline completely, a PWA also needs a service worker that caches its static files.
- A persistent cache keeps data on the device after the browser is closed. Do not enable it on shared devices for sensitive data.
- The official push message example uses a 1st gen function and `sendToDevice()`, which `firebase-admin` 14 does not have. Use `sendEachForMulticast()` of `getMessaging()`.
- The FirebaseUI examples of the official page are omitted. See the [FirebaseUI repository](https://github.com/firebase/firebaseui-web) for the current API.
- Source: https://firebase.google.com/docs/web/pwa (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Setup](./setup.md)
- [Manage cache](../hosting/manage-cache.md)
