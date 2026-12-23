---
source: https://firebase.google.com/docs/storage/web/file-metadata
---

# File metadata (Web)

Read and update properties such as `contentType`, and store custom key-value pairs.

## Signature / Usage

### Read

```js
import { getStorage, ref, getMetadata } from "firebase/storage";

// Create a reference to the file whose metadata we want to retrieve
const storage = getStorage();
const forestRef = ref(storage, 'images/forest.jpg');

// Get metadata properties
getMetadata(forestRef)
  .then((metadata) => {
    // Metadata now contains the metadata for 'images/forest.jpg'
  })
  .catch((error) => {
    // Uh-oh, an error occurred!
  });
```

### Update

```js
import { getStorage, ref, updateMetadata } from "firebase/storage";

// Create a reference to the file whose metadata we want to change
const storage = getStorage();
const forestRef = ref(storage, 'images/forest.jpg');

// Create file metadata to update
const newMetadata = {
  cacheControl: 'public,max-age=300',
  contentType: 'image/jpeg'
};

// Update metadata properties
updateMetadata(forestRef, newMetadata)
  .then((metadata) => {
    // Updated metadata for 'images/forest.jpg' is returned in the Promise
  }).catch((error) => {
    // Uh-oh, an error occurred!
  });
```

Set a property to `null` to delete it. Properties that you leave out are not changed.

### Custom metadata

```js
const metadata = {
  customMetadata: {
    'location': 'Yosemite, CA, USA',
    'activity': 'Hiking'
  }
};
```

## Options / Props

| Property | Type | Writable |
| --- | --- | --- |
| `bucket`, `generation`, `metageneration`, `fullPath`, `name` | string | No |
| `size` | number | No |
| `timeCreated`, `updated` | string | No |
| `md5Hash` | string | On upload only |
| `cacheControl` | string | Yes |
| `contentDisposition` | string | Yes |
| `contentEncoding` | string | Yes |
| `contentLanguage` | string | Yes |
| `contentType` | string | Yes |
| `customMetadata` | Object of string values | Yes |

## Notes

- Setting `md5Hash` on upload currently has no effect, because hash verification is not implemented.
- Keep app data in a database and only small, file-related values in custom metadata.
- `cacheControl: 'public,...'` lets shared caches store the file. Do not use it for private files.
- If rules rely on custom metadata such as an owner, do not let clients change that value with an `update` rule.
- Source: https://firebase.google.com/docs/storage/web/file-metadata (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Upload files](./web-upload-files.md)
- [Rule conditions](./security-rules-conditions.md)
