---
source: https://docs.cloud.google.com/managed-spark/docs/guides/cmek-serverless
---

# CMEK for serverless batches and sessions

Use customer-managed encryption keys (CMEK) in Cloud KMS to encrypt data that Managed Service for Apache Spark serverless writes to persistent disk and to the staging bucket, and to encrypt batch job arguments. By default customer content is encrypted at rest with Google default encryption.

## Signature / Usage

### Key resource name

```text
projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
```

### Grant the Managed Service for Apache Spark Service Agent use of the key

```bash
gcloud projects add-iam-policy-binding KMS_PROJECT_ID \
--member serviceAccount:service-PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
--role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/guides/cmek-serverless (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Formerly Google Cloud Serverless for Apache Spark / Dataproc Serverless (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The API stays `dataproc.googleapis.com`.
- Parameters: `kmsKey` (in the batch, session or session template `ExecutionConfig`) takes your key, or with Autokey the key handle resource name; `stagingBucket` (same place) takes the name of a Cloud Storage bucket on which you added your key; `--resource-type` for Autokey key handle creation is `dataproc.googleapis.com/Batch` or `dataproc.googleapis.com/Session`.
- Service accounts that must be able to use the key (Cloud KMS CryptoKey Encrypter/Decrypter, `roles/cloudkms.cryptoKeyEncrypterDecrypter`): the Compute Engine Service Agent service account (if it is not listed on the IAM page, click "Include Google-provided role grants"), the Managed Service for Apache Spark Service Agent service account (example above), and the Cloud Storage Service Agent service account (the source's step is to add your key on the bucket).
- When you use a CMEK you create the key and manage access to it, and you can revoke access to prevent decryption of your DEKs and data.
- Beginning April 23, 2024: Managed Service for Apache Spark also uses your CMEK to encrypt batch job arguments (the `cryptoKeyEncrypterDecrypter` role must be assigned to the Service Agent service account); `batches.list` returns an `unreachable` field listing batches with job arguments that couldn't be decrypted, and `batches.get` gives more information on them.
- The key must be in the same location as the encrypted resource: for example a CMEK for a batch in `us-central1` must be in `us-central1`.
- Cloud KMS Autokey: enable Autokey on the folder that contains your project, create a key handle with `--resource-type` set to `dataproc.googleapis.com/Batch` or `dataproc.googleapis.com/Session`, grant permissions to the service accounts and configure the batch or session workload as in the manual steps, and specify the key handle resource name in place of the key resource name in the `kmsKey` field.
- Manual steps: create a key, copy its resource name, grant the three service agents the role, enable the Cloud KMS API on the project that runs the resources, add the key on the bucket, then specify `kmsKey` and `stagingBucket` when you submit a batch workload or create an interactive session or runtime profile (session template). If the Managed Service for Apache Spark Service Agent role is not attached to the service agent, add `serviceusage.services.use` to a custom role attached to it.
- `KMS_PROJECT_ID` is the project that runs Cloud KMS (it can also be the project that runs the resources); `PROJECT_NUMBER` is the project number (not the project ID) of the project that runs the resources.
- In the Console, set the key under Create a runtime profile, Additional configuration, Network and security, Encryption, Cloud KMS key, and the bucket under Runtime configuration, Staging bucket.

## Related

- [customer-managed-encryption.md](./customer-managed-encryption.md)
- [iam-serverless.md](./iam-serverless.md)
- [principals.md](./principals.md)
