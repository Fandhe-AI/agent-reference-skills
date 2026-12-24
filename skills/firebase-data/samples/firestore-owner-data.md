---
source: https://firebase.google.com/docs/firestore/query-data/listen
---

# Firestore: documents of the signed-in user

Each cart has an owner. The rules check the owner, and the query asks only for documents that the rules allow.

Adapted (not in the official docs): combines the `carts` rules of the rules guide with the official `addDoc()` and `onSnapshot()` examples. The rules also prevent a change of the owner.

`firestore.rules`:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /carts/{cartID} {
      allow create: if request.auth != null && request.auth.uid == request.resource.data.ownerUID;
      allow read, delete: if request.auth != null && request.auth.uid == resource.data.ownerUID;
      allow update: if request.auth != null && request.auth.uid == resource.data.ownerUID
                    && request.resource.data.ownerUID == resource.data.ownerUID;
    }
  }
}
```

App:

```js
import { initializeApp } from "firebase/app";
import { getAuth, onAuthStateChanged } from "firebase/auth";
import {
  addDoc, collection, getFirestore, onSnapshot, query, serverTimestamp, where
} from "firebase/firestore";

// TODO: Replace the following with your app's Firebase project configuration
const firebaseConfig = {
  // ...
};

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

export function addCart(uid, item) {
  return addDoc(collection(db, "carts"), {
    ownerUID: uid,
    item,
    createdAt: serverTimestamp()
  });
}

let unsubscribe = () => {};

onAuthStateChanged(getAuth(app), (user) => {
  unsubscribe(); // stop listening for the previous user
  unsubscribe = () => {};
  if (!user) return;

  // Rules are not filters: the query itself must ask for the user's documents only.
  const q = query(collection(db, "carts"), where("ownerUID", "==", user.uid));
  unsubscribe = onSnapshot(q, (snapshot) => {
    snapshot.forEach((doc) => console.log(doc.id, doc.data()));
  }, (error) => {
    console.error("Listener stopped:", error.code);
  });
});
```

## Notes

- Without the `where()` clause, the query is rejected, even if every document in the collection belongs to the user.
- `createdAt` is `null` in the first local snapshot, until the server has set it.
- Source: https://firebase.google.com/docs/firestore/manage-data/add-data (addDoc and serverTimestamp, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/manage-deploy (carts rules, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/query-data/listen (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Listen for realtime updates](../references/firestore/query-data-listen.md)
- [Rules and Authentication](../references/rules/rules-and-auth.md)
- [Test these rules](./rules-unit-test.md)
