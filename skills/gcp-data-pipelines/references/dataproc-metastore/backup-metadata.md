---
source: https://docs.cloud.google.com/dataproc-metastore/docs/backup-metadata
---

# Back up a Dataproc Metastore service

A backup takes a snapshot of a service, saving its configuration settings and all stored metadata. You can later restore it into a new service. Scheduled backups (Dataproc Metastore 2) run at cron intervals and are written to Cloud Storage in Avro format.

## Signature / Usage

### Backup considerations

- For each service, you can create and store up to seven backups at a time. If you try to exceed seven backups, the backup process fails; delete one of the stored backups first.
- While a backup operation is running, you can't update the service (for example, change configuration settings), but you can still use it for normal operations. When the backup completes, the service returns to the active state regardless of whether the backup succeeded.
- Scheduled backups need a Cloud Storage backup location, are always created in the Avro format, use the UTC time zone by default (you can change the time zone when creating the backup for the first time) and can run at hourly, daily, weekly or monthly intervals; the minimum hourly interval is 4 hours.

### Create a backup

```bash
gcloud metastore services backups create BACKUP \
    --location=LOCATION \
    --service=SERVICE \
    --description=DESCRIPTION
```

Replace `BACKUP` with the ID or fully qualified identifier for the backup, `LOCATION` with the region of the service, `SERVICE` with the service name and `DESCRIPTION` with a description of the backup.

### Create a service with a scheduled backup

Adapted (not in the official docs): the cron expression is quoted (`--scheduled-backup-cron="SCHEDULED_BACKUP_CRON"`) so that a value such as `0 0 * * *` is passed as one argument (see Notes).

```bash
gcloud metastore services create SERVICE \
   --location=LOCATION \
   --enable-scheduled-backup \
   --scheduled-backup-cron="SCHEDULED_BACKUP_CRON" \
   --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION
```

`SCHEDULED_BACKUP_CRON` is the frequency in cron time format (unix-cron, five fields; `0 0 * * *` schedules a daily backup) and `SCHEDULED_BACKUP_LOCATION` is the Cloud Storage location, for example `gs://my-bucket/path/to/location`. Or use a configuration file, where `SCHEDULED_BACKUP_CONFIGS_FROM_FILE` is a path to a JSON file with the values `enabled`, `cron_schedule`, `time_zone` and `backup_location`:

```bash
gcloud metastore services create SERVICE \
   --location=LOCATION \
   --scheduled-backup-configs-from-file=SCHEDULED_BACKUP_CONFIGS_FROM_FILE
```

Example configuration file:

```json
{
"enabled": true,
"cron_schedule": "0 0 * * *",
"time_zone": "PST",
"backup_location": "gs://my-bucket/path/to/location"
}
```

### Update a scheduled backup

Adapted (not in the official docs): removed the trailing `\` after the last flag, which would continue the command onto the next line.

```bash
gcloud metastore services update SERVICE \
   --location=LOCATION \
   --enable-scheduled-backup \
   --scheduled-backup-cron="SCHEDULED_BACKUP_CRON" \
   --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION
```

```bash
gcloud metastore services update SERVICE \
   --location=LOCATION \
   --scheduled-backup-configs-from-file=SCHEDULED_BACKUP_CONFIGS_FROM_FILE
```

Adapted (not in the official docs): removed the trailing comma, which is invalid in JSON.

```json
{
"enabled": false
}
```

### View scheduled backups

Replace `BUCKET_NAME` with the path to the bucket that stores the scheduled backups:

```bash
gcloud storage ls gs://BUCKET_NAME/SERVICE/LOCATION
```

## Notes
- Corrected from the official docs: the source writes `--scheduled-backup-cron=SCHEDULED_BACKUP_CRON` unquoted in the create and update commands. A cron expression such as `0 0 * * *` contains spaces and `*`, so unquoted the shell splits it into several arguments and expands `*` into file names; the commands here quote the value.

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/backup-metadata (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the update example ended with `--scheduled-backup-location=SCHEDULED_BACKUP_LOCATION \` and the disable-config file was `{"enabled": false,}`. The source's update section links `gcloud metastore services backups create` for what is a `services update` command.
- Scheduled backups can be set at service creation or added by updating the service; they need a Cloud Storage backup location. The source shows these for Dataproc Metastore 2.
- The source says the sample config "sets the backup schedule to every hour" but its `cron_schedule` is `0 0 * * *` (daily); the file is kept as written.
- History shows up to the latest 7 backups; deleting a service deletes its backups history. Delete a backup in the console from the Backup/Restore page.
- Required roles: Dataproc Metastore Editor (`roles/metastore.editor`) on the metadata service or Dataproc Metastore Administrator (`roles/metastore.admin`) on the project, for full control to complete a backup; Dataproc Metastore Metadata Operator (`roles/metastore.metadataOperator`) for read and modify access to specific metadata of databases and tables; Cloud Storage Object User (`roles/storage.objectUser`) on the Dataproc Metastore service agent to use the Cloud Storage object that stores scheduled backups.
- Required permissions: `metastore.backups.create` to back up a metadata service; to use the Cloud Storage object, `orgpolicy.policy.get`, `resourcemanager.projects.get`, `resourcemanager.projects.list`, `storage.managedFolders.create`, `storage.managedFolders.delete`, `storage.managedFolders.get`, `storage.managedFolders.list`, `storage.multipartUploads.*`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.get`, `storage.objects.list`, `storage.objects.restore` and `storage.objects.update`.
- The source also shows Console steps and REST (https://docs.cloud.google.com/dataproc-metastore/docs/reference/rest/v1/projects.locations.services.backups/create). Restore: https://docs.cloud.google.com/dataproc-metastore/docs/restore-metadata.

## Related

- [export-metadata.md](./export-metadata.md)
- [import-metadata.md](./import-metadata.md)
- [create-service.md](./create-service.md)
