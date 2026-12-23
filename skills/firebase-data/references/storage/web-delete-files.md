---
source: https://firebase.google.com/docs/storage/web/delete-files
---

# Delete files (Web)

Delete a file with `deleteObject()`.

## Signature / Usage

```js
import { getStorage, ref, deleteObject } from "firebase/storage";

const storage = getStorage();

// Create a reference to the file to delete
const desertRef = ref(storage, 'images/desert.jpg');

// Delete the file
deleteObject(desertRef).then(() => {
  // File deleted successfully
}).catch((error) => {
  // Uh-oh, an error occurred!
});
```

## Notes

- `deleteObject()` returns a `Promise`. It rejects if the file does not exist or the rules deny the delete.
- Soft delete is on by default, so a deleted file can usually be restored for 7 days with Google Cloud Storage tools.
- The client SDK deletes one file at a time. To delete everything below a path, use `gcloud storage rm -r` or a server.
- Corrected: the official text calls the method `delete()`. The modular SDK exports `deleteObject()`, as the example shows.
- Source: https://firebase.google.com/docs/storage/gcp-integration (batch delete, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/web/delete-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Handle errors](./web-handle-errors.md)
- [Google Cloud integration](./gcp-integration.md)
