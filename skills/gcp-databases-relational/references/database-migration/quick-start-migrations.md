---
source: https://docs.cloud.google.com/database-migration/docs/postgres/quick-start-migrations-guide
---

# Quick-start migrations (PostgreSQL)

Quick-start migrations are a lightweight continuous flow for homogeneous PostgreSQL migrations: Database Migration Service sets up networking, connection profiles and the migration job, and replicates with native logical replication (`pgnative`), so no `pglogical` extension and no demotion of the destination. Generally available for Cloud SQL for PostgreSQL and AlloyDB for PostgreSQL destinations (December 17, 2026). The steps below are for Cloud SQL.

## Signature / Usage

### Prepare the source: migration user

Create a dedicated migration user, then run for each database to migrate:

```sql
-- Grant the REPLICATION attribute
ALTER ROLE MIGRATION_USER REPLICATION;

-- Grant database-level permissions.
-- Repeat for each database you want to migrate.
GRANT CONNECT, CREATE ON DATABASE DATABASE_NAME TO MIGRATION_USER;

-- Grant schema-level usage.
-- Repeat for each schema in each database you want to migrate.
GRANT USAGE ON SCHEMA SCHEMA_NAME TO MIGRATION_USER;
```

The user also needs ownership access to the migrated tables. Add it to the group that owns them (works for all sources):

```sql
-- Grant table ownership.
GRANT TABLE_OWNER_GROUP_NAME TO MIGRATION_USER;
```

The alternative in the source, assigning `SUPERUSER`, is only for sources other than Cloud SQL for PostgreSQL and grants far more than table access.

Tables without primary keys don't replicate `UPDATE` / `DELETE` during change data capture unless you set a replica identity (use one of the two forms):

```sql
ALTER TABLE TABLE_NAME REPLICA IDENTITY FULL;
ALTER TABLE TABLE_NAME REPLICA IDENTITY USING INDEX INDEX_NAME;
```

### Prepare the source: replication settings (self-managed)

Saving these changes requires a full database restart:

```sql
ALTER SYSTEM SET wal_level = 'logical';
```

```sql
ALTER SYSTEM SET wal_sender_timeout = 0;
```

```sql
ALTER SYSTEM SET max_replication_slots = NUMBER_OF_SLOTS;
```

```sql
ALTER SYSTEM SET max_wal_senders = NUMBER_OF_SENDERS;
```

```sql
ALTER SYSTEM SET max_worker_processes = NUMBER_OF_PROCESSES;
```

### gcloud: private IP connectivity (Private Service Connect interfaces)

Create a network attachment in a network that reaches the source (or reuse one):

```bash
gcloud compute network-attachments create NETWORK_ATTACHMENT \
  --region=REGION \
  --connection-preference=ACCEPT_MANUAL \
  --producer-accept-list=DEST_PROJECT_ID \
  --subnets=default \
  --project=SOURCE_PROJECT_ID
```

Get the Database Migration Service tenant project ID with a dry run:

```bash
gcloud database-migration private-connections create PRIVATE_CONN \
  --region=REGION \
  --network-attachment=NETWORK_ATTACHMENT_URI \
  --display-name=PRIVATE_CONN \
  --format="value(metadata.metadata.tenant_project_id)" \
  --validate-only
```

Accept the tenant project and the destination project on the attachment, then create the private connection:

```bash
gcloud compute network-attachments update NETWORK_ATTACHMENT \
  --region=REGION \
  --producer-accept-list=DEST_PROJECT_ID,DMS_TENANT_ID \
  --project=SOURCE_PROJECT_ID
```

```bash
gcloud database-migration private-connections create PRIVATE_CONN \
  --region=REGION \
  --network-attachment=NETWORK_ATTACHMENT_URI \
  --display-name=PRIVATE_CONN
```

### gcloud: public IP connectivity

Create a private connection with a reserved public IP, then fetch the address and allow it on the source (`pg_hba.conf`, security groups or firewall rules):

```bash
gcloud database-migration private-connections create \
  CONNECTION_ID \
  --region=REGION \
  --display-name="DISPLAY" \
  --reserved-public-ip \
  --no-async
```

```bash
gcloud database-migration connection-profiles fetch-static-ips \
  REGION \
  --fetch-reserved-public-ips
```

### gcloud: connection profiles

Source profile. `PRIVATE_CONN` is the name of the private connection created above; after the public IP steps, pass that `CONNECTION_ID` to `--private-connection` (Not from the source: the guide doesn't say which value to use for public IP). `SOURCE_DATABASE` is one of the databases that you migrate.

Adapted (not in the official docs): added `--database=SOURCE_DATABASE`, which the gcloud help requires for native logical migrations.

Adapted (not in the official docs): replaced --password=SOURCE_PASSWORD with --prompt-for-password so the password is not stored in shell history.

```bash
gcloud database-migration connection-profiles create postgresql \
  SOURCE_CONN_ID \
  --region=REGION \
  --role=SOURCE \
  --host=SOURCE_PRIVATE_IP \
  --port=SOURCE_PORT \
  --database=SOURCE_DATABASE \
  --username=SOURCE_USER \
  --prompt-for-password \
  --private-connection=PRIVATE_CONN \
  --no-async
```

Destination profile, for a new instance you created first or an existing one. `DEST_USER` is the migration user on the destination, and `REGION` must be the destination instance's region:

Adapted (not in the official docs): replaced --password=DEST_PASSWORD with --prompt-for-password so the password is not stored in shell history.

```bash
gcloud database-migration connection-profiles create postgresql DEST_CONN_ID \
  --region=REGION \
  --cloudsql-instance=DEST_INSTANCE \
  --username=DEST_USER \
  --prompt-for-password \
  --role=DESTINATION \
  --no-async
```

### gcloud: create and start the migration job

`DATABASES_LIST` is a comma-separated list of the databases to migrate.

```bash
gcloud database-migration migration-jobs create \
  MIGRATION_JOB_ID \
  --region=REGION \
  --type=CONTINUOUS \
  --source=SOURCE_CONN_ID \
  --destination=DEST_CONN_ID \
  --use-postgres-native \
  --postgres-max-additional-subscriptions=10 \
  --databases-filter=DATABASES_LIST \
  --no-async
```

```bash
gcloud database-migration migration-jobs \
start MIGRATION_JOB_ID \
  --region=REGION
```

### Cut over

1. Stop all writes on the source (for example switch it to read-only).
2. Wait until the replication delay is at or close to zero, so that outstanding changes are processed.
3. Promote the migration job ([promote-migration.md](./promote-migration.md)). Promotion only ends replication; the destination stays writable during the whole migration.
4. Optionally verify the migrated data.

## Options / Props

### Quick-start compared with standard migrations

| Feature | Standard (`pglogical`) | Quick-start (native replication) |
|---|---|---|
| Source extension | `pglogical` required | Not required |
| Destination | Empty and demoted (Cloud SQL) or in bootstrapping mode (AlloyDB) | Can be a live instance serving other databases |
| Network | PSC interfaces, VPC peering, reverse SSH, public IP; the destination connects to the source | Database Migration Service connects to source and destination independently |
| Tables without primary keys | Not supported (see Notes) | Replicated with replica identity `INDEX` or `FULL` |
| Jobs per source instance | One | Several in parallel, different databases, up to 50 databases per job |
| Destination object owner | `postgres` | The migration user generated by the console, or the one you supply with gcloud |

### Limitations

| Topic | Limit |
|---|---|
| PostgreSQL versions | 9.6 and lower not supported |
| Source connectivity | No reverse-SSH tunnel |
| Source SSL options | Only none and required; standard migrations also support `verify-ca` and `verify-full` |
| Destination | Needs a private IP (public IP may be enabled too); for existing instances, mTLS must not be enforced |
| Other | Standard migration fidelity limitations apply, except that `pglogical` isn't needed and tables without primary keys can migrate ([known-limitations.md](./known-limitations.md)) |

AlloyDB destinations differ: Private Service Connect must be enabled and private services access isn't supported (https://docs.cloud.google.com/database-migration/docs/about-quick-start-migrations).

### APIs and roles

Enable the Database Migration Service, Compute Engine, Cloud SQL Admin and Network Connectivity APIs in the destination project (Compute Engine and Network Connectivity also in a separate source project). Assign roles directly to the accounts: roles inherited through Google group membership aren't supported.

| Project | Principal | Roles |
|---|---|---|
| Source (private IP connectivity to a source in a Google Cloud project) | User running the migration | `roles/compute.networkAdmin`, `roles/browser` |
| Source (same case) | Destination project's DMS service agent `service-DESTINATION_PROJECT_NUMBER@gcp-sa-datamigration.iam.gserviceaccount.com` | `roles/compute.networkViewer` |
| Destination | User running the migration | `roles/datamigration.admin`, `roles/cloudsql.admin`, `roles/browser` |
| Destination | DMS service agent | `roles/datamigration.serviceAgent` (granted when the API is enabled) |

### Source flags

On Cloud SQL sources, set `cloudsql.logical_decoding` to `on` and `wal_sender_timeout` to `0` as database flags, then restart the instance. Size these parameters as below on both Cloud SQL and self-managed sources.

| Parameter | Minimum value |
|---|---|
| `max_replication_slots` | At least the databases migrated per job, plus some reserves for table synchronization; the source's example is 5 databases times 2 jobs = 10, plus slots already used |
| `max_wal_senders` | At least `max_replication_slots`, plus senders already used |
| `max_worker_processes` | Databases to migrate, plus processes already used |

## Notes

- Adapted from the official docs: replaced `--password=SOURCE_PASSWORD` and `--password=DEST_PASSWORD` with `--prompt-for-password` so passwords aren't stored in shell history (the flag is in the `gcloud database-migration connection-profiles create postgresql` help).
- Encryption: the console offers None or Required for the source, and Required doesn't verify the server certificate; the gcloud commands above set no SSL option. Not from the source: over a public IP path, prefer private connectivity, or a standard migration with TLS or mTLS, which verify the server.
- The source profile command names a private IP (`SOURCE_PRIVATE_IP`) and the guide shows no separate command for the public IP path; its console steps say to enter the public IP address of the source there.
- A destination must have a private IP, through private services access or Private Service Connect (for example `--enable-private-service-connect`).
- Not from the source: `--producer-accept-list` sets the list, so check a reused network attachment's current list before updating it; `wal_sender_timeout = 0` disables the timeout for inactive replication connections, so consider restoring the previous value after the migration.
- Source inconsistency: the overview says quick-start reaches sources over private IP, VPC peering or public IP and its limitations list PSC interfaces, VPC peering or public IP (https://docs.cloud.google.com/database-migration/docs/about-quick-start-migrations); the guide lists only public IP and PSC interfaces (https://docs.cloud.google.com/database-migration/docs/postgres/quick-start-migrations-guide).
- Source inconsistency: the overview table says standard migrations don't support tables without primary keys (https://docs.cloud.google.com/database-migration/docs/about-quick-start-migrations); the known limitations page says their initial snapshot and `INSERT` statements are migrated (https://docs.cloud.google.com/database-migration/docs/postgres/known-limitations).
- Source inconsistency: the overview table says that the destination of a standard migration "Must be empty and demoted (for Cloud SQL)"; the page on creating a standard migration job says that a destination instance created with Database Migration Service "isn't demoted" (https://docs.cloud.google.com/database-migration/docs/postgres/create-migration-job).
- Source inconsistency: the guide's connection profile commands have no `--database`; the gcloud help says "For Native Logical Postgres migrations, one of the replicating databases must be specified" (https://docs.cloud.google.com/sdk/gcloud/reference/database-migration/connection-profiles/create/postgresql). The source profile above therefore sets `--database` (not run). The destination command stays as in the guide: the help doesn't say whether a destination profile needs the flag too.
- The predefined roles in the table are broad. The guide lists the exact permissions under "Required permissions (source)" and "Required permissions (destination)". Not from the source: a custom role with only those permissions limits the access.
- The console can also start a quick-start migration from a Cloud SQL or AlloyDB instance. The source also shows Windows PowerShell and cmd.exe tabs, omitted here.
- Source: https://docs.cloud.google.com/database-migration/docs/postgres/quick-start-migrations-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/database-migration/docs/postgres/promote-migration (retrieved 2026-12-24; the replication delay step)
- Source: https://docs.cloud.google.com/database-migration/docs/about-quick-start-migrations (retrieved 2026-12-24; CC BY 4.0)
- Source: https://docs.cloud.google.com/database-migration/docs/release-notes (retrieved 2026-12-24; general availability date)
- Source: https://docs.cloud.google.com/database-migration/docs/postgres/create-migration-job (retrieved 2026-12-24; destination state only)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/database-migration/connection-profiles/create/postgresql (retrieved 2026-12-24; `--database` and `--prompt-for-password`)

## Related

- [configure-source-database.md](./configure-source-database.md)
- [networking-methods.md](./networking-methods.md)
- [promote-migration.md](./promote-migration.md)
- [known-limitations.md](./known-limitations.md)
