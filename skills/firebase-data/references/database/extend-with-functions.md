---
source: https://firebase.google.com/docs/database/extend-with-functions
---

# Trigger Cloud Functions (2nd gen)

Run server code when data at a path is created, updated or deleted.

## Signature / Usage

```js
// The Cloud Functions for Firebase SDK to setup triggers and logging.
const {onRequest} = require("firebase-functions/https");
const {onValueCreated} = require("firebase-functions/database");
const {logger} = require("firebase-functions");

// The Firebase Admin SDK to access the Firebase Realtime Database.
const admin = require("firebase-admin");
admin.initializeApp();
```

```js
// Listens for new messages added to /messages/:pushId/original and creates an
// uppercase version of the message to /messages/:pushId/uppercase
// for all databases in 'us-central1'
exports.makeuppercase = onValueCreated(
  "/messages/{pushId}/original",
  (event) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = event.data.val();
    logger.log("Uppercasing", event.params.pushId, original);
    const uppercase = original.toUpperCase();
    // You must return a Promise when performing
    // asynchronous tasks inside a function, such as
    // writing to the Firebase Realtime Database.
    // Setting an "uppercase" sibling in the
    // Realtime Database returns a Promise.
    return event.data.ref.parent.child("uppercase").set(uppercase);
  },
);
```

### Instance and path

Adapted (not in the official docs): the functions are exported, the `require` line is added, and the capture pattern `*@gmail.com` is replaced with `*-us`.

```js
const {onValueWritten} = require("firebase-functions/database");

// All Realtime Database instances at path "/user/{uid}"
// There must be at least one Realtime Database present.
exports.onWrittenFunctionDefault = onValueWritten("/user/{uid}", (event) => {
  // ...
});

// Instance named "my-app-db-2", at path "/user/{uid}".
// The "my-app-db-2" instance must exist in this region.
exports.onWrittenFunctionInstance = onValueWritten(
  {
    ref: "/user/{uid}",
    instance: "my-app-db-2"
  },
  (event) => {
    // ...
  }
);

// Instance with "my-app-db-" prefix, at path "/user/{uid}", where uid ends with -us.
// There must be at least one Realtime Database with "my-app-db-*" prefix in this region.
exports.onWrittenFunctionPattern = onValueWritten(
  {
    ref: "/user/{uid=*-us}",
    instance: "my-app-db-*"
  },
  (event) => {
    // ...
  }
);
```

### Previous value

Adapted (not in the official docs): the missing `.` in `exports.makeUppercase` is added.

```js
exports.makeUppercase = onValueWritten("/messages/{pushId}/original", (event) => {
  // Only edit data when it is first created.
  if (event.data.before.exists()) {
    return null;
  }
  // Exit when the data is deleted.
  if (!event.data.after.exists()) {
    return null;
  }
  // Grab the current value of what was written to the Realtime Database.
  const original = event.data.after.val();
  console.log('Uppercasing', event.params.pushId, original);
  const uppercase = original.toUpperCase();
  // You must return a Promise when performing asynchronous tasks inside a Functions such as
  // writing to the Firebase Realtime Database.
  // Setting an "uppercase" sibling in the Realtime Database returns a Promise.
  return event.data.after.ref.parent.child('uppercase').set(uppercase);
});
```

### Who made the change

Adapted (not in the official docs): the handler returns early when the data was deleted.

```js
// The Cloud Functions for Firebase SDK to setup triggers and logging.
const {onValueWritten} = require("firebase-functions/v2/database");
const {logger} = require("firebase-functions");
const admin = require("firebase-admin");

admin.initializeApp();

exports.dbtrigger = onValueWritten("/messages/{pushId}/original", async (event) => {
  // Exit when the data is deleted.
  if (!event.data.after.exists()) {
    return null;
  }

  // 1. Check whether authtype is admin. If it is, skip this operation.
  if (event.authType === "admin") {
    logger.log("Modification by admin detected. Skipping uppercase conversion.");
    return null;
  }

  // 2. Retrieve the userID of the sender (assumed sibling node 'senderId')
  const snapshot = await event.data.after.ref.parent.child("senderId").get();
  const senderId = snapshot.val();

  // 3. Check if userID of sender of message = event.authid
  if (senderId !== event.authId) {
    logger.error(`Unauthorized write: senderId (${senderId}) does not match authId (${event.authId})`);
    return null;
  }

  // Grab the value that was written to the Realtime Database.
  const original = event.data.after.val();
  logger.log("Uppercasing", event.params.pushId, original);
  const uppercase = original.toUpperCase();

  // Return the promise to set the "uppercase" sibling node.
  return event.data.after.ref.parent.child("uppercase").set(uppercase);
});
```

## Options / Props

| Handler | Fires when | `event.data` |
| --- | --- | --- |
| `onValueWritten()` | Data is created, updated or deleted | `Change` with `before` and `after` |
| `onValueCreated()` | Data is created | Snapshot of the new data |
| `onValueUpdated()` | Data is updated | `Change` with `before` and `after` |
| `onValueDeleted()` | Data is deleted | Snapshot of the deleted data |

| Event field | Meaning |
| --- | --- |
| `params` | Values of the named captures |
| `ref`, `instance`, `location`, `firebaseDatabaseHost` | Where the change happened |
| `authType` | `app_user`, `admin`, `unauthenticated` or `unknown` |
| `authId` | User ID for `app_user`; service account or IAM user email for `admin` |

| Pattern | Use |
| --- | --- |
| `{key}`, `{key=*}`, `{key=prefix*}`, `{key=*suffix}` | Capture one path segment |
| `*`, `prefix*`, `*suffix` | Match one path segment without capturing |
| `**` | Not supported by Realtime Database |
| `instance: "my-app-*-prod"` | Match instances; captures are not allowed here |

## Notes

- The official page labels this feature a public preview: it can change incompatibly and has no SLA.
- Deploy the function in the region of the database instance. A mismatch adds latency or makes the deployment fail. Without `instance`, the function listens to all instances in its region.
- Functions run with administrative privileges and bypass Security Rules. Treat the written data as untrusted: these examples call `toUpperCase()`, which throws if a client writes a value that is not a string. Enforce the type with a `.validate` rule or check it in the function.
- One write can match a wildcard path several times. Do not write to a path that triggers the same function.
- `admin.initializeApp()` must run only once, even if several of these examples share a file.
- Corrected: the official pattern `/user/{uid=*@gmail.com}` can never match, because keys cannot contain `.`.
- Corrected: `onValueWritten()` also fires on deletes, where the official `dbtrigger` example would call `toUpperCase()` on `null`.
- Source: https://www.npmjs.com/package/firebase-functions/v/7.4.1 (event and option types, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/limits (key characters, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Limits](./usage-limits.md)
- [Cloud Firestore triggers](../firestore/extend-with-functions-2nd-gen.md)
