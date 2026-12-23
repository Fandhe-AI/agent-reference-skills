---
source: https://firebase.google.com/docs/firestore/solutions/delete-collections
---

# Delete collections with a callable function

No operation deletes a collection atomically, and deleting a document leaves its subcollections. A callable Cloud Function lets selected users delete a whole tree from the client.

## Signature / Usage

Callable function (1st gen), restricted to users with the `admin` claim:

Adapted (not in the official docs): the `firebase-tools` delete call with `functions.config()` and a login token is replaced with the Admin SDK `recursiveDelete`, the imports are added, and `path` is validated.

```javascript
const functions = require('firebase-functions/v1');
const { initializeApp } = require('firebase-admin/app');
const { getFirestore } = require('firebase-admin/firestore');
initializeApp();

/**
 * Initiate a recursive delete of documents at a given path.
 *
 * The calling user must be authenticated and have the custom "admin" attribute
 * set to true on the auth token.
 *
 * This delete is NOT an atomic operation and it's possible
 * that it may fail after only deleting some documents.
 *
 * @param {string} data.path the document or collection path to delete.
 */
exports.recursiveDelete = functions
  .runWith({
    timeoutSeconds: 540,
    memory: '2GB'
  })
  .https.onCall(async (data, context) => {
    // Only allow admin users to execute this function.
    if (!(context.auth && context.auth.token && context.auth.token.admin)) {
      throw new functions.https.HttpsError(
        'permission-denied',
        'Must be an administrative user to initiate delete.'
      );
    }

    const path = data.path;
    if (typeof path !== 'string' || path.split('/').some((segment) => segment === '')) {
      throw new functions.https.HttpsError(
        'invalid-argument',
        'path must be a non-empty document or collection path.'
      );
    }
    console.log(
      `User ${context.auth.uid} has requested to delete path ${path}`
    );

    // An even number of segments is a document, an odd number a collection.
    const db = getFirestore();
    const ref = path.split('/').length % 2 === 0 ? db.doc(path) : db.collection(path);
    await db.recursiveDelete(ref);

    return {
      path: path
    };
  });
```

Call it from the client:

```js
/**
 * Call the 'recursiveDelete' callable function with a path to initiate
 * a server-side delete.
 */
function deleteAtPath(path) {
    var deleteFn = firebase.functions().httpsCallable('recursiveDelete');
    deleteFn({ path: path })
        .then(function(result) {
            logMessage('Delete success: ' + JSON.stringify(result));
        })
        .catch(function(err) {
            logMessage('Delete failed, see console,');
            console.warn(err);
        });
}
```

## Options / Props

| Limitation | Detail |
| --- | --- |
| Consistency | Not atomic; queries during a delete can see partial results, and deletes can partially fail |
| Timeout | 540 seconds at most; the official page suggests running very large deletes (over 2,000,000 documents) on your own server |
| Console | Deleting many documents can make the data viewer slow or time out |

## Notes

- Callable functions are not secure by default: check authorization before any destructive action.
- Deletes incur read and delete costs (see [pricing](./pricing.md)).
- Adapted: `functions.config()` was removed in `firebase-functions` 7, and `--token` authentication is deprecated in `firebase-tools` 16.0.1.
- The client snippet uses the namespaced API (`firebase/compat/*` in `firebase` 13.5.1) and relies on your own `logMessage` helper.
- Source: https://firebase.google.com/docs/firestore/manage-data/delete-data (`recursiveDelete`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/solutions/delete-collections (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Delete data](./manage-data-delete-data.md)
- [Cloud Functions triggers](./extend-with-functions.md)
