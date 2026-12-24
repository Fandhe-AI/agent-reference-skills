---
source: https://firebase.google.com/docs/storage/gcp-integration
---

# Google Cloud integration

The files are in an ordinary Google Cloud Storage bucket, so its APIs, `gcloud storage`, versioning and lifecycle rules also apply.

## Signature / Usage

### Node.js library

Adapted (not in the official docs): the deprecated `google-cloud` package is replaced with `@google-cloud/storage`.

```js
const {Storage} = require('@google-cloud/storage');

// Enable Cloud Storage
const gcs = new Storage({
  projectId: 'grape-spaceship-123',
  keyFilename: '/path/to/keyfile.json'
});

// Reference an existing bucket.
const bucket = gcs.bucket('BUCKET_NAME');

// Upload a local file to a new file to be created in your bucket.
bucket.upload('/photos/zoo/zebra.jpg', function(err, file) {
  if (!err) {
    // "zebra.jpg" is now in your bucket.
  }
});

// Download a file from your bucket.
bucket.file('giraffe.jpg').download({
  destination: '/photos/zoo/giraffe.jpg'
}, function(err) {});
```

### Move and delete with gcloud

```bash
gcloud storage mv gs://OLD_BUCKET_REFERENCE gs://NEW_BUCKET_REFERENCE
```

Delete all files under a path:

```bash
gcloud storage rm -r gs://BUCKET_NAME/PATH_TO_DELETE
```

Delete all files in a bucket but keep the bucket:

Adapted (not in the official docs): the URL is quoted so that the shell does not expand `**`.

```bash
gcloud storage rm -r "gs://BUCKET_NAME/**"
```

### Object versioning

```bash
gcloud storage buckets update gs://BUCKET_NAME --versioning
```

### Lifecycle

Delete every file one day after its creation:

```json
{
  "lifecycle": {
    "rule":
    [
      {
        "action": {"type": "Delete"},
        "condition": {"age": 1}
      }
    ]
  }
}
```

```bash
gcloud storage buckets update gs://BUCKET_NAME --lifecycle-file=lifecycle.json
```

## Options / Props

| Topic | Detail |
| --- | --- |
| Access control | Google Cloud APIs use IAM and ACLs, not Firebase Authentication or Security Rules |
| Service account | `service-PROJECT_NUMBER@gcp-sa-firebasestorage.iam.gserviceaccount.com` |
| VPC Service Controls | Restrict access to buckets to a security perimeter |
| Request rates | Buckets scale automatically, but ramp up high request rates gradually |

| Console action (**Files** tab) | Steps |
| --- | --- |
| Upload | **Upload file**, select files, **Open** |
| Download / delete | Select the boxes, then **Download** / **Delete** |
| New folder | Click the folder icon, enter a name, **Add folder** |
| New download URL | Click the file, expand **File location**, **Create new download URL**; **revoke** removes the old one |

## Notes

- **`rm -r` deletes without a confirmation prompt.** Check the path first with `gcloud storage ls`. `gcloud storage rm -r gs://BUCKET_NAME` also deletes the bucket; deleting the default bucket can break the Firebase SDKs in the project.
- A lifecycle rule applies to **all** files that meet its conditions, including existing ones. The example has only `age`, so it deletes every file in the bucket after a day. Keep files with a different lifetime in another bucket.
- `--lifecycle-file` replaces all existing lifecycle rules of the bucket. To keep them, read them first with `gcloud storage buckets describe gs://BUCKET_NAME` and include them in the file.
- With versioning, old versions are stored and billed. Reads return the latest version; restore an older one with the Google Cloud tools.
- In a legacy `*.appspot.com` bucket, App Engine files share the bucket. Public Security Rules expose them too.
- A project with a former Datastore Master/Slave app or a domain-prefixed ID (`domain.com:project-1234`) cannot use Cloud Storage for Firebase.
- Corrected: the official example requires `google-cloud`. npm marks that package as deprecated and points to `@google-cloud/storage`.
- Source: https://docs.cloud.google.com/storage/docs/managing-lifecycles (replacement of existing rules, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/manage-stored-files (console actions, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/google-cloud (deprecation notice, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/@google-cloud/storage/v/9.1.0 (`Storage` class, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/gcp-integration (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Admin SDK](./admin-start.md)
- [Monitor usage](./monitor-storage.md)
