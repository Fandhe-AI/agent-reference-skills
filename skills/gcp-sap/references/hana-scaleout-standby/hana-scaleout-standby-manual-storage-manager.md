---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles
---

# SAP HANA scale-out with standby hosts on SLES (manual): install and configure the storage manager

The Google Cloud storage manager for SAP HANA (`gceStorageClient`) is a high-availability framework that handles dynamic disk attachment, disk detachment, fencing and file system mounts during a host failover. On a takeover, the host auto-failover solution uses the SAP HANA Storage Manager API and this tool to move the volume mounts from the failed host to the standby host. It is required for SAP HANA systems that use host auto-failover on Google Cloud. To deploy it you install the OS-level binaries on all hosts, delegate specific root-level execution privileges to the `SID_LCadm` user, and define the topology mapping in a `global.ini` under `/hana/shared`.

## Signature / Usage

### Install the storage manager (all nodes)

1. Connect to a deployed compute instance by SSH and update the mandatory Python dependency module. Commands on this page shown without `sudo` (`mkdir` and `chown` under `/usr/sap`, editing `global.ini` under `/hana/shared`, `sudoers`) run as root; switch with `sudo -i` before them:

```bash
sudo zypper in -f -y python3-pyasn1-modules
```

2. Register the `gceStorageClient` repository:

Adapted (not in the official docs): the source adds `--gpgcheck-allow-unsigned-package`, which accepts unsigned packages from this repository; it is removed.

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-sapgcestorageclient-sles$(grep -oP '(?<=^VERSION_ID=).+' /etc/os-release | tr -d '"' | cut -f1 -d.)-\$basearch google-sapgcestorageclient
```

3. Install the package:

Adapted (not in the official docs): the source adds `--no-gpg-checks`, which turns off signature verification for a package installed and run as root; it is removed.

```bash
sudo zypper install -y google-sapgcestorageclient
```

4. Repeat on all other compute instances of the scale-out system.

### Configure the file system (master node)

Run the script provided by Google Cloud on the master node. The changes are propagated to all nodes at once because `/hana/shared` is accessible from all of them:

```bash
sudo /usr/sap/google-sapgcestorageclient/install.sh
sudo chmod +x /hana/shared/gceStorageClient/send_metrics.sh
```

### Configure the OS for the storage manager (all nodes)

1. Configure the gcloud CLI to work under the target `SID_LCadm` account (replace `SID` with the SID):

```bash
mkdir -p /usr/sap/SID/home/.config/gcloud/
chown -R 900:79 /usr/sap/SID/home/.config/gcloud/
```

2. Allow the tool to run low-level Linux administration actions such as managing volume groups and flushing the CSCI mappings, by adding the required paths to an allowlist in the `sudoers` registry. The procedure is recommended by SUSE; alternatively add the access directly to `/etc/sudoers` instead of a drop-in file. Create the file with `visudo`:

```bash
sudo visudo -f /etc/sudoers.d/gceStorageClient
```

Append this block (replace `SID_LC` with the lowercase SID):

```text
SID_LCadm ALL=NOPASSWD: /sbin/multipath,/sbin/multipathd,/usr/bin/sg_persist,/bin/mount,/bin/umount,/bin/kill,/usr/bin/lsof,/usr/bin/systemctl,/sbin/xfs_repair,/usr/bin/mkdir,/sbin/vgscan,/sbin/pvscan,/sbin/lvscan,/sbin/vgchange,/sbin/lvdisplay,/usr/bin/gcloud,/sbin/dmsetup
```

3. Make sure `/etc/sudoers` includes the drop-in directory: for SLES for SAP 15 SP3 or later:

```text
@includedir /etc/sudoers.d
```

For versions up to SLES for SAP 15 SP2 (the `#` is part of the syntax and does not mean the line is a comment):

```text
#includedir /etc/sudoers.d
```

4. Repeat on all other compute instances.

### Configure the storage manager (master node)

Link the deployed disks to their SAP HANA scale-out partition IDs in the `global.ini` of the SAP Storage Connector:

```bash
cd /hana/shared/gceStorageClient
vi global.ini
```

Add the disk-to-partition mapping in the format `partition_PARTITION_NUMBER_USAGE_TYPE__PARAMETER= VALUE`, where `PARTITION_NUMBER` is a number or the wildcard `*`, `USAGE_TYPE` is `data`, `log` or the wildcard `*`, and `PARAMETER` and `VALUE` are user-defined. The source's example:

```ini
[persistence]
basepath_datavolumes = /hana/data/HS4
basepath_logvolumes = /hana/log/HS4
use_mountpoints = yes
basepath_shared = no
[storage]
ha_provider = gceStorageClient
ha_provider_path = /hana/shared/gceStorageClient
partition_1_data__pd = hana-scaleout-w-failover-data00001
partition_1_log__pd = hana-scaleout-w-failover-log00001
partition_2_data__pd = hana-scaleout-w-failoverw1-data00002
partition_2_log__pd = hana-scaleout-w-failoverw1-log00002
partition_3_data__pd = hana-scaleout-w-failoverw2-data00003
partition_3_log__pd = hana-scaleout-w-failoverw2-log00003
partition_4_data__pd = hana-scaleout-w-failoverw3-data00004
partition_4_log__pd = hana-scaleout-w-failoverw3-log00004
partition_*_data__dev = /dev/vg_hana_data/data
partition_*_log__dev = /dev/vg_hana_log/log
partition_*_data__mountOptions = -t xfs -o logbsize=256k
partition_*_log__mountOptions = -t xfs -o logbsize=256k
partition_*_*__fencing = disabled
[trace]
ha_gcestorageclient = info
```

In the example, `partition_1_data__pd` is the name of the disk that hosts `/hana/data` on the first node (usually the master node), `partition_1_log__pd` the disk that hosts `/hana/log` on the first node, and `partition_*_data__dev` the path of the logical volume inside the compute instance, such as `/dev/vg_hana_data/data`.

Add the email address of the service account created for the storage manager (see the infrastructure page):

```text
partition_*_*__gcloudAccount = STORAGE_CLIENT_SERVICE_ACCOUNT
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/release-notes (retrieved 2026-12-24): "[February 16, 2021] Version 1.*n* releases of the gceStorageClient for SAP HANA host auto-failover are deprecated." The entry also says "Version 1.*n* releases of the gceStorageClient will be supported until December 31, 2021."
- Adapted from the official docs: the source registers the repository with `zypper addrepo --gpgcheck-allow-unsigned-package` and installs with `zypper --no-gpg-checks install`, which turn off GPG signature checks for a package that runs as root; both flags are removed here. If zypper rejects the package or the repository key, resolve the key or signature problem instead of turning the checks off.
- The `sudoers` line gives `SID_LCadm` passwordless root execution of `mount`, `umount`, `kill`, `systemctl`, `vgchange`, `xfs_repair`, `mkdir`, `dmsetup` and `gcloud` (and `multipath`, `multipathd`, `sg_persist`, `lsof`, `lvscan` and the other paths in the source's line). The entries restrict the commands but not their arguments, so `SID_LCadm` can run each listed command with any arguments as root (`mount`, `kill`, `systemctl` and `gcloud` in particular make this effectively full root access); treat `SID_LCadm` as privileged and do not widen the list.
- Fencing is `partition_*_*__fencing = disabled` in this file at this point and is enabled later (see the HANA installation page).
- `install.sh`, `chown` and `sudoers` changes run as root on SAP hosts; test in a non-production cluster first.
- Compute Engine service accounts and IAM belong to the gcp-compute and gcp-foundation skills.

## Related

- [hana-scaleout-standby-manual-infrastructure.md](./hana-scaleout-standby-manual-infrastructure.md)
- [hana-scaleout-standby-manual-lvm-disks.md](./hana-scaleout-standby-manual-lvm-disks.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
