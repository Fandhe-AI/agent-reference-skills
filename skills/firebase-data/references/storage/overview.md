---
source: https://firebase.google.com/docs/storage
---

# Cloud Storage for Firebase

Stores and serves user files such as images, audio and video in a Google Cloud Storage bucket, directly from clients and protected by Security Rules.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/storage/web/start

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

## Options / Props

| Capability | Description |
| --- | --- |
| Robust transfers | Uploads and downloads resume where they stopped |
| Security | Firebase Authentication and Security Rules by file name, size, content type and metadata; VPC Service Controls |
| Server access | Admin SDK and Google Cloud Storage APIs on the same bucket |

| Bucket | Name | Location | No-cost usage |
| --- | --- | --- | --- |
| Default, created after September 2024 | `PROJECT_ID.firebasestorage.app` | Any Cloud Storage location except configurable dual-regions | "Always Free" tier in `US-CENTRAL1`, `US-EAST1`, `US-WEST1` |
| Legacy default | `PROJECT_ID.appspot.com` | An App Engine location, tied to the project's default Google Cloud resources | 5 GB stored; 1 GB downloads, 20,000 uploads and 50,000 downloads per day |

## Notes

- The project must be on the pay-as-you-go Blaze plan, also for an existing default bucket. Set up budget alerts.
- The location of a bucket cannot be changed. Create more buckets for other regions or storage classes.
- Steps: add the SDK, create a reference, upload or download, secure the files with rules, and optionally create download URLs.
- Source: https://firebase.google.com/docs/storage/locations (locations, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024 (bucket names and pricing, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on the Web](./web-start.md)
- [Security Rules](./security.md)
- [FAQ and troubleshooting](./faq-and-troubleshooting.md)
