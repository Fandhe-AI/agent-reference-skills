---
source: https://docs.cloud.google.com/dataproc-metastore/docs/export-metadata
---

# Export metadata from a Dataproc Metastore service

Save the metadata of a service in a portable format (a set of Avro files in a folder, or a single MySQL dump file) in Cloud Storage, so you can import it into another service or a self-managed Hive Metastore.

## Signature / Usage

```bash
gcloud metastore services export gcs SERVICE \
    --location=LOCATION \
    --destination-folder=gs://bucket-name/path/to/folder \
    --dump-type=DUMP_TYPE
```

Replace `SERVICE` with the name of the service, `LOCATION` with the region of the service, `bucket-name/path/to/folder` with the Cloud Storage destination folder for the export and `DUMP_TYPE` with the type of database dump the export generates (`mysql` or `avro`; the default is `mysql`).

### Formats

- Avro: only supported for Hive versions 2.3.6 and 3.1.2. The export creates a `<table-name>.avro` file for each table in your database. The service can use the MySQL or Spanner database type.
- MySQL: supported for all versions of Hive. The export creates a single SQL file that contains all your table information. The service must use the MySQL database type; the source adds "The Spanner database type doesn't support MySQL imports."

### Required roles

- To export metadata, one of Dataproc Metastore Editor (`roles/metastore.editor`), Dataproc Metastore Administrator (`roles/metastore.admin`) or Dataproc Metastore Metadata Operator (`roles/metastore.metadataOperator`) on the service (permission `metastore.services.export`).
- For MySQL and Avro, to use the Cloud Storage object for the export, grant your user account and the Dataproc Metastore service agent `roles/storage.objectCreator` on the bucket (permission `storage.objects.create`).

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/export-metadata (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Only metadata is exported; data created by Apache Hive in internal tables isn't replicated.
- The export job creates a new subfolder in the destination Cloud Storage URI.
- While an export runs you can't update the service, but normal operations continue. The service returns to the active state when the export completes, regardless of whether it succeeded, so check the result.
- Export history shows up to the last 25 exports; deleting the service deletes the history.
- The source also shows Console steps and REST (https://docs.cloud.google.com/dataproc-metastore/docs/reference/rest/v1/projects.locations.services/exportMetadata).

## Related

- [import-metadata.md](./import-metadata.md)
- [backup-metadata.md](./backup-metadata.md)
