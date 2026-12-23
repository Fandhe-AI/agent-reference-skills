---
source: https://firebase.google.com/docs/storage/extend-with-functions
---

# Trigger Cloud Functions

Run server code when files are uploaded, updated, archived or deleted.

## Signature / Usage

```js
const {onObjectFinalized} = require("firebase-functions/storage");
```

```js
const {initializeApp} = require("firebase-admin/app");
const {getStorage} = require("firebase-admin/storage");
const logger = require("firebase-functions/logger");
const path = require("path");

// library for image resizing
const sharp = /** @type {typeof import("sharp")} */ (require("sharp"));

initializeApp();
```

Adapted (not in the official docs): the first check also handles a file without a content type.

```js
/**
 * When an image is uploaded in the Storage bucket,
 * generate a thumbnail automatically using sharp.
 */
exports.generateThumbnail = onObjectFinalized({cpu: 2}, async (event) => {

  const fileBucket = event.data.bucket; // Storage bucket containing the file.
  const filePath = event.data.name; // File path in the bucket.
  const contentType = event.data.contentType; // File content type.

  // Exit if this is triggered on a file that is not an image.
  if (!contentType || !contentType.startsWith("image/")) {
    return logger.log("This is not an image.");
  }
  // Exit if the image is already a thumbnail.
  const fileName = path.basename(filePath);
  if (fileName.startsWith("thumb_")) {
    return logger.log("Already a Thumbnail.");
  }

  // Download file into memory from bucket.
  const bucket = getStorage().bucket(fileBucket);
  const downloadResponse = await bucket.file(filePath).download();
  const imageBuffer = downloadResponse[0];
  logger.log("Image downloaded!");

  // Generate a thumbnail using sharp.
  const thumbnailBuffer = await sharp(imageBuffer)
    .resize({
      width: 200,
      height: 200,
      withoutEnlargement: true,
    })
    .toBuffer();
  logger.log("Thumbnail created");

  // Prefix 'thumb_' to file name.
  const thumbFileName = `thumb_${fileName}`;
  const thumbFilePath = path.join(path.dirname(filePath), thumbFileName);

  // Upload the thumbnail.
  const metadata = {contentType: contentType};
  await bucket.file(thumbFilePath).save(thumbnailBuffer, {
    metadata: metadata,
  });
  return logger.log("Thumbnail uploaded!");
});
```

### Another bucket

Adapted (not in the official docs): the `require` line is added.

```js
const {onObjectArchived} = require("firebase-functions/storage");

// scope handler to a specific bucket, using storage options parameter
exports.archivedopts = onObjectArchived({ bucket: "myBucket" }, (event) => {
  //...
});
```

## Options / Props

| Handler | Fires when |
| --- | --- |
| `onObjectFinalized` | A file or a new generation of it was created, also by copying; not for failed uploads |
| `onObjectDeleted` | A file was permanently deleted, also by overwriting or lifecycle rules; not for archiving |
| `onObjectArchived` | A live version was archived (bucket with versioning) |
| `onObjectMetadataUpdated` | The metadata of a file changed |

| `event.data` | Meaning |
| --- | --- |
| `bucket`, `name` | Bucket and path of the file |
| `contentType`, `size` | Type and size |
| `metageneration` | Metadata version; `1` for a new file |

## Notes

- The function must be in the location of the bucket, or inside it for a dual-region or multi-region. For a `us-central1` trigger, any location works. Otherwise the deployment can fail.
- A function that writes to its own bucket triggers itself again. The `thumb_` check stops the loop, so keep an equivalent check.
- The example loads the whole file into memory. Limit the upload size in the Security Rules.
- `contentType` is optional in the event type. The official example calls `startsWith()` without a check, which throws for a file without a content type.
- Return or await every asynchronous task.
- Corrected: the official list names the handler `onMetadataUpdated`. `firebase-functions` 7.4.1 exports `onObjectMetadataUpdated`.
- Source: https://www.npmjs.com/package/firebase-functions/v/7.4.1 (exported handlers, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Admin SDK](./admin-start.md)
- [Google Cloud integration](./gcp-integration.md)
