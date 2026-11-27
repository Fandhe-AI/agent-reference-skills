---
source: https://docs.cloud.google.com/dataflow/docs/guides/customer-managed-encryption-keys
---

# Dataflow customer-managed encryption keys (CMEK)

Dataflow encrypts customer content at rest by default (Google default encryption). With Cloud KMS customer-managed encryption keys you control protection level, location, rotation, usage and access of the keys that protect pipeline state. Keys can be created manually or with Cloud KMS Autokey. This page covers setup, the key grants, creating a CMEK-protected pipeline, verifying key usage, disabling or destroying keys, CMEK-protected sources and sinks, audit logging and troubleshooting.

## Signature / Usage

### Grant Encrypter/Decrypter to the Dataflow service account

```bash
gcloud projects add-iam-policy-binding KMS_PROJECT_ID \
--member serviceAccount:service-PROJECT_NUMBER@dataflow-service-producer-prod.iam.gserviceaccount.com \
--role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Grant Encrypter/Decrypter to the Compute Engine service account

```bash
gcloud projects add-iam-policy-binding KMS_PROJECT_ID \
--member serviceAccount:service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com \
--role roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Create a pipeline protected by Cloud KMS (Java)

Dataflow does not support creating default Cloud Storage paths for temporary files when using a Cloud KMS key. Specifying `gcpTempLocation` is required.

Adapted (not in the official docs): added the missing `\` after the closing quote so `-Pdataflow-runner` is part of the same command.

```bash
mvn compile exec:java -Dexec.mainClass=org.apache.beam.examples.WordCount \
  -Dexec.args="--inputFile=gs://dataflow-samples/shakespeare/kinglear.txt \
               --output=gs://STORAGE_BUCKET/counts \
               --runner=DataflowRunner --project=PROJECT_ID \
               --gcpTempLocation=gs://STORAGE_BUCKET/tmp \
               --dataflowKmsKey=KMS_KEY" \
  -Pdataflow-runner
```

### Create a pipeline protected by Cloud KMS (Python)

```bash
python -m apache_beam.examples.wordcount \
  --input gs://dataflow-samples/shakespeare/kinglear.txt \
  --output gs://STORAGE_BUCKET/counts \
  --runner DataflowRunner \
  --region HOST_GCP_REGION \
  --project PROJECT_ID \
  --temp_location gs://STORAGE_BUCKET/tmp/ \
  --dataflow_kms_key=KMS_KEY
```

### Verify Cloud KMS key usage

Run `gcloud dataflow jobs describe JOB_ID` and search the output for the line that contains `serviceKmsKeyName`; it shows that a Cloud KMS key was used for Dataflow pipeline state encryption.

### Troubleshooting errors

The full key path looks like `projects/<project-id>/locations/<gcp-region>/keyRings/<key-ring-name>/cryptoKeys/<key-name>`.

```text
Workflow failed. Causes: Cloud KMS key <key-name> cannot be validated.
```

Verify the full key path and look for typos.

```text
Workflow failed. Causes: Cloud KMS key Permission 'cloudkms.cryptoKeyVersions.useToEncrypt' denied on resource
'projects/<project-id>/locations/<gcp-region>/keyRings/<key-ring-name>/cryptoKeys/<key-name>' (or it may not exist). cannot be validated.
```

Verify the project ID in the key path and that you have permission to use the key.

```text
Workflow failed. Causes: Cloud KMS key projects/<project-id>/locations/<gcp-region>/keyRings/<key-ring-name>/cryptoKeys/<key-name>
can't protect resources for this job. Make sure the region of the KMS key matches the Dataflow region.
```

Use a regional key in the same region as the Dataflow job.

## Notes

- Support and limitations:
  - Apache Beam Java SDK: 2.13.0 and later
  - Apache Beam Python SDK: 2.13.0 and later
  - Apache Beam Go SDK: 2.40.0 and later
  - Key location: Regional keys only; the CMEK region must equal the Dataflow job region. Multi-region and global keys are not supported. Overriding the worker region or zone to a region other than the key's makes regional keys not work.
- Cloud KMS quota impact:
  - Software CMEK keys generated in Cloud KMS: None
  - Hardware keys (Cloud HSM): Cloud HSM quotas in the project that contains the key
  - External keys (Cloud EKM): Cloud EKM quotas in the project that contains the key
- Pipeline state locations protected by Cloud KMS:
  - Persistent Disks attached to workers: Persistent Disk-based shuffle and streaming state storage
  - Dataflow Shuffle state: Batch pipelines
  - Cloud Storage buckets with temporary export or import data: Only default keys set by the user at the bucket level
  - Cloud Storage buckets with binary files containing pipeline code: Only default keys set by the user at the bucket level
  - Cloud Storage buckets with sampled pipeline data: When data sampling is enabled
  - Dataflow Streaming Engine state: Streaming pipelines
- Encryption of pipeline state artifacts:
  - Batch: Always protected by CMEK
  - Streaming created after March 7, 2024: All user data encrypted with CMEK
  - Streaming created before March 7, 2024: Not protected; drain or cancel the job and restart it to enable
- Service accounts to grant Encrypter/Decrypter on source and sink keys:
  - Cloud Storage: `service-{project_number}@gs-project-accounts.iam.gserviceaccount.com`
  - BigQuery: `bq-{project_number}@bigquery-encryption.iam.gserviceaccount.com`
  - Pub/Sub: `service-{project_number}@gcp-sa-pubsub.iam.gserviceaccount.com`
- Placeholders:
  - `PROJECT_ID`: Project ID of the project running Dataflow
  - `PROJECT_NUMBER`: Project number of the project running Dataflow
  - `KMS_PROJECT_ID`: Project ID of the project running Cloud KMS
  - `KMS_KEY`: The Cloud KMS key (full key path, or a key provisioned with Autokey)
- Sources and sinks:
  - BigQuery, Java: `withKmsKey(String kmsKey)` on the return values of `BigQueryIO.readTableRows()`, `BigQueryIO.read()`, `BigQueryIO.writeTableRows()`, `BigQueryIO.write()`
  - BigQuery, Python: `kms_key` argument in `BigQuerySource` and `BigQuerySink` (see Notes for their current names)
  - BigQuery, Go: BigQuery IOs don't support using the kms key in Go
  - Pub/Sub: Dataflow uses your topic CMEK configuration
- Source: https://docs.cloud.google.com/dataflow/docs/guides/customer-managed-encryption-keys (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source names the Java method `with_kms_key()` (the Python spelling). In Apache Beam 2.60.0, `BigQueryIO.TypedRead` and `BigQueryIO.Write` define `withKmsKey(String kmsKey)` (https://raw.githubusercontent.com/apache/beam/v2.60.0/sdks/java/io/google-cloud-platform/src/main/java/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.java, retrieved 2026-11-28); `readTableRows()` / `read()` return `TypedRead` and `writeTableRows()` / `write()` return `Write`. For Python the source's `kms_key` argument is right, but in the same Beam version `BigQuerySource` is marked `@deprecated(since='2.25.0', current="ReadFromBigQuery")` and `BigQuerySink` is "A deprecated alias for WriteToBigQuery" (`@deprecated(since='2.11.0', current="WriteToBigQuery")`); `WriteToBigQuery` takes `kms_key` (https://raw.githubusercontent.com/apache/beam/v2.60.0/sdks/python/apache_beam/io/gcp/bigquery.py, retrieved 2026-11-28).
- Corrected from the official docs: the Java example ended `--dataflowKmsKey=KMS_KEY"` followed by a line `-Pdataflow-runner` with no line continuation; a `\` was added after the closing quote.
- Job metadata is not encrypted with Cloud KMS keys (job names, parameter values, pipeline graph, job IDs, worker IP addresses).
- Irreversible: disabling or destroying the key cancels the jobs using it, and the operation is permanent. If you use Cloud EKM, disable or destroy the key in the external key manager. With Streaming Engine, take a snapshot of the job before disabling the key. Try this in a disposable project first.
- If a Cloud EKM key becomes unavailable during job or pipeline creation, the job or pipeline is canceled.
- If the Dataflow service account can no longer use the key, Dataflow halts all data ingestion and processing as soon as possible and cleans up the Google Cloud resources attached to the job. Jobs validate this periodically. Revoke the Encrypter/Decrypter role from both the Dataflow service account and the Compute Engine service account to remove access. Key rings cannot be deleted but have no billable cost or quota impact.
- The Cloud Console "Create job from template" page prompts to grant the Encrypter/Decrypter permissions to the Compute Engine and Dataflow service accounts; its "Select a customer-managed key" list only shows keys with regional scope global or the selected region (regional keys are recommended). If granting fails with `service account not found`, create the service agent manually.
- Cloud KMS Autokey: generate a key by following "Using Autokey with Dataflow resources" in the Cloud KMS documentation, then use it as `KMS_KEY`; Autokey must be enabled first.
- Cloud KMS audit logs: Dataflow provides the job ID as context to Cloud KMS callers. Admin Activity logs are always written; Data Access logs only if explicitly enabled.
- CMEK adds no cost beyond Cloud KMS key operations; it can be used in all Dataflow regions where Cloud KMS is available (see Cloud KMS pricing).
- If you are not creating new objects in a source or sink, you do not need to specify its key; for connectors without CMEK support the Dataflow CMEK settings are irrelevant.
- `gcloud dataflow jobs describe` takes `--region` (gcloud 593.0.0 help: "Defaults to 'us-central1'"); add `--region=REGION` for jobs in other regions.
- The source also shows a Go command-line example (omitted) and Console procedures.

## Related

- [security-and-permissions.md](./security-and-permissions.md)
- [access-control.md](./access-control.md)
