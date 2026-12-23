---
source: https://docs.cloud.google.com/sql/docs/mysql/migrate-xtrabackup-physical-file
---

# Migrate from a Percona XtraBackup physical file

Migrate an external MySQL database (on-premises or self-managed on a Compute Engine VM) into Cloud SQL for MySQL by uploading Percona XtraBackup physical files to Cloud Storage. The source says this can be up to 10 times faster than a logical dump migration.

## Signature / Usage

Back up and prepare on the external server:

```bash
sudo xtrabackup --backup \
--target-dir=XTRABACKUP_PATH \
--user=USERNAME \
--password=PASSWORD \
--parallel=THREADS
```

```bash
sudo xtrabackup --prepare --target-dir=XTRABACKUP_PATH \
    --use-memory=MEMORY
```

Upload the files:

```bash
gcloud storage rsync XTRABACKUP_PATH CLOUD_STORAGE_BUCKET --recursive
```

Start the migration with the Cloud SQL Admin API. `migrationType` must be `PHYSICAL`:

```bash
gcloud auth login
ACCESS_TOKEN="$(gcloud auth print-access-token)"
curl --header "Authorization: Bearer ${ACCESS_TOKEN}" \
     --header 'Content-Type: application/json' \
     --data '{
               "syncMode": "SYNC_MODE",
               "skipVerification": false,
               "migrationType": "PHYSICAL"
              }' \
     -X POST \
https://sqladmin.googleapis.com/v1/projects/PROJECT_ID/instances/REPLICA_NAME/startExternalSync
```

`SYNC_MODE` is `offline` (one-time) or `online` (continuous replication).

## Options / Props

### Version support

| Source | XtraBackup | Target replica |
|--------|-----------|----------------|
| MySQL 5.7 | 2.4 | Same major version |
| MySQL 8.0 | 8.0.x, equal to or later than the source server | Same major; the minor version may be set and must be the same or later than the source |
| MySQL 8.4 | Any 8.4 release | Same major; the minor version can't be chosen, so the source must run the same or an earlier 8.4 minor version |
| MySQL 5.6, 9.7 | — | Not supported |

### Before you begin

- Your user account needs the Cloud SQL Admin, Storage Admin and Compute Viewer roles.
- The external server must meet the requirements for replication (Set up the external server for replication: https://docs.cloud.google.com/sql/docs/mysql/replication/configure-replication-from-external#set_up_the_external_server_for_replication).
- Create a replication user account on the external server if there isn't one; its user name and password are needed for the source representation instance.
- The user that runs the backup (`--user=USERNAME`) needs backup privileges on the source database. The source names only `BACKUP_ADMIN`, which MySQL 5.7 doesn't have. The minimum privileges for a full backup in the Percona docs are `RELOAD`, `LOCK TABLES`, `PROCESS` and `REPLICATION CLIENT` for XtraBackup 2.4 (MySQL 5.7); XtraBackup 8.0 and 8.4 add `BACKUP_ADMIN` and `SELECT` on `log_status`, `keyring_component_status` and `replication_group_members` in `performance_schema`.

### Procedure

1. Back up (full backup only) and prepare, then upload to Cloud Storage.
2. Create a source representation instance (`onPremisesConfiguration.dumpFilePath` is the bucket) and a target replica (or demote an existing replica).
3. Call `verifyExternalSyncSettings` with `migrationType: PHYSICAL`; grant the returned service account `Storage Object Viewer` on the bucket and verify again.
4. Add database users (they aren't migrated), then call `startExternalSync`.

### Limitations

- Only Percona XtraBackup full backups; no incremental or partial backups.
- No migration from Amazon Aurora or Amazon RDS for MySQL, to an earlier major or minor version, or between machine architectures (ARM and x86).
- `innodb_page_size` must be the default `16384`; binary log format must be `ROW`.
- Database users, privileges and plugins aren't migrated. A single Cloud Storage object is limited to 5 TB.
- With high availability configured, the SLA doesn't apply until the initial import completes.

## Notes

- Don't set `skipVerification` to `true` for a physical migration: Cloud SQL then doesn't check that the MySQL version of the file is compatible with the replica.
- The official backup example passes `--password=PASSWORD` on the command line, so the value can end up in shell history and be visible in the process list; restrict access to the server accordingly and clear history.
- If `migrationType` is omitted it defaults to `LOGICAL` and the import fails.
- The target disk size must be larger than the uploaded physical files.
- Database Migration Service can also perform this migration.
- Source: https://docs.cloud.google.com/sql/docs/mysql/migrate-xtrabackup-physical-file (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.percona.com/percona-xtrabackup/2.4/using_xtrabackup/privileges.html, https://docs.percona.com/percona-xtrabackup/8.0/privileges.html and https://docs.percona.com/percona-xtrabackup/8.4/privileges.html (retrieved 2026-12-24; the backup user privileges)

## Related

- [import-export.md](./import-export.md)
- [replication.md](./replication.md)
