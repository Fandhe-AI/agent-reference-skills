---
source: https://docs.cloud.google.com/bigquery/docs/cross-cloud-connections
---

# Cross-cloud connections

Cross-cloud connections are BigQuery connections that bring data from AWS, Microsoft Azure, and Salesforce Data 360 into a standard BigQuery region for querying. They are an alternative to standard connections that use BigQuery Omni, which deploys compute workers in remote regions. They give access to BigQuery AI, Gemini Enterprise Agent Platform, materialized views, and user-defined functions, and use standard slot reservations and commitments.

## Signature / Usage

AWS connection (`LOCATION` is a standard BigQuery location, not an Omni location):

```sh
bq mk --connection \
   --connection_type='AWS' \
   --location=LOCATION \
   --project_id=PROJECT_ID \
   --properties='{"accessRole":{"iamRoleId":"arn:aws:iam::AWS_ACCOUNT_ID:role/ROLE_NAME"},"crossCloudCacheOptions":{"enabled":CROSS_CLOUD_CACHE_ENABLED}}' \
   CONNECTION_ID
```

Azure connection with a federated identity:

```sh
bq mk --connection \
   --connection_type='Azure' \
   --tenant_id=TENANT_ID \
   --location=LOCATION \
   --federated_azure=true \
   --federated_app_client_id=APP_ID \
   --project_id=PROJECT_ID \
   --properties='{"crossCloudCacheOptions":{"enabled":CROSS_CLOUD_CACHE_ENABLED}}' \
   CONNECTION_ID
```

External table over Amazon S3:

```sql
CREATE SCHEMA `my-project.aws_raw_data`
  OPTIONS (
    location = 'us-east4');

CREATE EXTERNAL TABLE `my-project.aws_raw_data.sales_parquet`
WITH CONNECTION `us-east4.my-aws-connection`
  OPTIONS (
    format = 'PARQUET',
    uris = ['s3://my-data-bucket/sales/year=2025/*']);
```

## Options / Props

| Placeholder | Description |
| --- | --- |
| `AWS_ACCOUNT_ID`, `ROLE_NAME` | Parts of the IAM role ARN |
| `TENANT_ID`, `APP_ID` | Azure Directory (tenant) ID and Application (client) ID |
| `CROSS_CLOUD_CACHE_ENABLED` | Optional `true` or `false`; defaults to `false` |
| `CONNECTION_ID` | ID of the connection resource |

### Setup steps

| Source | Steps |
| --- | --- |
| AWS | Create the IAM policy and role as for standard connections, create the connection, note its identity with `bq show --connection`, add it to the role's trust policy |
| Azure | Create the application and assign its role (such as Storage Blob Data Reader) as for standard connections, create the connection, add a federated credential with the connection identity |
| Data 360 | Link the dataset as in the Salesforce quickstart, but create the linked dataset in a standard BigQuery location |

### Errors

| Symptom | Check |
| --- | --- |
| Connection isn't authorized to assume the AWS IAM role | `iamRoleId` is the role ARN; the trust policy has the connection's `identity`; wait for propagation |
| AWS session duration is smaller than requested | Set the role's maximum session duration to 12 hours (`43200` seconds) |
| Cannot assume the role with a custom Google identity provider | Add the connection's `identity` to the provider's audiences |
| `AccessDenied` from S3 | Paths exist; `s3:ListBucket`, `s3:GetObject`, and `kms:Decrypt` for KMS-encrypted objects |
| Azure application rejects the connection | `customerTenantId` and `federatedApplicationClientId` match; the federated credential uses the connection `identity` |
| `AccessDenied` from Azure Blob Storage | Assign a role such as Storage Blob Data Reader on the account or container |

## Notes

- Generally available: the release notes of November 25, 2026 announce cross-cloud connections as GA.
- Creating a connection needs `roles/bigquery.admin` on the project, and third-party rights to create the IAM policy and role (AWS) or app registration and role assignment (Azure).
- Cross-cloud caching is disabled by default. When enabled, retrieved file blocks are cached in the connection's region.
- Choose the standard region physically closest to the data; the official page lists AWS and Azure region mappings (for example `us-east-1` to `us-east4`, Japan East to `asia-northeast1`).
- For Apache Iceberg catalogs or engines other than BigQuery, consider the cross-cloud data access of borderless Lakehouse.
- Source: https://docs.cloud.google.com/bigquery/docs/cross-cloud-connections (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/release-notes (retrieved 2026-12-24)

## Related

- [connections-api-intro.md](./connections-api-intro.md)
- [external-data-sources.md](./external-data-sources.md)
- [omni-introduction.md](../lakehouse-iceberg-omni/omni-introduction.md)
