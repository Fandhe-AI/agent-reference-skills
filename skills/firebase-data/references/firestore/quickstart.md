---
source: https://firebase.google.com/docs/firestore/quickstart
---

# Cloud Firestore quickstart (web)

Create a database in the Firebase console (Databases & Storage > Firestore), pick a location and a starting mode, then use the modular web SDK.

## Signature / Usage

```bash
npm install firebase@13.5.1 --save
```

Initialize:

```js
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://support.google.com/firebase/answer/7015592
const firebaseConfig = {
    FIREBASE_CONFIGURATION
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);


// Initialize Cloud Firestore and get a reference to the service
const db = getFirestore(app);
```

Add documents (collections and documents are created on first write):

```js
import { collection, addDoc } from "firebase/firestore";

try {
  const docRef = await addDoc(collection(db, "users"), {
    first: "Ada",
    last: "Lovelace",
    born: 1815
  });
  console.log("Document written with ID: ", docRef.id);
} catch (e) {
  console.error("Error adding document: ", e);
}
```

```js
// Add a second document with a generated ID.
import { addDoc, collection } from "firebase/firestore";

try {
  const docRef = await addDoc(collection(db, "users"), {
    first: "Alan",
    middle: "Mathison",
    last: "Turing",
    born: 1912
  });

  console.log("Document written with ID: ", docRef.id);
} catch (e) {
  console.error("Error adding document: ", e);
}
```

Read them back:

```js
import { collection, getDocs } from "firebase/firestore";

const querySnapshot = await getDocs(collection(db, "users"));
querySnapshot.forEach((doc) => {
  console.log(doc.id, "=>", doc.data());
});
```

Starter rules, user-keyed access:

```
// Allow read/write access to a document keyed by the user's UID
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}
```

Production mode (deny all clients):

```
// Deny read/write access to all users under any conditions
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false;
    }
  }
}
```

## Options / Props

| Starting mode | Effect |
| --- | --- |
| Test mode | Mobile and web clients can read and write; anyone can read and overwrite your data |
| Production mode | Denies all mobile and web client access; authenticated application servers still have access |

## Notes

- Test mode leaves data open. Secure it before deploying, and use [App Check](https://firebase.google.com/docs/app-check) to limit access to your app clients.
- Server client libraries use IAM instead of Security Rules.
- The location cannot be chosen if the project's default Google Cloud resource location is already set.
- With multiple databases, deploy rules per database.
- Replace `FIREBASE_CONFIGURATION` with your app's `firebaseConfig`.
- The namespaced (compat) variants on the official page mix `firebase/compat/app` with `firebase/firestore` imports and are not included.
- A lightweight REST-only alternative is [Firestore Lite](./solutions-firestore-lite.md).
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. With version 2, a recursive wildcard also matches zero path items.
- Source: https://firebase.google.com/docs/firestore/quickstart (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Data model](./data-model.md)
- [Add and update data](./manage-data-add-data.md)
- [Security Rules basics](../rules/basics.md)
