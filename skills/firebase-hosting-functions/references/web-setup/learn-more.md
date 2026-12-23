---
source: https://firebase.google.com/docs/web/learn-more
---

# Understand Firebase for web

API styles, ways to add the SDK, the configuration object, and several projects in one app.

## Signature / Usage

### Modular API

Code is organized around functions, and the service is the first argument:

```javascript
import { getAuth, onAuthStateChanged } from "firebase/auth";

const auth = getAuth(firebaseApp);
onAuthStateChanged(auth, user => {
  // Check for user status
});
```

### Configuration object

Corrected: the official example has backticks inside the value of `storageBucket`. They are removed here.

```javascript
var firebaseConfig = {
  apiKey: "API_KEY",
  authDomain: "PROJECT_ID.firebaseapp.com",
  // The value of `databaseURL` depends on the location of the database
  databaseURL: "https://DATABASE_NAME.firebaseio.com",
  projectId: "PROJECT_ID",
  // The value of `storageBucket` depends on when you provisioned your default bucket (learn more)
  storageBucket: "PROJECT_ID.firebasestorage.app",
  messagingSenderId: "SENDER_ID",
  appId: "APP_ID",
  // For Firebase JavaScript SDK v7.20.0 and later, `measurementId` is an optional field
  measurementId: "G-MEASUREMENT_ID",
};
```

### Several projects in one app

Corrected: the official comment says that `otherProject.name` is `"otherProject"`. It is the name that you pass, `"other"`.

```javascript
import { initializeApp, getApp } from "firebase/app";
import { getStorage } from "firebase/storage";
import { getFirestore } from "firebase/firestore";

// Initialize Firebase with a default Firebase project
initializeApp(firebaseConfig);

// Initialize Firebase with a second Firebase project
const otherProject = initializeApp(otherProjectFirebaseConfig, "other");

console.log(getApp().name);  // "[DEFAULT]"
console.log(otherProject.name);    // "other"

// Use the shorthand notation to access the default project's Firebase services
const defaultStorage = getStorage();
const defaultFirestore = getFirestore();

// Use the otherProject variable to access the second project's Firebase services
const otherStorage = getStorage(otherProject);
const otherFirestore = getFirestore(otherProject);
```

### Local web server

Some parts of the SDK need a page from a server instead of a local file. After `firebase init`, run in the project directory:

```bash
firebase serve
```

## Options / Props

### npm or CDN

| | npm with a bundler | CDN |
| --- | --- | --- |
| Size | Unused code is removed | Whole library of each product |
| Build tool | Required | Not required |
| Server-side rendering | Yes | No |
| Use for | Production apps | Small pages, first tries |

### Fields of the configuration object

| Field | Required | Details |
| --- | --- | --- |
| `apiKey`, `projectId`, `appId` | Yes | Do not edit them. Wrong values cause serious problems for users |
| `authDomain` | For sign-in with a popup or redirect | Can be [changed for redirects](https://firebase.google.com/docs/auth/web/redirect-best-practices#update-authdomain) |
| `databaseURL` | For Realtime Database | Appears after you create the database; get the object again |
| `storageBucket` | For Cloud Storage | `*.firebasestorage.app`, or `*.appspot.com` for older default buckets |
| `messagingSenderId` | For Cloud Messaging | Project number |
| `measurementId` | For Analytics | Appears after you enable Analytics; get the object again |

## Notes

- The *namespaced* API (`firebase.auth()`) gets no new features. Its libraries are in `firebase/compat/*`. [Upgrade](./modular-upgrade.md) old code.
- The package selects the browser or Node.js bundle. If the wrong one is loaded, check the entry point settings of your bundler (`main`, `browser`, `module`).
- Each project has its own configuration and authentication state.
- Reserved Hosting URLs (`/__/firebase/...`) are meant for old workflows. Do not use them in new apps.
- Source: https://firebase.google.com/docs/web/learn-more (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Setup](./setup.md)
- [Alternative ways to add the SDK](./alt-setup.md)
- [Multiple projects](../projects/multiprojects.md)
- [API keys](../projects/api-keys.md)
