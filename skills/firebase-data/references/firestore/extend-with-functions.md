---
source: https://firebase.google.com/docs/firestore/extend-with-functions
---

# Cloud Functions triggers (1st gen)

Run Node.js code on Firestore changes. 2nd gen supports the same with more features; prefer [the 2nd gen guide](./extend-with-functions-2nd-gen.md) for new work.

## Signature / Usage

Adapted (not in the official docs): `require('firebase-functions')` is changed to `require('firebase-functions/v1')`.

```javascript
const functions = require('firebase-functions/v1');

exports.myFunction = functions.firestore
  .document('my-collection/{docId}')
  .onWrite((change, context) => { /* ... */ });
```

Wildcard path (values arrive in `context.params`):

```javascript
// Listen for changes in all documents in the 'users' collection
exports.useWildcard = functions.firestore
    .document('users/{userId}')
    .onWrite((change, context) => {
      // If we set `/users/marie` to {name: "Marie"} then
      // context.params.userId == "marie"
      // ... and ...
      // change.after.data() == {name: "Marie"}
    });
```

Create trigger:

```javascript
exports.createUser = functions.firestore
    .document('users/{userId}')
    .onCreate((snap, context) => {
      // Get an object representing the document
      // e.g. {'name': 'Marie', 'age': 66}
      const newValue = snap.data();

      // access a particular field as you would any JS property
      const name = newValue.name;

      // perform desired operations ...
    });
```

Update trigger:

```javascript
exports.updateUser = functions.firestore
    .document('users/{userId}')
    .onUpdate((change, context) => {
      // Get an object representing the document
      // e.g. {'name': 'Marie', 'age': 66}
      const newValue = change.after.data();

      // ...or the previous value before this update
      const previousValue = change.before.data();

      // access a particular field as you would any JS property
      const name = newValue.name;

      // perform desired operations ...
    });
```

Delete trigger:

```javascript
exports.deleteUser = functions.firestore
    .document('users/{userID}')
    .onDelete((snap, context) => {
      // Get an object representing the document prior to deletion
      // e.g. {'name': 'Marie', 'age': 66}
      const deletedValue = snap.data();

      // perform desired operations ...
    });
```

Write back to the triggering document, guarding against loops:

```javascript
// Listen for updates to any `user` document.
exports.countNameChanges = functions.firestore
    .document('users/{userId}')
    .onUpdate((change, context) => {
      // Retrieve the current and previous value
      const data = change.after.data();
      const previousData = change.before.data();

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
      return change.after.ref.set({
        name_change_count: count + 1
      }, {merge: true});
    });
```

## Options / Props

| Trigger | Fires when |
| --- | --- |
| `onCreate` | A document is written for the first time |
| `onUpdate` | An existing document has a value changed |
| `onDelete` | A document with data is deleted |
| `onWrite` | Any of the above |

## Notes

- Adapted: in `firebase-functions` 7.4.1 the package root exports the v2 API; `functions.firestore.document()` is exported by `firebase-functions/v1`.
- Events fire only on document changes; a no-op write produces no update or write event. Triggers cannot target fields. Paths must not end with a slash and must point to a document (`users/{userId}/{messageCollectionId}` is invalid).
- `change.before.data()` / `change.after.data()` give the state before / after; `snap.data()` or `snap.get()` access fields.
- **Writing to the triggering document risks an infinite loop**; exit early when nothing needs changing.
- Events are delivered **at least once** and ordering is not guaranteed; make functions idempotent.
- Reads and writes in functions are **not** controlled by Security Rules.
- The official text lists `remove()` as a `DocumentReference` method; the Admin SDK `DocumentReference` types define `delete()`, not `remove()`.
- 1st gen needs an existing `(default)` database in Native mode (no named databases, no Datastore mode). The trigger and function must be in the same project; one trigger covers one database. Deleting a database does not delete its triggers.
- Oversized events may not be delivered (logged in platform logs); migrate to 2nd gen or reduce the document size.
- For Cloud Run functions themselves, see the `gcp-run` skill.
- Source: https://firebase.google.com/docs/firestore/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [2nd gen triggers](./extend-with-functions-2nd-gen.md)
