---
source: https://firebase.google.com/docs/auth/web/service-worker-sessions
---

# Session Management with Service Workers

A service worker can attach the current Firebase ID token to same-origin requests, so the server receives it on every request without client page code.

## Signature / Usage

A client can fetch the current ID token with `getIdToken(auth.currentUser)` and send it itself; the service worker does it on every request.

### Service worker

Initialize Auth inside the worker and expose a promise for the current ID token.

```javascript
import { initializeApp } from "firebase/app";
import { getAuth, onAuthStateChanged, getIdToken } from "firebase/auth";

// Initialize the Firebase app in the service worker script.
initializeApp(config);

/**
 * Returns a promise that resolves with an ID token if available.
 * @return {!Promise<?string>} The promise that resolves with an ID token if
 *     available. Otherwise, the promise resolves with null.
 */
const auth = getAuth();
const getIdTokenPromise = () => {
  return new Promise((resolve, reject) => {
    const unsubscribe = onAuthStateChanged(auth, (user) => {
      unsubscribe();
      if (user) {
        getIdToken(user).then((idToken) => {
          resolve(idToken);
        }, (error) => {
          resolve(null);
        });
      } else {
        resolve(null);
      }
    });
  });
};
```

Intercept fetches and add the `Authorization` header for same-origin HTTPS (or `localhost`) requests only.

```javascript
const getOriginFromUrl = (url) => {
  // https://stackoverflow.com/questions/1420881/how-to-extract-base-url-from-a-string-in-javascript
  const pathArray = url.split('/');
  const protocol = pathArray[0];
  const host = pathArray[2];
  return protocol + '//' + host;
};

// Get underlying body if available. Works for text and json bodies.
const getBodyContent = (req) => {
  return Promise.resolve().then(() => {
    if (req.method !== 'GET') {
      if (req.headers.get('Content-Type').indexOf('json') !== -1) {
        return req.json()
          .then((json) => {
            return JSON.stringify(json);
          });
      } else if (
        req.headers.get('Content-Type').indexOf('multipart/form-data') !== -1
      ) {
        return req.clone().arrayBuffer();
      } else {
        return req.text();
      }
    }
  }).catch((error) => {
    // Ignore error.
  });
};

self.addEventListener('fetch', (event) => {
  /** @type {FetchEvent} */
  const evt = event;

  const requestProcessor = (idToken) => {
    let req = evt.request;
    let processRequestPromise = Promise.resolve();
    // For same origin https requests, append idToken to header.
    if (self.location.origin == getOriginFromUrl(evt.request.url) &&
        (self.location.protocol == 'https:' ||
         self.location.hostname == 'localhost') &&
        idToken) {
      // Clone headers as request headers are immutable.
      const headers = new Headers();
      req.headers.forEach((val, key) => {
        headers.append(key, val);
      });
      // Add ID token to header.
      headers.append('Authorization', 'Bearer ' + idToken);
      processRequestPromise = getBodyContent(req).then((body) => {
        try {
          req = new Request(req.url, {
            method: req.method,
            headers: headers,
            mode: 'same-origin',
            credentials: req.credentials,
            cache: req.cache,
            redirect: req.redirect,
            referrer: req.referrer,
            body,
            // bodyUsed: req.bodyUsed,
            // context: req.context
          });
        } catch (e) {
          // This will fail for CORS requests. We just continue with the
          // fetch caching logic below and do not pass the ID token.
        }
      });
    }
    return processRequestPromise.then(() => {
      return fetch(req);
    });
  };
  // Fetch the resource after checking for the ID token.
  // This can also be integrated with existing logic to serve cached files
  // in offline mode.
  evt.respondWith(getIdTokenPromise().then(requestProcessor, requestProcessor));
});
```

Claim the current page on activation:

```javascript
self.addEventListener('activate', (event) => {
  event.waitUntil(clients.claim());
});
```

### Client

Install the worker on the sign-in / sign-up page, and bundle it so it keeps working after the browser is closed.

```javascript
// Install servicerWorker if supported on sign-in/sign-up page.
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/service-worker.js', {scope: '/'});
}
```

After sign-in, redirect as usual (for example `window.location.assign('/profile')`); the worker adds the header before the redirect completes.

### Server: Node.js (Admin SDK)

```javascript
  // Server side code.
  const { initializeApp } = require('firebase-admin/app');
  const { getAuth } = require('firebase-admin/auth');

  // The Firebase Admin SDK is used here to verify the ID token.
  initializeApp();

  function getIdToken(req) {
    // Parse the injected ID token from the request header.
    const authorizationHeader = req.headers.authorization || '';
    const components = authorizationHeader.split(' ');
    return components.length > 1 ? components[1] : '';
  }

  function checkIfSignedIn(url) {
    return (req, res, next) => {
      if (req.url == url) {
        const idToken = getIdToken(req);
        // Verify the ID token using the Firebase Admin SDK.
        // User already logged in. Redirect to profile page.
        getAuth().verifyIdToken(idToken).then((decodedClaims) => {
          // User is authenticated, user claims can be retrieved from
          // decodedClaims.
          // In this sample code, authenticated users are always redirected to
          // the profile page.
          res.redirect('/profile');
        }).catch((error) => {
          next();
        });
      } else {
        next();
      }
    };
  }

  // If a user is signed in, redirect to profile page.
  app.use(checkIfSignedIn('/'));
```

### Server: FirebaseServerApp (Next.js)

Adapted (not in the official docs): made the component `async` and awaited `headers()`, which is asynchronous since Next.js 15, and awaited `auth.authStateReady()` before reading `auth.currentUser`.

```javascript
import { initializeServerApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';
import { headers } from 'next/headers';
import { redirect } from 'next/navigation';

export default async function MyServerComponent() {

    // Get relevant request headers (in Next.JS)
    const authIdToken = (await headers()).get('Authorization')?.split('Bearer ')[1];

    // Initialize the FirebaseServerApp instance.
    const serverApp = initializeServerApp(firebaseConfig, { authIdToken });

    // Initialize Firebase Authentication using the FirebaseServerApp instance.
    const auth = getAuth(serverApp);
    await auth.authStateReady();

    if (auth.currentUser) {
        redirect('/profile');
    }

    // ...
}
```

## Options / Props

| Approach | Characteristics |
| --- | --- |
| Client-sent ID token | A script must run on the client to fetch and send it |
| [Session cookies](./admin-manage-cookies.md) | Best for server-side `httpOnly` cookie apps; harder to keep in sync with client SDK tokens |
| Service worker | Backend and frontend stay in sync; the SDK refreshes expired tokens |

## Notes

- Source: https://firebase.google.com/docs/auth/web/service-worker-sessions (retrieved 2026-12-23)
- The Next.js `headers()` change is documented at <https://nextjs.org/docs/app/api-reference/functions/headers>.
- Adapted: in `@firebase/auth` 1.13.13 (the version used by `firebase` 13.5.1), a `FirebaseServerApp` signs in the `authIdToken` user asynchronously, so `auth.currentUser` is not yet set right after `getAuth(serverApp)`.
- `config` and `firebaseConfig` stand for your Firebase config object.
- The Node.js example calls `verifyIdToken` without `checkRevoked`; see [Manage sessions](./admin-manage-sessions.md) to detect revoked tokens.
- Service workers are single origin and only install on HTTPS or `localhost`. Because only your origin can invoke the worker, a different-origin site's request appears unauthenticated (no CSRF through this path). Older browsers need a fallback.
- Sample app: <https://github.com/FirebaseExtended/firebase-auth-service-worker-sessions>

## Related

- [Verify ID tokens](./admin-verify-id-tokens.md)
- [Session cookies](./admin-manage-cookies.md)
