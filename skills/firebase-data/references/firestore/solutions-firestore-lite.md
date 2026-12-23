---
source: https://firebase.google.com/docs/firestore/solutions/firestore-lite
---

# Firestore Lite

A standalone REST-only web SDK for single document fetches, queries and updates, much smaller than the full SDK. It is available through npm.

## Signature / Usage

```js
import { initializeApp } from "firebase/app";
import {
   getFirestore,
   getDoc,
   updateDoc
} from 'firebase/firestore/lite';
```

Adapted (not in the official docs): the import path `@firebase/firestore/lite` is changed to `firebase/firestore/lite`.

```js
import {
 getFirestore,
 getDoc,
 updateDoc,
 doc
} from 'firebase/firestore/lite';

const firestore = getFirestore(app);
const docRef = doc(firestore, 'collection/doc');
const docSnap = await getDoc(docRef);
await updateDoc(docRef, "field", 'value');
```

## Options / Props

| Omitted from Lite | Detail |
| --- | --- |
| Snapshot listeners | `onSnapshot`, `DocumentChange`, `SnapshotListenerOptions`, `SnapshotMetadata`, `SnapshotOptions`, `Unsubscribe` |
| Persistence helpers | `enableIndexedDbPersistence`, `enableMultiTabIndexedDbPersistence`, `clearIndexedDbPersistence` |
| Bundles | `loadBundle`, `LoadBundleTask`, `LoadBundleTaskProgress` |

## Notes

- Lite also omits latency compensation, offline caching and query resumption.
- Use it when the app needs no live updates, is connected, and bundle size matters.
- Adapted: the second official example imports from `@firebase/firestore/lite`; applications import `firebase/firestore/lite`, as the first example does.
- The official page spells one helper `enableIndexedDBPersistence`; the exported name is `enableIndexedDbPersistence`.
- Source: https://firebase.google.com/docs/firestore/solutions/firestore-lite (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Offline data](./manage-data-enable-offline.md)
- [Client libraries](./client-libraries.md)
