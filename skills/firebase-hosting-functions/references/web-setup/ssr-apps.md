---
source: https://firebase.google.com/docs/web/ssr-apps
---

# Server-side rendering with FirebaseServerApp

`FirebaseServerApp` runs the JavaScript SDK on a server **as the signed-in user**, so Security Rules apply. The [Admin SDK](../admin-setup/setup.md) has full access instead.

## Signature / Usage

### Render as the user

The browser sends the ID token, for example in the `Authorization` header that a [service worker](https://firebase.google.com/docs/auth/web/service-worker-sessions) adds.

Adapted (not in the official docs): one function combines the official examples for `authIdToken` and `releaseOnDeref`, reads the token from the header, and waits until the SDK has checked it.

```typescript
/// Next.js
import { headers } from "next/headers";
import { initializeServerApp } from "firebase/app";
import { getAuth } from "firebase/auth";

// Replace the following with your app's
// Firebase project configuration
const firebaseConfig = {
  // ...
};

export async function getServerUser() {
  const headersObj = await headers();
  const authIdToken = headersObj.get("Authorization")?.match(/^Bearer (.+)$/)?.[1];
  const serverApp = initializeServerApp(firebaseConfig, {
    authIdToken,
    releaseOnDeref: headersObj,
  });
  const serverAuth = getAuth(serverApp);
  await serverAuth.authStateReady();
  return { serverApp, user: serverAuth.currentUser }; // user is null without a valid token
}
```

### Pass a Firestore result to the browser

On the server:

Adapted (not in the official docs): the unused import is removed, and the collection has a name.

```javascript
import { collection, getDocs, query } from 'firebase/firestore';

// Assuming a configured instance of Firestore in the variable `firestore`.
const queryRef = query(collection(firestore, "cities"));
const querySnapshot = await getDocs(queryRef);
const querySnapshotJson = querySnapshot.toJSON();
```

In the browser, read it once:

```javascript
import {
  querySnapshotFromJSON
} from 'firebase/firestore';

// deserializedSnapshot is an object of type QuerySnapshot:

const deserializedSnapshot =
  querySnapshotFromJSON(firestore, querySnapshotJson);
```

Or continue with live updates:

Corrected: the official example calls `qs.data()`, which a `QuerySnapshot` does not have. Read the data of each document.

```javascript
import { onSnapshotResume } from 'firebase/firestore';

const observer = {
  next: (qs) => {
    console.log("onSnapshot invoked: ", qs.docs.map((doc) => doc.data()));
  },
  error: (e) => {
    console.log("error callback invoked: ", e.toString());
  }
};
const unsubscribe = onSnapshotResume(firestore, querySnapshotJson, observer);
```

## Options / Props

### `FirebaseServerAppSettings`

| Field | Description |
| --- | --- |
| `authIdToken` | ID token of the user. The SDK signs the user in without a sign-in method |
| `appCheckToken` | App Check token from the browser, which the SDK adds to its requests |
| `releaseOnDeref` | Object with the lifetime of the request, for example its headers. The app is released when the object is garbage collected |

### Firestore serialization

| Object | To JSON | From JSON |
| --- | --- | --- |
| `Bytes`, `GeoPoint`, `Timestamp`, `VectorValue` | `value.toJSON()` | Static `fromJSON()`, for example `Bytes.fromJSON(json)` |
| `DocumentSnapshot` | `snapshot.toJSON()` | `documentSnapshotFromJSON(firestore, json)` |
| `QuerySnapshot` | `snapshot.toJSON()` | `querySnapshotFromJSON(firestore, json)` |

## Notes

- Do not store a rendered page of a user in a shared cache. Send `Cache-Control: private` for it.
- Calls with the same configuration and settings get the same instance, with a reference count. Without `releaseOnDeref`, call `deleteApp()` yourself. Do not use both.
- An expired or invalid token does not throw. The SDK writes an error or warning to the console, and no user is signed in. Refresh the token in the service worker before you send it.
- The server instance cannot sign users in or out. Change the session in the browser.
- The data from `onSnapshotResume` is not put into the local cache of the query immediately. Later updates fill the cache.
- App Hosting is one place to run such apps. Its [SDK integration](../app-hosting/firebase-sdks.md) can also initialize the Admin SDK.
- Source: https://firebase.google.com/docs/web/ssr-apps (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Best practices and troubleshooting](./best-practices.md)
- [App Hosting](../app-hosting/overview.md)
