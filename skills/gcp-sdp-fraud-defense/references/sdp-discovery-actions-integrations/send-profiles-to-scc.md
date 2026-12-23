---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/send-profiles-to-scc
---

# Publish Data Profiles to Security Command Center

Overview of what you must do so that Sensitive Data Protection data profiles generate findings in Security Command Center (SCC), the findings generated per table or file store profile, and example queries to find them.

## Signature / Usage

### List `Data sensitivity` and `Data risk` findings for a BigQuery table

```sql
state="ACTIVE"
AND NOT mute="MUTED"
AND category="DATA_RISK" OR category="DATA_SENSITIVITY"
AND resource.display_name="PROJECT_ID:DATASET_ID.TABLE_ID"
```

Replace `PROJECT_ID` (project containing the table), `DATASET_ID` and `TABLE_ID`.

### List findings for a Cloud SQL instance

```sql
state="ACTIVE"
AND NOT mute="MUTED"
AND category="DATA_RISK" OR category="DATA_SENSITIVITY"
AND resource.name:"INSTANCE_NAME"
```

`INSTANCE_NAME` is a portion of the name of the Cloud SQL instance.

### List findings with `High` severity

```sql
state="ACTIVE"
AND NOT mute="MUTED"
AND category="DATA_RISK" OR category="DATA_SENSITIVITY"
AND severity="HIGH"
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Each table data profile or file store data profile generates the following Security Command Center findings when the discovery service publishes data profiles to Security Command Center.
- Vulnerability `Public sensitive data` (`PUBLIC_SENSITIVE_DATA`): the resource has high-sensitivity data that can be accessed by anyone on the internet. Supported assets: `aiplatform.googleapis.com/Dataset`, `aiplatform.googleapis.com/TuningJob`, `bigquery.googleapis.com/Dataset`, `bigquery.googleapis.com/Table`, `sqladmin.googleapis.com/Instance`, `storage.googleapis.com/Bucket`, Amazon S3 bucket, Azure Blob Storage container. Remediation: for Google Cloud data, remove `allUsers` and `allAuthenticatedUsers` from the data asset's IAM policy; for Amazon S3 data, configure block public access settings or update the object's ACL to deny public read access; for Azure Blob Storage data, remove public access to the container and the blobs. Compliance standards: not mapped. Sensitive Data Protection might produce a data access audit log entry when profiling a tuning job within a Cloud Storage bucket; the action is performed by an internal Sensitive Data Protection service account.
- Vulnerability `Secrets in environment variables` (`SECRETS_IN_ENVIRONMENT_VARIABLES`): secrets such as passwords, authentication tokens, and Google Cloud credentials in environment variables; enable it with secrets discovery ([secrets-discovery.md](./secrets-discovery.md)). Supported assets: `cloudfunctions.googleapis.com/CloudFunction`, `run.googleapis.com/Revision`. Remediation: for Cloud Run functions, remove the secret from the environment variable and store it in Secret Manager instead; for Cloud Run service revisions, move all traffic off of the revision, and then delete the revision. Compliance standards: CIS GCP Foundation 1.3: 1.18; CIS GCP Foundation 2.0: 1.18.
- Vulnerability `Secrets in storage` (`SECRETS_IN_STORAGE`): secrets such as passwords, authentication tokens, and cloud credentials in the resource. Supported assets: the same as `Public sensitive data`. Remediation: for Google Cloud data, run a deep inspection scan of the resource to identify all affected resources (for Cloud SQL data, export it to a CSV or AVRO file in a Cloud Storage bucket and scan the bucket; for other cloud providers, manually inspect the bucket or container); remove the detected secrets; consider resetting the credentials; for Google Cloud data, consider storing the secrets in Secret Manager instead. Compliance standards: not mapped.
- Misconfiguration `Sensitive data CMEK disabled` (`SENSITIVE_DATA_CMEK_DISABLED`): the resource has high-sensitivity or moderate-sensitivity data and isn't using a customer-managed encryption key (CMEK). Supported assets: `aiplatform.googleapis.com/Dataset`, `bigquery.googleapis.com/Dataset`, `bigquery.googleapis.com/Table`, `sqladmin.googleapis.com/Instance`, `storage.googleapis.com/Bucket`, Amazon S3 bucket, Azure Blob Storage container. Remediation: use CMEK on the BigQuery table or dataset; see the Cloud SQL for MySQL or Cloud SQL for PostgreSQL CMEK documentation; use CMEK on the Cloud Storage bucket. Compliance standards: not mapped.
- Observation `Data sensitivity` (`DATA_SENSITIVITY`): the sensitivity level of the data in a data asset; data is sensitive if it contains PII or other elements that might require additional control or management. The finding's severity is the sensitivity level calculated when generating the data profile.
- Observation `Data risk` (`DATA_RISK`): the risk associated with the data in its current state, considering the sensitivity level and the presence of access controls. The finding's severity is the data risk level calculated when generating the data profile.
- Workflow: check the Security Command Center activation type (you might have a default organization-level discovery subscription depending on the service tier), activate it if needed, confirm **Sensitive Data Protection** is enabled in Security Command Center as an integrated service, then create a discovery scan configuration per data source with **Publish to Security Command Center** kept enabled. For an existing configuration, enable **Publish to Security Command Center** in its **Actions** section and click **Save**.
- Automatic enablement: when you activate Security Command Center Premium or Enterprise at the organization level, Sensitive Data Protection creates Security Command Center-managed discovery scan configurations for BigQuery, Cloud SQL, Cloud Storage, Gemini Enterprise Agent Platform datasets, Amazon S3, Azure Blob Storage and Secrets/credentials vulnerabilities. It is a one-time operation for the resource types supported at activation, only for types that have no organization-level or folder-level configuration. Agent Platform tuning jobs aren't included; Cloud SQL still needs service connections; Amazon S3 and Azure Blob Storage need Security Command Center Enterprise and a connector. The Enterprise tier shuts down on May 21, 2027; organizations on it move to Premium automatically on or after that date.
- Billing: an organization-level Premium or Enterprise activation includes discovery at the organization or folder level only, so set the scope of your configuration to the organization, not a project. A project-level scope incurs separate discovery charges, and discovery on the Standard tier or with a project-level Premium activation is priced separately.
- To change the inspection template, schedules, filters or other actions of a managed configuration, convert it to a customer-managed one first; saving the change converts it permanently. If you downgrade to the Standard tier or deactivate Security Command Center, managed configurations are deleted and active customer-managed organization-level and folder-level ones are paused.
- Enable discovery manually if Security Command Center was activated before automatic enablement became available (December 17, 2024 for Enterprise; December 14, 2026 for Premium), for a resource type added after activation, or on the Standard tier.
- Enabling discovery manually with default settings at the organization level, per discovery type: **BigQuery**, **Cloud Storage** and **Vertex AI datasets** create a configuration that profiles that data across the organization and sends the profiles to Security Command Center; **Cloud SQL** also starts creating default connections for each Cloud SQL instance (this can take a few hours), and the configuration is created in paused mode with errors indicating the absence of credentials until you update each connection with database user credentials; **Secrets/credentials vulnerabilities** detects and reports unencrypted secrets in Cloud Run environment variables; **Amazon S3** and **Azure Blob Storage** profile the data your AWS or Azure connector has access to and require Security Command Center Enterprise and that connector.
- Product name: the **Vertex AI datasets** discovery type and "Gemini Enterprise Agent Platform datasets" are the same data; the Security Command Center page describes that type as "Creates a discovery configuration for profiling Gemini Enterprise Agent Platform datasets across the organization". The resource types keep the `aiplatform.googleapis.com` prefix.
- Latency: findings can appear within a few minutes; for larger organizations or specific configurations it can take up to 12 hours before initial findings appear.
- Security Command Center's attack path simulation can prioritize resources automatically by the sensitivity of the data they contain.
- The queries are entered in the **Query editor** field. As written they chain `OR` and `AND` without parentheses; they are copied from the source.
- The source also shows Console click-paths, which are omitted.
- Distance: Security Command Center itself is covered by `gcp-security-compliance`; CMEK / KMS and Secret Manager by `gcp-security`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/send-profiles-to-scc (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/send-profiles-to-scc (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; when to enable discovery manually)
- Source: https://docs.cloud.google.com/security-command-center/docs/activate-sensitive-data-discovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; automatic enablement and managed scan configurations)

## Related

- [secrets-discovery.md](./secrets-discovery.md)
- [enable-discovery-actions.md](./enable-discovery-actions.md)
