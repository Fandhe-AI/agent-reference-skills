---
source: https://docs.cloud.google.com/developer-device-platform/device-run/share-storage
---

# Share Cloud Storage buckets with the Developer Device Platform

Developer Device Platform (DDP) has a dedicated service agent that reads and writes Cloud Storage with its own credentials. Both the calling principal of `CreateSession` and the service agent need Cloud Storage permissions on the referenced buckets. Status: Preview.

## Signature / Usage

### Grant the caller access

```bash
gcloud storage buckets add-iam-policy-binding gs://INPUT_BUCKET_NAME \
  --member="serviceAccount:CALLER_SERVICE_ACCOUNT" \
  --role="roles/storage.objectViewer"

gcloud storage buckets add-iam-policy-binding gs://OUTPUT_BUCKET_NAME \
  --member="serviceAccount:CALLER_SERVICE_ACCOUNT" \
  --role="roles/storage.objectUser"
```

### Grant the service agent read access on a bucket in another project

Adapted (not in the official docs): the literal `<var>` tags that the source shows around the placeholders are removed.

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-devicerun.iam.gserviceaccount.com" \
    --role="roles/storage.objectViewer"
```

## Options / Props

### Caller permissions (required from January 18, 2027)

| Bucket | Permissions | Example role |
|---|---|---|
| Input (test binaries, APKs, IPAs, pushed files) | `storage.objects.get` | `roles/storage.objectViewer` |
| Output | `storage.objects.create`, `storage.objects.delete` | `roles/storage.objectUser` |
| Smart sharding | `storage.objects.get`, `storage.objects.create`, `storage.objects.delete` | `roles/storage.objectUser` |

### Service agent

| Item | Value |
|---|---|
| Service agent | `service-PROJECT_NUMBER@gcp-sa-devicerun.iam.gserviceaccount.com`, created the first time DDP is used in a project. |
| Service agent role | `roles/devicerun.serviceAgent`, assigned at the project level when the Device Run API (`devicerun.googleapis.com`) is enabled. |
| Read access for buckets in other projects | `roles/storage.objectViewer` on the bucket. |
| Write access (not recommended) | `roles/storage.objectUser` |

## Notes

- Starting January 18, 2027, the caller needs these permissions directly; grant them before that date to avoid `403` (`PERMISSION_DENIED`) errors (2026-11-19 release note).
- Prefer bucket-level grants, as in the commands above, over project-wide ones. Sharing is needed for the service agent when the bucket is in a different project or has bucket-level access restrictions; the source recommends against placing output files in buckets outside the project where DDP was triggered.
- Validation: if the caller or the service agent cannot access the specified buckets, the session fails to start.
- Related docs named by the source: service agent types, the list of all service agents, and Cloud Storage roles and permissions (IAM documentation).
- Release notes: https://docs.cloud.google.com/developer-device-platform/release-notes (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/developer-device-platform/device-run/share-storage (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [device-run.md](./device-run.md)
- [android-instrument.md](./android-instrument.md)
- [ios.md](./ios.md)
