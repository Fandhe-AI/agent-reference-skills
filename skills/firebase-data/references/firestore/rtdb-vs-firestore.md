---
source: https://firebase.google.com/docs/firestore/rtdb-vs-firestore
---

# Choose between Cloud Firestore and Realtime Database

Firebase recommends Cloud Firestore for new customers. Realtime Database suits simple data models with simple lookups and low-latency synchronization.

## Signature / Usage

Both can be used in one app. The presence solution syncs a Realtime Database status into Cloud Firestore with a Cloud Function:

Snippet taken from https://firebase.google.com/docs/firestore/solutions/presence

```js
const functions = require("firebase-functions/v1");
const {initializeApp} = require("firebase-admin/app");
const {getFirestore} = require("firebase-admin/firestore");
initializeApp();

// Since this code will be running in the Cloud Functions environment
// we call initialize Firestore without any arguments because it
// detects authentication from the environment.
const firestore = getFirestore();

// Create a new function which is triggered on changes to /status/{uid}
// Note: This is a Realtime Database trigger, *not* Firestore.
exports.onUserStatusChanged = functions.database
  .ref("/status/{uid}")
  .onUpdate(async (change, context) => {
    // Get the data written to Realtime Database
    const eventStatus = change.after.val();

    // Then use other event data to create a reference to the
    // corresponding Firestore document.
    const userStatusFirestoreRef = firestore.doc(
      `status/${context.params.uid}`,
    );

    // It is likely that the Realtime Database change that triggered
    // this event has already been overwritten by a fast change in
    // online / offline status, so we'll re-read the current data
    // and compare the timestamps.
    const statusSnapshot = await change.after.ref.once("value");
    const status = statusSnapshot.val();
    functions.logger.log(status, eventStatus);
    // If the current timestamp for this data is newer than
    // the data that triggered this event, we exit this function.
    if (status.last_changed > eventStatus.last_changed) {
      return null;
    }

    // Otherwise, we convert the last_changed field to a Date
    eventStatus.last_changed = new Date(eventStatus.last_changed);

    // ... and write it to Firestore.
    return userStatusFirestoreRef.set(eventStatus);
  });
```

## Options / Props

| Aspect | Cloud Firestore | Realtime Database |
| --- | --- | --- |
| Data model | Documents in collections; subcollections | One large JSON tree |
| Offline support | Apple, Android, web | Apple, Android |
| Presence | Not native (sync through Cloud Functions) | Supported |
| Queries | Indexed, compound filtering and sorting, shallow, whole documents | Deep, filter or sort on one property, always whole subtree |
| Writes | Set, update, array and numeric operators; transactions across the database | Set and update; transactions on one data subtree |
| Location | Regional and multi-region, typically within 30 ms | Regional, typically within 10 ms |
| Typical uptime | 99.999% | 99.95% |
| Scaling | Automatic; no limits on concurrent connections or database write rate | About 200,000 connections and 1,000 writes/second per database, then shard |
| Security | Non-cascading rules that combine authorization and validation; IAM for server SDKs; rules constrain queries | Cascading read/write rules, separate `validate` |
| Pricing | Mainly per operation, plus storage and bandwidth | Bandwidth and storage only, at a higher rate |

## Notes

- Cloud Firestore still has limits on write rates to individual documents or indexes.
- A Cloud Firestore query fails entirely if it could return documents the user cannot read.
- Realtime Database query performance degrades as the data grows.
- Source: https://firebase.google.com/docs/firestore/solutions/presence (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rtdb-vs-firestore (the Realtime Database edition of this page, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/rtdb-vs-firestore (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Presence](./solutions-presence.md)
- [Data model](./data-model.md)
- [Realtime Database](../database/overview.md)
