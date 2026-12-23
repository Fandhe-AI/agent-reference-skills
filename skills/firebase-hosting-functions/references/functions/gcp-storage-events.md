---
source: https://firebase.google.com/docs/functions/gcp-storage-events
---

# Cloud Storage triggers

Run code when objects in Cloud Storage are finalized, deleted, archived, or have their metadata updated.

## Signature / Usage
### Import and set up
```javascript
 const {onObjectFinalized} = require("firebase-functions/storage");
```
```javascript
 const {initializeApp} = require("firebase-admin/app");
const {getStorage} = require("firebase-admin/storage");
const logger = require("firebase-functions/logger");
const path = require("path");

// library for image resizing
const sharp = /** @type {typeof import("sharp")} */ (require("sharp"));

initializeApp();
```
### Scope to a bucket
Use the following pattern to scope your function to a specific Cloud Storage bucket and set any desired options:
```javascript
// scope handler to a specific bucket, using storage options parameter
exports.archivedopts = onObjectArchived({ bucket: "myBucket" }, (event) => {
  //...
});
```
By contrast, the example thumbnail generator function is scoped to the default bucket for the project:
```javascript
exports.generateThumbnail = onObjectFinalized({cpu: 2}, async (event) => {
// ...
});
```
### Read object attributes
Cloud Functions exposes a number of Cloud Storage object attributes such as the object's size and content type for the file updated. The `metageneration` attribute is incremented whenever there's a change to the object's metadata. For new objects, the `metageneration` value is `1`.
```javascript
const fileBucket = event.data.bucket; // Storage bucket containing the file.
const filePath = event.data.name; // File path in the bucket.
const contentType = event.data.contentType; // File content type.
```
### Download, transform, and upload a file
For some cases, it may not be necessary to download files from Cloud Storage. However, to perform intensive tasks such as generating a thumbnail image from a file stored in Cloud Storage, you need to download files to the functions instance---that is, the virtual machine that runs your code.
Adapted (not in the official docs): `contentType` is read with optional chaining, files over a size limit are skipped before the download, and the download is pinned to the generation of the event.
```javascript
// Example limit. Choose a value that fits the memory of your function.
const MAX_IMAGE_BYTES = 20 * 1024 * 1024;

/**
 * When an image is uploaded in the Storage bucket,
 * generate a thumbnail automatically using sharp.
 */
exports.generateThumbnail = onObjectFinalized({cpu: 2}, async (event) => {

  const fileBucket = event.data.bucket; // Storage bucket containing the file.
  const filePath = event.data.name; // File path in the bucket.
  const contentType = event.data.contentType; // File content type.

  // Exit if this is triggered on a file that is not an image.
  if (!contentType?.startsWith("image/")) {
    return logger.log("This is not an image.");
  }
  // Exit if the image is already a thumbnail.
  const fileName = path.basename(filePath);
  if (fileName.startsWith("thumb_")) {
    return logger.log("Already a Thumbnail.");
  }

  // Exit if the image is too large to load into memory.
  if (!(Number(event.data.size) <= MAX_IMAGE_BYTES)) {
    return logger.log("The image is too large.");
  }

  // Download file into memory from bucket.
  const bucket = getStorage().bucket(fileBucket);
  const downloadResponse = await bucket
    .file(filePath, {generation: event.data.generation})
    .download();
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
Download the file to a temporary directory on your Cloud Functions instance. In this location, you can process the file as needed and then upload to Cloud Storage. When performing asynchronous tasks, make sure you return a JavaScript promise in your callback.
### Function location
A mismatch between locations can result in deployment failure. Also, distance between the location of a Cloud Storage bucket and the location of the function can create significant network latency. To avoid these situations, specify the [function location](https://firebase.google.com/docs/functions/locations) so that it matches the bucket/trigger location in one of these ways:

- Function location is the same as the trigger location
- Function location is inside the trigger location (when the trigger region is dual/multi region)
- Function may be in any location if the trigger region is set to `us-central1`

## Options / Props
### Handlers
| Handler | Description |
|---|---|
| `onObjectArchived` | Only sent when a bucket has enabled [object versioning](https://cloud.google.com/storage/docs/object-versioning). This event indicates that the live version of an object has become an archived version, either because it was archived or because it was overwritten by the upload of an object of the same name. |
| `onObjectDeleted` | Sent when an object has been permanently deleted. This includes objects that are overwritten or are deleted as part of the bucket's [lifecycle configuration](https://cloud.google.com/storage/docs/lifecycle). For buckets with [object versioning](https://cloud.google.com/storage/docs/object-versioning) enabled, this is not sent when an object is archived (see `onObjectArchived`), even if archival occurs via the `storage.objects.delete` method. |
| `onObjectFinalized` | Sent when a new object (or a new generation of an existing object) is successfully created in the bucket. This includes copying or rewriting an existing object. A failed upload does not trigger this event. |
| `onObjectMetadataUpdated` | Sent when the metadata of an existing object changes. |

## Notes
- Corrected: the official list says `onMetadataUpdated`; the export in `firebase-functions` 7.4.1 is `onObjectMetadataUpdated`.
- Corrected: the official handler description refers to `onArchive`; the 2nd gen handler is `onObjectArchived`.
- Avoid writing back to the same bucket without an exit condition (the thumbnail sample checks the `thumb_` prefix).
- Adapted: `contentType` is optional in the `firebase-functions` 7.4.1 types, and objects can be stored without it, so the thumbnail sample uses `contentType?.startsWith()` and skips such objects.
- Adapted: the official thumbnail sample loads the whole object into memory without checking its size. The sample here compares `event.data.size` with the example `MAX_IMAGE_BYTES` limit first, and downloads the same `generation` that was checked, so an overwrite between the event and the download cannot bypass the limit. If that generation no longer exists, the download fails, and the event for the newer generation handles the file. A small compressed image can still expand to many pixels, so keep the `limitInputPixels` check of `sharp` enabled.
- Source: https://firebase.google.com/docs/functions/gcp-storage-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Manage functions](./manage-functions.md)
- [Retry asynchronous functions](./retries.md)
- [Run functions locally](./local-emulator.md)
