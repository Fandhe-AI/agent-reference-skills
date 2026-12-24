---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery
---

# Recover SAP HANA from disk snapshot based backups

Recovery procedures using the `hanadiskrestore` command of Google Cloud's Agent for SAP (3.17 (latest) documentation) for scale-up, scale-up HA, scale-up DR and scale-out (without host auto-failover) systems. When you restore, you can give a target Cloud KMS key to encrypt the new disks (CMEK for single-disk and striped systems, from GMEK or between CMEK keys, including keys in other projects or organizations).

Availability: for scale-up systems that use striped disks to host `/hana/data`, and scale-out systems that don't use host auto-failover, the disk snapshot feature is a Preview offering; contact Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).

Argument versions: `-group-snapshot-name` needs agent 3.6 or later, `-new-disk-suffix` 3.11, `-new-disk-names` 3.12 and the `-target-kms-*` arguments 3.14 (see the Options table).

## Signature / Usage

### Recover the `/hana/data` disk(s) (scale-up, HA and DR)

One `/hana/data` disk (the part in square brackets is optional):

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskrestore \
-project=SOURCE_PROJECT_ID \
-sid=SID \
-source-snapshot=SOURCE_SNAPSHOT_NAME \
[-new-disk-name=NEW_DISK_NAME \
-new-disk-type=NEW_DISK_TYPE \
-target-kms-key=TARGET_KMS_KEY \
-target-kms-keyring=TARGET_KMS_KEYRING \
-target-kms-location=TARGET_KMS_LOCATION \
-target-kms-project=TARGET_KMS_PROJECT_ID \
-target-kms-service-account=TARGET_KMS_SERVICE_ACCOUNT]
```

More than one `/hana/data` disk:

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskrestore \
-project=SOURCE_PROJECT_ID \
-sid=SID \
-group-snapshot-name=SOURCE_SNAPSHOT_GROUP_NAME \
[-source-disks=COMMA_SEPARATED_DISK_NAMES_FOR_RECOVERY \
-new-disk-type=NEW_DISK_TYPE \
-new-disk-names=COMMA_SEPARATED_NAMES_FOR_NEW_DISKS \
-new-disk-suffix=NEW_DISK_SUFFIX \
-target-kms-key=TARGET_KMS_KEY \
-target-kms-keyring=TARGET_KMS_KEYRING \
-target-kms-location=TARGET_KMS_LOCATION \
-target-kms-project=TARGET_KMS_PROJECT_ID \
-target-kms-service-account=TARGET_KMS_SERVICE_ACCOUNT]
```

If you script `hanadiskrestore` and your Compute Engine instances run RHEL for SAP images, use:

```text
sudo su - -c "/usr/bin/google_cloud_sap_agent hanadiskrestore"
```

### Recover the SAP HANA database (as `SIDadm`)

Recover to the snapshot time. Switch user (`SID_LC` is the SID, lowercase letters):

```text
su - SID_LCadm
```

```text
HDBSettings.sh recoverSys.py --command="RECOVER DATA USING SNAPSHOT CLEAR LOG;"
```

Connect to the system database (`SYSTEM_DB_PASSWORD`, `INSTANCE_NUMBER` are placeholders):

```text
hdbsql -d SYSTEMDB -u system -p "SYSTEM_DB_PASSWORD" -i INSTANCE_NUMBER
```

Recover each tenant database (`TENANT_SID` is the tenant SID):

```text
RECOVER DATA FOR TENANT_SID USING SNAPSHOT CLEAR LOG
```

Recover to a specific point in time. First verify that you created a `/hana/log` backup in Cloud Storage with the Backint feature; the database timestamp is interpreted as UTC. Then, as `SIDadm`:

```text
HDBSettings.sh recoverSys.py --command "RECOVER DATABASE UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CLEAR LOG USING SNAPSHOT"
```

Connect with the same `hdbsql` command as above, then for each tenant database recover to the same UTC point in time:

Adapted (not in the official docs): the source's tenant example uses the fixed future timestamp `'2099-12-31 12:00:00'`, which recovers the tenant to the latest state instead of the chosen point in time; it is replaced with the placeholder used for the system database.

```text
RECOVER DATABASE FOR TENANT_SID UNTIL TIMESTAMP 'YYYY-MM-DD HH:MM:SS' CLEAR LOG USING SNAPSHOT
```

### Scale-up HA system

1. Verify that you have a snapshot of the `/hana/data` disk of the primary node.
2. As root put the cluster in maintenance mode.

#### SLES

```text
crm configure property maintenance-mode=true
```

#### RHEL

```text
pcs property set maintenance-mode=true
```

3. Stop SAP HANA on both nodes, then switch to the primary node:

```text
HDB stop
```

4. On the primary node run the `hanadiskrestore` command above.
5. Unregister the secondary node, then disable system replication on the primary node:

```text
hdbnsutil -sr_unregister
```

```text
hdbnsutil -sr_disable
```

6. On the primary node recover the database (snapshot time or point in time, see above).
7. Enable system replication on the primary and re-register the standby node:

```text
hdbnsutil -sr_enable --name=PRIMARY_SITE_NAME
```

Adapted (not in the official docs): line continuation backslashes added; the source writes the arguments on separate lines without them, which would run `hdbnsutil -sr_register` without its arguments.

```text
hdbnsutil -sr_register \
   --name=SECONDARY_SITE_NAME \
   --remoteHost=PRIMARY_HOST_NAME \
   --remoteInstance=INSTANCE_NUMBER \
   --replicationMode=sync \
   --operationMode=logreplay
```

8. On the standby node, as `SIDadm`, start SAP HANA (`HDB start`); registration does not start it. Then verify that the standby database is fully synchronized, and as root leave maintenance mode.

#### SLES

```text
crm configure property maintenance-mode=false
```

#### RHEL

```text
pcs property set maintenance-mode=false
```

### Scale-up DR deployment

1. Stop SAP HANA on both primary and standby instances (`HDB stop`), then switch to the primary instance.
2. Run `hanadiskrestore` (above) on the primary instance.
3. On the primary instance disable system replication (`hdbnsutil -sr_disable`).
4. On the primary instance, where step 2 restored the disks, recover the database (snapshot time or point in time, above). The source writes "On the DR instance" for this step; see Notes.
5. On the primary instance run `hdbnsutil -sr_enable --name=PRIMARY_SITE_NAME`, register the standby instance with the same `hdbnsutil -sr_register` options as in the HA procedure, start SAP HANA on the standby instance (`HDB start` as `SIDadm`), and verify that the standby is fully synchronized.

### Scale-out system without host auto-failover

1. On each node stop SAP HANA, then as root unmount `/hana/data`:

```text
HDB STOP
```

2. Recover the disks:

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskrestore \
    -project=SOURCE_PROJECT_ID \
    -sid=SID \
    -group-snapshot-name=SOURCE_SNAPSHOT_GROUP_NAME \
    -source-disks=COMMA_SEPARATED_DISK_NAMES_FOR_RECOVERY \
    [-new-disk-type=NEW_DISK_TYPE \
    -new-disk-names=COMMA_SEPARATED_NAMES_FOR_NEW_DISKS \
    -new-disk-suffix=NEW_DISK_SUFFIX \
    -target-kms-key=TARGET_KMS_KEY \
    -target-kms-keyring=TARGET_KMS_KEYRING \
    -target-kms-location=TARGET_KMS_LOCATION \
    -target-kms-project=TARGET_KMS_PROJECT_ID \
    -target-kms-service-account=TARGET_KMS_SERVICE_ACCOUNT]
```

3. On each worker node, as root, rescan the volume groups:

```text
/sbin/dmsetup remove_all
/sbin/vgscan -v --mknodes
/sbin/vgchange -ay
/sbin/lvscan
mount -av
```

4. On each worker node, as root, recover the database as `SIDadm` (snapshot time or point in time, above).
5. On each worker node, start SAP HANA.
6. Repeat steps 2, 3 and 4 above for the master node in your scale-out deployment: run `hanadiskrestore` (step 2), rescan the volume groups (step 3) and recover the database (step 4). These are the source's steps 3-5; its step 2 (unmount) is not part of the repeat.

## Options / Props

| Placeholder | Meaning |
|-------------|---------|
| `SOURCE_PROJECT_ID` | Project in which the disk snapshot exists. |
| `SID` | SAP system identifier. |
| `SOURCE_SNAPSHOT_NAME` | One-disk case: snapshot used to create the new disk. |
| `SOURCE_SNAPSHOT_GROUP_NAME` | More-than-one-disk case: snapshot group used to create the new disks (`-group-snapshot-name`, from agent 3.6). |
| `NEW_DISK_NAME`, `NEW_DISK_TYPE`, `NEW_DISK_SUFFIX` | Name, type and name suffix of the new disk(s); see the arguments page. `-new-disk-suffix` is from agent 3.11. |
| `COMMA_SEPARATED_NAMES_FOR_NEW_DISKS` | Names for the disks the agent creates (`-new-disk-names`, from agent 3.12). |
| `COMMA_SEPARATED_DISK_NAMES_FOR_RECOVERY` | Disks you want to restore from the snapshot based backup. |
| `TARGET_KMS_KEY`, `TARGET_KMS_KEYRING`, `TARGET_KMS_LOCATION`, `TARGET_KMS_PROJECT_ID`, `TARGET_KMS_SERVICE_ACCOUNT` | Cloud KMS key, key ring, location, project and service account used to encrypt the restored disks (`-target-kms-*` arguments, from agent 3.14). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Logging: `hanadiskrestore.log` is in `/var/log/google-cloud-sap-agent/` when run as `root`; from version 3.17, when run as `SIDadm` or another non-root user, the default is `~/.local/state/google-cloud-sap-agent/hanadiskrestore.log`.
- The source repeats the same recovery blocks inside the scale-up, HA, DR and scale-out procedures; they are shown once above. Corrected from the official docs: the `hdbnsutil -sr_register` block has no line continuation backslashes in the source; they are added above.
- These steps stop SAP HANA, put the cluster in maintenance mode, unregister and disable system replication, detach and recreate `/hana/data` disks and run commands as root. They change a production SAP system: test them in a non-production cluster first. Do not skip the order given by the source.
- For HA and DR the source says to recover the disk on the primary node / instance; the standby is re-registered afterwards.
- Source inconsistency: in the DR procedure the source runs `hanadiskrestore` on the primary instance (its step 3) but recovers the SAP HANA database on the DR instance (its step 5), whereas the HA procedure recovers the database on the primary node. The steps above follow the source as written; no primary source settles which instance is intended. The steps above recover the database on the primary instance, because the restored disks are attached there and step 5 re-enables replication from the primary; verify the procedure with the official page before running it on a production system.
- `SYSTEM_DB_PASSWORD` in the `hdbsql ... -p` command is a placeholder, as in the source; the command takes the password on the command line, so it can appear in the shell history and process list. Use an `hdbuserstore` key (`hdbsql -U KEY`) where your policy requires it; the source does not show this form for recovery.
- Recovery needs `SIDadm`; the agent commands use `sudo`. Cluster commands `crm` (SLES) and `pcs` (RHEL) are SAP-side tools copied as the source writes them; Pacemaker configuration is covered by other gcp-sap categories.
- SAP HANA `RECOVER DATABASE` statement: https://help.sap.com/docs/SAP_HANA_PLATFORM/4fe29514fd584807ac9f2a04f6754767/c4205f73bb571014ba46d209981bc1f5.html?version=2.0.00#example%3A
- Compute Engine disks and KMS keys belong to the gcp-compute and gcp-security skills.
- Adapted from the official docs: the point-in-time tenant example in the source is `RECOVER DATABASE FOR TENANT_SID UNTIL TIMESTAMP '2099-12-31 12:00:00' CLEAR LOG USING SNAPSHOT`; a future timestamp means recovery to the most recent state, so the example uses the same `'YYYY-MM-DD HH:MM:SS'` placeholder as the system database.
- Added to the official procedure: the source stops SAP HANA on both nodes, re-registers the standby and then verifies synchronization without a step that starts SAP HANA on the standby; the HA and DR procedures above start it with `HDB start` after registration, because `hdbnsutil -sr_register` does not start the database.

## Related

- [hanadiskrestore-arguments.md](./hanadiskrestore-arguments.md)
- [disk-snapshot-backup.md](./disk-snapshot-backup.md)
- [disk-snapshot-planning.md](./disk-snapshot-planning.md)
