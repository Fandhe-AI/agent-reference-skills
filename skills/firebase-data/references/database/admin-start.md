---
source: https://firebase.google.com/docs/database/admin/start
---

# Get started with the Admin SDK

Access Realtime Database from a server with full or limited privileges.

## Signature / Usage

### Administrative privileges

```js
import { initializeApp } from 'firebase-admin/app';
import { getDatabase } from 'firebase-admin/database';

// Initialize the app with Application Default Credentials, granting admin privileges
initializeApp({
  // The database URL depends on the location of the database
  databaseURL: "https://DATABASE_NAME.firebaseio.com"
});

// As an admin, the app has access to read and write all data, regardless of Security Rules
const db = getDatabase();
const ref = db.ref("restricted_access/secret_document");
ref.once("value", (snapshot) => {
  console.log(snapshot.val());
});
```

### Limited privileges

Give the service an identifier in the rules:

Adapted (not in the official docs): the `public_resource` entry, which lets anyone read and write, is removed.

```json
{
  "rules": {
    "some_resource": {
      ".read": "auth.uid === 'my-service-worker'",
      ".write": false
    },
    "another_resource": {
      ".read": "auth.uid === 'my-service-worker'",
      ".write": "auth.uid === 'my-service-worker'"
    }
  }
}
```

```js
import { initializeApp } from 'firebase-admin/app';
import { getDatabase } from 'firebase-admin/database';

// Initialize the app with a custom auth variable, limiting the server's access
initializeApp({
  // The database URL depends on the location of the database
  databaseURL: "https://DATABASE_NAME.firebaseio.com",
  databaseAuthVariableOverride: {
    uid: "my-service-worker"
  }
});

// The app only has access as defined in the Security Rules
const db = getDatabase();
const ref = db.ref("/some_resource");
ref.once("value", (snapshot) => {
  console.log(snapshot.val());
});
```

## Options / Props

| `initializeApp()` option | Effect |
| --- | --- |
| `databaseURL` | URL of the instance, `firebaseio.com` or `firebasedatabase.app` depending on the location |
| `databaseAuthVariableOverride` omitted | Full access; Security Rules are bypassed |
| `databaseAuthVariableOverride: { uid: "..." }` | Rules are evaluated with this object as `auth` |
| `databaseAuthVariableOverride: null` | Rules are evaluated as an unauthenticated client; only public data is accessible |

## Notes

- Full access needs credentials of a service account with the Editor role on the project. Prefer limited privileges for jobs with a known scope, for example a read-only rule for a reporting job.
- The Node.js Admin SDK is for privileged environments. For an end-user Node.js app, use the client JavaScript SDK.
- `firebase-admin` 14.7.0 requires Node.js 22 or later.
- Adapted: with `databaseAuthVariableOverride: null` the official page reads `/public_resource`. Add a rule for public data only if everyone may access it.
- Source: https://www.npmjs.com/package/firebase-admin/v/14.7.0 (options and engines, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/admin/start (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Save data](./admin-save-data.md)
- [Retrieve data](./admin-retrieve-data.md)
- [Structure data](./web-structure-data.md)
