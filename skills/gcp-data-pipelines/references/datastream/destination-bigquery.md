---
source: https://docs.cloud.google.com/datastream/docs/destination-bigquery
---

# BigQuery as a Datastream destination

Datastream writes change data to BigQuery tables in merge or append-only mode and appends a `datastream_metadata` `STRUCT` column to each table. This page covers metadata fields, cost management and known limitations.

## Signature / Usage

### Create a BigQuery destination connection profile

```bash
gcloud datastream connection-profiles create CONNECTION_PROFILE \
  --location=us-central1 --type=bigquery --display-name=my-profile
```

### `datastream_metadata` fields

- Merge write mode, tables with a primary key at the source: `UUID` (`STRING`) and `SOURCE_TIMESTAMP` (`INTEGER`).
- Merge write mode, tables without a primary key: an additional field `IS_DELETED` (`BOOLEAN`), which indicates whether the data is associated with a `DELETE` operation at the source. Tables without primary keys are append-only.
- Append-only write mode (same fields for tables with and without primary keys): `UUID` (`STRING`), `SOURCE_TIMESTAMP` (`INTEGER`), `CHANGE_SEQUENCE_NUMBER` (`STRING`, an internal sequence number for each change event), `CHANGE_TYPE` (`STRING`: `INSERT`, `UPDATE-INSERT`, `UPDATE-DELETE` or `DELETE`) and `SORT_KEYS` (an array of `STRING` values to sort the change events).

### Known limitations

- Primary keys in BigQuery must be of the data types `DATE`, `BOOL`, `GEOGRAPHY`, `INT64`, `NUMERIC`, `BIGNUMERIC`, `STRING`, `TIMESTAMP` or `DATETIME`. Tables that contain primary keys of unsupported data types aren't replicated. Tables with primary keys of `FLOAT` or `REAL` data types aren't replicated.
- Out-of-range date and time literals, such as PostgreSQL infinity date types, are mapped as follows: positive `DATE` to `9999-12-31`, negative `DATE` to `0001-01-01`, positive `TIMESTAMP` to `9999-12-31 23:59:59.999000 UTC`, negative `TIMESTAMP` to `0001-01-01 00:00:00 UTC`.
- By default, adding a primary key to a table already replicated without one, or removing a primary key from a table replicated with one, isn't supported; contact Google Support for such changes.
- The characters `.`, `$`, `/`, `@` and `+` in table names are replaced with underscores (for example, `table.name` becomes `table_name`).
- BigQuery doesn't support more than four clustering columns; with more than four primary key columns, Datastream uses four primary key columns as the clustering columns.
- For Salesforce and Salesforce Marketing Cloud (Preview) sources, the **Dataset for each schema** option isn't supported.

## Notes

- The maximum event size when you stream data into BigQuery is 20 MB.
- Cost: BigQuery costs are charged separately from Datastream. CDC background merge jobs performed without a `BACKGROUND` or `BACKGROUND_CHANGE_DATA_CAPTURE` reservation assignment use on-demand pricing; the source recommends a BigQuery slot reservation and tuning `max_staleness` (a lower value means more frequent merge operations and higher costs, but fresher data).
- For Oracle, PostgreSQL and SQL Server sources in append-only mode with LOB columns, intermediate changes might not be captured for rapid back-to-back updates or a quick delete after an insert (supplementation lookups); this doesn't apply to MySQL or MongoDB.
- Also review BigQuery change data capture limitations; BigQuery itself is covered by the `gcp-bigquery` skill.
- The source has no code; the block creates a BigQuery destination connection profile (gcloud 593.0.0 help example).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/connection-profiles/create (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/destination-bigquery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-bigquery-destination.md](./configure-bigquery-destination.md)
- [create-a-stream.md](./create-a-stream.md)
- [behavior-overview.md](./behavior-overview.md)
