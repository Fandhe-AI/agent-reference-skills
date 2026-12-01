---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Prepare SAP HANA on both hosts: verify, autostart, SSH keys, backup

After Terraform deploys the VMs, install SAP HANA on the primary and secondary sites (follow the SAP documentation for your SAP HANA version), verify the installation and Google Cloud's Agent for SAP, disable autostart, optionally set up SSH keys for SSFS key synchronization, and back up the databases to create a recovery point before system replication.

## Signature / Usage

### Verify the SAP HANA installation

Connect by SSH to a deployed compute instance, switch to `SID_LCadm`, and verify that services such as `hdbnameserver` and `hdbindexserver` are running:

```bash
su - SID_LCadm
```

```bash
HDB info
```

### Validate Google Cloud's Agent for SAP

On each instance, the output of the status command must contain `active (running)`. If the agent is not running, restart it (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

```bash
systemctl status google-cloud-sap-agent
```

In the SAP system, enter transaction `ST06` and check these fields in the overview pane: **Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE`, **Enhanced Monitoring Details** `ACTIVE`.

### Disable SAP HANA autostart

Pacemaker manages the starting and stopping of the SAP HANA instances in the cluster. On each host as `SID_LCadm`, stop SAP HANA, set `Autostart=0` in the profile, save, and start SAP HANA again:

```console
> HDB stop
```

```bash
vi /usr/sap/SID/SYS/profile/SID_HDBINST_NUM_HOST_NAME
```

```bash
Autostart=0
```

```console
> HDB start
```

### Configure SSH keys between the hosts

The SSFS keys must be synchronized between the HA cluster hosts. These steps create root SSH connections between the two instances (the RHEL guide marks this section "Optional"). If your organization's guidelines do not allow it, remove the metadata and the keys from `authorized_keys` after deployment, or synchronize SSFS keys and transfer files by other means (Cloud Shell upload / download, a Cloud Storage bucket, Backint of Google Cloud's Agent for SAP, or a shared folder on Filestore or Google Cloud NetApp Volumes).

On the primary instance as root, generate a key and update the secondary instance metadata, then authorize the primary to itself:

```console
# sudo ssh-keygen
```

```console
# gcloud compute instances add-metadata secondary-host-name \
 --metadata "ssh-keys=$(whoami):$(cat ~/.ssh/id_rsa.pub)" --zone secondary-zone
```

```console
# cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys
```

On the secondary instance as root, repeat all three steps: generate a key, update the primary instance's metadata with the secondary's key, and authorize the secondary to itself:

```console
# sudo ssh-keygen
```

```console
# gcloud compute instances add-metadata primary-host-name \
 --metadata "ssh-keys=$(whoami):$(cat ~/.ssh/id_rsa.pub)" --zone primary-zone
```

```console
# cat ~/.ssh/id_rsa.pub >> ~/.ssh/authorized_keys
```

Confirm in both directions (secondary to primary, then primary as root to secondary):

```console
# ssh primary-host-name
```

```console
# ssh secondary-host-name
```

### Back up the databases

Backups initiate database logging for system replication and create a recovery point. With multiple tenant databases (MDC), back up each tenant. The Terraform configuration uses `/hanabackup/data/SID` as the default backup directory. On the primary host as `SID_LCadm`:

```bash
sudo -i -u SID_LCadm
```

Single-database-container system:

```console
> hdbsql -t -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

Multi-database-container system: back up the system database and each tenant:

```console
> hdbsql -t -d SYSTEMDB -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

```console
> hdbsql -t -d SID -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "backup data using file ('full')"
```

Confirm that logging mode is `normal` (expected output `VALUE` / `"normal"`):

```console
> hdbsql -u system -p SYSTEM_PASSWORD -i INST_NUM \
  "select value from "SYS"."M_INIFILE_CONTENTS" where key='log_mode'"
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. The commands are the same on both OSs. RHEL for SAP 9.0 or later: make sure the packages `chkconfig` and `compat-openssl11` are installed on the instances that run SAP HANA (SAP Note [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316)).
- `SYSTEM_PASSWORD` is the source's placeholder for the SAP HANA `SYSTEM` user password; never store a real password in a page or script. The `hdbsql ... -p SYSTEM_PASSWORD` commands put the plain-text password on the command line, so it is recorded in shell history and visible in the process list while the command runs (the fast restart page carries the same warning); change the `SYSTEM` password afterwards if that is not acceptable.
- Disabling autostart and stopping SAP HANA affect a running SAP system; run them in a maintenance window or a non-production cluster first.
- `gcloud compute instances add-metadata` itself is covered by `gcp-compute`.
- Console and transaction screenshots, and the example command outputs (agent status, `systemReplicationStatus`), are omitted.

## Related

- [hana-scaleup-ha-fast-restart.md](./hana-scaleup-ha-fast-restart.md)
- [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md)
- [hana-scaleup-ha-terraform-deployment.md](./hana-scaleup-ha-terraform-deployment.md)
