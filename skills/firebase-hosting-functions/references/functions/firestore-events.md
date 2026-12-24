---
source: https://firebase.google.com/docs/functions/firestore-events
---

# Cloud Firestore triggers

Run code when Cloud Firestore documents are created, updated, deleted, or written, without changing client code.

## Signature / Usage
### Define a trigger
To define a Cloud Firestore trigger, specify a document path and an event type:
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
### Single document and wildcards
If you want to trigger an event for *any* change to a specific document then you can use the following function.
```javascript
const {
  onDocumentWritten,
  Change,
  FirestoreEvent
} = require('firebase-functions/v2/firestore');

exports.myfunction = onDocumentWritten("users/marie", (event) => {
  // Your code here
});
```
If you want to attach a trigger to a group of documents, such as any document in a certain collection, then use a `{wildcard}` in place of the document ID.

Wildcard matches are extracted from the document path and stored into `event.params`. You may define as many wildcards as you like to substitute explicit collection or document IDs, for example `users/{userId}`.

If a document in `users` has subcollections and a field in one of those subcollections' documents is changed, the `userId` wildcard is *not* triggered.

Your trigger must *always* point to a document, even if you're using a wildcard. For example, `users/{userId}/{messageCollectionId}` is not valid because `{messageCollectionId}` is a collection. However, `users/{userId}/{messageCollectionId}/{messageId}` *is* valid because `{messageId}` will always point to a document.
### Create events
You can trigger a function to fire any time a new document is created in a collection. This example function triggers every time a new user profile is added:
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
Update events use `onDocumentUpdated`, delete events use `onDocumentDeleted`, where `event.data` is the deleted snapshot; all changes use `onDocumentWritten`, where `event.data.before` and `event.data.after` hold the previous and current state.
### Read data
When a function is triggered, you might want to get data from a document that was updated, or get the data prior to update. You can get the prior data by using `event.data.before`, which contains the document snapshot before the update. Similarly, `event.data.after` contains the document snapshot state after the update.

Adapted (not in the official docs): `event.data.after.data.get()` is not a function; `get()` is called on the snapshot.
```javascript
// Fetch data using standard accessors
const age = event.data.after.data().age;
const name = event.data.after.data()['name'];

// Fetch data using built in accessor
const experience = event.data.after.get('experience');
```
### Write data
Each function invocation is associated with a specific document in your Cloud Firestore database. You can access that document in the snapshot returned to your function.

The document reference includes methods like `update()`, `set()`, and `delete()` so you can modify the document that triggered the function.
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
> [!WARNING]
> **Warning:** Any time you write to the same document that triggered a function, you are at risk of creating an infinite loop. Use caution and ensure that you safely exit the function when no change is needed.
### Data outside the trigger event
Cloud Functions execute in a trusted environment. They are authorized as a service account on your project, and you can perform reads and writes using the [Firebase Admin SDK](https://firebase.google.com/docs/reference/admin):

Adapted (not in the official docs): the first function (same export name, `{ ... }` placeholder) is removed, and `return` is added.
```javascript
const { initializeApp } = require('firebase-admin/app');
const { getFirestore, Timestamp, FieldValue } = require('firebase-admin/firestore');

initializeApp();
const db = getFirestore();

exports.writetofirestore = onDocumentWritten('users/{userId}', (event) => {
    return db.doc('some/otherdoc').set({
      // Update otherdoc
    });
  });
```
> **Note:** Reads and writes performed in Cloud Functions are not controlled by your security rules, they can access any part of your database.
### Authentication context
If you use one of the of the following event types, you can access user authentication information about the principal that triggered the event. This information is in addition to the information returned in the base event.

- `onDocumentCreatedWithAuthContext`
- `onDocumentWrittenWithAuthContext`
- `onDocumentDeletedWithAuthContext`
- `onDocumentUpdatedWithAuthContext`

The `WithAuthContext` variants add `event.authType` and `event.authId` to the event.
### Limitations
- Cloud Functions (1st gen) prerequisites an existing "(default)" database in Firestore native mode. It does not support Cloud Firestore named databases or Datastore mode. Please use Cloud Functions (2nd gen) to configure events in such cases.
- Cross project setup with Cloud Functions and Cloud Firestore trigger is a limitation. To setup Cloud Firestore trigger Cloud Functions must be in the same project.
- Ordering is not guaranteed. Rapid changes can trigger function invocations in an unexpected order.
- Events are delivered at least once, but a single event may result in multiple function invocations. Avoid depending on exactly-once mechanics, and write [idempotent functions](https://cloud.google.com/blog/products/serverless/cloud-functions-pro-tips-building-idempotent-functions).
- [Cloud Firestore in Datastore mode](https://docs.cloud.google.com/datastore/docs/firestore-or-datastore) requires Cloud Functions (2nd gen). Cloud Functions (1st gen) does not support Datastore mode.
- A trigger is associated with a single database. You cannot create a trigger that matches multiple databases.
- Deleting a database does not automatically delete any triggers for that database. The trigger stops delivering events but continues to exist until you [delete the trigger](https://cloud.google.com/eventarc/docs/managing-triggers#trigger-delete).
- If a matched event exceeds the [maximum request size](https://cloud.google.com/functions/quotas#resource_limits), the event might not be delivered to Cloud Functions (1st gen).
  - Events not delivered because of request size are logged in [platform logs](https://cloud.google.com/logging/docs/api/platform-logs) and count towards the log usage for the project.

## Options / Props
### Event types
| Event Type | Trigger |
|---|---|
| `onDocumentCreated` | Triggered when a document is written to for the first time. |
| `onDocumentUpdated` | Triggered when a document already exists and has any value changed. |
| `onDocumentDeleted` | Triggered when a document is deleted. |
| `onDocumentWritten` | Triggered when `onDocumentCreated`, `onDocumentUpdated` or `onDocumentDeleted` is triggered. |
| `onDocumentCreatedWithAuthContext` | `onDocumentCreated` with additional authentication information |
| `onDocumentWrittenWithAuthContext` | `onDocumentWritten` with additional authentication information |
| `onDocumentDeletedWithAuthContext` | `onDocumentDeleted` with additional authentication information |
| `onDocumentUpdatedWithAuthContext` | `onDocumentUpdated` with additional authentication information |

## Notes
- Corrected: the text says the document reference has `remove()`; the Admin SDK `DocumentReference` method is `delete()`.
- Omitted: the wildcard trigger samples, and the authentication-context sample, which uses an undefined `data.after.ref` and treats unknown or unauthenticated callers whose `authId` ends with `@example.com` as verified admins. In `firebase-functions` 7.4.1, `authType` is one of `service_account`, `api_key`, `system`, `unauthenticated`, or `unknown`.
- The samples that import `Change` and `FirestoreEvent` with `require` use them as TypeScript types only.
- Corrected: the official write-back sample does not return the `set()` promise, so the function can end before the write completes; `return` is added.
- Server-side Firestore administration is covered by the `gcp-databases-nosql` skill.
- Adapted: `get()` is called on the `after` snapshot, and the duplicate placeholder write-back function is removed.
- The last sample also needs `onDocumentWritten` from `firebase-functions/v2/firestore`.
- The `countnamechanges` sample reads and writes the count without a transaction, so concurrent or repeated events can produce a wrong count. Use `FieldValue.increment()` or a transaction, and make the function idempotent.
- Source: https://firebase.google.com/docs/functions/firestore-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Retry asynchronous functions](./retries.md)
- [Sync, async, and promises](./terminate-functions.md)
- [Auth blocking triggers](./auth-blocking-events.md)
- [Unit testing of Cloud Functions](./unit-testing.md)
