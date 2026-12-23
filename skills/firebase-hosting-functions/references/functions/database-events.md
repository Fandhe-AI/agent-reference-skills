---
source: https://firebase.google.com/docs/functions/database-events
---

# Realtime Database triggers

Run code when data in Firebase Realtime Database is written, created, updated, or deleted.

## Signature / Usage
> [!NOTE]
> **Note:** This feature is a public preview. This means that the functionality might change in backward-incompatible ways. A preview release is not subject to any SLA or deprecation policy and may receive limited or no support.
### Import modules
```javascript
// The Cloud Functions for Firebase SDK to setup triggers and logging.
const {onRequest} = require("firebase-functions/https");
const {onValueCreated} = require("firebase-functions/database");
const {logger} = require("firebase-functions");

// The Firebase Admin SDK to access the Firebase Realtime Database.
const admin = require("firebase-admin");
admin.initializeApp();
```
### Specify instance and path
To control when and where your function should trigger, configure your function with a path and optionally a Realtime Database instance. If you do not specify an instance, the function listens to the all Realtime Database instances in the function region. You may also specify a Realtime Database instance pattern to deploy to a selective subset of instances in the same region.
```javascript
// All Realtime Database instances at path "/user/{uid}"
// There must be at least one Realtime Database present.
const onWrittenFunctionDefault = onValueWritten("/user/{uid}", (event) => {
  // ...
});

// Instance named "my-app-db-2", at path "/user/{uid}".
// The "my-app-db-2" instance must exist in this region.
const OnWrittenFunctionInstance = onValueWritten(
  {
    ref: "/user/{uid}",
    instance: "my-app-db-2"
  },
  (event) => {
    // ...
  }
);

// Instance with "my-app-db-" prefix, at path "/user/{uid}", where uid ends with @gmail.com.
// There must be at least one Realtime Database with "my-app-db-*" prefix in this region.
const onWrittenFunctionInstance = onValueWritten(
  {
    ref: "/user/{uid=*@gmail.com}",
    instance: "my-app-db-*"
  },
  (event) => {
    // ...
  }
);
```
Path specifications match *all* writes that touch a path, including writes that happen anywhere below it. If you set the path for your function as `/foo/bar`, it matches events at both of these locations:
```text
/foo/bar
/foo/bar/baz/really/deep/path
```
In either case, Firebase interprets that the event occurs at `/foo/bar`, and the event data includes the old and new data at `/foo/bar`. If the event data might be large, consider using multiple functions at deeper paths instead of a single function near the root of your database. For the best performance, only request data at the deepest level possible.
### Handle event data
When a Realtime Database event triggers, it passes an `Event` object to your handler function. This object has a `data` property, which, for creation and deletion events, contains a snapshot of the data created or deleted.

In this example, the function retrieves the data for the referenced path, converts the string at that location to uppercase, and writes that modified string to the database:

Adapted (not in the official docs): the function exits when `original` is not a string.
```javascript
// Listens for new messages added to /messages/:pushId/original and creates an
// uppercase version of the message to /messages/:pushId/uppercase
// for all databases in 'us-central1'
exports.makeuppercase = onValueCreated(
  "/messages/{pushId}/original",
  (event) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = event.data.val();
    // Exit when the value is not a string.
    if (typeof original !== "string") {
      return null;
    }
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
### Read the previous value
For `write` or `update` events, the `data` property is a `Change` object that contains two snapshots that represent the data state before and after the triggering event. The `Change` object has a `before` property that lets you inspect what was saved to Realtime Database *before* the event and an `after` property that represents the state of the data *after* the event happened.

For example, the `before` property can be used to make sure the function only uppercases text when it is first created:

Adapted (not in the official docs): `exports makeUppercase` is a syntax error; it is written as `exports.makeUppercase`, and the function exits when `original` is not a string.
```javascript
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
        // Exit when the value is not a string.
        if (typeof original !== "string") {
          return null;
        }
        console.log('Uppercasing', event.params.pushId, original);
        const uppercase = original.toUpperCase();
        // You must return a Promise when performing asynchronous tasks inside a Functions such as
        // writing to the Firebase Realtime Database.
        // Setting an "uppercase" sibling in the Realtime Database returns a Promise.
        return event.data.after.ref.parent.child('uppercase').set(uppercase);
      });
```
### Access authentication context
This code only transforms the text of the message to uppercase if the user who triggered the function is not an administrator. Additionally, the code also checks if the user who triggered the message is the actual sender of the message.

Adapted (not in the official docs): the function exits when the data is deleted or is not a string.
```javascript
// The Cloud Functions for Firebase SDK to setup triggers and logging.
const {onValueWritten} = require("firebase-functions/v2/database");
const {logger} = require("firebase-functions");
const admin = require("firebase-admin");

admin.initializeApp();

exports.dbtrigger = onValueWritten("/messages/{pushId}/original", async (event) => {
  // 1. Check whether authtype is admin. If it is, skip this operation.
  if (event.authType === "admin") {
    logger.log("Modification by admin detected. Skipping uppercase conversion.");
    return null;
  }

  // Exit when the data is deleted or is not a string.
  if (typeof event.data.after.val() !== "string") {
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
### Function location
Distance between the location of a Realtime Database instance and the location of the function can create significant network latency. Also, a mismatch between regions can result in deployment failure. To avoid these situations, specify the [function location](./manage-functions.md) so that it matches the [database instance location](https://firebase.google.com/docs/projects/locations#rtdb-locations).
### Wildcard and capture
You can use `{key}`, `{key=*}`, `{key=prefix*}`, `{key=*suffix}` for capturing. `*`, `prefix*`, `*suffix` for single-segment wildcarding. Note: `**` represents multi-segment wildcarding, which Realtime Database does not support. See [Understand path patterns](https://cloud.google.com/eventarc/docs/path-patterns#apply_a_path_pattern).

**Path wildcarding.** You can specify a path component as a wildcard:

- Using asterisk, `*`. For example, `foo/*` matches any children one level of the node hierarchy below `foo/`.
- Using a segment containing exactly asterisk, `*`. For example, `foo/app*-us` matches any child segments below `foo/` with `app` prefix and `-us` suffix.

Paths with wildcards can match multiple events from, for example, a single write. An insert of
```json
{
  "foo": {
    "hello": "world",
    "firebase": "functions"
  }
}
```
matches the path `"/foo/*"` twice: once with `"hello": "world"` and again with `"firebase": "functions"`.

**Path capturing.** You can capture path matches into named variables to be used in your function code (e.g. `/user/{uid}`, `/user/{uid=*-us}`).

The values of the capture variables are available within the [database.DatabaseEvent.params](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.database.databaseevent#databasedatabaseeventparams) object of your function.

**Instance wildcarding.** You can also specify an instance component using wildcarding. A instance wildcard can have prefix, suffix or both (e.g. `my-app-*-prod`).

| **Specifying `ref`** | **Specifying `instance`** | **Behavior** |
|---|---|---|
| Single (`/foo/bar`) | Not specifying | Scopes handler to all instances in the function region. |
| Single (`/foo/bar`) | Single (`'my-new-db'`) | Scopes handler to the specific instance in the function region. |
| Single (`/foo/bar`) | Pattern (`'inst-prefix*'`) | Scopes handler to all instances that match the pattern in the function region. |
| Pattern (`/foo/{bar}`) | Not specifying | Scopes handler to all instances in the function region. |
| Pattern (`/foo/{bar}`) | Single (`'my-new-db'`) | Scopes handler to the specific instance in the function region. |
| Pattern (`/foo/{bar}`) | Pattern (`'inst-prefix*'`) | Scopes handler to all instances that match the pattern in the function region. |
### Authentication context fields
For functions triggered by RTDB eventarc events, authentication context is included in the event payload:

- **authtype** : The type of principal that triggered the event. The possible values are:
  - `app_user`: An end user of the developer's application.
  - `admin`: A service account.
  - `unauthenticated`: An unauthenticated user.
  - `unknown`: Default when authentication information is unavailable.
- **authid** : The unique identifier of the principal.
  - If `authtype` is `app_user`, this is the user's UID.
  - If `authtype` is `admin`, this is the service account or IAM user email.

## Options / Props
### Handlers
| Handler | Description |
|---|---|
| `onValueWritten()` | Triggered when data is created, updated, or deleted in Realtime Database. |
| `onValueCreated()` | Only triggered when data is created in Realtime Database. |
| `onValueUpdated()` | Only triggered when data is updated in Realtime Database. |
| `onValueDeleted()` | Only triggered when data is deleted in Realtime Database. |

## Notes
- Realtime Database triggers are labeled public preview on the official page.
- The auth context sample checks `event.authType === "admin"` and compares a stored `senderId` with `event.authId`. A client can write `senderId` itself, so enforce ownership with Realtime Database Security Rules as well.
- Path wildcards do not support the multi-segment `**`.
- Adapted: the syntax error `exports makeUppercase` is written as `exports.makeUppercase`. The auth context sample exits when the new value is not a string, because `onValueWritten` also fires on deletion, where `event.data.after.val()` is `null` and `toUpperCase()` throws.
- Adapted: the uppercase samples exit when `original` is missing or not a string, because any client with write access can store another type and `toUpperCase()` would throw.
- Source: https://firebase.google.com/docs/functions/database-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Sync, async, and promises](./terminate-functions.md)
- [Retry asynchronous functions](./retries.md)
- [Unit testing of Cloud Functions](./unit-testing.md)
