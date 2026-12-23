---
source: https://firebase.google.com/docs/firestore/extend-with-functions-2nd-gen
---

# Cloud Functions triggers (2nd gen)

2nd gen is built on Cloud Run and Eventarc and offers more control over performance and runtime.

## Signature / Usage

```javascript
const {
  onDocumentWritten,
  onDocumentCreated,
  onDocumentUpdated,
  onDocumentDeleted,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.myfunction = onDocumentWritten("my-collection/{docId}", (event) => {
   /* ... */
});
```

Wildcards (values arrive in `event.params`):

```javascript
const {
  onDocumentWritten,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.myfunction = onDocumentWritten("users/{userId}/{messageCollectionId}/{messageId}", (event) => {
    // If we set `/users/marie/incoming_messages/134` to {body: "Hello"} then
    // event.params.userId == "marie";
    // event.params.messageCollectionId == "incoming_messages";
    // event.params.messageId == "134";
    // ... and ...
    // event.data.after.data() == {body: "Hello"}
});
```

Create:

```javascript
const {
  onDocumentCreated,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.createuser = onDocumentCreated("users/{userId}", (event) => {
    // Get an object representing the document
    // e.g. {'name': 'Marie', 'age': 66}
    const snapshot = event.data;
    if (!snapshot) {
        console.log("No data associated with the event");
        return;
    }
    const data = snapshot.data();

    // access a particular field as you would any JS property
    const name = data.name;

    // perform more operations ...
});
```

Update:

```javascript
const {
  onDocumentUpdated,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.updateuser = onDocumentUpdated("users/{userId}", (event) => {
    // Get an object representing the document
    // e.g. {'name': 'Marie', 'age': 66}
    const newValue = event.data.after.data();

    // access a particular field as you would any JS property
    const name = newValue.name;

    // perform more operations ...
});
```

Delete:

```javascript
const {
  onDocumentDeleted,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.deleteuser = onDocumentDeleted("users/{userId}", (event) => {
    // Get an object representing the document
    // e.g. {'name': 'Marie', 'age': 66}
    const snap =  event.data;
    const data =  snap.data();

    // perform more operations ...
});
```

Read fields:

Adapted (not in the official docs): `event.data.after.data.get(...)` is changed to `event.data.after.get(...)`.

```javascript
// Fetch data using standard accessors
const age = event.data.after.data().age;
const name = event.data.after.data()['name'];

// Fetch data using built in accessor
const experience = event.data.after.get('experience');
```

Write back to the triggering document, guarding against loops:

```javascript
const {onDocumentUpdated} = require('firebase-functions/v2/firestore');

exports.countnamechanges = onDocumentUpdated('users/{userId}', (event) => {
  // Retrieve the current and previous value
  const data = event.data.after.data();
  const previousData = event.data.before.data();

  // We'll only update if the name has changed.
  // This is crucial to prevent infinite loops.
  if (data.name == previousData.name) {
    return null;
  }

  // Retrieve the current count of name changes
  let count = data.name_change_count;
  if (!count) {
    count = 0;
  }

  // Then return a promise of a set operation to update the count
  return event.data.after.ref.set({
    name_change_count: count + 1
  }, {merge: true});

});
```

Authentication context:

Adapted (not in the official docs): the official example is trimmed to reading `authType` and `authId`.

```javascript
const {onDocumentWrittenWithAuthContext} = require('firebase-functions/v2/firestore');

exports.syncUser = onDocumentWrittenWithAuthContext("users/{userId}", (event) => {
    const snapshot = event.data.after;
    if (!snapshot) {
        console.log("No data associated with the event");
        return;
    }
    const data = snapshot.data();

    // retrieve auth context from event
    const { authType, authId } = event;
});
```

Use the Admin SDK for other documents:

Adapted (not in the official docs): the first block is an excerpt of the official one; its two `writetofirestore` definitions are not part of it.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getFirestore, Timestamp, FieldValue } = require('firebase-admin/firestore');

initializeApp();
const db = getFirestore();
```

Adapted (not in the official docs): `return` is added before the write to `some/otherdoc`.

```javascript
  exports.writetofirestore = onDocumentWritten('users/{userId}', (event) => {
    return db.doc('some/otherdoc').set({
      // Update otherdoc
    });
  });
```

## Options / Props

| Trigger (from `firebase-functions/v2/firestore`) | Fires when |
| --- | --- |
| `onDocumentCreated` | A document is written for the first time |
| `onDocumentUpdated` | An existing document has a value changed |
| `onDocumentDeleted` | A document is deleted |
| `onDocumentWritten` | Any of the above |
| `...WithAuthContext` variants | Same, plus `authType` and `authId` about the principal |

## Notes

- Adapted: `data` on a `DocumentSnapshot` is a method, so `after.data.get(...)` fails; `after.get(fieldPath)` is the accessor.
- Adapted: the Admin SDK write example returns the promise from `set()`. A function keeps running until the returned promise settles; without `return` the write may not complete. See https://firebase.google.com/docs/functions/terminate-functions.
- Adapted: of the two `writetofirestore` definitions in the official block, the `"some/doc"` one (`set({ ... })`) is omitted and the `'users/{userId}'` one is shown separately.
- Adapted: the authentication context example is trimmed. The official code writes through `data.after.ref` (where `data` is the plain object from `snapshot.data()`) and uses the optional `authId` without a check.
- `event.data.before` / `event.data.after` give the state before / after. A path must point to a document; a wildcard does not fire for changes in subcollections.
- **Writing to the triggering document risks an infinite loop**; exit early when nothing changes.
- `authId` is optional in the `firebase-functions` 7.4.1 types. The official example derives a `verified` flag from it for `unauthenticated` / `unknown` principals by email domain; do not use such a check for authorization decisions.
- The official text lists `remove()` among the document reference methods; the Admin SDK `DocumentReference` types define `delete()`, not `remove()`.
- Events are delivered **at least once** and ordering is not guaranteed; make functions idempotent. Reads and writes in functions are **not** controlled by Security Rules.
- One trigger covers one database; deleting a database does not delete its triggers. The function and trigger must be in the same project. 1st gen (not 2nd gen) requires a `(default)` Native mode database and does not support Datastore mode.
- For Cloud Run functions themselves, see the `gcp-run` skill.
- Source: https://firebase.google.com/docs/firestore/extend-with-functions-2nd-gen (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [1st gen triggers](./extend-with-functions.md)
- [Distributed counters](./solutions-counters.md)
