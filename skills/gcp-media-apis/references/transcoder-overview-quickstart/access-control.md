---
source: https://docs.cloud.google.com/transcoder/docs/access-control
---

# Transcoder API Access Control

The Transcoder API uses IAM for access control, configured at the project level (for example, granting developers access to list and get all jobs within a project). Every Transcoder API method requires the caller to have the necessary permissions. When you create your first job, the API creates a service account that by default has access to all of your project's Cloud Storage buckets and Pub/Sub topics.

## Signature / Usage

### Service account created on the first job

The source page has no code block. Creating a job (below) triggers creation of the service account `service-PROJECT_NUMBER@gcp-sa-transcoder.iam.gserviceaccount.com`, where `PROJECT_NUMBER` is the project number of your project with the Transcoder API enabled. The account is granted the Transcoder Service Agent role (`roles/transcoder.serviceAgent`) and can download and upload files to your project's Cloud Storage buckets and publish status updates to your project's Pub/Sub topics.

```bash
gcloud transcoder jobs create \
  --input-uri="gs://STORAGE_BUCKET_NAME/STORAGE_INPUT_VIDEO" \
  --location=LOCATION \
  --output-uri="gs://STORAGE_BUCKET_NAME/STORAGE_OUTPUT_FOLDER/"
```

### Limiting access

Remove the Transcoder Service Agent role from the service account and replace it with more fine-grained access:

1. In the Google Cloud console, go to the IAM page (**Permissions** tab), find the service account with the Transcoder Service Agent role, select the edit button and delete that role.
2. For each Cloud Storage bucket: open the bucket, **Permissions** tab, **Add**, type the service account name in **New principals**, select the role **Storage Object Admin** (`roles/storage.objectAdmin`), **Save**.
3. (Optional) For any configured Pub/Sub topic: open the topic, **Permissions** tab, **Add principal**, type the service account name, select the role **Pub/Sub Publisher** (`roles/pubsub.publisher`), **Save**.

## Options / Props

### Required permissions

Method names are shortened so that each method's full name begins with `projects.locations`.

| Method | Required permission |
|---|---|
| `jobs.create` | `transcoder.jobs.create` on the parent Google Cloud project |
| `jobs.delete` | `transcoder.jobs.delete` on the parent Google Cloud project |
| `jobs.get` | `transcoder.jobs.get` on the parent Google Cloud project |
| `jobs.list` | `transcoder.jobs.list` on the parent Google Cloud project |
| `jobTemplates.create` | `transcoder.jobTemplates.create` on the parent Google Cloud project |
| `jobTemplates.delete` | `transcoder.jobTemplates.delete` on the parent Google Cloud project |
| `jobTemplates.get` | `transcoder.jobTemplates.get` on the parent Google Cloud project |
| `jobTemplates.list` | `transcoder.jobTemplates.list` on the parent Google Cloud project |

### Roles

| IAM role | Permissions |
|---|---|
| Transcoder Viewer (`roles/transcoder.viewer`): Viewer of all transcoder resources. | `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transcoder.jobTemplates.get`, `transcoder.jobTemplates.list`, `transcoder.jobTemplates.listEffectiveTags`, `transcoder.jobTemplates.listTagBindings`, `transcoder.jobs.get`, `transcoder.jobs.list`, `transcoder.jobs.listEffectiveTags`, `transcoder.jobs.listTagBindings` |
| Transcoder Admin (`roles/transcoder.admin`): Full access to all transcoder resources. | `resourcemanager.projects.get`, `resourcemanager.projects.list`, `transcoder.*`: `transcoder.jobTemplates.create`, `transcoder.jobTemplates.createTagBinding`, `transcoder.jobTemplates.delete`, `transcoder.jobTemplates.deleteTagBinding`, `transcoder.jobTemplates.get`, `transcoder.jobTemplates.list`, `transcoder.jobTemplates.listEffectiveTags`, `transcoder.jobTemplates.listTagBindings`, `transcoder.jobs.create`, `transcoder.jobs.createTagBinding`, `transcoder.jobs.delete`, `transcoder.jobs.deleteTagBinding`, `transcoder.jobs.get`, `transcoder.jobs.list`, `transcoder.jobs.listEffectiveTags`, `transcoder.jobs.listTagBindings` |

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/access-control (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/transcoder/docs/transcode-video
- The roles `roles/owner` and `roles/editor` grant the permissions associated with `roles/transcoder.admin`; `roles/viewer` grants the permissions associated with `roles/transcoder.viewer`. These basic roles include permissions for other Google Cloud services as well.
- Permissive default: by default the Transcoder API has access to all of your project's Cloud Storage buckets and Pub/Sub topics. Remove the Transcoder Service Agent role and grant per-bucket and per-topic access (steps above) to narrow this.
- It can take up to 7 minutes for the API service account to deploy. If you try to create a job and receive a permissions error, try again after waiting 7 minutes.
- IAM in general is covered by `gcp-foundation`; Cloud Storage by `gcp-storage`; Pub/Sub by `gcp-messaging-workflows`.

## Related

- [before-you-begin.md](./before-you-begin.md)
- [create-pub-sub.md](./create-pub-sub.md)
- [overview.md](./overview.md)
