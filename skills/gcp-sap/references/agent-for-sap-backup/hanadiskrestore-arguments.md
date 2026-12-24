---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery
---

# Disk snapshot restore arguments, system copy and snapshot consistency checks

Reference for `hanadiskrestore` arguments, the system copy / system refresh procedure that uses a disk snapshot based backup of one SAP HANA system to recover another, and the snapshot consistency check with `hdbpersdiag` (Google Cloud's Agent for SAP 3.17 (latest) documentation).

## Signature / Usage

### Perform a system copy or system refresh

1. In the source system create a snapshot based backup with `hanadiskbackup`.
2. In the target system recover the disk that hosts `/hana/data` with `hanadiskrestore`. If the source and target SIDs differ, rename the `/hana/data/SID` directory in the target system (`SOURCE_SID`, `TARGET_SID` are the SIDs):

```bash
mv /hana/data/SOURCE_SID /hana/data/TARGET_SID
```

3. If data encryption is enabled in the source system, import its encryption keys into the target before recovery. In the source system back up the root keys of the system database and of each tenant database:

```bash
hdbnsutil -backupRootKeys FILE_NAME_SYS.rkb --type=ALL --database_name=SYSTEMDB
```

```bash
hdbnsutil -backupRootKeys FILE_NAME_TENANT.rkb --type=ALL --database_name=TENANT_DB_NAME
```

Verify the backup files, then in the target system import them (system database, then each tenant database):

```bash
ls -ltr *.rkb
```

```bash
hdbnsutil -recoverRootKeys FILE_NAME_SYS.rkb --dbid=SYSTEM_DB_ID --password=SYSTEM_DB_PASSWORD
```

```bash
hdbnsutil -recoverRootKeys FILE_NAME_TENANT.rkb --dbid=TENANT_DB_ID --password=TENANT_DB_PASSWORD
```

4. In the target system recover the system database:

```bash
HDBSettings.sh recoverSys.py --command "RECOVER DATABASE UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CLEAR LOG USING SOURCE 'SYSTEMDB@SOURCE_SID' USING CATALOG BACKINT USING SNAPSHOT"
```

5. Optionally rename the tenant database to the source SID (SAP HANA document "Rename a Tenant Database"). Connect to the system database and recover each tenant database:

```text
hdbsql -d SYSTEMDB -u system -p "SYSTEM_DB_PASSWORD" -i INSTANCE_NUMBER
```

```sql
RECOVER DATABASE FOR TARGET_SID UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CLEAR LOG USING SOURCE 'TARGET_SID@SOURCE_SID' USING CATALOG BACKINT USING SNAPSHOT
```

6. Connect to each tenant database, stop the target system and run the consistency check as `SIDadm` (replace `HANA_DATA_DIRECTORY`, for example `/hana/data/SBX/mnt00001/hdb00001`):

```text
hdbsql -d TENANT_SID -u system -p "TENANT_DB_PASSWORD" -i INSTANCE_NUMBER
```

```bash
HDB stop
```

```bash
hdbpersdiag -c 'check all' -e HANA_DATA_DIRECTORY
```

7. If the consistency check fails, start the target system again (`HDB start` as `SIDadm`) and connect with `hdbsql` to the system database and to each tenant database (commands above). Verify that data encryption is enabled on all of them and enable it where it is `FALSE`. Then stop the system again (`HDB stop`) and re-run `hdbpersdiag`, which runs on the stopped system:

```sql
SELECT * FROM SYS.M_ENCRYPTION_OVERVIEW
```

```sql
ALTER SYSTEM PERSISTENCE ENCRYPTION ON;
ALTER SYSTEM LOG ENCRYPTION ON;
ALTER SYSTEM BACKUP ENCRYPTION ON;
```

### Validate snapshot consistency

Create a temporary disk from a snapshot made by `hanadiskbackup`:

```bash
gcloud compute disks create DISK_NAME \
   --size=SIZE \
   --source-snapshot=SNAPSHOT_NAME \
   --type=DISK_TYPE \
   --zone=ZONE
```

Attach it to a Compute Engine instance other than the SAP HANA host:

```bash
gcloud compute instances attach-disk COMPUTE_INSTANCE_NAME \
   --disk=DISK_NAME \
   --zone=ZONE
```

Connect with SSH and mount the new disk as a temporary file system. Find the volume group with no active logical volume (`vgdisplay`), rename it by its VG UUID, then activate and mount it:

```bash
vgdisplay
```

```bash
vgrename Fa52zl-AROR-LH2k-aG4z-LbrB-cvTz-TZhEfR vg_hana_data_temp
```

```bash
vgchange -a y vg_hana_data_temp
lvchange -a y /dev/vg_hana_data_temp/data
```

```bash
mkdir /hana/data_temp
mount /dev/vg_hana_data_temp/data /hana/data_temp
```

```bash
lsblk
```

As `SIDadm` run `hdbpersdiag` for the data volumes in the temporary file system, and check its output:

Adapted (not in the official docs): the source loops over `$(find ...)` and passes `$directory` unquoted, which splits paths at spaces and expands globs; `find -exec` passes each directory as one argument. The source also writes the arguments here as `-c -e 'check all' DIRECTORY`, unlike the consistency check above (`-c 'check all' -e DIRECTORY`); the form above is used for both.

```text
find /hana/data_temp/SID/mnt00001/hdb* -type d -exec hdbpersdiag -c 'check all' -e {} \;
```

Adapted (not in the official docs): the source detaches the disk while `/hana/data_temp` is still mounted and the volume group is active; unmount the file system and deactivate the volume group first so the instance keeps no stale mount or device.

```bash
umount /hana/data_temp
vgchange -a n vg_hana_data_temp
```

Detach the disk from the compute instance, then delete it.

Adapted (not in the official docs): the source block omits the command name; the step text links `gcloud compute instances detach-disk`, so it is added.

```bash
gcloud compute instances detach-disk COMPUTE_INSTANCE_NAME \
   --disk=DISK_NAME \
   --zone=ZONE
```

```bash
gcloud compute disks delete DISK_NAME \
   --zone=ZONE
```

## Options / Props

### `hanadiskrestore` arguments

| Argument | Description |
|----------|-------------|
| `-sid` | SAP system identifier. |
| `-data-disk-name` | Optional. Source disk hosting `/hana/data`; from version 3.4 optional because the agent detects it (the argument overrides detection). |
| `-source-disks` | Comma separated names of disks hosting `/hana/data` for the deployment you recover, for example `-source-disks="disk-name-1, disk-name-2"`. From version 3.7. Required for scale-out; optional for scale-up with striped disks; not supported for scale-up with a single disk. |
| `-data-disk-zone` | Optional. Zone of the source disk; optional from version 3.4. |
| `-source-snapshot` | One-disk case: snapshot to recover from. |
| `-new-disk-name` | Name of the new disk; not applicable for `/hana/data` on more than one disk. |
| `-group-snapshot-name` | Snapshot group to recover from; from version 3.6; not supported for scale-up with a single disk. |
| `-project` | Optional. Project of the source snapshot; by default the project where SAP HANA runs. |
| `-csek-key-file` | Optional. Absolute path of the JSON file with the RSA-wrapped customer-supplied key matching a snapshot encrypted with `-source-disk-key-file` at backup. The file is a JSON array of objects with `uri` (the `https://compute.googleapis.com/compute/v1/projects/PROJECT_ID/global/snapshots/SNAPSHOT_NAME` URL), `key` and `key-type` (`rsa-encrypted`). From version 3.2; single-disk restore (`-source-snapshot`) only, not `-group-snapshot-name`. |
| `-new-disk-type` | Optional. Persistent Disk or Hyperdisk type; defaults to the source type. Use an SSD-based disk type certified by SAP for SAP HANA. |
| `-new-disk-prefix` | Optional. Prefix for new disk names; versions 3.7 to 3.10; not supported for a single `/hana/data` disk. |
| `-new-disk-suffix` | Optional. Suffix for new disk names; from version 3.11; not supported for a single `/hana/data` disk. |
| `-new-disk-names` | Optional. Comma separated names for the new disks; from version 3.12; not supported for a single `/hana/data` disk. |
| `-target-kms-key` | Optional. Cloud KMS key for the restored disk(s); requires `-target-kms-keyring`; from version 3.14. |
| `-target-kms-keyring` | Optional. Key ring of the target key; requires `-target-kms-key`; from version 3.14. |
| `-target-kms-location` | Optional. Location of the key ring (regional, multi-regional such as `us`, `eur4`, `nam4`, or `global`); defaults to the region of the disk zone; from version 3.14. |
| `-target-kms-project` | Optional. Project of the key; defaults to the current project; from version 3.14. |
| `-target-kms-service-account` | Optional. Service account with encrypter / decrypter permissions on the key (for example `roles/cloudkms.cryptoKeyEncrypterDecrypter`); defaults to the Compute Engine service agent (`service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`); from version 3.14. |
| `-hana-sidadm` | Optional. The `SIDadm` OS user. |
| `-force-stop-hana` | Optional. `true` forcefully stops SAP HANA before recovery; default `false`. |
| `-provisioned-iops` | Optional. IOPS for a new Hyperdisk volume. |
| `-provisioned-throughput` | Optional. Throughput for a new Hyperdisk volume. |
| `-labels-on-detached-disk` | Optional. Labels for the detached disk, for example `-labels-on-detached-disk="label1=value1,label2=value2"`; from version 3.4. |
| `-send-metrics-to-monitoring` | Optional. Send the restore duration to Cloud Monitoring; default `TRUE`; from version 3.4. |
| `-disk-size-gb` | Optional. Size in GB of the new disk; defaults to the existing size and must not be smaller. |
| `-loglevel` | Optional. `debug`, `info` (default), `warn`, `error`. |
| `-log-path` | Optional. Log file of `hanadiskrestore`. As `root` the default is `/var/log/google-cloud-sap-agent/hanadiskrestore.log`; from version 3.17 the default for a non-root user (such as `SIDadm`) is `~/.local/state/google-cloud-sap-agent/hanadiskrestore.log`; from version 3.5. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source block for the detach step reads `COMPUTE_INSTANCE_NAME \` / `--disk=DISK_NAME \` / `--zone=ZONE` with no command word, although the step links to the `gcloud compute instances detach-disk` command.
- The source tags the system copy `RECOVER DATABASE ...` and `SELECT * FROM SYS.M_ENCRYPTION_OVERVIEW` statements as `bash`; they are SQL statements for `hdbsql`.
- Block outputs from the source (`ls -ltr *.rkb`, `vgdisplay`, `lsblk`) are omitted. The sample key in the `-csek-key-file` table row is not reproduced.
- `SYSTEM_DB_PASSWORD` and `TENANT_DB_PASSWORD` are placeholders, as in the source; the `hdbnsutil -recoverRootKeys` and `hdbsql -p` commands take them on the command line.
- `hdbsql`, `hdbnsutil`, `HDBSettings.sh`, `vgrename`, `vgchange`, `lvchange` and `hdbpersdiag` are SAP-side or OS tools copied as the source writes them. Run the system copy and the recovery in a non-production system first; they stop SAP HANA, rename data directories and recreate volumes.
- Source inconsistency: the system copy procedure runs `hdbpersdiag -c 'check all' -e HANA_DATA_DIRECTORY`, while the snapshot validation procedure runs `hdbpersdiag -c -e 'check all' $directory` (the `-c` argument and its value are placed differently). This page uses the `-c 'check all' -e DIRECTORY` form in both places; confirm the argument order with the `hdbpersdiag` usage of your SAP HANA revision before you rely on the check.
- The `-csek-key-file` row refers to a snapshot encrypted with `-source-disk-key-file` at backup time, but `-source-disk-key-file` does not appear in the `hanadiskbackup` argument table of the backup page; the source mentions it only in this row.
- If the temporary volume group is kept, you can reuse it for future consistency checks; otherwise delete it (source step).
- `gcloud compute disks create / attach-disk / detach-disk / delete` belong to the gcp-compute skill.
- Adapted from the official docs: the source's consistency check is `for directory in $(find /hana/data_temp/SID/mnt00001/hdb* -type d); do hdbpersdiag -c -e 'check all' $directory; done`; it is rewritten with `find -exec` so each directory is passed as a single argument.
- Added to the official procedure: the source runs `SELECT * FROM SYS.M_ENCRYPTION_OVERVIEW` and the `ALTER SYSTEM ... ENCRYPTION ON` statements right after `HDB stop`; SQL needs a running system, so step 7 starts SAP HANA first and stops it again before `hdbpersdiag`.
- Added to the official procedure: the source detaches the validation disk right after `hdbpersdiag` while `/hana/data_temp` is mounted and `vg_hana_data_temp` is active; this page runs `umount /hana/data_temp` and `vgchange -a n vg_hana_data_temp` before `gcloud compute instances detach-disk`.

## Related

- [disk-snapshot-recovery.md](./disk-snapshot-recovery.md)
- [disk-snapshot-backup.md](./disk-snapshot-backup.md)
- [disk-snapshot-planning.md](./disk-snapshot-planning.md)
