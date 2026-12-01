---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide
---

# SAP HANA host auto-failover and the storage manager for SAP HANA

Google Cloud supports SAP HANA host auto-failover, the local fault-recovery solution of SAP HANA: one or more standby hosts in a scale-out system take over from a failed master or worker host, and the failed host restarts as a standby. Covers when to use it, the storage manager for SAP HANA (`gceStorageClient`), its versions, update, `global.ini`, sudo access, service account, NFS and OS support.

## Signature / Usage

### Limits and when to use it

SAP supports up to three standby hosts in scale-out systems on Google Cloud; they do not count against the maximum of 16 active hosts. Standby hosts hold no data and process no work. Host auto-failover protects against failures of the SAP HANA instance, the host OS and the host VM, but for VM failures automatic restart (typically faster) and live migration already protect against planned and unplanned VM outages. It does not protect against zonal failures (all nodes are in one zone) and does not preload data into standby memory, so node recovery time is dominated by loading data into the standby's memory. Consider it for: failures in the software or OS of a node that Google Cloud might not detect; lift-and-shift migrations that must reproduce an on-premises configuration; and cases where a fully replicated cross-zone HA configuration is cost-prohibitive and the business tolerates longer node recovery and the risk of zonal failure.

### The storage manager for SAP HANA

`/hana/data` and `/hana/log` are mounted on master and worker hosts only. On takeover, the SAP HANA Storage Connector API and the Google Cloud storage manager for SAP HANA standby nodes move the volume mounts to the standby host. The storage manager is required for systems that use host auto-failover. Versions 2.0 and later are supported; all earlier versions are deprecated and not supported (update the system to the latest version). The default installation directory is `/hana/shared/gceStorageClient`; from version 2.0 the version number is in the comments at the top of `gceStorageClient.py` (if it is missing you are looking at a deprecated version):

```text
"""Google Cloud Storage Manager for SAP HANA Standby Nodes.

The Storage Manager for SAP HANA implements the API from the SAP provided
StorageConnectorClient to allow attaching and detaching of disks when
running in Compute Engine.

Build Date: Wed Jan 27 06:39:49 PST 2021
Version: 2.0.20210127.00-00

"""
```

### Installing the storage manager

The recommended method is an automated deployment of a scale-out system that includes the latest storage manager. To add host auto-failover to an existing scale-out system, deploy a new scale-out system with Google Cloud's Terraform configuration file and load the data from the existing system by SAP HANA backup and restore or system replication, which can limit downtime (SAP Note 2473002 - Using HANA system replication to migrate scale out system, `https://launchpad.support.sap.com/#/notes/2473002`). If you cannot automate, install manually per "Manual deployment: SAP HANA scale-out with host auto-failover on SLES" (`https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles`).

### Updating the storage manager (version 2 only)

If your version was downloaded before February 1, 2021, install version 2 first. Steps:

1. Check the version of your current storage manager.

   RHEL:

   ```bash
   sudo yum check-update google-sapgcestorageclient
   ```

   SLES:

   ```bash
   sudo zypper list-updates -r google-sapgcestorageclient
   ```
2. If an update exists, install it.

   RHEL:

   ```bash
   sudo yum update google-sapgcestorageclient
   ```

   SLES:

   ```bash
   sudo zypper update
   ```

   The updated file is installed in `/usr/sap/google-sapgcestorageclient/gceStorageClient.py`.
3. Replace the existing `gceStorageClient.py` with the updated file. If the existing file is in the default `/hana/shared/gceStorageClient`, use the installation script:

   ```bash
   sudo /usr/sap/google-sapgcestorageclient/install.sh
   ```

   If the existing file is elsewhere, copy the updated file into the same location, replacing the existing file.

### Configuration parameters in `global.ini`

Parameters of the storage manager, including whether fencing is enabled, are stored in the `[storage]` section of `global.ini`; the Terraform deployment adds them for you. Example of the `global.ini` created for the storage manager:

```text
[persistence]
basepath_datavolumes = %BASEPATH_DATAVOLUMES%
basepath_logvolumes = %BASEPATH_LOGVOLUMES%
use_mountpoints = %USE_MOUNTPOINTS%
basepath_shared = %BASEPATH_SHARED%

[storage]
ha_provider = gceStorageClient
ha_provider_path = %STORAGE_CONNECTOR_PATH%
partition_*_*__fencing = enabled

#
# Example configuration for 2+1 setup
#
# partition_1_*__pd = node-mnt00001
# partition_2_*__pd = node-mnt00002
# partition_3_*__pd = node-mnt00003
# partition_*_data__dev = /dev/hana/data
# partition_*_log__dev = /dev/hana/log
# partition_*_*__gcloudAccount = svc-acct-name@project-id.iam.gserviceaccount.com
# partition_*_data__mountOptions = -t xfs -o logbsize=256k
# partition_*_log__mountOptions = -t xfs -o logbsize=256k

[trace]
ha_gcestorageclient = info
```

### Sudo access for the storage manager

To manage SAP HANA services and storage, the storage manager uses the `SID_LCadm` user account and needs sudo access to certain binaries (the required binaries changed over time; after manually replacing an earlier version you might need to update the `SID_LCadm` entry in `/etc/sudoers`). The automation scripts configure this for you. If you install manually, use `visudo` to edit `/etc/sudoers` and give `SID_LCadm` sudo access to the binaries listed below for your OS.

RHEL:

```text
/bin/kill
/bin/mount
/bin/umount
/sbin/dmsetup
/sbin/lvdisplay
/sbin/lvscan
/sbin/pvscan
/sbin/vgchange
/sbin/vgscan
/usr/bin/gcloud
/usr/bin/lsof
/usr/bin/mkdir
/usr/bin/sg_persist
/usr/bin/systemctl
/usr/sbin/lsof
/usr/sbin/xfs_repair
```

SLES:

```text
/bin/kill
/bin/mount
/bin/umount
/sbin/dmsetup
/sbin/lvdisplay
/sbin/lvscan
/sbin/pvscan
/sbin/vgchange
/sbin/vgscan
/sbin/xfs_repair
/usr/bin/gcloud
/usr/bin/lsof
/usr/bin/mkdir
/usr/bin/sg_persist
/usr/bin/systemctl
/usr/sbin/lsof
```

Example `/etc/sudoers` entry created by the Terraform configuration for scale-out with host auto-failover (the system ID is replaced with `SID_LC`). It includes binaries that are no longer required but are retained for backward compatibility; include only those in the preceding list.

```text
SID_LCadm ALL=NOPASSWD: /sbin/multipath,/sbin/multipathd,/etc/init.d/multipathd,/usr/bin/sg_persist,/bin/mount,/bin/umount,/bin/kill,/usr/bin/lsof,/usr/bin/systemctl,/usr/sbin/lsof,/usr/sbin/xfs_repair,/sbin/xfs_repair,/usr/bin/mkdir,/sbin/vgscan,/sbin/pvscan,/sbin/lvscan,/sbin/vgchange,/sbin/lvdisplay,/usr/bin/gcloud,/sbin/dmsetup
```

### Service account for the storage manager

Create a dedicated service account (see "Create a service account") with a role that includes the permissions below, set the VM's access scope to `cloud-platform` so IAM roles fully determine the VM's permissions, and use custom or predefined roles. By default the storage manager uses the active service account or user account that the gcloud CLI is authorized to use on the hosts. Check the active account:

```bash
gcloud auth list
```

To change the account: make sure the service account is available on each host in the scale-out system:

```bash
gcloud auth list
```

Then in the `[storage]` section of `global.ini`, set `partition_*_*__gcloudAccount` (replace `SERVICE_ACCOUNT` with the service account email address used by the storage manager for its `gcloud` commands):

```text
[storage]
ha_provider = gceStorageClient
...
partition_*_*__gcloudAccount = SERVICE_ACCOUNT
```

### NFS storage for host auto-failover

A scale-out system with host auto-failover requires an NFS solution, such as Filestore, to share `/hana/shared` and `/hanabackup` between all hosts; you set it up yourself and give its details in the deployment file so the NFS directories are mounted during deployment. The NFS volume must be empty, because existing files (especially ones referencing the SID) can conflict with the deployment process. The master host manages the NFS server. If you use a backup solution such as the Cloud Storage Backint agent for SAP HANA, you can remove `/hanabackup` from the NFS server after deployment ("File sharing solutions for SAP on Google Cloud", `https://docs.cloud.google.com/sap/docs/filers-for-sap`).

### Automated deployment

The Terraform configuration for scale-out with host auto-failover (`https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide`) deploys one master SAP HANA instance, 1 to 15 worker hosts, 1 to 3 standby hosts, a VM for each host, SSD-based Persistent Disk or Hyperdisk volumes for the master and worker hosts and the storage manager for SAP HANA standby nodes. Set up the NFS solution (for example Filestore, "Creating Instances") before deploying.

## Options / Props

### Required IAM permissions for the storage manager service account

| Permission | Used for |
| --- | --- |
| `compute.instances.reset` | `gcloud compute instances reset` |
| `compute.disks.get` | `gcloud compute disks describe` (get information about a Persistent Disk or Hyperdisk volume) |
| `compute.instances.attachDisk` | `gcloud compute instances attach-disk` |
| `compute.instances.detachDisk` | `gcloud compute instances detach-disk` |
| `compute.instances.list` | `gcloud compute instances list` |
| `compute.disks.list` | `gcloud compute disks list` |

### Supported operating systems for host auto-failover

| OS | Supported versions |
| --- | --- |
| RHEL for SAP | 7.7 or later; 8.1 or later; 9.0 or later (before installing SAP software on RHEL for SAP 9.x, install additional packages, especially `chkconfig` and `compat-openssl11`; Compute Engine images install them automatically; SAP note 3108316) |
| SLES for SAP | 12 SP5; 15 SP1 or later |

The source lists "RHEL for SAP 7.7 or later". The OS support table in `hana-os-support.md` (same category) marks RHEL 7.7 as Deprecated and Discontinued, so do not plan a new host auto-failover system on RHEL 7.7; check `hana-os-support.md` for the currently supported RHEL versions.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: "All versions earlier than 2.0 are deprecated and not supported." (storage manager for SAP HANA; https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide, retrieved 2026-11-30). Google's release notes also state that version 1.n releases of the gceStorageClient are deprecated (https://docs.cloud.google.com/sap/docs/release-notes, "[February 16, 2021] Version 1.*n* releases of the gceStorageClient for SAP HANA host auto-failover are deprecated.", retrieved 2026-11-30).
- The `sudoers` entry runs the listed binaries as root without a password for the `SID_LCadm` user (`NOPASSWD`), which is broad access (`mount`, `kill`, `gcloud`); keep it limited to the listed binaries. The storage manager service account can reset VMs and attach and detach disks. Keep these permissions limited to the cluster hosts.
- Source inconsistency: this page's source lists "RHEL for SAP 7.7 or later" as supported for host auto-failover, while the SAP HANA OS support source (see `hana-os-support.md`) lists RHEL 7.7 as Deprecated / Discontinued.
- Takeover, disk detach / attach, `visudo` edits and package updates on the master, worker or standby hosts change a production SAP system; test them in a non-production system first.
- The source shows the update commands under `### RHEL` and `### SLES` tabs; they are shown as labeled blocks here. The source fences use `sh` or no language; they are shown as `bash` or `text`.
- The `[storage]` snippet with `...` is an indented fragment in the source and is shown as `text`.
- The source also shows an architecture diagram with `gceStorageClient`; it is omitted.
- Compute IAM roles belong to `gcp-compute`; service accounts belong to `gcp-foundation`.

## Related

- [hana-ha-planning-cluster.md](./hana-ha-planning-cluster.md)
- [hana-ha-planning-vip.md](./hana-ha-planning-vip.md)
- [hana-architectures-automation.md](./hana-architectures-automation.md)
