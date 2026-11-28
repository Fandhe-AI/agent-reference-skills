---
source: https://docs.cloud.google.com/transcoder/docs/how-to/before-you-begin
---

# Before You Begin with the Transcoder API

Setup steps for the Transcoder API: create a Google Cloud project, enable the API, create authentication credentials, grant IAM roles, and create a Cloud Storage bucket for transcoder job output files.

## Signature / Usage

### Create a Cloud Storage bucket for output

Create the bucket in the same location as your Transcoder API jobs (see the Media assets section of the Locations page). Console steps in short: Cloud Storage **Buckets** page, **Create**, enter a unique bucket name (do not include sensitive information, because the bucket namespace is global and publicly visible), choose a location, set the default class to **Standard**, choose access control and data protection options, **Create**, then **Create Folder** for the encoded video outputs.

The source page has no code block. The snippet below creates a Cloud Storage bucket from the command line.

```bash
gcloud storage buckets create gs://BUCKET_NAME
```

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/how-to/before-you-begin (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/livestream/docs/how-to/before-you-begin
- The borrowed command has no location flag; this page asks for a bucket in the same location as your Transcoder API jobs.
- The "Create a project" section of the source contains only a note: add the IAM role `roles/storage.admin` to your Google account for more control over your project's Cloud Storage buckets. The console steps for enabling the API and creating credentials are not reproduced in the twin.
- Permissive: `roles/storage.admin` gives administrative control over the project's Cloud Storage buckets; grant it only if you need that control.
- Bucket options from the console steps: hierarchical namespace cannot be enabled on existing buckets; the **Prevent public access** setting cannot be changed if it is enforced at an organization policy.
- Cloud Storage is covered by `gcp-storage`; IAM in general by `gcp-foundation`.

## Related

- [transcode-video.md](./transcode-video.md)
- [access-control.md](./access-control.md)
- [create-pub-sub.md](./create-pub-sub.md)
