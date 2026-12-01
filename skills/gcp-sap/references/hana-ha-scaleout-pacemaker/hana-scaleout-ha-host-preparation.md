---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Prepare the hosts: SSH keys, autostart, Fast Restart, resource agent packages

Before configuring system replication and Pacemaker, set up passwordless SSH between all nodes (including the majority maker), disable SAP HANA autostart, enable SAP HANA Fast Restart, and install the scale-out resource agents (SLES) or build `/etc/hosts` (RHEL). Each step has manual and automated forms; the automated forms read the instance list `nodes.txt` from the overview page. Applies to SLES and RHEL unless a heading says otherwise.

## Signature / Usage

### Passwordless SSH access

Passwordless SSH is required between all nodes, including the majority maker, to configure the Pacemaker cluster and synchronize the SAP HANA secure store (SSFS) keys. Add the SSH public keys to the instance metadata of all deployed instances; the metadata format is `USERNAME: PUBLIC-KEY-VALUE`.

Manual steps: collect the `root` public key of each instance in the primary and secondary systems and the majority maker, write each as a line prefixed with `root:` into `public-ssh-keys.txt`, then upload the file as metadata to all instances.

```bash
gcloud compute ssh --quiet --zone ZONE_ID INSTANCE_NAME -- sudo cat /root/.ssh/id_rsa.pub
```

```text
root:ssh-rsa AAAAB3NzaC1JfuYnOI1vutCs= root@INSTANCE_NAME
```

```bash
gcloud compute instances add-metadata --metadata-from-file ssh-keys=public-ssh-keys.txt --zone ZONE_ID INSTANCE_NAME
```

Automated steps (run from the Google Cloud console, for all instances in `nodes.txt`):

Adapted (not in the official docs): the source pipes `echo 'root:'` and the key through `tr -ds '\n' " "`, which also removes the newline after each key, so all keys end up on one line; `printf 'root:%s\n'` writes one `root:ssh-rsa ... root@HOST` line per host, the format shown above. The loop also reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;  do echo "Collecting public-key from ${HOST}"; printf 'root:%s\n' "$(gcloud compute ssh --quiet --zone "${ZONE}" "${HOST}" --tunnel-through-iap -- sudo cat /root/.ssh/id_rsa.pub)" >> public-ssh-keys.txt; done 10< nodes.txt
```

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;  do echo "Adding public keys to ${HOST}"; gcloud compute instances add-metadata --metadata-from-file ssh-keys=public-ssh-keys.txt --zone "${ZONE}" "${HOST}"; done 10< nodes.txt
```

### Disable SAP HANA autostart

For each SAP HANA instance in the cluster, SAP HANA autostart must be disabled: for failovers, Pacemaker manages starting and stopping the instances. Manual steps: on each host as `SID_LCadm` stop SAP HANA, edit the profile, set `Autostart=0`, save, and start SAP HANA again.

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

Automated steps for all instances in `nodes.txt`:

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;
 do gcloud compute ssh --verbosity=none --zone "${ZONE}" "${HOST}" -- "echo Setting Autostart=0 on \$HOSTNAME;
 sudo sed -i 's/Autostart=1/Autostart=0/g' /usr/sap/SID/SYS/profile/SID_HDBINST_NUM_\$HOSTNAME";
 done 10< nodes.txt
 
```

### Enable SAP HANA Fast Restart

Google Cloud strongly recommends SAP HANA Fast Restart for each SAP HANA instance, especially larger ones: it reduces restart time when SAP HANA terminates but the operating system keeps running. The OS and kernel settings set by the Google automation scripts already support it; you define the `tmpfs` file system and configure SAP HANA. Manual steps (NUMA nodes of an `m2-ultramem-208`, numbered 0-3, as the example). Specify `SID` with uppercase letters in the `mkdir` / `chown` / `mount` commands below:

```bash
lscpu | grep NUMA
```

Adapted (not in the official docs): the source's last command, `chmod 777 -R /hana/tmpfs*/SID`, would make the Fast Restart directories writable by every local user and is left out; ownership and mode of the mounted `tmpfs` file systems are set with mount options below.

```bash
mkdir -pv /hana/tmpfs{0..3}/SID
chown -R SID_LCadm:sapsys /hana/tmpfs*/SID
```

Adapted (not in the official docs): `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` is added to the `tmpfs` mount options, because the root of a new `tmpfs` is otherwise owned by root with mode `1777` (writable by every local user) and the `chown` before the mount does not apply to it; `SIDADM_UID` and `SAPSYS_GID` are the numeric IDs from `id -u SID_LCadm` and `id -g SID_LCadm`.

```bash
mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs0/SID
mount tmpfsSID1 -t tmpfs -o mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs1/SID
mount tmpfsSID2 -t tmpfs -o mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs2/SID
mount tmpfsSID3 -t tmpfs -o mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770 /hana/tmpfs3/SID
```

Add the mount points to `/etc/fstab` so they survive a reboot:

Adapted (not in the official docs): the source writes `tmpfsSID1` for the `tmpfs2` and `tmpfs3` entries; they use `tmpfsSID2` and `tmpfsSID3` to match the mount commands. The same `uid`, `gid` and `mode` options are added, as above.

```text
tmpfsSID0 /hana/tmpfs0/SID tmpfs rw,nofail,relatime,mpol=prefer:0,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID1 /hana/tmpfs1/SID tmpfs rw,nofail,relatime,mpol=prefer:1,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID2 /hana/tmpfs2/SID tmpfs rw,nofail,relatime,mpol=prefer:2,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
tmpfsSID3 /hana/tmpfs3/SID tmpfs rw,nofail,relatime,mpol=prefer:3,uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770
```

Optionally limit `tmpfs` memory with the `size` option (or overall with `persistent_memory_global_allocation_limit` in the `[memorymanager]` section of `global.ini`):

Adapted (not in the official docs): the volume is already mounted above, so the size is applied with `remount` instead of mounting a second `tmpfs` over it; add `size=250G` to its `/etc/fstab` entry as well to keep the limit after a reboot.

```bash
mount -o remount,size=250G /hana/tmpfs0/SID
```

Reference the `tmpfs` locations (semicolon-separated; eight volumes 0..7 for an `m2-ultramem-416`) in the `[persistence]` section of `global.ini`, then restart SAP HANA, because the following SQL statement needs a running database:

```text
[persistence]
basepath_datavolumes = /hana/data
basepath_logvolumes = /hana/log
basepath_persistent_memory_volumes = /hana/tmpfs0/SID;/hana/tmpfs1/SID;/hana/tmpfs2/SID;/hana/tmpfs3/SID
```

With SAP HANA running after the restart, choose the tables for persistent memory:

```text
ALTER TABLE exampletable persistent memory ON immediate CASCADE
```

To change the default for new tables, add the parameter `table_default` in the `indexserver.ini` file:

```text
[persistent_memory]
table_default = ON
```

Automated steps: on the host VM as root, download `sap_lib_hdbfr.sh`, make it executable, inspect it and check it with `-help` (if it returns an error, contact Cloud Customer Care), then run it with the SID in uppercase (for example `AHA`) and the Secret Manager secret holding the SYSTEM user's password; the plain text form records the password in the command-line history of the VM, so change the password afterwards.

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

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -s SECRET_NAME 
```

```bash
sudo ./sap_lib_hdbfr.sh -h 'SID' -p 'PASSWORD'
```

### SLES: replace the scale-up resource agents (all hosts including the majority maker)

Uninstall the scale-up resource agents and install the scale-out ones. For SLES for SAP 15 SP6 or later, `SAPHanaSR-angi` is recommended; for SLES for SAP 15 SP5 or earlier use `SAPHanaSR-ScaleOut` and `SAPHanaSR-ScaleOut-doc`. Install `socat` and the latest OS patches.

```bash
zypper remove SAPHanaSR SAPHanaSR-doc
```

#### SLES for SAP 15 SP5 or earlier

```bash
zypper in SAPHanaSR-ScaleOut SAPHanaSR-ScaleOut-doc
```

#### SLES for SAP 15 SP6 or SP7, and 16 or later

```bash
zypper install SAPHanaSR-angi
```

```bash
zypper install socat
```

```bash
zypper patch
```

Automated for all instances in `nodes.txt`:

#### SLES for SAP 15 SP5 or earlier

Adapted (not in the official docs): the source reads each `nodes.txt` line (`ZONE HOST`) into one variable `HOST` and relies on word splitting of the unquoted `--zone $HOST`; the loop reads `ZONE` and `HOST` separately with `read -r` and quotes them.

```bash
while read -r -u10 ZONE HOST ;  do gcloud compute ssh --zone "${ZONE}" "${HOST}" -- "sudo zypper remove -y SAPHanaSR SAPHanaSR-doc; sudo zypper in -y SAPHanaSR-ScaleOut SAPHanaSR-ScaleOut-doc socat; sudo zypper patch -y"; done 10< nodes.txt
```

#### SLES for SAP 15 SP6 or SP7, and 16 or later

The source gives the same script under both headings:

Adapted (not in the official docs): the source reads each `nodes.txt` line (`ZONE HOST`) into one variable `HOST` and relies on word splitting of the unquoted `--zone $HOST`; the loop reads `ZONE` and `HOST` separately with `read -r` and quotes them.

```bash
while read -r -u10 ZONE HOST ;  do gcloud compute ssh --zone "${ZONE}" "${HOST}" -- "sudo zypper remove -y SAPHanaSR SAPHanaSR-doc; sudo zypper in -y SAPHanaSR-angi socat; sudo zypper patch -y"; done 10< nodes.txt
```

### RHEL: build the /etc/hosts list

Generate `hosts.txt` with the IP addresses and host names, then append it to `/etc/hosts` on all hosts of the cluster, including the majority maker. Package installation for RHEL is on the Pacemaker cluster page.

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted. The loop skips a line whose zone or host name is not a valid Compute Engine name before the values are put into the remote command.

```bash
while read -r -u10 ZONE HOST ; do [[ "${ZONE}" =~ ^[a-z0-9-]+$ && "${HOST}" =~ ^[a-z]([-a-z0-9]*[a-z0-9])?$ ]] || continue; gcloud compute instances list --filter="name=( 'NAME' ${HOST} )" --format="csv[separator=' ',no-heading](networkInterfaces[0].networkIP,name)" >> hosts.txt; done 10< nodes.txt
```

Adapted (not in the official docs): the loop reads `ZONE` and `HOST` with `read -r` and quotes them as `"${ZONE}"` / `"${HOST}"`; the source expands them unquoted.

```bash
while read -r -u10 ZONE HOST ;  do gcloud compute ssh --tunnel-through-iap --quiet "${HOST}" --zone "${ZONE}" -- "sudo tee -a /etc/hosts" < hosts.txt; done 10< nodes.txt
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- These commands run as root or `SID_LCadm` against a production SAP system (`HDB stop`, `zypper`, `mount`, `/etc/fstab` and `global.ini` changes); test them in a non-production cluster first. Run the Fast Restart script in a non-production environment and verify the results before production: "You assume the responsibility for correctly enabling SAP HANA Fast Restart."
- Adapted from the official docs: the key collection loop writes each key with `printf 'root:%s\n'` instead of piping `echo 'root:'` and the key through `tr -ds '\n' " "`, which joins the keys of all hosts into one line. SSH keys are distributed through instance metadata; OS login must be disabled until the deployment is complete. The automated Autostart script prints "No such file or directory" for the majority maker (no SAP HANA installed): ignore it.
- Fast Restart is enabled automatically if SAP HANA is deployed with Google Cloud's Terraform module `sap_hana` or `sap_hana_ha`, version `202309280828` or later, or the module `manual_sap_hana_scaleup_ha`. For the initial deployment or a resize that increases the number of NUMA nodes, SAP HANA must be running while the script runs; when resizing to fewer NUMA nodes, SAP HANA must be stopped and you then update the SAP HANA configuration manually. If you change machine types and the NUMA node count changes, adjust the `tmpfs` file system and the `[persistence]` section. Complete instructions: https://help.sap.com/viewer/6b94445c94ae495c83a19646e7c3fd56/LATEST/en-US/ce158d28135147f099b761f8b1ee43fc.html.
- Adapted from the official docs: the source also runs `chmod 777 -R /hana/tmpfs*/SID` after the `chown`, which makes the Fast Restart directories world-writable; it is left out of the steps here. Corrected from the official docs: the source's `/etc/fstab` block repeats `tmpfsSID1` for NUMA nodes 2 and 3 while the mount commands use `tmpfsSID2` / `tmpfsSID3`; the fence uses the consistent forms (as in `hana-fast-restart-config.md`). The `ALTER TABLE` statement is SQL and runs only after SAP HANA is started; the source says "Restart SAP HANA after modifying the `global.ini` file" before it.
- Adapted from the official docs: the optional size limit in the source runs `mount tmpfsSID0 -t tmpfs -o mpol=prefer:0,size=250G /hana/tmpfs0/SID` on a mount point that already has a `tmpfs` mounted, which mounts a second `tmpfs` over the first instead of resizing it; the page uses `mount -o remount,size=...` (tmpfs(5): `size` can be changed on remount) and the `/etc/fstab` entry for the persistent limit. The source also shows an example run output of `sap_lib_hdbfr.sh`; not repeated here.
- OS differences:

| Item | SLES | RHEL |
|---|---|---|
| Scale-out resource agent package | `SAPHanaSR-angi` (15 SP6 or later) or `SAPHanaSR-ScaleOut` + `SAPHanaSR-ScaleOut-doc` (15 SP5 or earlier) | `resource-agents-sap-hana-scaleout` (Pacemaker cluster page) |
| Host name resolution | not configured in this step | `/etc/hosts` built from `hosts.txt` |

- Boundary: gcloud `compute` commands are published by `gcp-compute`; Secret Manager by `gcp-security`; IAP tunnel by `gcp-security`.
- Adapted from the official docs: the `nodes.txt` loops read `ZONE` and `HOST` with `read -r`, quote them, and no longer rely on word splitting of one variable.
- Adapted from the official docs: the `tmpfs` mount commands and `/etc/fstab` entries add `uid=SIDADM_UID,gid=SAPSYS_GID,mode=0770` (tmpfs mount options: https://man7.org/linux/man-pages/man5/tmpfs.5.html), so the Fast Restart file systems are restricted to `SID_LCadm` and the `sapsys` group after the first mount and after a reboot.

## Related

- [hana-scaleout-ha-overview.md](./hana-scaleout-ha-overview.md)
- [hana-scaleout-ha-verify-agent.md](./hana-scaleout-ha-verify-agent.md)
- [hana-scaleout-ha-system-replication-hooks.md](./hana-scaleout-ha-system-replication-hooks.md)
