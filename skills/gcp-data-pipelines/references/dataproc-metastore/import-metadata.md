---
source: https://docs.cloud.google.com/dataproc-metastore/docs/import-metadata
---

# Import metadata into a Dataproc Metastore service

Populate an existing Dataproc Metastore service with metadata stored in a portable format (a set of Avro files in a folder, or a single MySQL dump file in Cloud Storage), typically exported from another service or a self-managed Hive Metastore (HMS). Importing overwrites all existing metadata in the service.

## Signature / Usage

### Import from Cloud Storage

```bash
gcloud metastore services import gcs SERVICE_ID \
  --location=LOCATION \
  --import-id=IMPORT_ID \
  --description=DESCRIPTION \
  --dump-type=DUMP_TYPE \
  --database-dump=DATABASE_DUMP
```

Replace `SERVICE_ID` with the ID or fully qualified name of the service, `LOCATION` with its region, `IMPORT_ID` with an ID or fully qualified name for the import (for example `import1`), `DESCRIPTION` (optional) with a description you can edit later with `gcloud metastore services imports update IMPORT`, `DUMP_TYPE` with the type of the external database (`mysql` or `avro`; the default is `mysql`) and `DATABASE_DUMP` with the Cloud Storage path to the database files, which must begin with `gs://`: for Avro the folder where the Avro files are stored, for MySQL the MySQL file (object).

### Formats

- The MySQL or Avro files must be generated from a relational database; files in a different format, such as PostgreSQL, must be converted to Avro or MySQL first.
- Avro: only supported for Hive versions 2.3.6 and 3.1.2. Include a `<table-name>.avro` file for each Hive table, even if the table is empty; `<table-name>` must be all caps, for example `AUX_TABLE.avro`. The service can use the MySQL or Spanner database type. Upload the files into a Cloud Storage folder.
- MySQL: supported for all Hive versions. A single SQL file containing all of your table information; MySQL dumps obtained from a Managed Service for Apache Spark cluster using Native SQL are also supported. The service must use the MySQL database type (the Spanner database type doesn't support MySQL imports). Upload the SQL file into a Cloud Storage bucket.

### Required roles

- To import metadata: Dataproc Metastore Editor (`roles/metastore.editor`) on the metadata service or Dataproc Metastore Administrator (`roles/metastore.admin`) on the project (permission `metastore.imports.create`).
- For MySQL and Avro: grant your user account and the Dataproc Metastore service agent Storage Object Viewer (`roles/storage.objectViewer`) on the bucket containing the metadata dump (permission `storage.objects.get`).

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/import-metadata (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Import overwrites existing metadata ("Caution: Import overwrites existing data."). Try it in a disposable project first.
- Only metadata is imported; data that Apache Hive created in internal tables isn't replicated. Importing doesn't transform content or migrate files (update locations manually) and doesn't restore or replace fine-grained IAM policies.
- With VPC Service Controls you can only import from a bucket in the same service perimeter.
- While an import runs you can't update the service, but it can still be used for normal operations. Success returns the service to the active state; failure rolls back to the previous healthy state.
- Validation checks the tables in the SQL dump and the Avro filenames; a missing table fails the import. The Dataproc Metastore Toolkit (https://github.com/GoogleCloudPlatform/dataproc-metastore-toolkit) can check compatibility beforehand.
- Via the API you can create, list, describe and update imports but not delete them; deleting the service deletes imports. Import history shows up to the last 25 imports.
- The source also shows Console steps and REST (https://docs.cloud.google.com/dataproc-metastore/docs/reference/rest/v1/projects.locations.services.metadataImports/create).

## Related

- [export-metadata.md](./export-metadata.md)
- [backup-metadata.md](./backup-metadata.md)
- [create-service.md](./create-service.md)
