---
source: https://docs.cloud.google.com/bigquery/docs/migration/external-metastore-lakehouse-migration
---

# Migrate metadata from external catalogs to Lakehouse REST catalog tables for Apache Iceberg

Preview. BigQuery Migration Service migrates metadata from Apache Hive Metastore and Apache Iceberg REST Catalogs to Lakehouse REST catalog tables for Apache Iceberg. This is a one-time sync. This page belongs to BigQuery's migration docs; gcp-bigquery holds BigQuery itself.

## Signature / Usage

### Create a service identity for the BigQuery Migration Service

```bash
gcloud beta services identity create --service=bigquerymigration.googleapis.com --project=PROJECT_ID
```

Replace `PROJECT_ID` with your project ID.

### Secret for an Apache Iceberg REST catalog

If you migrate to an Apache Iceberg REST catalog, create a secret in the following format to authorize the migration:

```json
{
  "client_id": "CLIENT_ID",
  "client_secret": "CLIENT_SECRET",
  "polaris_realm": "POLARIS_REALM",
  "scope": "SCOPE"
}
```

Replace `CLIENT_ID` with the OAuth 2.0 client ID, `CLIENT_SECRET` with the OAuth 2.0 client secret, `POLARIS_REALM` with the realm for the Polaris catalog (required only for Apache Polaris; for example `FINANCE`) and `SCOPE` (optional) with the OAuth 2.0 scope (default `PRINCIPAL_ROLE:ALL`).

### Limitations

- Warning (from the source): modifying data on both the source and destination tables after a migration can lead to data loss.
- The migration is a one-time sync; continuous or periodic syncs aren't supported, so writes made after migration aren't visible until you migrate again.
- Nested namespaces aren't supported. The Iceberg REST catalog only supports Parquet data files. Borderless Lakehouse doesn't support Apache Iceberg V3 tables.
- Organization policies that enforce domain-restricted sharing aren't supported.

### Required roles

- Your user account, on the custom service account at the resource level: Service Account User (`roles/iam.serviceAccountUser`) and Migration Management Editor (`roles/bigquerymigration.migrationEditor`).
- The custom service account (not your user account): Compute Network Admin (`roles/compute.networkAdmin`) for the network attachment, BigQuery Admin (`roles/bigquery.admin`) for the BigQuery Data Transfer Service, BigLake Editor (`roles/biglake.editor`) for Lakehouse resources, and Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`) on the customer-provided secret.
- The BigQuery migration service agent (not your user account): Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`) on the custom service account, so it can impersonate the custom service account to authorize against the Dataproc Metastore during discovery. Also create the service identity for the BigQuery Migration Service (command above) and grant it `roles/iam.serviceAccountTokenCreator`.
- The BigQuery Data Transfer Service agent (not your user account), on the project: BigLake Admin (`roles/biglake.admin`), Storage Transfer Admin (`roles/storagetransfer.admin`), Storage Admin (`roles/storage.admin`) and Service Usage Consumer (`roles/serviceusage.serviceUsageConsumer`).

## Notes

- Source: https://docs.cloud.google.com/bigquery/docs/migration/external-metastore-lakehouse-migration (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- The APIs to enable: BigLake, BigQuery Data Transfer, BigQuery Migration, Secret Manager, Storage Transfer. Enabling APIs needs `serviceusage.services.enable`. A service agent is created when you enable the Data Transfer API.
- The source requires administrator roles (`roles/bigquery.admin`, `roles/compute.networkAdmin`, `roles/biglake.admin`, `roles/storage.admin`) for the custom service account and the Data Transfer Service agent, and warns that granting the roles to the wrong principal might result in permission errors. By default the console IAM page hides Google-managed service agents; select **Include Google-provided role grants** to see them.
- Only regional Secret Manager secrets are supported, and the secret's region must match the migration region, which also decides where orchestration, the data transfer and created resources (network attachments, secrets) run.
- Create the Lakehouse catalog first: https://docs.cloud.google.com/biglake/docs/use-biglake-metastore-iceberg-rest-catalog#create-biglake-catalog. Migrated metadata is stored in the Cloud Storage bucket specified for the catalog. Migration is started in the console (Migration > Services > Register or Migrate Open Lakehouse), with source URL, service account (otherwise your user credential is used) and optional network attachment.
- No cost to transfer metadata; Lakehouse pricing applies afterwards (https://cloud.google.com/products/biglake/pricing).
- The source also shows Console steps.
- Hive Metastore sources include a Dataproc Metastore (the migration service agent impersonates the custom service account to authorize against it during discovery).

## Related

- [overview.md](./overview.md)
- [hms-federation.md](./hms-federation.md)
