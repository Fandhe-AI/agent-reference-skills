---
source: https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config
---

# Enable the SAP HANA Fast Restart option

How to enable the SAP HANA Fast Restart option with the automation script from Google Cloud or manually. Google Cloud recommends enabling it, especially for multi-terabyte workloads. The audience is SAP Basis and system administrators.

## Signature / Usage

### Before you begin

Select the project where SAP HANA runs, and make sure the `SIDadm` OS user you use has permission to start and stop SAP HANA. If you use the automation script and store the SAP HANA database password in Secret Manager, grant the service account (not your user account) the Secret Manager Secret Accessor role (`roles/secretmanager.secretAccessor`, permission `secretmanager.versions.access`).

### Enable with the automation script

Test the script in a non-production environment before you use it in production; you are responsible for the configuration of the option.

1. Establish an SSH connection with the compute instance running your SAP HANA workload.
2. As the `SIDadm` user, stop the SAP HANA database.
3. Download the `sap_lib_hdbfr.sh` script:

   ```bash
   wget https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/lib/sap_lib_hdbfr.sh
   ```
4. Make it executable:

   ```bash
   sudo chmod +x sap_lib_hdbfr.sh
   ```
5. Verify that the script has no errors (if it returns an error, contact Cloud Customer Care):

   ```bash
   ./sap_lib_hdbfr.sh -help
   ```
6. Enable the option by running the script:

   ```bash
   sudo ./sap_lib_hdbfr.sh -h 'SID' -s SECRET_NAME
   ```

   If you are not using a Secret Manager secret, you can provide the password in plain text; Google Cloud recommends against this because the password is recorded in the command-line history of the instance:

   ```bash
   sudo ./sap_lib_hdbfr.sh -h 'SID' -p PASSWORD
   ```

   The output is similar to the following:

   ```text
   INFO - Script is running in standalone mode
   ls: cannot access '/hana/tmpfs*': No such file or directory
   INFO - Setting up HANA Fast Restart for system 'TST/00'.
   INFO - Number of NUMA nodes is 2
   INFO - Number of directories /hana/tmpfs* is 0
   INFO - HANA version 2.57
   INFO - No directories /hana/tmpfs* exist. Assuming initial setup.
   INFO - Creating 2 directories /hana/tmpfs* and mounting them
   INFO - Adding /hana/tmpfs* entries to /etc/fstab. Copy is in /etc/fstab.20220625_030839
   INFO - Updating the HANA configuration.
   INFO - Running command: select * from dummy
   DUMMY
   "X"
   1 row selected (overall time 4124 usec; server time 130 usec)

   INFO - Running command: ALTER SYSTEM ALTER CONFIGURATION ('global.ini', 'SYSTEM') SET ('persistence', 'basepath_persistent_memory_volumes') = '/hana/tmpfs0/TST;/hana/tmpfs1/TST;'
   0 rows affected (overall time 3570 usec; server time 2239 usec)

   INFO - Running command: ALTER SYSTEM ALTER CONFIGURATION ('global.ini', 'SYSTEM') SET ('persistent_memory', 'table_unload_action') = 'retain';
   0 rows affected (overall time 4308 usec; server time 2441 usec)

   INFO - Running command: ALTER SYSTEM ALTER CONFIGURATION ('indexserver.ini', 'SYSTEM') SET ('persistent_memory', 'table_default') = 'ON';
   0 rows affected (overall time 3422 usec; server time 2152 usec)
   ```
7. As the `SIDadm` user, start the SAP HANA database.

### Enable manually

1. SSH to the instance and, as `SIDadm`, stop the SAP HANA database.
2. Review the NUMA topology (example output for an `m2-ultramem-208`, which has four NUMA nodes numbered 0-3):

   ```bash
   sudo lscpu | grep NUMA
   ```

   ```text
   NUMA node(s):        4
   NUMA node0 CPU(s):   0-25,104-129
   NUMA node1 CPU(s):   26-51,130-155
   NUMA node2 CPU(s):   52-77,156-181
   NUMA node3 CPU(s):   78-103,182-207
   ```
3. As root (for example after `sudo -i`; switch back to `SID_LCadm` only to stop or start SAP HANA), create a directory for each NUMA node and assign ownership to the SAP HANA administrator user and group:

   Adapted (not in the official docs): the source writes `NEW_NUMA_NODE_INDEX_RANGE` here, but the placeholder explained below is `NUMA_NODE_INDEX_RANGE`.

   Adapted (not in the official docs): the source's last command, `chmod 777 -R /hana/tmpfs*/SID`, would make the Fast Restart directories writable by every local user and is left out; ownership and mode of the mounted `tmpfs` file systems are set with mount options below.

   ```bash
   mkdir -pv /hana/tmpfsNUMA_NODE_INDEX_RANGE/SID
   chown -R SID_LCadm:sapsys /hana/tmpfs*/SID
   ```

   `SID` is the SAP system ID (for example `AB1`); `NUMA_NODE_INDEX_RANGE` is the index range of the NUMA nodes on your instance, written as a shell brace expression including the braces (for an `m2-ultramem-208` with four NUMA nodes, `{0..3}`, so the command becomes `mkdir -pv /hana/tmpfs{0..3}/SID`; typing `0..3` without braces creates the single directory `/hana/tmpfs0..3/SID`); `SID_LC` is the SID in lowercase (for example `ab1`).
4. Mount the NUMA node directories to `tmpfs`:

   Adapted (not in the official docs): `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` is added to the `tmpfs` mount options, because the root of a new `tmpfs` is otherwise owned by root with mode `1777` (writable by every local user) and the `chown` before the mount does not apply to it; `SIDADM_UID` and `SAPSYS_GID` are the numeric IDs from `id -u SID_LCadm` and `id -g SID_LCadm`.

   ```bash
   sudo mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs0/SID
   sudo mount tmpfsSID1 -t tmpfs -o mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs1/SID
   sudo mount tmpfsSID2 -t tmpfs -o mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs2/SID
   sudo mount tmpfsSID3 -t tmpfs -o mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs3/SID
   ```
5. Make the mounts persist after reboot by adding these entries to `/etc/fstab`:

   Adapted (not in the official docs): the source writes `tmpfsSID1` for the `tmpfs2` and `tmpfs3` entries; they use `tmpfsSID2` and `tmpfsSID3` to match the mount commands. The same `uid`, `gid` and `mode` options are added, as above.

   ```text
   tmpfsSID0 /hana/tmpfs0/SID tmpfs rw,nofail,relatime,mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsSID1 /hana/tmpfs1/SID tmpfs rw,nofail,relatime,mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsSID2 /hana/tmpfs2/SID tmpfs rw,nofail,relatime,mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsSID3 /hana/tmpfs3/SID tmpfs rw,nofail,relatime,mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   ```
6. (Optional) Limit `tmpfs` memory use: limit one NUMA node volume (replace `SIZE`, for example `250G`):

   Adapted (not in the official docs): the volume is already mounted in step 4, so the size is applied with `remount` instead of mounting a second `tmpfs` over it; add `size=SIZE` to its `/etc/fstab` entry as well to keep the limit after a reboot.

   ```bash
   sudo mount -o remount,size=SIZE /hana/tmpfs0/SID
   ```

   or limit the overall `tmpfs` memory for all NUMA nodes for a given SAP HANA instance and compute instance by setting `persistent_memory_global_allocation_limit` in the `[memorymanager]` section of `global.ini`.
7. Tell SAP HANA about the `tmpfs` locations in the `[persistence]` section of `global.ini`, separating locations with a semicolon (this example is for an `m2-ultramem-208` with four NUMA nodes; an `m2-ultramem-416` needs eight memory volumes):

   ```text
   [persistence]
   basepath_datavolumes = /hana/data
   basepath_logvolumes = /hana/log
   basepath_persistent_memory_volumes = /hana/tmpfs0/SID;/hana/tmpfs1/SID;/hana/tmpfs2/SID;/hana/tmpfs3/SID
   ```
8. As `SIDadm`, start the SAP HANA database. The `ALTER TABLE` statement in the next step is an SQL statement and needs the running database.
9. With SAP HANA running, turn on persistent memory for tables or partitions: run (replace `TABLE_OR_PARTITION_NAME`):

   ```sql
   ALTER TABLE TABLE_OR_PARTITION_NAME persistent memory ON immediate CASCADE
   ```

   and update the memory persistence settings in `indexserver.ini`:

   ```text
   [persistent_memory]
   table_default = ON
   ```

   For information from SAP about controlling columns, tables and monitoring views, see "Persistent Memory" (`https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/1f61b13e096d4ef98e62c676debf117e.html`).

## Options / Props

### Script arguments

| Argument | Description |
| --- | --- |
| `-h 'SID'` | The SAP system ID (SID) of your SAP HANA workload, for example `AB1`. |
| `-s SECRET_NAME` | Name of the Secret Manager secret that securely stores the password for the `SYSTEM` user of the SAP HANA database; it must exist in the same project that runs the workload. |
| `-p PASSWORD` | The password of the `SYSTEM` user, in plain text (not recommended). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `mkdir` / `chown` block in the source uses `NEW_NUMA_NODE_INDEX_RANGE` while its placeholder list names `NUMA_NODE_INDEX_RANGE`; the `/etc/fstab` example writes `tmpfsSID1` for the `tmpfs2` and `tmpfs3` entries while the mount commands use `tmpfsSID2` and `tmpfsSID3`. The fences use the consistent forms.
- Corrected from the official docs: the source lists "8. To turn on persistent memory for any SAP HANA tables or partitions ... run `ALTER TABLE ...`" and then "9. As the `SIDadm` user, start the SAP HANA database", although SAP HANA was stopped in step 1 and an SQL statement cannot run on a stopped database. The steps here start SAP HANA first (step 8) and run the SQL afterwards (step 9). The same ordering is used in `hana-scaleout-standby-fast-restart.md`.
- Adapted from the official docs: the source describes `NUMA_NODE_INDEX_RANGE` only as "the index range of the NUMA nodes" with the example `0..3`. In `mkdir -pv /hana/tmpfsNUMA_NODE_INDEX_RANGE/SID` the range must be a bash brace expression (`{0..3}`) to create one directory per NUMA node; the Fast Restart page for scale-out (`hana-scaleout-standby-fast-restart.md`) uses the same form (`mkdir -pv /hana/tmpfs{0..3}/SID`).
- Adapted from the official docs: the source also runs `chmod 777 -R /hana/tmpfs*/SID` after the `chown`, which makes the Fast Restart directories world-writable; it is left out of the steps here.
- `sudo ./sap_lib_hdbfr.sh -h 'SID' -p PASSWORD` records the password in the command-line history; use the Secret Manager form instead (the source recommends it). The script is downloaded with `wget` and run as root; test it in a non-production environment first, as the source states.
- The mount, `/etc/fstab` and `global.ini` changes and stopping SAP HANA run against a production SAP system: test them in a non-production system first.
- Secret Manager roles belong to `gcp-security`.
- Adapted from the official docs: the `tmpfs` mount commands and `/etc/fstab` entries add `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` (tmpfs mount options: https://man7.org/linux/man-pages/man5/tmpfs.5.html), so the Fast Restart file systems are restricted to `SID_LCadm` and the `sapsys` group after the first mount and after a reboot.
- Adapted from the official docs: the optional size limit in the source runs `mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,size=...` on a mount point that already has a `tmpfs` mounted, which mounts a second `tmpfs` over the first instead of resizing it; the page uses `mount -o remount,size=...` (tmpfs(5): `size` can be changed on remount) and the `/etc/fstab` entry for the persistent limit.

## Related

- [hana-fast-restart-resize.md](./hana-fast-restart-resize.md)
- [hana-operations-admin.md](./hana-operations-admin.md)
