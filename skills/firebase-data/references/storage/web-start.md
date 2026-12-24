---
source: https://firebase.google.com/docs/storage/web/start
---

# Get started on the Web

Create a bucket and connect the JavaScript SDK to it.

## Signature / Usage

1. Upgrade the project to the Blaze plan.
2. In the console, open **Databases & Storage** > **Storage**, click **Get started**, select a location and configure the Security Rules.
3. Initialize the SDK with the bucket name:

```js
import { initializeApp } from "firebase/app";
import { getStorage } from "firebase/storage";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
  storageBucket: 'BUCKET_NAME'
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Cloud Storage and get a reference to the service
const storage = getStorage(app);
```

### Another bucket

```js
import { getApp } from "firebase/app";
import { getStorage } from "firebase/storage";

// Get a non-default Storage bucket
const firebaseApp = getApp();
const storage = getStorage(firebaseApp, "gs://my-custom-bucket");
```

### Another Firebase app

```js
import { getStorage } from "firebase/storage";

// Get the default bucket from a custom firebase.app.App
const storage1 = getStorage(customApp);

// Get a non-default bucket from a custom firebase.app.App
const storage2 = getStorage(customApp, "gs://my-custom-bucket");
```

### Imported bucket

Give Firebase access to the existing files of a bucket that you import:

```bash
gcloud storage objects update --recursive --add-acl-grant=entity=user-service-PROJECT_NUMBER@gcp-sa-firebasestorage.iam.gserviceaccount.com,role=OWNER gs://BUCKET_NAME
```

## Options / Props

| `storageBucket` | Bucket |
| --- | --- |
| `PROJECT_ID.firebasestorage.app` | Default bucket created on or after September 2024 |
| `PROJECT_ID.appspot.com` | Legacy default bucket |

## Notes

- By default only authenticated users can read or write. The official page suggests public rules to start without Authentication. That opens the bucket to everyone, including people who do not use your app, so set up Authentication instead or use the emulator.
- Several buckets are useful for different regions or storage classes. A second Firebase app lets one user stay signed in with several accounts.
- The `gcloud` command changes the ACL of every object in the bucket. New buckets do not need it.
- Before launch: enable App Check, set up budget alerts and monitor usage.
- Source: https://firebase.google.com/docs/storage/web/start (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Create references](./web-create-reference.md)
- [Upload files](./web-upload-files.md)
- [Security Rules](./security.md)
