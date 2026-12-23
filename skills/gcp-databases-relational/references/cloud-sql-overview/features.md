---
source: https://docs.cloud.google.com/sql/docs/postgres/features
---

# Cloud SQL for PostgreSQL features

Major features and capabilities of Cloud SQL for PostgreSQL, supported connection paths, and differences from standard PostgreSQL.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sql/docs/quotas (PostgreSQL command to inspect a setting that is exposed as a Cloud SQL flag):

```sql
SELECT * FROM pg_settings WHERE name = 'max_connections';
```

## Options / Props

| Area | Details |
|------|---------|
| Feature support | Fully managed PostgreSQL in the cloud; instances in the Americas, EU, Asia, and Australia. Migration to Cloud SQL via Database Migration Service (DMS). Customer data encrypted on Google's internal networks and in database tables, temporary files, and backups. Secure external connections with the Cloud SQL Auth Proxy or SSL/TLS. Data replication between zones with automatic failover; import/export with SQL dump files. PostgreSQL client-server protocol and standard connectors. Automated backups, on-demand backups, point-in-time recovery; instance cloning. Google Cloud Observability logging and monitoring integration. Multiple PostgreSQL versions; logical replication; read pools and read pool autoscaling; storage shrink. Extensions: see "Configure PostgreSQL extensions". Procedural language: `PL/pgSQL`. |
| Supported languages (App Engine flexible environment) | C#, Go, Java, Node.js, PHP, Python, Ruby. External applications can use the standard PostgreSQL client-server protocol. |
| How you can connect | `psql` client, third-party tools using the PostgreSQL protocol, external applications, App Engine, Compute Engine, Google Kubernetes Engine, Cloud Run functions, Cloud Run. Connecting with Private Google access isn't supported. |
| Unsupported features | Any feature that requires `SUPERUSER` privileges, except: `CREATE EXTENSION` only for supported extensions; `CREATE CAST` / `DROP CAST` if assigned the `cloudsqlsuperuser` role. The `WITHOUT FUNCTION` cast method. Custom background workers. The `psql` client in Cloud Shell doesn't support operations that require a reconnection, such as `\c` to another database. LLVM JIT compilation. |
| Notable differences | Some PostgreSQL options and parameters aren't enabled for editing as Cloud SQL flags. |

### Extension behavior changes

The December 18, 2026 release note says that the behavior of `PostGIS`, `pageinspect`, `pg_ivm`, `pg_partman` and `pgtt` changed. The extensions page describes the following behavior.

| Extension | Behavior (version conditions from the source) |
|-----------|-----------------------------------------------|
| PostGIS | FlatGeobuf ingestion (PostGIS 3.2 and later): `ST_FromFlatGeobuf()` requires exact integer and floating-point column types (`smallint`, `integer`, `real`) without automatic widening and stores DateTime values as written in `timestamp without time zone` columns (no UTC conversion); `ST_FromFlatGeobufToTable()` double-quotes schema, table and column identifiers, so pass unquoted lowercase schema and table names. Raster polygonization (PostGIS 2.3 through 3.2): `ST_DumpAsPolygons()` and `ST_Polygon()` don't validate or repair output polygons; wrap in `ST_MakeValid()` if needed. Long spheroid display names are truncated to 16 bytes |
| pageinspect | On PostgreSQL 9.6 through 11, `tuple_data_split()` supports only heap-backed relations |
| pg_ivm | Version 1.17 is the default for new installs on PostgreSQL 13 through 18; there is no in-place `ALTER EXTENSION pg_ivm UPDATE` from 1.9 or earlier (drop and re-create). 1.10 and later: concurrent writes to multi-table IMMV base tables under `REPEATABLE READ` or `SERIALIZABLE` wait for locks and can return `40001` (retry); installations on 1.9 and earlier still fail immediately with `55P03`. 1.15 and later: `pg_dump` doesn't export `pgivm.pg_ivm_immv` rows directly; use `pgivm.get_restore_immv_commands()` and `pgivm.restore_immv()` |
| pg_partman | `apply_privileges()` runs with the calling user's privileges, so that role must own or hold grant privileges on the partitioned tables; `reapply_privileges()` updates the default partition on PostgreSQL 14 through 18, and needs `pg_partman` 4.6.0 or later on PostgreSQL 13 and earlier |
| pgtt | Default `PUBLIC` privileges on `pgtt_schema.pg_global_temp_tables` and global temporary table templates are `SELECT`-only; for a trusted non-owner role to create them, grant `CREATE` on `pgtt_schema` and `INSERT` on `pgtt_schema.pg_global_temp_tables` (plus `UPDATE` to rename) |

## Notes

- Managed PostgreSQL on Google Cloud — distinct from Supabase Postgres (`supabase`), Cloudflare D1 / Hyperdrive (`cloudflare-storage`), and the Node.js client `mssql` / ORM `drizzle` (those skills cover client code, not the managed service).
- The source links to the supported versions (`db-versions`), editions, locations, flags, extensions and per-platform connection guides (omitted).
- Source: https://docs.cloud.google.com/sql/docs/postgres/features (retrieved 2026-11-16; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sql/docs/postgres/extensions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the extension behavior)
- Source: https://docs.cloud.google.com/sql/docs/release-notes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the December 18, 2026 entry)

## Related

- [editions-intro.md](./editions-intro.md)
- [db-versions.md](./db-versions.md)
- [locations.md](./locations.md)
- [feature-support.md](./feature-support.md)
