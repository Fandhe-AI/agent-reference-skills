---
source: https://docs.cloud.google.com/datastream/docs/configure-bigquery-destination
---

# Configure a BigQuery destination for Datastream

Datastream uses BigQuery built-in change data capture (CDC) support and applies streamed changes through the BigQuery Storage Write API (gRPC). This page covers permissions, destination datasets, write mode and the data staleness limit.

## Signature / Usage

### Create a stream with a BigQuery destination

```bash
gcloud datastream streams create STREAM --location=us-central1 \
  --display-name=my-stream --source=source \
  --oracle-source-config=source_config.json \
  --destination=destination \
  --bigquery-destination-config=destination_config.json \
  --backfill-none
```

### Setup steps

1. Make sure that the BigQuery API is enabled in your Google Cloud project.
2. If you want to use the **Single dataset for all schemas** option, create a dataset in BigQuery.
3. Configure the destination dataset for your stream.
4. Configure write mode.
5. Specify the maximum data staleness limit for your stream.

### Destination datasets

- **Dataset for each schema**: the dataset is selected or automatically created by Datastream in the specified BigQuery location, based on the schema name of the source (for a MySQL source with a `mydb` database and an `employees` table, Datastream creates the `mydb` dataset and `employees` table). Datasets are created in the project you select (by default the current project). Not supported for Salesforce sources.
- **Single dataset for all schemas**: you select a BigQuery dataset, and Datastream creates all tables in it as `<schema>_<table>` (for example `mydb_employees`). You can select a dataset from any Google Cloud project or create a new one. If your source is Salesforce, Datastream uses the customer domain as the dataset name.

### Write mode

- **Merge** (default): BigQuery reflects the way your data is stored in the source database and consolidates changes with existing data, creating final tables that are replicas of the source tables; no historical record of the change events is kept. Merge mode is only applicable for tables with primary keys; tables without primary keys are append-only.
- **Append-only**: adds data to BigQuery as a stream of changes (`INSERT`, `UPDATE-INSERT`, `UPDATE-DELETE` and `DELETE` events); use it to retain the historical state of your data.

Append-only scenarios:

- Initial backfill: all events are written as `INSERT` type events, with the same timestamp, universally unique identifier (UUID) and change sequence number.
- Primary key update: two rows are written, an `UPDATE-DELETE` row with the original primary key and an `UPDATE-INSERT` row with the new primary key.
- Row update: a single `UPDATE-INSERT` row is written.
- Row deletion: a single `DELETE` row is written.

## Notes

- The permissions required for using the API and ingesting data to BigQuery are granted to the Datastream Service Agent role (`roles/datastream.serviceAgent`).
- You don't need to create the datasets in the same region as your stream, but the source recommends keeping all resources for the stream, as well as datasets, in the same region for cost and performance optimization.
- Data staleness limit: BigQuery applies source modifications in the background on an ongoing basis, or at query run time, according to the limit. When Datastream creates a table, the table's `max_staleness` option is set from the stream's current limit; the limit doesn't affect the frequency of the BigQuery merge jobs.
- The create-a-stream page adds that the staleness limit is only available when **Merge** mode is selected, and that **0 minutes** makes BigQuery always return query results based on the freshest data, at the highest query cost.
- Append-only with large object (LOB, TOAST etc.) columns on Oracle, PostgreSQL and SQL Server sources may miss intermediate changes for rapid back-to-back updates or a quick delete after an insert; this doesn't apply to MySQL or MongoDB sources.
- The source has no code; the block creates a stream with an Oracle source and a BigQuery destination (gcloud 593.0.0 help example). The source does not show the contents of `destination_config.json`.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/configure-bigquery-destination (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/datastream/docs/create-a-stream (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [destination-bigquery.md](./destination-bigquery.md)
- [create-a-stream.md](./create-a-stream.md)
