---
source: https://firebase.google.com/docs/storage/web/upload-files
---

# Cloud Storage: upload an image of the user

The path contains the user ID, so that the rules can check it. The app shows the progress and reads the file back.

Adapted (not in the official docs): combines the official upload, download and rules examples, with a generated file name instead of the name chosen by the user.

`storage.rules`:

```
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /users/{userId}/images/{imageId} {
      allow get, delete: if request.auth != null && request.auth.uid == userId;
      // Only allow uploads of any image file that's less than 5MB
      allow create: if request.auth != null && request.auth.uid == userId
                    && request.resource.size < 5 * 1024 * 1024
                    && request.resource.contentType.matches('image/.*');
    }
  }
}
```

App:

```js
import { getAuth } from "firebase/auth";
import { getBlob, getStorage, ref, uploadBytesResumable } from "firebase/storage";

export function uploadImage(file, onProgress) {
  const user = getAuth().currentUser;
  if (!user) throw new Error("Sign in first");

  const storageRef = ref(getStorage(), `users/${user.uid}/images/${crypto.randomUUID()}`);
  const uploadTask = uploadBytesResumable(storageRef, file, { contentType: file.type });

  return new Promise((resolve, reject) => {
    uploadTask.on('state_changed',
      (snapshot) => onProgress((snapshot.bytesTransferred / snapshot.totalBytes) * 100),
      reject, // for example storage/unauthorized or storage/canceled
      () => resolve(storageRef)
    );
  });
}

// The rules are checked on every call, unlike with a download URL.
export async function showImage(storageRef, img) {
  const url = URL.createObjectURL(await getBlob(storageRef));
  img.onload = () => URL.revokeObjectURL(url);
  img.src = url;
}
```

## Notes

- Call `initializeApp()` with your configuration first, and sign the user in.
- `getBlob()` in a browser needs a CORS configuration on the bucket.
- `contentType` comes from the client and does not prove what the file contains.
- `crypto.randomUUID()` works only on HTTPS pages and on `localhost`.
- Source: https://firebase.google.com/docs/storage/web/download-files (getBlob and CORS, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/security/rules-conditions (size and type, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/upload-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Upload files](../references/storage/web-upload-files.md)
- [Rule conditions](../references/storage/security-rules-conditions.md)
- [Resize images with a function](../references/storage/extend-with-functions.md)
