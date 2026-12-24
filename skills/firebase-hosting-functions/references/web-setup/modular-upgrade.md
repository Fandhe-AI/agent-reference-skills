---
source: https://firebase.google.com/docs/web/modular-upgrade
---

# Upgrade to the modular API

Move code from the namespaced API (version 8 and `compat`) to the modular API, one product at a time.

## Signature / Usage

1. Install the current version.
2. Change all imports to `compat`. The code keeps working.
3. Refactor one product to the modular API, then compile and test.
4. Repeat for each product.
5. Change the initialization code **last**.
6. Remove all `compat` imports. Only then does the app become smaller.

```bash
npm i firebase@13.5.1
```

### Imports

```javascript
// compat packages are API compatible with namespaced code
import firebase from 'firebase/compat/app';
import 'firebase/compat/auth';
import 'firebase/compat/firestore';
```

### Authentication

Before:

```javascript
import firebase from "firebase/compat/app";
import "firebase/compat/auth";

const auth = firebase.auth();
auth.onAuthStateChanged(user => {
  // Check for user status
});
```

After:

```javascript
import { getAuth, onAuthStateChanged } from "firebase/auth";

const auth = getAuth(firebaseApp);
onAuthStateChanged(auth, user => {
  // Check for user status
});
```

### Cloud Firestore

Before:

```javascript
const db = firebase.firestore();
db.collection("cities").where("capital", "==", true)
    .get()
    .then((querySnapshot) => {
        querySnapshot.forEach((doc) => {
            // doc.data() is never undefined for query doc snapshots
            console.log(doc.id, " => ", doc.data());
        });
    })
    .catch((error) => {
        console.log("Error getting documents: ", error);
    });
```

After:

```javascript
import { getFirestore, collection, query, where, getDocs } from "firebase/firestore";

const db = getFirestore(firebaseApp);

const q = query(collection(db, "cities"), where("capital", "==", true));

const querySnapshot = await getDocs(q);
querySnapshot.forEach((doc) => {
  // doc.data() is never undefined for query doc snapshots
  console.log(doc.id, " => ", doc.data());
});
```

### Initialization, as the last step

```javascript
import { initializeApp } from "firebase/app"

const firebaseApp = initializeApp({ /* config */ });
```

### Redirect sign-in

`getRedirectResult` now returns `null` when there was no redirect:

Corrected: the official example uses an undefined variable `provider`. Use the class of your provider.

```javascript
import { getRedirectResult, GoogleAuthProvider } from "firebase/auth";

async function readRedirectResult(auth) {
  const result = await getRedirectResult(auth);
  if (result === null || GoogleAuthProvider.credentialFromResult(result) === null) {
    return null;
  }
  return result;
}
```

## Options / Props

| Namespaced | Modular |
| --- | --- |
| `firebase.initializeApp(config)` | `initializeApp(config)` |
| `firebase.auth()` | `getAuth(app)` |
| `auth.onAuthStateChanged(cb)` | `onAuthStateChanged(auth, cb)` |
| `auth.getRedirectResult()`: `UserCredential` with `user: null` | `getRedirectResult(auth)`: `null` |
| `firebase.firestore()` | `getFirestore(app)` |
| `db.collection("cities")` | `collection(db, "cities")` |
| `snapshot.exists` (property) | `snapshot.exists()` (**method**) |

## Notes

- **`if (snapshot.exists)` is always true in the modular API**, because it tests the method. Search for this pattern in the whole code.
- `firebase.initializeApp()` of `compat` initializes both APIs. The modular `initializeApp()` initializes only the modular API, so change it after all other code.
- Old and new code can be mixed, also inside one product, as long as the `compat` package is imported.
- For a page without a bundler, the `compat` CDN scripts still give you `window.firebase`. Use them only as an intermediate step.
- Corrected: the official page says that a future version "such as version 10 or version 11" removes the `compat` libraries. `firebase` 13.5.1 still has them, but they get no new features.
- Source: https://firebase.google.com/docs/web/modular-upgrade (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Module bundling](./module-bundling.md)
- [Understand Firebase for web](./learn-more.md)
