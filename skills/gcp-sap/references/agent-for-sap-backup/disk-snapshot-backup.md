---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery
---

# Create disk snapshot based backups of SAP HANA

Prerequisites, permissions and the `hanadiskbackup` command of Google Cloud's Agent for SAP (3.17 (latest) documentation). The SAP HANA system must run on a Compute Engine instance with a certified OS, not use host auto-failover, have `/hana/data` independently on SSD-based Persistent Disk or Hyperdisk volume(s) (more than one disk only when they are Hyperdisk volumes), map `/hana/data` to a logical volume. The procedure page also lists "The underlying infrastructure is not deployed using Infrastructure as Code (IaC) tools such as Terraform"; the planning page says the agent can create backups of IaC-deployed systems but cannot recover them, so with IaC you can still back up and recover by changing the IaC disk definition instead of running `hanadiskrestore` (disk-snapshot-planning.md).

Availability: for scale-up systems that use striped disks to host `/hana/data`, and scale-out systems that don't use host auto-failover, the disk snapshot feature is a Preview offering; contact Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).

Order: if `/hana/data` is on more than one disk, first create the consistency group (section "Create a consistency group" below, in the same region as the disks), then run `hanadiskbackup`. Set the permissions in "Options / Props" before the first backup.

## Signature / Usage

### Validate the setup (agent version 3.7 or later)

```bash
sudo /usr/bin/google_cloud_sap_agent status -f="disk_snapshot"
```

A correct setup prints output that includes:

```text
Agent Status:
    ...
    Systemd Service Enabled: True
    Systemd Service Running: True
    Cloud API Full Scopes: True
    Configuration File: /etc/google-cloud-sap-agent/configuration.json
    Configuration Valid: True
...
---
Disk Snapshot: Enabled
    Status: Fully Functional
    IAM Permissions: All granted
...
```

### OS user sudo access

The OS user must be `root` or have `sudo` access to the commands below; for example, create a group in `/etc/sudoers.d`:

```text
%sapagent_snapshot_sudoers ALL=(ALL:ALL) NOPASSWD:/sbin/lvdisplay, /sbin/vgscan, /sbin/dmsetup, /sbin/lvscan, /usr/sbin/xfs_freeze, /usr/bin/google_cloud_sap_agent
```

### Back up with `hanadiskbackup`

Scale-up with one data disk (from version 3.3 `-source-disk` and `-source-disk-zone` are optional because the agent detects the disk; if given they override detection). With an `hdbuserstore` key:

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskbackup \
      -project=DESTINATION_PROJECT_ID \
      -sid=SID \
      -hdbuserstore-key=HDB_USERSTORE_KEY
```

With a user name and a Secret Manager secret:

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskbackup \
      -project=DESTINATION_PROJECT_ID \
      -host=HANA_HOST_ADDRESS \
      -port=HANA_PORT_NUMBER \
      -sid=SID \
      -hana-db-user=HANA_USERNAME \
      -password-secret=HANA_USER_PWD_SECRET_NAME
```

With a user name and password (the source recommends `-hdbuserstore-key` or `-password-secret` instead):

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskbackup \
      -project=DESTINATION_PROJECT_ID \
      -host=HANA_HOST_ADDRESS \
      -port=HANA_PORT_NUMBER \
      -sid=SID \
      -hana-db-user=HANA_USERNAME \
      -password=HANA_PASSWORD
```

Scale-up with striped data disks uses the same three commands (the `-source-disks` argument is optional). Scale-out except host auto-failover uses the same commands plus `-source-disks="COMMA_SEPARATED_DISK_NAMES"`, for example:

```bash
sudo /usr/bin/google_cloud_sap_agent hanadiskbackup \
      -project=DESTINATION_PROJECT_ID \
      -sid=SID \
      -hdbuserstore-key=HDB_USERSTORE_KEY \
      -source-disks="COMMA_SEPARATED_DISK_NAMES"
```

Placeholders: `DESTINATION_PROJECT_ID` is the project where the snapshot is created; `HANA_HOST_ADDRESS` is the hostname or IP address of the Compute Engine instance (in HA or DR the local host of the primary node, not the virtual IP); `HANA_PORT_NUMBER`, `SID`, `HANA_USERNAME`, `HDB_USERSTORE_KEY`, `HANA_USER_PWD_SECRET_NAME`, `HANA_PASSWORD` as named; `COMMA_SEPARATED_DISK_NAMES` lists the disks that host `/hana/data` in the scale-out system.

### Review the SAP HANA backup catalog

```sql
SELECT BACKUP_ID, STATE_NAME, COMMENT FROM M_BACKUP_CATALOG WHERE ENTRY_TYPE_NAME = 'data snapshot'
```

```text
BACKUP_ID,STATE_NAME,COMMENT
BACKUP_ID,"successful","SNAPSHOT_IDENTIFIER"
```

### Create a consistency group (more than one `/hana/data` disk)

Create a consistency group in the same region as the disks and note its name; the agent uses it during backup (https://docs.cloud.google.com/compute/docs/disks/async-pd/manage-consistency-groups#create_a_consistency_group).

## Options / Props

### Permissions for snapshots (grant to the Compute Engine instance's service account)

Also grant the instance's service account `roles/iam.serviceAccountUser` (Service Account User) so the agent can attach disks.

Scale-up with one data disk (all mandatory):

```text
# Mandatory permissions
compute.disks.create
compute.disks.createSnapshot
compute.disks.get
compute.disks.setLabels
compute.disks.use
compute.globalOperations.get
compute.instances.attachDisk
compute.instances.detachDisk
compute.instances.get
compute.snapshots.create
compute.snapshots.get
compute.snapshots.setLabels
compute.snapshots.useReadOnly
compute.zoneOperations.get
```

Scale-up with striped data disks, and scale-out except host auto-failover (identical lists in the source):

```text
# Mandatory permissions
compute.disks.create
compute.disks.get
compute.disks.list
compute.disks.setLabels
compute.disks.use
compute.disks.useReadOnly
compute.globalOperations.get
compute.instances.attachDisk
compute.instances.detachDisk
compute.instances.get
compute.instantSnapshotGroups.create
compute.instantSnapshotGroups.get
compute.instantSnapshotGroups.list
compute.instantSnapshotGroups.useReadOnly
compute.instantSnapshots.list
compute.instantSnapshots.useReadOnly
compute.resourcePolicies.use
compute.resourcePolicies.useReadOnly
compute.snapshots.create
compute.snapshots.get
compute.snapshots.list
compute.snapshots.setLabels
compute.snapshots.useReadOnly
compute.snapshotGroups.create
compute.snapshotGroups.get
compute.snapshotGroups.list
compute.snapshotGroups.useReadOnly
compute.zoneOperations.get

# Recommended permissions
compute.disks.addResourcePolicies
compute.disks.removeResourcePolicies
compute.instantSnapshotGroups.delete
compute.snapshotGroups.delete
```

The recommended permissions remove and add disks from the consistency group, delete the temporary instant snapshot groups after durable snapshots exist, and let the agent roll back created snapshot groups if it fails to register a backup in the SAP HANA backup catalog.

### Other permissions

| Item | Requirement |
|------|-------------|
| SAP HANA database user | `BACKUP OPERATOR` or `BACKUP ADMIN` privilege. |
| CMEK for restored disks | The Compute Engine service agent (`service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`) needs `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key given by `-target-kms-key` and on any CMEK key used by the source snapshots. |
| Key in another organization | In the organization hosting the key: `constraints/iam.allowedPolicyMemberDomains` must permit identities from your VM's organization (Domain Restricted Sharing), and a VPC Service Controls perimeter needs ingress rules allowing the VM's service account to reach the Cloud KMS API and the key. |

### `hanadiskbackup` arguments

| Argument | Description |
|----------|-------------|
| `-port` | SAP HANA port that accepts backup and recovery requests. |
| `-sid` | SAP system identifier. |
| `-hana-db-user` | SAP HANA database user for the backup; can be skipped with `-hdbuserstore-key`. |
| `-password` | Plain text password; do not combine with `-password-secret` or `-hdbuserstore-key`. |
| `-password-secret` | Optional. Secret Manager secret name holding the password (at least 8 characters with an uppercase letter, a lowercase letter and a number); the secret must exist in the project given by `-project`. |
| `-hdbuserstore-key` | `hdbuserstore` key for one specific SAP HANA instance (no keys with hostnames of several instances); `hdbsql` and `hdbuserstore` must be installed and `SIDadm` must be able to query with the key (`hdbsql -U HDB_USERSTORE_KEY "SELECT * FROM DUMMY"`). From version 3.3; lets you skip `-host`, `-port`, `-hana-db-user`. |
| `-host` | Optional. IP address of the instance hosting SAP HANA; default `localhost`. |
| `-project` | Optional. Project where the SAP HANA instance runs. |
| `-abandon-prepared` | Optional. Ignore an existing snapshot based backup; default `false`. |
| `-snapshot-name` | Optional. One-disk only. Default `PREFIX-TIMESTAMP_IN_UTC-SOURCE_DISK_NAME`; the prefix defaults to `snapshot` (prefix from version 3.11). |
| `-snapshot-prefix` | Optional. Prefix for snapshot or group snapshot names; from version 3.11. |
| `-snapshot-description` | Optional. One-disk only. |
| `-snapshot-type` | Optional. More-than-one-disk only. `STANDARD` (default) or `ARCHIVE`; from version 3.6. |
| `-group-snapshot-name` | Optional. Snapshot group name; from version 3.6. Default `PREFIX-TIMESTAMP_IN_UTCCONSISTENCY_GROUP_NAME`; prefix defaults to `group-snapshot` (prefix from version 3.11). |
| `-labels` | Optional. For example `-labels="label1=value1,label2=value2"`. |
| `-source-disks` | Names of the disks hosting `/hana/data`, comma separated, for example `-source-disks="disk-name-1, disk-name-2"`. Optional for striped scale-up; required for scale-out. |
| `-storage-location` | Optional. Cloud Storage region or multi-region for the snapshot. |
| `-freeze-file-system` | Optional. Freeze the SAP HANA file system; default `false`; from version 3.2. |
| `-send-metrics-to-monitoring` | Optional. Default `TRUE`. |
| `-loglevel` | Optional. `debug`, `info` (default), `warn`, `error`. |
| `-confirm-data-snapshot-after-create` | Optional. `TRUE` confirms to SAP HANA right after creation without waiting for the upload; default `FALSE` (confirm after CREATE and UPLOAD); from version 3.4. |
| `-hana-query-timeout` | Optional. SAP HANA query timeout in seconds; default `600` (10 minutes); from version 3.15-952132455. |
| `-log-path` | Optional. Log file of `hanadiskbackup`. As `root` the default is `/var/log/google-cloud-sap-agent/hanadiskbackup.log`; from version 3.17 the default for a non-root user (such as `SIDadm`) is `~/.local/state/google-cloud-sap-agent/hanadiskbackup.log` (in earlier versions, specify a path where the non-root user has write permissions); from version 3.5. |
| `-collect-support-bundle-on-failure` | Optional. Generate a support bundle if `hanadiskbackup` fails; default `true`; from version 3.16. |
| `-support-bundle-path` | Optional. Directory for that support bundle. From version 3.17 the default is `/var/lib/google-cloud-sap-agent/bundles/` as `root` and `~/.local/state/google-cloud-sap-agent/bundles/` as a non-root user (in version 3.16 it was `/tmp/google-cloud-sap-agent/`); from version 3.16. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Plain text passwords on the command line appear in the shell history and process list; the source recommends `-hdbuserstore-key` or `-password-secret`. The source also gives an authentication preference order: `-hdbuserstore-key`, then `-password`, then `-password-secret`; specify only one option.
- `SNAPSHOT_IDENTIFIER` in the catalog `COMMENT` column: for one disk the `-snapshot-name` value (default `snapshot-SOURCE_DISK_NAME-YYYYMMDD-HHMMSS`); for several disks the `-group-snapshot-name` value (default `CONSISTENCY_GROUP_NAME-YYYYMMDD-HHMMMSS`). Verify snapshots on the Compute Engine Snapshots page or in `hanadiskbackup.log` (`/var/log/google-cloud-sap-agent/hanadiskbackup.log` when run as `root`; `~/.local/state/google-cloud-sap-agent/hanadiskbackup.log` when run as a non-root user, from version 3.17).
- Source inconsistency: the argument table gives the default snapshot name as `PREFIX-TIMESTAMP_IN_UTC-SOURCE_DISK_NAME`, while the catalog-output description gives `snapshot-SOURCE_DISK_NAME-YYYYMMDD-HHMMSS`; for groups the argument table gives `PREFIX-TIMESTAMP_IN_UTCCONSISTENCY_GROUP_NAME` and the catalog description `CONSISTENCY_GROUP_NAME-YYYYMMDD-HHMMMSS` ("HHMMMSS" as written in the source). Both are kept as written; check the actual names on the Snapshots page or in the log.
- The `/etc/sudoers.d` line grants passwordless (`NOPASSWD`) execution of `/usr/bin/google_cloud_sap_agent` and the listed LVM / `xfs_freeze` tools, which is root-level access for every member of the group. Restrict group membership, and test the setup in a non-production system first.
- The source repeats the argument table for each topology; the table above merges the three. `-source-disk` and `-source-disk-zone` appear only in the prose for the one-disk case.
- Status check `-f="disk_snapshot"` is supported from version 3.7.
- The backup freezes or snapshots a production SAP HANA data volume and creates billable snapshots; run it first in a non-production system. Compute Engine disks, snapshots and IAM roles belong to the gcp-compute skill; Secret Manager to gcp-security.
- Source inconsistency: the procedure page (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/perform-disk-snapshot-backup-recovery) lists "not deployed using Infrastructure as Code (IaC) tools" as a prerequisite, while the planning page (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/disk-snapshot-backup-recovery) says "The agent can create backups but cannot perform recovery" for IaC deployments.

## Related

- [disk-snapshot-planning.md](./disk-snapshot-planning.md)
- [disk-snapshot-recovery.md](./disk-snapshot-recovery.md)
- [hanadiskrestore-arguments.md](./hanadiskrestore-arguments.md)
