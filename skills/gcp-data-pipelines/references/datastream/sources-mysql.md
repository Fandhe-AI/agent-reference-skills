---
source: https://docs.cloud.google.com/datastream/docs/sources-mysql
---

# MySQL as a Datastream source

Datastream replicates historical data and ongoing changes from a MySQL database using binlog-based or global transaction identifier (GTID)-based replication. The CDC method is selected when you create a stream. This page covers behavior, supported versions, best practices and known limitations.

## Signature / Usage

### Start a stream object backfill

```bash
gcloud datastream objects start-backfill my-object \
    --stream=my-stream --location=us-central1
```

### Switch from binlog-based to GTID-based replication without a backfill

1. Ensure that all requirements for GTID-based replication are satisfied.
2. Optionally, create and run a test GTID-based stream.
3. Create a GTID-based stream. Don't start it yet.
4. Stop application traffic to the source database.
5. Pause the existing binlog-based stream.
6. Wait a few minutes until Datastream has caught up (in the stream's Monitoring tab, the values for Data freshness and Throughput need to be `0`).
7. Start the GTID-based stream.
8. Resume traffic to the source database.

These steps require database downtime; similar steps might also be useful when you upgrade the major version of your MySQL source.

### Supported versions and database types

- Versions: MySQL 5.6, MySQL 5.7, MySQL 8.0, MySQL 8.4 (supported only for GTID-based replication). GTID-based replication is only supported for versions 5.7 and later.
- Types: self-hosted MySQL, Cloud SQL for MySQL (Cloud SQL for MySQL Enterprise Plus sources are supported when using GTID-based replication), Amazon RDS for MySQL, Amazon Aurora MySQL, MariaDB, Alibaba Cloud PolarDB, Percona Server for MySQL.

### Limits and conditions

- Streams are limited to 10,000 tables.
- Replicated tables must use the `InnoDB` storage engine; tables using `MyISAM` aren't supported and fail stream validation.
- `maxConcurrentCdcTasks` can be increased up to the maximum supported value of 50, provided that the load on the source database remains under control.
- `max_allowed_packet`: the source recommends its maximum allowed value of 1G (the default, for example 16MB-64MB, might be too small).
- Binary log files larger than 4 GiB aren't supported; keep individual transactions under 4 GiB.
- A table with more than 500 million rows can't be backfilled unless the table has a unique index, none of the index columns are nullable, the index isn't descending, and all columns of the index are included in the stream.
- MariaDB: GTID-based replication isn't supported (use binlog-based replication); for MariaDB versions 11.4 to 12.2, enable `binlog_legacy_event_pos`; the `UUID` data type (introduced in MariaDB 10.7) isn't supported, so exclude such columns.

## Notes

- Binlog and GTID replication both replicate all or selected databases and tables, all historical data, all DML changes, and only committed changes. GTID adds seamless failover support.
- For production sources with a replica or high availability configuration, the source calls GTID mandatory for resilient replication. Binlog position-based replication can break during failover.
- When replicating from a read replica, provision it with resources comparable to the primary to avoid "double lag".
- `maxConcurrentCdcTasks` controls parallel CDC tasks for binlog replication (example in the source: `10-15` for a source producing 10 binlog files per minute at peak).
- Datastream periodically fetches the latest schema from the source; some events might get processed incorrectly or dropped between schema fetches, which can cause data discrepancies.
- Unsupported items: views; spatial types such as `GEOMETRY`, `POINT`, `LINESTRING`, `POLYGON` (replaced with `NULL`); the zero value `0000-00-00 00:00:00` in `DATETIME`, `DATE` or `TIMESTAMP` columns (replaced with `NULL`); JSON values containing `DECIMAL`, `NEWDECIMAL`, `TIME`, `TIME2` `DATETIME`, `DATETIME2`, `DATE`, `TIMESTAMP` or `TIMESTAMP2` (events discarded); binary log transaction compression; SSL certificate chains (single x509 PEM certificates only); `ON UPDATE CASCADE` / `ON DELETE CASCADE` (not written to the binary log; triggers are a workaround); `DROP PARTITION` (metadata-only, not replicated); distributed (XA) transactions (changes from prepared XA transactions are replicated even if later rolled back).
- These schema changes may cause data corruption or failure: dropping columns, adding columns to the middle of a table, changing a column data type, reordering columns, dropping tables (if recreated), truncating tables.
- For MySQL 8.0 and later, `binlog_row_value_options` must be set to an empty value (set it explicitly on sources such as Oracle Cloud Infrastructure).
- Tables with an `INVISIBLE` primary key can't be backfilled. `FEDERATED` tables may cause connectivity issues; remove them and increase `connect_timeout`, `net_read_timeout` and `max_allowed_packet`.
- Additional GTID limitations: recovering GTID-based streams is only available with the Datastream API; `CREATE TABLE ... SELECT` isn't supported; tagged GTIDs aren't supported.
- Cloud SQL Enterprise Plus instances must use GTID-based replication (near-zero downtime maintenance).
- If a backfill isn't an issue, you can truncate your tables in BigQuery, delete the old stream and start a new one with backfill. Truncating tables and deleting streams are destructive; try them in a disposable project first.
- The source has no code; the block starts a backfill for one stream object (gcloud 593.0.0 help example). The source links Manage backfill for the objects of a stream for backfill management.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/objects/start-backfill (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/sources-mysql (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sources-postgresql.md](./sources-postgresql.md)
- [create-a-stream.md](./create-a-stream.md)
- [run-a-stream.md](./run-a-stream.md)
