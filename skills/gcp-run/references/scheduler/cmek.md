---
source: https://docs.cloud.google.com/scheduler/docs/use-cmek
---

# Customer-managed encryption keys (CMEK) for Cloud Scheduler

Protect job data at rest with a symmetric Cloud KMS key that you manage. You specify one key per project and per supported Cloud Scheduler region. Generally available since November 20, 2026.

## Signature / Usage

### Enable the Cloud KMS API in the key project

```bash
gcloud services enable cloudkms.googleapis.com \
    --project=KMS_PROJECT_ID
```

### Grant the service agent access to the key

```bash
gcloud kms keys add-iam-policy-binding KEY_NAME \
    --keyring=KEY_RING \
    --location=LOCATION \
    --project=KMS_PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-cloudscheduler.iam.gserviceaccount.com \
    --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

If the API was enabled recently and the project has no jobs yet, you might first need to create the service agent with `gcloud beta services identity create --service=cloudscheduler.googleapis.com --project=PROJECT_ID`.

### Enable CMEK for a region

```bash
gcloud scheduler cmek-config update \
    --location=LOCATION \
    --kms-key-name=KEY_NAME \
    --kms-keyring=KEY_RING \
    --kms-project=KMS_PROJECT_ID
```

### Verify

```bash
gcloud scheduler cmek-config describe \
    --location=LOCATION
```

### Disable CMEK for a region

```bash
gcloud scheduler cmek-config update \
    --location=LOCATION \
    --clear-kms-key
```

## Options / Props

### What the key protects

| Target | Protected data |
|---|---|
| HTTP or HTTPS endpoint | HTTP request body and custom headers |
| Pub/Sub topic | Message payload and attributes |
| App Engine application | Not protected |

### Roles

| Task | Role | Granted on |
|---|---|---|
| Grant the service agent access to the key | Cloud KMS Admin (`roles/cloudkms.admin`) | The key, key ring, or project that contains the key |
| Enable or disable CMEK | Cloud Scheduler Admin (`roles/cloudscheduler.admin`) | The Cloud Scheduler project |
| View the configuration or operation status | Cloud Scheduler Viewer (`roles/cloudscheduler.viewer`) or Cloud Scheduler Admin | The Cloud Scheduler project |

### Organization policy constraints

| Constraint | Effect |
|---|---|
| `constraints/gcp.restrictNonCmekServices` | You can't create or update resources until a key is enabled, and you can't disable CMEK for a region |
| `constraints/gcp.restrictCmekCryptoKeyProjects` | The key must come from an approved project |

Jobs that target an App Engine application aren't subject to these policies.

## Notes

- The key ring must be in the same region as the protected Cloud Scheduler region; it can be in a different project. The key must use the symmetric encryption algorithm.
- Enabling, changing or disabling a key is asynchronous and returns a long-running operation; check it with `gcloud scheduler operations describe`.
- Enabling a key encrypts new, updated and existing jobs in that project and region. Disabling CMEK returns existing jobs to Google default encryption.
- Rotating the key in Cloud KMS doesn't automatically re-encrypt existing jobs or move new jobs to the new primary version.
- Don't disable or destroy an earlier key version that a region still uses. First update `cmek-config` to a different key or disable CMEK for the region; otherwise job management operations and executions in that region fail. Destroying a key version permanently blocks access and can cause unrecoverable data loss.
- If you revoke `roles/cloudkms.cryptoKeyEncrypterDecrypter` from the service agent, the encrypted job data can't be accessed: active job executions fail, and you can't create CMEK-integrated jobs or view or list CMEK-encrypted jobs (you can still delete them).
- `FAILED_PRECONDITION` with "Your project is currently not compatible with CMEK in Cloud Scheduler": existing jobs haven't been migrated to support CMEK. Check that the service agent has `roles/cloudscheduler.serviceAgent` (or `roles/pubsub.publisher` on each target topic) and fix Pub/Sub jobs with invalid topic names, then open a support request to complete the migration.
- Adapted from the official docs: the source says "customer headers" for HTTP targets; this page reads it as custom headers.
- Source: https://docs.cloud.google.com/scheduler/docs/use-cmek (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/scheduler/docs/release-notes (November 20, 2026 entry; retrieved 2026-12-24)

## Related

- [access-control.md](./access-control.md)
- [http-target-auth.md](./http-target-auth.md)
- [locations.md](./locations.md)
