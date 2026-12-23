---
source: https://firebase.google.com/docs/storage/web/upload-files
---

# Upload files (Web)

Upload blobs, byte arrays or strings, with metadata, progress and pause.

## Signature / Usage

### Blob or File

```js
import { getStorage, ref, uploadBytes } from "firebase/storage";

const storage = getStorage();
const storageRef = ref(storage, 'some-child');

// 'file' comes from the Blob or File API
uploadBytes(storageRef, file).then((snapshot) => {
  console.log('Uploaded a blob or file!');
});
```

### Byte array

```js
import { getStorage, ref, uploadBytes } from "firebase/storage";

const storage = getStorage();
const storageRef = ref(storage, 'some-child');

const bytes = new Uint8Array([0x48, 0x65, 0x6c, 0x6c, 0x6f, 0x2c, 0x20, 0x77, 0x6f, 0x72, 0x6c, 0x64, 0x21]);
uploadBytes(storageRef, bytes).then((snapshot) => {
  console.log('Uploaded an array!');
});
```

### String

```js
import { getStorage, ref, uploadString } from "firebase/storage";

const storage = getStorage();
const storageRef = ref(storage, 'some-child');

// Raw string is the default if no format is provided
const message = 'This is my message.';
uploadString(storageRef, message).then((snapshot) => {
  console.log('Uploaded a raw string!');
});

// Base64 formatted string
const message2 = '5b6p5Y+344GX44G+44GX44Gf77yB44GK44KB44Gn44Go44GG77yB';
uploadString(storageRef, message2, 'base64').then((snapshot) => {
  console.log('Uploaded a base64 string!');
});
```

### Pause, resume, cancel

```js
import { getStorage, ref, uploadBytesResumable } from "firebase/storage";

const storage = getStorage();
const storageRef = ref(storage, 'images/mountains.jpg');

// Upload the file and metadata
const uploadTask = uploadBytesResumable(storageRef, file);

// Pause the upload
uploadTask.pause();

// Resume the upload
uploadTask.resume();

// Cancel the upload
uploadTask.cancel();
```

### Progress, errors and metadata

Adapted (not in the official docs): the download URL is not written to the log.

```js
import { getStorage, ref, uploadBytesResumable, getDownloadURL } from "firebase/storage";

const storage = getStorage();

// Create the file metadata
/** @type {any} */
const metadata = {
  contentType: 'image/jpeg'
};

// Upload file and metadata to the object 'images/mountains.jpg'
const storageRef = ref(storage, 'images/' + file.name);
const uploadTask = uploadBytesResumable(storageRef, file, metadata);

// Listen for state changes, errors, and completion of the upload.
uploadTask.on('state_changed',
  (snapshot) => {
    // Get task progress, including the number of bytes uploaded and the total number of bytes to be uploaded
    const progress = (snapshot.bytesTransferred / snapshot.totalBytes) * 100;
    console.log('Upload is ' + progress + '% done');
    switch (snapshot.state) {
      case 'paused':
        console.log('Upload is paused');
        break;
      case 'running':
        console.log('Upload is running');
        break;
    }
  },
  (error) => {
    // A full list of error codes is available at
    // https://firebase.google.com/docs/storage/web/handle-errors
    switch (error.code) {
      case 'storage/unauthorized':
        // User doesn't have permission to access the object
        break;
      case 'storage/canceled':
        // User canceled the upload
        break;

      // ...

      case 'storage/unknown':
        // Unknown error occurred, inspect error.serverResponse
        break;
    }
  },
  () => {
    // Upload completed successfully, now we can get the download URL
    getDownloadURL(uploadTask.snapshot.ref).then((downloadURL) => {
      // Use downloadURL in the UI. Do not log it: it opens the file without the rules.
    });
  }
);
```

## Options / Props

| Function | Use |
| --- | --- |
| `uploadBytes(ref, data, metadata?)` | `Blob`, `File` or `Uint8Array`; returns a `Promise` |
| `uploadBytesResumable(ref, data, metadata?)` | Same data; returns an `UploadTask` |
| `uploadString(ref, value, format?, metadata?)` | `raw` (default), `base64`, `base64url` or `data_url` |

| `TaskSnapshot` property | Meaning |
| --- | --- |
| `bytesTransferred` / `totalBytes` | Progress |
| `state` | State of the upload, for example `running` or `paused` |
| `metadata` | Metadata sent, then the metadata returned by the server |
| `task` / `ref` | The upload task / the reference |

## Notes

- Uploading to an existing path overwrites the file. The reference must have a path: an upload to the root of the bucket fails.
- `file.name` comes from the user. Two users with the same file name overwrite each other's file, so use a path with the user ID and a generated name.
- `contentType` is set by the client and is not proof of the content. Limit size and type in the Security Rules.
- Without `contentType` and a file extension, the type is `application/octet-stream`.
- Cancelling makes the upload fail with `storage/canceled`.
- Anyone who has a download URL can read the file, regardless of the rules, until the URL is revoked. The official example logs the URL, which gives access to everyone who can read the log.
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (function signatures, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/upload-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [File metadata](./web-file-metadata.md)
- [Handle errors](./web-handle-errors.md)
- [Rule conditions](./security-rules-conditions.md)
