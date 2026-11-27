---
source: https://docs.cloud.google.com/data-fusion/docs/how-to/customer-managed-encryption-keys
---

# Customer-managed encryption keys (CMEK) in Cloud Data Fusion

By default Cloud Data Fusion encrypts customer content at rest (Google default encryption). With CMEK in Cloud KMS you control key protection level, location, rotation, usage and access. CMEK covers data written to Google internal resources in tenant projects and data written by pipelines: pipeline logs and metadata, Managed Service for Apache Spark cluster metadata (persistent disks and the staging bucket), and Cloud Storage, BigQuery, Pub/Sub and Spanner data sinks, actions and sources. Key usage tracking is supported for the `Instance` resource. CMEK is not supported in Google Cloud Observability.

## Signature / Usage

### Key resource name

The key resource name has the form `projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME`. The key ring location must match the instance region; multi-region or global keys aren't allowed at the instance level.

### Grant the key to the project's service agents

Grant the Cloud KMS CryptoKey Encrypter/Decrypter role (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) to:

- **Required**: the Cloud Data Fusion service agent, `service-PROJECT_NUMBER@gcp-sa-datafusion.iam.gserviceaccount.com`, so that Cloud Data Fusion can use CMEK to encrypt any customer data stored in tenant projects.
- **Required**: the Compute Engine service agent (by default granted the Compute Engine Service Agent role), `service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`, to encrypt persistent disk (PD) metadata written by the Managed Service for Apache Spark cluster running in your pipeline.
- **Required**: the Cloud Storage service agent, `service-PROJECT_NUMBER@gs-project-accounts.iam.gserviceaccount.com`, to encrypt the bucket that stores and caches pipeline information, data written to the cluster staging bucket and any other Cloud Storage buckets in your project used by your pipeline.
- **Required**: the Google Cloud Dataproc Service Agent, `service-PROJECT_NUMBER@dataproc-accounts.iam.gserviceaccount.com`.
- **Optional**: if your pipeline uses BigQuery, the BigQuery service account `bq-PROJECT_NUMBER@bigquery-encryption.iam.gserviceaccount.com`; if it uses Pub/Sub, `service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com`; if it uses Spanner, `service-PROJECT_NUMBER@gcp-sa-spanner.iam.gserviceaccount.com`.

### Create an instance with CMEK (REST)

```bash
export PROJECT=PROJECT_ID
export LOCATION=REGION
export INSTANCE=INSTANCE_ID
export DATA_FUSION_API_NAME=datafusion.googleapis.com
export KEY=KEY_NAME
```

Adapted (not in the official docs): the body is no longer inside single quotes only, so `$KEY` is expanded; the URL uses `$INSTANCE` instead of the literal `INSTANCE`, is quoted, uses the Discovery parameter name `instanceId`, and the field is `keyReference` as in the Discovery document.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" "https://$DATA_FUSION_API_NAME/v1/projects/$PROJECT/locations/$LOCATION/instances?instanceId=$INSTANCE" -X POST -d '{"description": "CMEK-enabled CDF instance created through REST.", "type": "BASIC", "cryptoKeyConfig": {"keyReference": "'"$KEY"'"} }'
```

### Change the key for pipeline sinks

Runtime argument (current pipeline only): in Pipeline Studio, drop-down next to **Run**, name `gcp.cmek.key.name`, value the key resource ID. System preference (all pipelines in the instance): **SYSTEM ADMIN** > **Configuration** > **System Preferences** > **Edit System Preferences**, key `gcp.cmek.key.name`.

## Options / Props

### Behavior of the key in supported plugins

| Supported plugins | Behavior of key |
|---|---|
| Cloud Data Fusion sinks: Cloud Storage | Encrypts data written to any bucket created by the plugin. If the bucket already exists, this value is ignored. |
| Cloud Data Fusion sinks: Cloud Storage multi-file | Encrypts data written to any bucket created by the plugin. |
| Cloud Data Fusion sinks: BigQuery | Encrypts data written to any bucket, dataset or table created by the plugin. |
| Cloud Data Fusion sinks: BigQuery multi-table | Encrypts data written to any bucket, dataset or table created by the plugin. |
| Cloud Data Fusion sinks: Pub/Sub | Encrypts data written to any topic created by the plugin. If the topic already exists, this value is ignored. |
| Cloud Data Fusion sinks: Spanner | Encrypts data written to any database created by the plugin. If the database already exists, this value is ignored. |
| Cloud Data Fusion actions: Cloud Storage Create, Cloud Storage Copy, Cloud Storage Move, Cloud Storage Done File Marker | Encrypts data written to any bucket created by the plugin. If the bucket already exists, this value is ignored. |
| Cloud Data Fusion actions: BigQuery Execute | Encrypts data written to the dataset or table that the plugin creates to store the query results. It's only applicable if you store the query results in a BigQuery table. |
| Cloud Data Fusion sources: BigQuery source | Encrypts data written to any bucket created by the plugin. If the bucket already exists, this value is ignored. |
| Cloud Data Fusion SQL engine: BigQuery Pushdown Engine | Encrypts data written to any bucket, dataset, or table created by the plugin. |

## Notes

- CMEK is available in all editions of Cloud Data Fusion version 6.5.0 and later. Keys must be in the same region as the instance; global keys are not supported (plugins such as the BigQuery sink can use multi-regional keys).
- Warning (from the source): if you disable the key the instance uses, the instance stops working and you can't access the UI; re-enable the key (takes a few minutes). If you destroy the primary key version initially used to encrypt an instance, the instance stops working, you cannot recover any data used by it, and you are still charged until the instance is deleted.
- The pipeline's own service account does not need the Encrypter/Decrypter role; if you get `service account not found`, you might need to manually create the service agent.
- The key applies only to newly created resources; manually apply the CMEK key to resources that already exist.
- Pre-created compute profiles use the instance key for persistent disk and staging bucket metadata. To use another key, create a new Managed Service for Apache Spark compute profile (recommended; Enterprise edition only) or edit an existing profile (Developer, Basic or Enterprise); to encrypt the staging bucket, pass a CMEK-enabled bucket in the profile. Cloud Data Fusion 6.9.2 supports passing the temp bucket as an argument.
- Corrected from the official docs: the source's REST command used `https://$DATA_FUSION_API_NAME/v1/projects/$PROJECT/locations/$LOCATION/instances?instance_id=INSTANCE` (unquoted, with the literal word `INSTANCE` although the previous block exports `INSTANCE=INSTANCE_ID`) and `-d '{... "cryptoKeyConfig": {"key_reference": "$KEY"} }'` (inside single quotes, so the shell never expands `$KEY`). The Discovery document names the query parameter `instanceId` and the `CryptoKeyConfig` field `keyReference`.
- Replace `PROJECT_ID` with the customer project that hosts the instance, `REGION` with a region close to your location (for example `us-east1`), `INSTANCE_ID` with the name of the instance and `KEY_NAME` with the full resource name of the CMEK key.
- Managed Service for Apache Spark is the name used in the source for what was formerly called Dataproc. The source also shows Console steps.
- Source: https://docs.cloud.google.com/data-fusion/docs/how-to/customer-managed-encryption-keys (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [access-control.md](./access-control.md)
- [create-instance.md](./create-instance.md)
