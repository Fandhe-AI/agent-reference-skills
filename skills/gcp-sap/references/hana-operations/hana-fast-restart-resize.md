---
source: https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config
---

# Modify the SAP HANA Fast Restart configuration after resizing the instance

After you increase or decrease the size of the Compute Engine instance that hosts SAP HANA, you must update the SAP HANA Fast Restart configuration to match the new NUMA topology. This page covers both directions and how to verify that the option is enabled.

## Signature / Usage

### After increasing the instance size

1. SSH to the resized instance and, as `SIDadm`, stop the SAP HANA database.
2. Note the NUMA topology of the resized instance:

   ```bash
   sudo lscpu | grep NUMA
   ```
3. Clear the occupied memory by unmounting the existing `tmpfs` file systems (replace `SID` with the SID of your SAP HANA database, for example `ABC`):

   ```bash
   sudo umount /hana/tmpfs0/SID
   sudo umount /hana/tmpfs1/SID
   sudo umount /hana/tmpfs2/SID
   sudo umount /hana/tmpfs3/SID
   ```
4. As root (for example after `sudo -i`), for each new NUMA node create a directory and assign ownership of the new directories to the SAP HANA administrator user and group. `NEW_NUMA_NODE_INDEX_RANGE` is the index range that denotes the new NUMA nodes, written as a shell brace expression including the braces (resizing an `m2-ultramem-208` with four NUMA nodes `0..3` to an `m2-ultramem-416` with 8 NUMA nodes gives `{4..7}`, so the command becomes `mkdir -pv /hana/tmpfs{4..7}/SID`; `4..7` without braces creates the single directory `/hana/tmpfs4..7/SID`); `SID_LC` is the SID in lowercase, for example `abc`:

   Adapted (not in the official docs): the source's last command, `chmod 777 -R /hana/tmpfs*/SID`, would make the Fast Restart directories writable by every local user and is left out; ownership and mode of the mounted `tmpfs` file systems are set with mount options below.

   ```bash
   mkdir -pv /hana/tmpfsNEW_NUMA_NODE_INDEX_RANGE/SID
   chown -R SID_LCadm:sapsys /hana/tmpfs*/SID
   ```
5. Mount each new NUMA node directory to the `tmpfs` file system:

   Adapted (not in the official docs): `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` is added to the `tmpfs` mount options, because the root of a new `tmpfs` is otherwise owned by root with mode `1777` (writable by every local user) and the `chown` before the mount does not apply to it; `SIDADM_UID` and `SAPSYS_GID` are the numeric IDs from `id -u SID_LCadm` and `id -g SID_LCadm`.

   ```bash
   sudo mount tmpfsSIDSERIAL_NUMBER_OF_NEW_NODE -t tmpfs -o mpol=prefer:SERIAL_NUMBER_OF_NEW_NODE,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfsSERIAL_NUMBER_OF_NEW_NODE/SID
   ```

   For the example (`m2-ultramem-208` to `m2-ultramem-416`, SID `ABC`):

   Adapted (not in the official docs): the same `uid`, `gid` and `mode` options are added, as above.

   ```bash
   sudo mount tmpfsABC4 -t tmpfs -o mpol=prefer:4,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs4/ABC
   sudo mount tmpfsABC5 -t tmpfs -o mpol=prefer:5,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs5/ABC
   sudo mount tmpfsABC6 -t tmpfs -o mpol=prefer:6,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs6/ABC
   sudo mount tmpfsABC7 -t tmpfs -o mpol=prefer:7,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs7/ABC
   ```

   Adapted (not in the official docs): step 3 unmounted `tmpfs0` to `tmpfs3` but the source mounts only the new nodes, so mount the existing nodes again too (same form as the enable procedure in the Fast Restart configuration page; the directories still exist after `umount`): The same `uid`, `gid` and `mode` options are added, as above.

   ```bash
   sudo mount tmpfsABC0 -t tmpfs -o mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs0/ABC
   sudo mount tmpfsABC1 -t tmpfs -o mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs1/ABC
   sudo mount tmpfsABC2 -t tmpfs -o mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs2/ABC
   sudo mount tmpfsABC3 -t tmpfs -o mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs3/ABC
   ```
6. Add an `/etc/fstab` entry for each new mount point so that the mounts persist after an OS reboot:

   Adapted (not in the official docs): the same `uid`, `gid` and `mode` options are added, as above.

   ```text
   tmpfsSIDSERIAL_NUMBER_OF_NEW_NODE /hana/tmpfsSERIAL_NUMBER_OF_NEW_NODE/SID tmpfs rw,nofail,relatime,mpol=prefer:SERIAL_NUMBER_OF_NEW_NODE,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   ```

   For the example:

   Adapted (not in the official docs): the same `uid`, `gid` and `mode` options are added, as above.

   ```text
   tmpfsABC4 /hana/tmpfs4/ABC tmpfs rw,nofail,relatime,mpol=prefer:4,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsABC5 /hana/tmpfs5/ABC tmpfs rw,nofail,relatime,mpol=prefer:5,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsABC6 /hana/tmpfs6/ABC tmpfs rw,nofail,relatime,mpol=prefer:6,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsABC7 /hana/tmpfs7/ABC tmpfs rw,nofail,relatime,mpol=prefer:7,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   ```
7. Update the `[persistence]` section of `global.ini` to include the new `tmpfs` locations, separated by semicolons:

   ```text
   [persistence]
   basepath_persistent_memory_volumes = /hana/tmpfs0/ABC;/hana/tmpfs1/ABC;/hana/tmpfs2/ABC;/hana/tmpfs3/ABC;/hana/tmpfs4/ABC;/hana/tmpfs5/ABC;/hana/tmpfs6/ABC;/hana/tmpfs7/ABC;
   ```
8. As `SIDadm`, start the SAP HANA database.

### After decreasing the instance size

1. SSH to the resized instance and, as `SIDadm`, stop the SAP HANA database.
2. Note the NUMA topology of the resized instance (`sudo lscpu | grep NUMA`):

   ```bash
   sudo lscpu | grep NUMA
   ```
3. As root, clear the occupied memory by unmounting and removing the directories that correspond to the NUMA nodes that are no longer present (`SID` is for example `ABC`; `NUMA_NODE_INDEX` is the index of the NUMA node that is no longer present):

   ```bash
   umount /hana/tmpfsNUMA_NODE_INDEX/SID
   rmdir /hana/tmpfsNUMA_NODE_INDEX/SID
   ```

   For the example (an `m2-ultramem-208` with four NUMA nodes `0..3` resized to an `m3-ultramem-128` with two), nodes 2 and 3 are removed:

   Adapted (not in the official docs): the source writes `unmount`, which is not a command; the step's own command is `umount`.

   ```text
   umount /hana/tmpfs2/ABC
   rmdir /hana/tmpfs2/ABC
   umount /hana/tmpfs3/ABC
   rmdir /hana/tmpfs3/ABC
   ```
4. Remove the entries of the removed NUMA nodes from `/etc/fstab`; the example result is:

   Adapted (not in the official docs): the same `uid`, `gid` and `mode` options are added, as above.

   ```text
   tmpfsABC0 /hana/tmpfs0/ABC tmpfs rw,nofail,relatime,mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   tmpfsABC1 /hana/tmpfs1/ABC tmpfs rw,nofail,relatime,mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
   ```
5. Remove the paths of the `tmpfs` locations that are no longer available from the `[persistence]` section of `global.ini`; the example result is:

   ```text
   [persistence]
   basepath_persistent_memory_volumes = /hana/tmpfs0/ABC;/hana/tmpfs1/ABC;
   ```
6. As `SIDadm`, start the SAP HANA database.

### Verify that Fast Restart is enabled

See SAP note 3439821 - How to know if SAP HANA database Fast Restart Option (FRO) is used on your HANA database or not (`https://me.sap.com/notes/3439821`).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/manage-hana-fast-restart-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source gives the range as `4..7`; in `mkdir -pv /hana/tmpfsNEW_NUMA_NODE_INDEX_RANGE/SID` it must be a bash brace expression (`{4..7}`) to create one directory per new NUMA node.
- Source inconsistency: the `mkdir` / `chown` block uses `NEW_NUMA_NODE_INDEX_RANGE` while the enable-procedure's placeholder is `NUMA_NODE_INDEX_RANGE`; this block is copied verbatim.
- Corrected from the official docs: the decrease example writes `unmount` where the step's own command is `umount`; the fence uses `umount`.
- Adapted from the official docs: the increase procedure unmounts `tmpfs0` to `tmpfs3` (step 3) but the source remounts only the new nodes (`tmpfs4` to `tmpfs7`); the remount of `tmpfs0` to `tmpfs3` in step 5 is added. `sudo mount -a` after the `/etc/fstab` step would also work but is not in the source, so it is not used.
- Adapted from the official docs: the source also runs `chmod 777 -R /hana/tmpfs*/SID` after the `chown`, which makes the Fast Restart directories world-writable; it is left out of the steps here.
- Unmounting `tmpfs`, editing `/etc/fstab` and `global.ini`, and stopping SAP HANA run against a production SAP system: test them in a non-production system first.
- Compute Engine instance resizing belongs to the `gcp-compute` skill.
- Adapted from the official docs: the `tmpfs` mount commands and `/etc/fstab` entries add `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` (tmpfs mount options: https://man7.org/linux/man-pages/man5/tmpfs.5.html), so the Fast Restart file systems are restricted to `SID_LCadm` and the `sapsys` group after the first mount and after a reboot.

## Related

- [hana-fast-restart-config.md](./hana-fast-restart-config.md)
- [hana-operations-admin.md](./hana-operations-admin.md)
