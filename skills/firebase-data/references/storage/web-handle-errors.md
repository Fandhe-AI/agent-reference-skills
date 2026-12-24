---
source: https://firebase.google.com/docs/storage/web/handle-errors
---

# Handle errors (Web)

Every failed operation rejects with an error whose `code` starts with `storage/`.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/storage/web/download-files

```js
import { getStorage, ref, getDownloadURL } from "firebase/storage";

// Create a reference to the file we want to download
const storage = getStorage();
const starsRef = ref(storage, 'images/stars.jpg');

// Get the download URL
getDownloadURL(starsRef)
  .then((url) => {
    // Insert url into an <img> tag to "download"
  })
  .catch((error) => {
    // A full list of error codes is available at
    // https://firebase.google.com/docs/storage/web/handle-errors
    switch (error.code) {
      case 'storage/object-not-found':
        // File doesn't exist
        break;
      case 'storage/unauthorized':
        // User doesn't have permission to access the object
        break;
      case 'storage/canceled':
        // User canceled the download
        break;

      // ...

      case 'storage/unknown':
        // Unknown error occurred, inspect the server response
        break;
    }
  });
```

## Options / Props

| Code | Reason |
| --- | --- |
| `storage/unknown` | Unknown error; inspect `error.serverResponse` |
| `storage/object-not-found` | No object at the reference |
| `storage/bucket-not-found` | No bucket is configured |
| `storage/project-not-found` | No project is configured for Cloud Storage |
| `storage/quota-exceeded` | Quota exceeded, or the project is on the Spark plan |
| `storage/unauthenticated` | The user is not signed in |
| `storage/unauthorized` | The Security Rules deny the action |
| `storage/retry-limit-exceeded` | The operation took too long; try again |
| `storage/invalid-checksum` | The file does not match the checksum on the server; upload again |
| `storage/canceled` | The user canceled the operation |
| `storage/invalid-event-name` | Unknown event name |
| `storage/invalid-url` | URL passed to `ref()` is not `gs://bucket/object` or `https://firebasestorage.googleapis.com/v0/b/bucket/o/object` |
| `storage/invalid-argument` | Unsupported data for `uploadBytes()` or `uploadString()` |
| `storage/no-default-bucket` | `storageBucket` is missing in the Firebase config |
| `storage/cannot-slice-blob` | The local file changed during the upload |
| `storage/server-file-wrong-size` | The size on the server differs; upload again |

## Notes

- On the Spark plan, calls fail with HTTP 402 or 403, which the SDK reports as `storage/quota-exceeded` or `storage/unauthorized`.
- `@firebase/storage` 0.14.7 defines more codes that the official table does not list, for example `storage/unauthorized-app`, `storage/invalid-format`, `storage/no-download-url` and `storage/app-deleted`.
- Adapted: the official table names the methods of the older namespaced API (`refFromURL()`, `put()`, `putString()`). The table above names the modular functions.
- Source: https://www.npmjs.com/package/@firebase/storage/v/0.14.7 (error codes, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024 (402 and 403 errors, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/handle-errors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [FAQ and troubleshooting](./faq-and-troubleshooting.md)
- [Security Rules](./security.md)
