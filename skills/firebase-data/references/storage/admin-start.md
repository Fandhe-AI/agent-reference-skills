---
source: https://firebase.google.com/docs/storage/admin/start
---

# Admin SDK

Access buckets from a server. The Admin SDK returns bucket objects of the `@google-cloud/storage` library.

## Signature / Usage

### Default bucket

Adapted (not in the official docs): the bucket name uses the current `firebasestorage.app` format.

```js
const { initializeApp, cert } = require('firebase-admin/app');
const { getStorage } = require('firebase-admin/storage');

const serviceAccount = require('./path/to/serviceAccountKey.json');

initializeApp({
  credential: cert(serviceAccount),
  storageBucket: '<BUCKET_NAME>.firebasestorage.app'
});

const bucket = getStorage().bucket();

// 'bucket' is an object defined in the @google-cloud/storage library.
// See https://googlecloudplatform.github.io/google-cloud-node/#/docs/storage/latest/storage/bucket
// for more details.
```

### Other bucket or app

```js
const bucket = getStorage().bucket('my-custom-bucket');
```

```js
const bucket = getStorage(customApp).bucket();
```

### Download URL

Adapted (not in the official docs): the top-level `await`, a syntax error in a CommonJS module, is moved into an `async` function.

```js
const { getStorage, getDownloadURL } = require('firebase-admin/storage');

async function createDownloadURL() {
  const fileRef = getStorage().bucket('my-bucket').file('my-file');
  return await getDownloadURL(fileRef);
}
```

## Options / Props

| API | Description |
| --- | --- |
| `storageBucket` | Default bucket name, without `gs://` |
| `getStorage(app?)` | Storage service of the default or a given app |
| `.bucket(name?)` | Default or named bucket |
| `getDownloadURL(file)` | Shareable URL that does not expire |

## Notes

- The Admin SDK bypasses Security Rules. Check the user's permission in your own code.
- **`getDownloadURL()` returns a permanent public link.** Everyone who has it can read the file until you revoke it in the console. For temporary access, use a signed URL of the Google Cloud Storage library.
- Never commit the service account key. In Google Cloud environments, call `initializeApp()` without `credential` to use Application Default Credentials.
- Legacy default buckets use `<BUCKET_NAME>.appspot.com`, as in the official example. Copy the exact name from the console.
- Source: https://firebase.google.com/docs/storage/manage-stored-files (revoking a URL, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/admin/start (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Google Cloud integration](./gcp-integration.md)
- [Trigger Cloud Functions](./extend-with-functions.md)
