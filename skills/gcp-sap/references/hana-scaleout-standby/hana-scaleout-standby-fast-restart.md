---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide
---

# SAP HANA scale-out with host auto-failover: enable SAP HANA Fast Restart

SAP HANA Fast Restart reduces restart time when SAP HANA terminates while the operating system keeps running. Google Cloud strongly recommends enabling it for every SAP HANA instance, especially for larger (multi-terabyte) instances. The OS and kernel settings configured by Google's automation scripts already support it; you define the `tmpfs` file system and configure SAP HANA, either manually or with Google's `sap_lib_hdbfr.sh` script. The same procedure applies on every host of the scale-out system (the manual SLES guide says to repeat it on all compute instances).

## Signature / Usage

### Manual steps

Manual SLES guide: connect to the compute instance by SSH and, as the `SID_LCadm` user, stop the SAP HANA database before the steps below; start the SAP HANA database again as `SID_LCadm` after the `global.ini` step and before the persistent memory SQL (see the Notes: the source starts SAP HANA only after the SQL step). The Terraform guide's manual steps do not include this stop but tell you to restart SAP HANA after modifying `global.ini`.

Display the NUMA topology (the source's example is an `m2-ultramem-208` VM with four NUMA nodes numbered 0-3):

```bash
lscpu | grep NUMA
```

As root (for example after `sudo -i`; use `SID_LCadm` only to stop or start SAP HANA), create a directory for each NUMA node and set ownership and permissions (example for four NUMA nodes, `SID` in uppercase):

Adapted (not in the official docs): the source's last command, `chmod 777 -R /hana/tmpfs*/SID`, would make the Fast Restart directories writable by every local user and is left out; ownership and mode of the mounted `tmpfs` file systems are set with mount options below.

```bash
mkdir -pv /hana/tmpfs{0..3}/SID
chown -R SID_LCadm:sapsys /hana/tmpfs*/SID
```

As root, mount the directories as `tmpfs` with a NUMA node preference (`mpol=prefer`):

Adapted (not in the official docs): `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` is added to the `tmpfs` mount options, because the root of a new `tmpfs` is otherwise owned by root with mode `1777` (writable by every local user) and the `chown` before the mount does not apply to it; `SIDADM_UID` and `SAPSYS_GID` are the numeric IDs from `id -u SID_LCadm` and `id -g SID_LCadm`.

```bash
mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs0/SID
mount tmpfsSID1 -t tmpfs -o mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs1/SID
mount tmpfsSID2 -t tmpfs -o mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs2/SID
mount tmpfsSID3 -t tmpfs -o mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs3/SID
```

Make the mounts persistent by adding entries to `/etc/fstab`:

Adapted (not in the official docs): the same `uid`, `gid` and `mode` options are added, as above.

```text
tmpfsSID0 /hana/tmpfs0/SID tmpfs rw,nofail,relatime,mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID1 /hana/tmpfs1/SID tmpfs rw,nofail,relatime,mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID2 /hana/tmpfs2/SID tmpfs rw,nofail,relatime,mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID3 /hana/tmpfs3/SID tmpfs rw,nofail,relatime,mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
```

Optionally limit the memory used by a NUMA node volume with the `size` option (for example `250G`); you can also limit overall `tmpfs` memory for all NUMA nodes of an instance and server node with `persistent_memory_global_allocation_limit` in the `[memorymanager]` section of `global.ini`:

Adapted (not in the official docs): the volume is already mounted above, so the size is applied with `remount` instead of mounting a second `tmpfs` over it; add `size=250G` to its `/etc/fstab` entry as well to keep the limit after a reboot.

```bash
mount -o remount,size=250G /hana/tmpfs0/SID
```

If you change machine types and the number of NUMA nodes changes, modify the `tmpfs` file system and the `[persistence]` section of the SAP HANA INI file to match.

Reference the `tmpfs` locations in the `[persistence]` section of `global.ini`, separated by semicolons (example for four NUMA nodes; an `m2-ultramem-416` would need eight memory volumes, 0..7), then start (restart) SAP HANA as `SID_LCadm`, because the following SQL statement needs a running database:

```ini
[persistence]
basepath_datavolumes = /hana/data
basepath_logvolumes = /hana/log
basepath_persistent_memory_volumes = /hana/tmpfs0/SID;/hana/tmpfs1/SID;/hana/tmpfs2/SID;/hana/tmpfs3/SID
```

Turn on persistent memory for an existing table (the manual guide writes `TABLE_OR_PARTITION_NAME` for the table or partition):

```sql
ALTER TABLE exampletable persistent memory ON immediate CASCADE
```

To change the default for new tables, add `table_default` to `indexserver.ini`:

```ini
[persistent_memory]
table_default = ON
```

### Automated steps

The script changes the `/hana/tmpfs*` directories, `/etc/fstab` and the SAP HANA configuration. Run it in a non-production environment first and verify the result; you assume responsibility for correctly enabling Fast Restart. The two guides give opposite instructions about the state of SAP HANA while the script runs; follow the guide you deploy with.

#### Terraform guide

For the initial deployment or when resizing to more NUMA nodes, SAP HANA must be running when you run the script; when resizing to fewer NUMA nodes, SAP HANA must be stopped, and you then update the SAP HANA configuration manually to complete the setup.

#### Manual SLES guide

As `SID_LCadm` stop the SAP HANA database first, run the script (steps 2 to 3 below, which are the source's steps 3 to 7), repeat those steps on all compute instances of the scale-out workload, then start the SAP HANA database on all of them as `SID_LCadm`. This guide runs the script with SAP HANA stopped for the initial setup as well.

#### Steps (both guides)

1. Connect to the host VM by SSH and switch to root:

```bash
sudo su -
```

2. Download the script, make it executable and check it (the source opens it in `vi`; if the help returns an error, contact Cloud Customer Care):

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

3. Run the script with the SID (uppercase, for example `AHA`) and the name of a Secret Manager secret that holds the password of the `SYSTEM` database user; the secret must exist in the project that contains the host VM:

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -s SECRET_NAME
```

Alternatively use a plain-text password (not recommended: it is recorded in the command-line history of the VM; change the password after Fast Restart is enabled):

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -p 'PASSWORD'
```

A successful initial run logs that it creates the `/hana/tmpfs*` directories and mounts them, adds `/hana/tmpfs*` entries to `/etc/fstab` (keeping a dated copy such as `/etc/fstab.20220625_030839`), and runs three `ALTER SYSTEM ALTER CONFIGURATION` statements: `('global.ini', 'SYSTEM') SET ('persistence', 'basepath_persistent_memory_volumes')`, `('global.ini', 'SYSTEM') SET ('persistent_memory', 'table_unload_action') = 'retain'` and `('indexserver.ini', 'SYSTEM') SET ('persistent_memory', 'table_default') = 'ON'`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-tf-deployment-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the `[persistence]` example uses `/hana/data` and `/hana/log`, but the storage manager configuration in the same manual guide uses `/hana/data/HS4` and `/hana/log/HS4`. Keep the `basepath_datavolumes` and `basepath_logvolumes` values your system already uses and add only `basepath_persistent_memory_volumes`.
- The Terraform guide notes that deployments with the `sap_hana` or `sap_hana_ha` modules version `202309280828` or later, or the `manual_sap_hana_scaleup_ha` module, enable fast restart automatically; it does not name the `sap_hana_scaleout` module, and the `sap_hana_scaleout` arguments on the arguments page have no fast-restart option.
- Source inconsistency: the Terraform guide runs the automation script with SAP HANA running (initial deployment, more NUMA nodes), while the manual SLES guide stops SAP HANA as `SID_LCadm` before the script and starts it afterwards; the body above keeps both and does not reconcile them.
- Corrected from the official docs: the manual SLES guide stops SAP HANA as `SID_LCadm` first, then lists `ALTER TABLE TABLE_OR_PARTITION_NAME persistent memory ON immediate CASCADE` as step 7 and "As the `SID_LCadm` user, start the SAP HANA database" only as step 8, so the SQL would run against a stopped database. The Terraform guide says "Restart SAP HANA after modifying the `global.ini` file" before the same statement. This page starts SAP HANA before the SQL statement in both cases (source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-with-standby-nodes-manual-config-sles, retrieved 2026-12-01).
- Source inconsistency: the Terraform guide's `/etc/fstab` example repeats `tmpfsSID1` for the `/hana/tmpfs2/SID` and `/hana/tmpfs3/SID` lines; the block above is the manual SLES guide's version (`tmpfsSID2`, `tmpfsSID3`), which matches the mount commands.
- Adapted from the official docs: the source also runs `chmod 777 -R /hana/tmpfs*/SID` after the `chown`, which makes the Fast Restart directories world-writable; it is left out of the steps here. `-p 'PASSWORD'` puts the SYSTEM password on the command line and in the shell history; prefer `-s SECRET_NAME`.
- The script, `mount`, `/etc/fstab` edits and `global.ini` changes run as root against SAP HANA hosts; test in a non-production system first. The source's `ALTER TABLE` statement enables persistent memory for a table and applies with `CASCADE`.
- SAP's authoritative instructions are the "SAP HANA Fast Restart Option" documentation; SAP content is not described here.
- Secret Manager belongs to the gcp-security skill.
- Adapted from the official docs: the `tmpfs` mount commands and `/etc/fstab` entries add `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` (tmpfs mount options: https://man7.org/linux/man-pages/man5/tmpfs.5.html), so the Fast Restart file systems are restricted to `SID_LCadm` and the `sapsys` group after the first mount and after a reboot.
- Adapted from the official docs: the optional size limit in the source runs `mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,size=...` on a mount point that already has a `tmpfs` mounted, which mounts a second `tmpfs` over the first instead of resizing it; the page uses `mount -o remount,size=...` (tmpfs(5): `size` can be changed on remount) and the `/etc/fstab` entry for the persistent limit.

## Related

- [hana-scaleout-standby-overview.md](./hana-scaleout-standby-overview.md)
- [hana-scaleout-standby-terraform-deploy-verify.md](./hana-scaleout-standby-terraform-deploy-verify.md)
- [hana-scaleout-standby-manual-hana-install.md](./hana-scaleout-standby-manual-hana-install.md)
