---
source: https://firebase.google.com/docs/storage/web/download-files
---

# Download files (Web)

Get a download URL, or download the data directly with the SDK.

## Signature / Usage

### Reference from a path or URL

Adapted (not in the official docs): the HTTPS URL has the `/v0` segment and an encoded slash.

```js
import { getStorage, ref } from "firebase/storage";

// Create a reference with an initial file path and name
const storage = getStorage();
const pathReference = ref(storage, 'images/stars.jpg');

// Create a reference from a Google Cloud Storage URI
const gsReference = ref(storage, 'gs://bucket/images/stars.jpg');

// Create a reference from an HTTPS URL
// Note that in the URL, characters are URL escaped!
const httpsReference = ref(storage, 'https://firebasestorage.googleapis.com/v0/b/bucket/o/images%2Fstars.jpg');
```

### Download URL

```js
import { getStorage, ref, getDownloadURL } from "firebase/storage";

const storage = getStorage();
const starsRef = ref(storage, 'images/stars.jpg');
getDownloadURL(starsRef)
  .then((url) => {
    // `url` is the download URL for 'images/stars.jpg'

    // This can be downloaded directly:
    const xhr = new XMLHttpRequest();
    xhr.responseType = 'blob';
    xhr.onload = (event) => {
      const blob = xhr.response;
    };
    xhr.open('GET', url);
    xhr.send();

    // Or inserted into an <img> element
    const img = document.getElementById('myimg');
    img.setAttribute('src', url);
  })
  .catch((error) => {
    // Handle any errors
  });
```

### CORS for direct downloads

Adapted (not in the official docs): the origin is one example site instead of `*`.

```json
[
  {
    "origin": ["https://app.example.com"],
    "method": ["GET"],
    "maxAgeSeconds": 3600
  }
]
```

```bash
gcloud storage buckets update gs://BUCKET_NAME --cors-file=cors.json
```

## Options / Props

| Function | Environment | Result |
| --- | --- | --- |
| `getDownloadURL(ref)` | All | URL string |
| `getBlob(ref)` | Browser | `Blob` |
| `getBytes(ref)` | All | `ArrayBuffer` |
| `getStream(ref)` | Node.js | Readable stream |

## Notes

- A download URL works for everyone who has it, until it is revoked. For private files, prefer `getBlob()` or `getBytes()`, which check the Security Rules on each call.
- `getBlob()`, `getBytes()` and the XHR example need the CORS configuration in a browser. An `<img>` element does not.
- `--cors-file` replaces the whole CORS configuration of the bucket. Read the current one first with `gcloud storage buckets describe gs://BUCKET_NAME`, and keep the entries that other apps need in the file.
- The official CORS example allows every origin (`"*"`). Use it only if any website may read the files.
- Corrected: the official HTTPS example has no `/v0` segment and joins folder and file with an encoded space. `@firebase/storage` 0.14.7 (`firebase` 13.5.1) accepts only URLs with a version segment, so the official form throws `storage/invalid-url`.
- Source: https://www.npmjs.com/package/@firebase/storage/v/0.14.7 (URL parsing and return types, retrieved 2026-12-23)
- Source: https://docs.cloud.google.com/storage/docs/json_api/v1/how-tos/performance (a patch replaces whole arrays, such as `cors`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/download-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Handle errors](./web-handle-errors.md)
- [Create references](./web-create-reference.md)
- [Google Cloud integration](./gcp-integration.md)
