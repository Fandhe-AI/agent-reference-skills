---
source: https://docs.cloud.google.com/livestream/docs/how-to/before-you-begin
---

# Before You Begin with the Live Stream API

Covers creating a Google Cloud project, enabling the Live Stream API, creating authentication credentials, granting IAM roles, creating a Cloud Storage bucket for the live stream output files, and installing an encoder to generate input streams.

## Signature / Usage

### Create a Cloud Storage bucket

Create a bucket to hold the live stream manifest and segment files. Replace `BUCKET_NAME` with a bucket name that meets the bucket naming requirements.

```bash
gcloud storage buckets create gs://BUCKET_NAME
```

### Install an encoder

The page uses `ffmpeg` to generate input streams. Install it in Cloud Shell with:

```bash
sudo apt install ffmpeg
```

## Notes

- The source suggests adding the IAM role `roles/storage.admin` to your Google Account for more control over your project's Cloud Storage buckets. Per the Cloud Storage roles reference, Storage Admin "Grants full control of objects and buckets"; grant it only to accounts that need that control.
- Bucket settings named in the source's Console steps: default storage class **Standard**; hierarchical namespace is optional and cannot be enabled in existing buckets; you choose whether the bucket enforces public access prevention, and that setting cannot be changed if it is enforced at an organization policy.
- The Console path (Buckets page, **Create**) is also described in the source and is omitted here, as are the project-creation steps.
- The source links to authentication credentials (https://docs.cloud.google.com/livestream/docs/authentication) and to IAM roles (see [access-control.md](./access-control.md)).
- Cloud Storage is covered by the `gcp-storage` skill; IAM in general and credentials by `gcp-foundation`.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/before-you-begin (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/storage (Storage Admin role description; retrieved 2026-11-14)

## Related

- [access-control.md](./access-control.md)
- [overview.md](./overview.md)
