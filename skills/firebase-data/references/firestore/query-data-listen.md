---
source: https://firebase.google.com/docs/firestore/query-data/listen
---

# Listen for realtime updates

`onSnapshot()` delivers the current contents immediately and again on every change.

## Signature / Usage

Listen to a document:

```javascript
import { doc, onSnapshot } from "firebase/firestore";

const unsub = onSnapshot(doc(db, "cities", "SF"), (doc) => {
    console.log("Current data: ", doc.data());
});
```

```javascript
const doc = db.collection('cities').doc('SF');

const observer = doc.onSnapshot(docSnapshot => {
  console.log(`Received doc snapshot: ${docSnapshot}`);
  // ...
}, err => {
  console.log(`Encountered error: ${err}`);
});
```

Tell local (not yet written) changes from server changes:

```javascript
import { doc, onSnapshot } from "firebase/firestore";

const unsub = onSnapshot(doc(db, "cities", "SF"), (doc) => {
  const source = doc.metadata.hasPendingWrites ? "Local" : "Server";
  console.log(source, " data: ", doc.data());
});
```

Receive metadata-only changes too:

```javascript
import { doc, onSnapshot } from "firebase/firestore";

const unsub = onSnapshot(
  doc(db, "cities", "SF"),
  { includeMetadataChanges: true },
  (doc) => {
    // ...
  });
```

Listen only to the local cache:

Adapted (not in the official docs): the callback body `{//...}` is changed to `{ /* ... */ }`, because `//` comments out the closing brace.

```javascript
const unsubscribe = onSnapshot(
   doc(db, "cities", "SF"),
    {
      includeMetadataChanges: true,
      source:'cache'
     },
    (documentSnapshot) => { /* ... */ }
  );
```

Listen to a query:

```javascript
import { collection, query, where, onSnapshot } from "firebase/firestore";

const q = query(collection(db, "cities"), where("state", "==", "CA"));
const unsubscribe = onSnapshot(q, (querySnapshot) => {
  const cities = [];
  querySnapshot.forEach((doc) => {
      cities.push(doc.data().name);
  });
  console.log("Current cities in CA: ", cities.join(", "));
});
```

View changes between snapshots:

```javascript
import { collection, query, where, onSnapshot } from "firebase/firestore";

const q = query(collection(db, "cities"), where("state", "==", "CA"));
const unsubscribe = onSnapshot(q, (snapshot) => {
  snapshot.docChanges().forEach((change) => {
    if (change.type === "added") {
        console.log("New city: ", change.doc.data());
    }
    if (change.type === "modified") {
        console.log("Modified city: ", change.doc.data());
    }
    if (change.type === "removed") {
        console.log("Removed city: ", change.doc.data());
    }
  });
});
```

Detach a listener:

```javascript
import { collection, onSnapshot } from "firebase/firestore";

const unsubscribe = onSnapshot(collection(db, "cities"), () => {
  // Respond to data
  // ...
});

// Later ...

// Stop listening to changes
unsubscribe();
```

Handle errors:

```javascript
import { collection, onSnapshot } from "firebase/firestore";

const unsubscribe = onSnapshot(
  collection(db, "cities"),
  (snapshot) => {
    // ...
  },
  (error) => {
    // ...
  });
```

```javascript
db.collection('cities')
  .onSnapshot((snapshot) => {
    //...
  }, (error) => {
    //...
  });
```

## Options / Props

| Item | Behavior |
| --- | --- |
| `metadata.hasPendingWrites` | Document has local changes not yet written to the backend |
| `includeMetadataChanges` | Also fire on metadata-only changes (default: not notified) |
| `source: 'cache'` | Listen only to the local cache, avoiding follow-up server fetches and their cost |
| `docChanges()` types | `added`, `modified`, `removed` |

## Notes

- Adapted: the official local-cache listener example does not parse as published (the line comment swallows the closing brace).
- Local writes invoke listeners immediately ("latency compensation"), before the data reaches the backend. To learn when a write completes, use the write's `Promise`.
- The first query snapshot contains `added` events for all matching documents; it may be served from the local cache first and then updated from the server.
- After an error the listener receives no more events and need not be detached.
- Detach listeners when no longer needed to stop bandwidth use.
- Realtime updates must be enabled on the database: enabled by default for Standard edition in Native mode, disabled by default for Enterprise edition. Pipeline operations and the PHP library do not support listeners.
- Listener billing depends on the database edition; see [pricing](./pricing.md).
- Source: https://firebase.google.com/docs/firestore/query-data/listen (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get data](./query-data-get-data.md)
- [Offline data](./manage-data-enable-offline.md)
