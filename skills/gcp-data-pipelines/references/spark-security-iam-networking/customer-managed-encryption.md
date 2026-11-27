---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/customer-managed-encryption
---

# Customer-managed encryption keys (CMEK) for clusters

Use Cloud KMS keys (CMEK) to encrypt cluster persistent disks, job argument data, the staging bucket, and workflow template job arguments. By default this data is encrypted with a Google-generated data encryption key (DEK) and key encryption key (KEK); CMEK lets you control the KEK. CMEK differs from Customer-Supplied Encryption Keys (CSEK).

## Signature / Usage

### Key resource name

```text
projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
```

### Let the Service Agent use the key

```bash
gcloud projects add-iam-policy-binding KMS_PROJECT_ID \
--member serviceAccount:service-PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com \
--role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Encrypt persistent disk data (`--gce-pd-kms-key`)

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --gce-pd-kms-key='projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME' \
    other arguments ...
```

Verify the key setting:

```bash
gcloud dataproc clusters describe CLUSTER_NAME \
    --region=REGION
```

```text
...
configBucket: dataproc- ...
  encryptionConfig:
    gcePdKmsKeyName: projects/project-id/locations/region/keyRings/key-ring-name/cryptoKeys/key-name
...
```

### Encrypt persistent disk and job argument data (`--kms-key`)

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --kms-key='projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME' \
    other arguments ...
```

```text
...
configBucket: dataproc- ...
  encryptionConfig:
  gcePdKmsKeyName: projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
  kmsKey: projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
...
```

### Encrypt the staging bucket data

Create your own bucket with CMEK, then pass it with `--bucket`:

```text
gcloud dataproc clusters create CLUSTER_NAME \
    --region=REGION \
    --bucket=CMEK_BUCKET_NAME \
    other arguments ...
```

CMEK-enabled buckets can also be passed to jobs that take bucket arguments:

Adapted (not in the official docs): the source writes the indentation and the separators between `--` and the bucket arguments as non-breaking spaces (U+00A0), which the shell does not treat as word separators; they were replaced with ordinary spaces.

```bash
gcloud dataproc jobs submit pyspark gs://cmek-bucket/wordcount.py \
    --region=region \
    --cluster=cluster-name \
    -- gs://cmek-bucket/shakespeare.txt gs://cmek-bucket/counts
```

### Workflow template job arguments

```text
gcloud dataproc workflow-templates create my-template-name \
    --region=region \
    --kms-key='projects/project-id/locations/region/keyRings/key-ring-name/cryptoKeys/key-name' \
    other arguments ...
```

```bash
gcloud dataproc workflow-templates describe TEMPLATE_NAME \
    --region=REGION
```

```text
...
id: my-template-name
encryptionConfig:
kmsKey: projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
...
```

REST: `WorkflowTemplate.EncryptionConfig.kmsKey` in a `workflowTemplates.create` request; the `workflowTemplates.get` response contains:

```text
...
"id": "my-template-name",
"encryptionConfig": {
  "kmsKey": "projects/project-id/locations/region/keyRings/key-ring-name/cryptoKeys/key-name"
},
```

## Notes

- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/configuring-clusters/customer-managed-encryption (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Formerly Dataproc on Compute Engine (renamed Managed Service for Apache Spark, https://docs.cloud.google.com/managed-spark/docs/release-notes, retrieved 2026-11-28). The gcloud group stays `dataproc`.
- What each setting encrypts: `--gce-pd-kms-key` (REST `ClusterConfig.EncryptionConfig.gcePdKmsKeyName`) encrypts data on persistent disks attached to cluster VMs; `--kms-key` (REST `Cluster.EncryptionConfig.kmsKey`) encrypts persistent disk data and job argument data (for example a query string submitted with a Spark SQL job); a CMEK bucket passed with `--bucket` (REST `ClusterConfig.configBucket`) holds cluster metadata, job driver output and other data written to the staging bucket; `--kms-key` on `gcloud dataproc workflow-templates create` (REST `WorkflowTemplate.EncryptionConfig.kmsKey`) encrypts workflow template job arguments and queries.
- Grant the Cloud KMS CryptoKey Encrypter/Decrypter role (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) to each of the Compute Engine Service Agent, Cloud Storage Service Agent and Managed Service for Apache Spark Service Agent service accounts on your project; the example shows the binding for the Managed Service for Apache Spark Service Agent only. `KMS_PROJECT_ID` is the project that contains the Cloud KMS key; `PROJECT_NUMBER` is the project number (not the project ID) of the project that runs Managed Service for Apache Spark resources.
- The key must be in the same location as the encrypted resource: for example a CMEK used for a resource in `us-central1` must also be in `us-central1`.
- Use either `--gce-pd-kms-key` or `--kms-key`, but not both. In REST, include either `gcePdKmsKeyName` or `kmsKey`, but not both, in a cluster creation request.
- Autokey can automate key creation: it generates key rings and keys on demand, and creates the service agents and grants them the required IAM roles.
- If the Managed Service for Apache Spark Service Agent role is not attached to the service agent, add `serviceusage.services.use` to a custom role attached to it. For workflow template CMEK also enable the Cloud KMS API on the project that runs the resources.
- Managed Service for Apache Spark doesn't manage customer managed encryption keys on your Cloud Storage bucket. Using a bucket with a customer-managed encryption key can slow write times to large files.
- Cloud External Key Manager (Cloud EKM): same steps as CMEK, but your key points to a URI for the externally managed key. Creation failures from EKM, the partner system or their communication are logged in Cloud Logging (View Log tab); with Cloud Shell, errors are also shown in the terminal.
- Adapted from the official docs: the `gcloud dataproc jobs submit pyspark` example writes `-- gs://cmek-bucket/shakespeare.txt gs://cmek-bucket/counts` (and its indentation) with non-breaking spaces (U+00A0) instead of spaces; ordinary spaces are used here.
- Commands with `other arguments ...` are shown as `text` because the source elides arguments. The source also shows REST verification, repeated `describe` outputs, the staging bucket REST variant and a Console key-copy tip.

## Related

- [cmek-serverless.md](./cmek-serverless.md)
- [service-accounts.md](./service-accounts.md)
- [security-best-practices.md](./security-best-practices.md)
