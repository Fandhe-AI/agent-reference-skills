---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Enable SAP HANA Fast Restart

Google Cloud strongly recommends enabling SAP HANA Fast Restart for each SAP HANA instance, especially larger ones; it reduces restart time when SAP HANA terminates but the operating system keeps running. The OS and kernel settings from Google Cloud's automation scripts already support it; you define the `tmpfs` file system and configure SAP HANA, either manually or with Google Cloud's script. Authoritative instructions: SAP HANA Fast Restart Option documentation on help.sap.com.

## Signature / Usage

### Manual steps

Display the NUMA topology (for example an `m2-ultramem-208` has four NUMA nodes, numbered 0-3):

```bash
lscpu | grep NUMA
```

Create a directory per NUMA node (example for nodes 0-3) and set permissions:

Adapted (not in the official docs): the source's last command, `chmod 777 -R /hana/tmpfs*/SID`, would make the Fast Restart directories writable by every local user and is left out; ownership and mode of the mounted `tmpfs` file systems are set with mount options below.

```bash
mkdir -pv /hana/tmpfs{0..3}/SID
chown -R SID_LCadm:sapsys /hana/tmpfs*/SID
```

Mount the directories to `tmpfs` with a NUMA node preference each (SID in uppercase):

Adapted (not in the official docs): `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` is added to the `tmpfs` mount options, because the root of a new `tmpfs` is otherwise owned by root with mode `1777` (writable by every local user) and the `chown` before the mount does not apply to it; `SIDADM_UID` and `SAPSYS_GID` are the numeric IDs from `id -u SID_LCadm` and `id -g SID_LCadm`.

```bash
mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs0/SID
mount tmpfsSID1 -t tmpfs -o mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs1/SID
mount tmpfsSID2 -t tmpfs -o mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs2/SID
mount tmpfsSID3 -t tmpfs -o mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs3/SID
```

Add entries to `/etc/fstab` so the mounts survive a reboot:

Adapted (not in the official docs): the source writes `tmpfsSID1` for the `tmpfs2` and `tmpfs3` entries; they use `tmpfsSID2` and `tmpfsSID3` to match the mount commands. The same `uid`, `gid` and `mode` options are added, as above.

```text
tmpfsSID0 /hana/tmpfs0/SID tmpfs rw,nofail,relatime,mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID1 /hana/tmpfs1/SID tmpfs rw,nofail,relatime,mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID2 /hana/tmpfs2/SID tmpfs rw,nofail,relatime,mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID3 /hana/tmpfs3/SID tmpfs rw,nofail,relatime,mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
```

Optional memory limit for one NUMA node volume (the `tmpfs` file system grows and shrinks dynamically):

Adapted (not in the official docs): the volume is already mounted above, so the size is applied with `remount` instead of mounting a second `tmpfs` over it; add `size=250G` to its `/etc/fstab` entry as well to keep the limit after a reboot.

```bash
mount -o remount,size=250G /hana/tmpfs0/SID
```

Configure the `[persistence]` section of `global.ini` (separate locations with a semicolon; four memory volumes correspond to `m2-ultramem-208`, an `m2-ultramem-416` needs eight, 0..7), then restart SAP HANA, because the following SQL statement needs a running database:

```text
[persistence]
basepath_datavolumes = /hana/data
basepath_logvolumes = /hana/log
basepath_persistent_memory_volumes = /hana/tmpfs0/SID;/hana/tmpfs1/SID;/hana/tmpfs2/SID;/hana/tmpfs3/SID
```

With SAP HANA running after the restart, turn on persistent memory for an existing table:

```text
ALTER TABLE exampletable persistent memory ON immediate CASCADE
```

Change the default for new tables in `indexserver.ini`:

```text
[persistent_memory]
table_default = ON
```

### Automated steps

The script changes `/hana/tmpfs*`, `/etc/fstab` and the SAP HANA configuration. For the initial deployment or a resize that increases NUMA nodes, SAP HANA must be running during the script. When a resize decreases the NUMA nodes, SAP HANA must be stopped, and afterwards you update the SAP HANA configuration manually (`[persistence]` section above). Connect by SSH to the host VM, switch to root, download the script, make it executable and check it (`vi` to inspect, `-help` to test; on an error contact Cloud Customer Care):

```bash
sudo su -
```

```bash
wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/lib/sap_lib_hdbfr.sh
```

```bash
chmod +x sap_lib_hdbfr.sh
```

```bash
vi sap_lib_hdbfr.sh
./sap_lib_hdbfr.sh -help
```

Run the script with the SYSTEM user password from a Secret Manager secret that exists in the project of the host VM (`SID` uppercase, for example `AHA`):

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -s SECRET_NAME 
```

Alternative with a plain-text password (not recommended: it is recorded in the command-line history of the VM; change the password after Fast Restart is enabled):

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -p 'PASSWORD'
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page; the procedure is identical on both OSs.
- If you deploy SAP HANA with Google Cloud's Terraform module `sap_hana` or `sap_hana_ha`, version `202309280828` or later, or the module `manual_sap_hana_scaleup_ha`, Fast Restart is enabled automatically.
- If you change machine types and the NUMA nodes increase or decrease, modify the `tmpfs` file system and the `[persistence]` section to match the new number of NUMA nodes.
- The memory of all NUMA nodes of one instance can also be limited with `persistent_memory_global_allocation_limit` in the `[memorymanager]` section of `global.ini`.
- Google strongly recommends running the script in a non-production environment and verifying the results thoroughly before production; you assume the responsibility for correctly enabling Fast Restart.
- Corrected from the official docs: the `/etc/fstab` example names the NUMA 2 and 3 entries `tmpfsSID1`, while the `mount` commands name them `tmpfsSID2` and `tmpfsSID3`; the fence uses the consistent forms (as in `hana-fast-restart-config.md`).
- The `ALTER TABLE` statement is SQL and runs only after SAP HANA is started: the source says "Restart SAP HANA after modifying the `global.ini` file" before it, and this page keeps that order.
- Adapted from the official docs: the optional size limit in the source runs `mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,size=250G /hana/tmpfs0/SID` on a mount point that already has a `tmpfs` mounted, which mounts a second `tmpfs` over the first instead of resizing it; the page uses `mount -o remount,size=...` (tmpfs(5): `size` can be changed on remount) and the `/etc/fstab` entry for the persistent limit.
- Adapted from the official docs: the source also runs `chmod 777 -R /hana/tmpfs*/SID` after the `chown`, which makes the Fast Restart directories world-writable; it is left out of the steps here.
- The script and directory commands run as root against a production SAP system; test in a non-production cluster first. Secret Manager is covered by `gcp-security`.
- The source also shows an example NUMA topology listing and the script's initial-run output; omitted.
- Adapted from the official docs: the `tmpfs` mount commands and `/etc/fstab` entries add `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` (tmpfs mount options: https://man7.org/linux/man-pages/man5/tmpfs.5.html), so the Fast Restart file systems are restricted to `SID_LCadm` and the `sapsys` group after the first mount and after a reboot.

## Related

- [hana-scaleup-ha-hana-setup.md](./hana-scaleup-ha-hana-setup.md)
- [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md)
