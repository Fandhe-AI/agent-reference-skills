---
source: https://docs.cloud.google.com/datastream/docs/sources-postgresql
---

# PostgreSQL as a Datastream source

Datastream replicates historical data and ongoing changes from PostgreSQL using logical decoding with the `pgoutput` plugin (standard for PostgreSQL 10 and later). This page covers behavior, versions, the AlloyDB free tier, best practices, read replica requirements and known limitations.

## Signature / Usage

### Generate WAL heartbeats for a read replica

Run on the primary instance with the `pg_cron` extension; replace `DATABASE_NAME` and `USERNAME` (typically `postgres`).

```sql
SELECT cron.schedule_in_database(
    'datastream-heartbeat',             -- Job name
    '* * * * *',                        -- Every minute
    $$SELECT pg_logical_emit_message(true, 'datastream', 'cdc heartbeat')$$,
    'DATABASE_NAME',              -- Change this to your database name
    'USERNAME',                   -- Username to run as
    true                                -- Enabled
);
```

### Versions and types

- PostgreSQL version 10 and later; replication from read replica instances for PostgreSQL version 16 and later.
- Types: self-hosted PostgreSQL, Cloud SQL for PostgreSQL, AlloyDB for PostgreSQL, AlloyDB Omni, Amazon RDS for PostgreSQL, Amazon Aurora PostgreSQL.
- Free Tier: stream from AlloyDB for PostgreSQL to BigQuery with up to 100 GiB of change data capture data free every month.
- Streams are limited to 10,000 tables.

### REPLICA IDENTITY recommendations (in order of preference)

1. **Best**: use a primary key. The default setting of `REPLICA IDENTITY DEFAULT` automatically and efficiently uses the existing primary key.
2. **Good**: if no primary key exists, create a `UNIQUE NOT NULL` index and set `REPLICA IDENTITY USING INDEX INDEX_NAME`.
3. **Least recommended**: only use `REPLICA IDENTITY FULL` on tables with no unique identifier. If you use BigQuery as a destination, `FULL` on a table with more than 16 columns exceeds the BigQuery 16-column limit for primary keys in `MERGE` operations and breaks the stream.

## Notes

- Datastream uses a single logical replication slot per stream. A large transaction or a high-volume table can delay all other tables in the stream; create separate streams for different sets of tables.
- Avoid long-running transactions (configure `statement_timeout` and `idle_in_transaction_session_timeout`); create a `PUBLICATION` that includes only the replicated tables.
- If a stream fails, is paused or is deleted without dropping the replication slot, PostgreSQL retains WAL files indefinitely, which can fill the disk. Alert on and monitor WAL disk usage.
- For read replicas: create publications on the primary instance, and generate the WAL heartbeats externally (Datastream generates them only when connected to a primary).
- Tables without primary keys must have a `REPLICA IDENTITY`, otherwise only `INSERT` events are replicated. Tables with primary keys can't have `REPLICA IDENTITY` set to `FULL` or `NOTHING` (must be `DEFAULT`).
- You can't configure PostgreSQL streams to start from the most recent position.
- These schema changes may cause data corruption or failure to process events downstream: dropping columns, adding columns to the middle of a table, changing the data type of a column, reordering columns, dropping tables (if the same table is recreated with new data).
- Backfill of tables over 500 million rows requires a unique B-tree index with no `DOUBLE`, `FLOAT`, `MONEY`, `REAL`, `JSON`, `JSONB`, `BYTEA`, `TXID`, `XML`, composite or geometric columns, no nullable columns, uniform ascending or descending order, and all index columns in the stream.
- Unsupported or altered: geometric types such as `BOX`, `CIRCLE`, `LINE`, `LSEG`, `PATH`, `POINT`, `POLYGON` (replicated as `NULL`); range types; arrays of unsupported data types (such as spatial types), arrays of `LTREE`, arrays of user-defined data types (including `ENUM`) and arrays of `DATE`, `TIMESTAMP` or `TIMESTAMPTZ` (such columns are ignored); `NaN` in `NUMERIC` (replaced with `NULL`); `hstore` (replaced with `NULL`); `JSON`/`JSONB` with more than 2950 nested objects (not replicated); non-ASCII records from a SQL_ASCII database (discarded); tables with Row-Level Security policies; generated columns; NULL bytes (`0x00`) in UTF-8 strings fail the insert batch.
- For streams created before February 17, 2026, UPDATE events for rows with TOAST values in replica identity columns are discarded; streams created after that date aren't subject to this exception.
- TOAST values dropped from the WAL during `UPDATE` are looked up actively on the source, so intermediate changes might not be captured (relevant for append-only write mode).
- A PostgreSQL major version upgrade might stop the stream: drop the replication slots before the upgrade and recreate them after; if streams fail, recover them with the new slot name and backfill if consistency is required.
- PostgreSQL system tables aren't replicated with the automated stream setup flow; if you add them by editing the stream, Datastream silently ignores them.
- Source: https://docs.cloud.google.com/datastream/docs/sources-postgresql (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sources-mysql.md](./sources-mysql.md)
- [destination-bigquery.md](./destination-bigquery.md)
- [create-a-stream.md](./create-a-stream.md)
