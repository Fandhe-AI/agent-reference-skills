---
source: https://docs.cloud.google.com/datastream/docs/create-a-stream
---

# Create a Datastream stream

A stream replicates data and schema changes from a source into BigQuery, Apache Iceberg tables or a Cloud Storage bucket. The console wizard selects connection profiles, objects to replicate, backfill mode and destination settings, then validates the stream before it starts.

## Signature / Usage

### Create a PostgreSQL to BigQuery stream with gcloud

```bash
gcloud datastream streams create STREAM --location=us-central1 \
  --display-name=my-stream --source=source \
  --postgresql-source-config=source_config.json \
  --destination=destination \
  --bigquery-destination-config=destination_config.json \
  --backfill-none
```

### Source configuration by type

- PostgreSQL: replication slot name (created specifically for this stream) and publication name.
- MySQL: CDC method, GTID-based replication (supports failovers) or binlog-based replication (you can't switch a running stream to a different source instance or a replica using this method).
- Oracle: CDC method, LogMiner or Binary reader (Preview), with Automatic Storage Management (ASM) or database directories (redo log and archived log directory names).
- SQL Server: CDC method, Transaction logs (best performance and more efficient, but requires additional configuration steps) or Change tables (easier to configure, fewer limitations, but lower throughput and higher load on the database).
- Salesforce, ServiceNow (Preview): polling interval in minutes. Dataverse (Preview): polling interval in the range `5` to `1440`.
- Salesforce Marketing Cloud (Preview), Workday (Preview): polling interval `5` to `1440` and full refresh polling interval `60` to `1440` minutes.
- MongoDB: databases and collections; for a BigQuery destination, partitioning is either none or by ingestion time.
- Spanner: optional maximum number of concurrent CDC and backfill tasks, RPC priority (Low, Medium, High), FGAC role, and **Backfill Data Boost enabled** (Data Boost must be enabled for the database).

### Object selection and backfill

- The object menu fails to load the list of tables and schemas if the database has more than 5,000 objects.
- Custom matching: a comma-separated list in the `[schema].[table]` format, where both the schema and the table can be a wildcard (asterisk); partial wildcards aren't allowed.
- The **Objects to exclude** list takes precedence over the **Objects to include** list.
- Backfill mode: **Automatic** (all existing data plus changes, with optional objects excluded from automatic backfill) or **Manual** (changes only).
- BigQuery partitioning: no partitioning, partitioning by ingestion time (hourly, daily, monthly or yearly; daily is the default) or by field. Partitioning filters can be used only in the append-only write mode.
- BigQuery clustering: up to four fields; without clustering settings, Datastream uses up to four primary keys of the source table as clustering keys. Partitioning and clustering are only applied to new tables in BigQuery.

### Destination settings

- BigQuery: schema grouping (**Dataset for each schema**, with location type, optional dataset prefix and encryption; or **Single dataset for all schemas**, with tables named `<mySchemaName>_<myTableName>`), stream write mode (**Merge** or **Append-only**) and the data staleness limit (only with **Merge**).
- Apache Iceberg tables: use or create a BigQuery connection profile; select the BigQuery connection ID (it needs write permissions on the underlying Cloud Storage bucket); Parquet file format and Iceberg table format; only the **Append-only** write mode.
- Cloud Storage: optional stream path prefix (for example `/root/example`), output format Avro or JSON; for JSON, **Include a Unified Types schema file in the file path** (`.schema` extension; not selected by default) and **Enable gzip compression** (selected by default).

## Options / Props

### Define stream details

| Field | Description |
|---|---|
| Stream name | Enter the display name of the stream. |
| Stream ID | Datastream populates this field automatically based on the stream name that you enter. You can keep the ID that's auto-generated or change it. |
| Region | Select the region where the stream is stored. Streams, like all resources, are saved in a region. Region selection doesn't impact whether your stream can connect to the source database or the destination, but can impact availability if the region experiences downtime. We recommend that you keep all resources for the stream in the same region as your source data to optimize cost and performance. |
| Source type | Select the profile type that you specified when you created a connection profile for your source. Or, if you haven't created a connection profile for the source database, you can create one now. |
| Destination type | Select the profile type that you specified when you created a connection profile for a BigQuery or Cloud Storage destination. Or, if you haven't created a connection profile for the destination, you can create one now. |
| Encryption | By default, your data is encrypted with a key that's managed by Google Cloud. If you want to manage your encryption, then you can use a customer-managed encryption key (CMEK): 1. Select the **Cloud KMS key** checkbox. 2. From the **Key type** drop-down menu, select **Cloud KMS** and then select your CMEK. If you don't see your key, then click **ENTER KEY RESOURCE NAME** to provide the resource name of the key that you want to use. For example, you can enter `projects/my-project-name/locations/my-location/keyRings/my-keyring/cryptoKeys/my-key` in the **Key resource name** field, and then click **SAVE**. As part of creating the stream, Datastream will verify that the CMEK exists, and that Datastream has permissions to use the key. |

## Notes

- **Dataset for each schema** isn't supported for Salesforce sources. If you select **0 minutes** as the staleness limit, BigQuery always returns query results based on the freshest data, at the highest query cost.
- For SQL Server sources, the `enable_ddl_support_for_ct` label replicates columns added to the source schema after the stream is created.
- Run validation before creating. Checks are source-specific (for example, MySQL: binary log format `ROW`, row image `FULL`, binlog compression disabled; PostgreSQL: `wal_level` `logical`, replication slot, publication; MongoDB: `readAnyDatabase` role, version 5.0 or later; Spanner: change stream with `NEW_ROW` value capture type).
- MySQL warning checks: `expire_logs_days`, `binlog_expire_logs_seconds` and `binlog retention hours` configured to values greater than `7`, `604800` and `168`, respectively; `max_allowed_packet` set to 1GB.
- Stream creation can increase load on the source database; create the stream without starting it and start it when the load can be incurred. Try the flow in a disposable project first.
- The source also links an automated stream setup flow from the Cloud SQL overview page and shows only Console steps; the block creates a PostgreSQL to BigQuery stream (gcloud 593.0.0 help example).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/create-a-stream (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-connection-profiles.md](./create-connection-profiles.md)
- [configure-bigquery-destination.md](./configure-bigquery-destination.md)
- [run-a-stream.md](./run-a-stream.md)
