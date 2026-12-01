---
source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
---

# SAP MaxDB RHEL HA cluster: MaxDB cluster resources and failover test

Create the cluster resources that move and run SAP MaxDB (`gcp-pd-move`, `LVM-activate`, `Filesystem`, `SAPDatabase`), prepare the second node, and test failover. Before these steps, make sure MaxDB and `x_server` are stopped and the `/sapdb` file system is unmounted. Editor's addition: as root on the node where the volume group for `/sapdb` is active, also deactivate it (`vgchange -an vgname_for_maxdb`) after the unmount, so that the cluster's `LVM-activate` resource activates it (see Notes; the infrastructure page notes that the source has no step that creates the volume group).

## Signature / Usage

`#` at the start of a line is the root prompt in the source. All resources go into the group `SAPMaxDB_Group`.

### Create the gcp-pd-move resource

The `gcp-pd-move` resource agent moves the persistent disk from one node to another during a cluster failover. As root on either node:

```console
# pcs resource create pd_move_resource_name gcp-pd-move \
  disk_name=regional_pd_name mode="READ_WRITE" disk_scope=regional \
  op monitor interval=10s timeout=15s \
  op start interval=0s timeout=300s \
  op stop interval=0s timeout=15s \
  --group SAPMaxDB_Group
```

### Create the LVM resource

The `LVM-activate` resource agent activates the LVM after the disk is moved to the other node:

```console
# pcs resource create lvm_resource_name LVM-activate \
  vgname=vgname_for_maxdb \
  vg_access_mode=system_id activation_mode=exclusive \
  --group SAPMaxDB_Group
```

Example:

```console
# pcs resource create sapdb_lvm LVM-activate \
  vgname=sapdb vg_access_mode=system_id \
  activation_mode=exclusive \
  --group SAPMaxDB_Group
```

### Create the file system resource

The file system resource unmounts `/sapdb` and mounts it on another node during failover:

```console
# pcs resource create fs_resource_name Filesystem \
  device=filesystem directory=/sapdb fstype=fs_type \
  --group SAPMaxDB_Group
```

Example:

```console
# pcs resource create sapdb_FS Filesystem \
  device=/dev/mapper/sapdb-sapdblv directory=/sapdb fstype=ext4 \
  --group SAPMaxDB_Group
```

### Prepare the MaxDB resource group

Sync the SAP MaxDB users and groups from the node where MaxDB was installed to the other node by copying the entries in `/etc/passwd` and `/etc/group`, for example:

Adapted (not in the official docs): the user name in the `/etc/passwd` line is `mdbadm`, matching its home directory and the `/etc/group` example (the source writes `madbadm`). Copy the entries with the user names, UIDs and GIDs that the installation actually created on the first node.

```text
 sdb:x:1002:1003:MaxDB User:/home/sdb:/bin/false
 mdbadm:x:1003:1005:SAP System Administrator:/home/mdbadm:/bin/csh
```

```text
 dba:x:1003:mdbadm
 sapsys:x:1005:
```

Sync MaxDB-specific files stored under the operating system directories, as root:

Adapted (not in the official docs): a space is restored between the source path and `target_host:` in the last three `rsync` lines, as in the first two (the source shows them joined, for example `sapservicestarget_host`).

```console
# rsync -av /etc/services target_host:/etc/services
# rsync -av /home/* target_host:/home
# rsync -av --exclude=sapservices /usr/sap/* target_host:/usr/sap
# rsync -av --ignore-existing /usr/sap/sapservices target_host:/usr/sap/sapservices
# rsync -av /etc/init.d/sapinit target_host:/etc/init.d/
```

MaxDB-specific files:

Adapted (not in the official docs): a space is restored between the source path and `target_host:` (the source shows `/etc/opttarget_host:/etc`); the source's comment line `# MaxDB specific files` is moved out of the block, which is tagged `console` because its lines start with the `#` root prompt.

```console
# rsync -av /etc/opt target_host:/etc
# rsync -av /var/lib/sdb target_host:/var/lib
```

On the second node, rename the environment files in the SAP OS users' home directories to use the node's hostname.

Adapted (not in the official docs): the fifth line renames `.dbenv_maxdb-ha-vm-1.sh` to `.dbenv_maxdb-ha-vm-2.sh` (the source writes `.sapenv_maxdb-ha-vm-2.sh`, which would overwrite the file that the first line created).

```text
mv .sapenv_maxdb-ha-vm-1.sh .sapenv_maxdb-ha-vm-2.sh
mv .sapenv_maxdb-ha-vm-1.csh .sapenv_maxdb-ha-vm-2.csh
mv .sapsrc_maxdb-ha-vm-1.sh  .sapsrc_maxdb-ha-vm-2.sh
mv .sapsrc_maxdb-ha-vm-1.csh  .sapsrc_maxdb-ha-vm-2.csh
mv .dbenv_maxdb-ha-vm-1.sh .dbenv_maxdb-ha-vm-2.sh
mv .dbenv_maxdb-ha-vm-1.csh .dbenv_maxdb-ha-vm-2.csh
```

The `SAPDatabase` resource agent does not use DB-specific commands to stop or start the database but relies on `saphostctrl` commands, and SAP Host Agent requires `xuser` entries for successful monitoring and control of MaxDB. As root, execute `SetDatabaseProperty` on the active node:

```bash
/usr/sap/hostctrl/exe/saphostctrl -host primary-host-name -user sapadm password \
  -dbname SID -dbtype ada -function SetDatabaseProperty DBCredentials=SET \
  -dboption User=SUPERDBA -dboption Password=password
```

Test the entries; even if the database is stopped the command should be able to bring the status back:

```bash
/usr/sap/hostctrl/exe/saphostctrl -host secondary-host-name -dbname SID \
  -dbtype ada -function GetDatabaseStatus
```

To prepare the second node, move the group to it from any node as root.

Adapted (not in the official docs): the group name is written `SAPMaxDB_Group` as in the resource commands (the source shows `SAPMaxDB_group` here).

```bash
pcs resource move SAPMaxDB_Group
```

The four resources (health check, `gcp-pd-move`, LVM and file system) migrate and start on the second node; watch with:

```bash
watch pcs status
```

`pcs resource move` leaves a location constraint on the group (see the health check page, where `pcs resource clear` removes the constraint that `pcs resource move` created). The source's text says the group moves "to maxdb-node-b", a name it does not define elsewhere; the second node is the other cluster node. Once the group is running on the second node, run `pcs resource clear SAPMaxDB_Group` (editor's addition, same form as the source's `pcs resource clear healthcheck_resource_name`) so the leftover constraint does not block later failover.

Once all four resources are started on the second node, execute `SetDatabaseProperty` on the now active node:

```bash
/usr/sap/hostctrl/exe/saphostctrl -host secondary-host-name -user sapadm password \
  -dbname SID -dbtype ada -function SetDatabaseProperty DBCredentials=SET \
  -dboption User=SUPERDBA -dboption Password=password
```

On node b, manually start MaxDB and `x_server` to check they start properly:

Adapted (not in the official docs): the source writes the user argument as `-u control, and password`, which the shell splits into separate arguments; it is written as `-u control,password`, the form of the source's `db_state` command.

```console
# dbmcli -d SID -u control,password db_online
# x_server start
```

If any errors are observed at this point, do not create the database resource.

### Create the SAP MaxDB resource

Create the database resource on the node where the group is active; Pacemaker uses the SAP database resource agent to monitor and control the SAP database.

Adapted (not in the official docs): a line continuation `\` is added after `AUTOMATIC_RECOVER="TRUE"` so `--group` belongs to the same command.

```console
# pcs resource create SAPDatabase_resource_name SAPDatabase \
  DBTYPE="ADA" SID="SID" STRICT_MONITORING="TRUE" \
  MONITOR_SERVICES="Database|x_server" AUTOMATIC_RECOVER="TRUE" \
  --group SAPMaxDB_Group
```

Expected final resources in `pcs status`: two `STONITH-...` (`stonith:fence_gce`) resources and, in `SAPMaxDB_Group`, `healthcheck_maxdb` (`service:haproxy`), `sapdb_regpd` (`ocf::heartbeat:gcp-pd-move`), `lvm_sapdb` (`ocf::heartbeat:LVM-activate`), `sapdb_fs` (`ocf::heartbeat:Filesystem`) and `MDB_SAPMaxDB` (`ocf::heartbeat:SAPDatabase`), all started on the active node.

### Test failover

Test by simulating a failure on the active host, on a test system or on your production system before you release it for use. Back up the system before the test. This procedure takes the network interface offline on the active host (single network interface), which validates both failover and fencing:

```console
# ip link set eth0 down
```

Reconnect to either host by SSH, change to root and enter `pcs status` to confirm that the previously passive host now has the Regional Persistent Disk attached and runs the MaxDB services. Automatic restart is enabled, so the stopped host restarts and becomes the passive host.

```console
# pcs status
```

## Options / Props

### Ways to simulate a failure

| Method | Applies to |
| --- | --- |
| Manually stop MaxDB or `x_server` | any |
| Kill the MaxDB or `x_server` process | any |
| `reboot` | the active node |
| `ip link set eth0 down` | instances with a single network interface |
| `iptables ... DROP` | instances with multiple network interfaces (on the secondary host, drop incoming and outgoing traffic based on the IP the primary uses for cluster communication) |
| `echo c > /proc/sysrq-trigger` | any |

### Resources in `SAPMaxDB_Group`

| Resource | Agent | Purpose |
| --- | --- | --- |
| health check | `service:haproxy` | Listener for the load balancer health check |
| `gcp-pd-move` resource | `ocf::heartbeat:gcp-pd-move` | Moves the regional persistent disk to the active node |
| LVM resource | `ocf::heartbeat:LVM-activate` | Activates the volume group after the disk moves |
| file system resource | `ocf::heartbeat:Filesystem` | Mounts `/sapdb` on the active node |
| database resource | `ocf::heartbeat:SAPDatabase` | Monitors and controls SAP MaxDB (`DBTYPE="ADA"`, `STRICT_MONITORING="TRUE"`, `MONITOR_SERVICES="Database\|x_server"`, `AUTOMATIC_RECOVER="TRUE"`) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the rsync lines are shown as `/usr/sap/sapservicestarget_host:/usr/sap/sapservices`, `/etc/init.d/sapinittarget_host:/etc/init.d/`, `/etc/opttarget_host:/etc` and `/var/lib/sdbtarget_host:/var/lib`; `pcs resource move SAPMaxDB_group` is shown with a lowercase `g`; the `/etc/opt` and `/var/lib/sdb` lines are in an `sh` block that starts with the comment line `# MaxDB specific files`, which is moved out of the block here, and the block is tagged `console`; the `SAPDatabase` command ends `AUTOMATIC_RECOVER="TRUE"` with no continuation before `--group SAPMaxDB_Group`.
- Corrected from the official docs: the rename list shows `mv .dbenv_maxdb-ha-vm-1.sh .sapenv_maxdb-ha-vm-2.sh`, which overwrites the `.sapenv_maxdb-ha-vm-2.sh` created by `mv .sapenv_maxdb-ha-vm-1.sh .sapenv_maxdb-ha-vm-2.sh` in the same block, while `.dbenv_maxdb-ha-vm-1.csh` becomes `.dbenv_maxdb-ha-vm-2.csh` (https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel). The `dbmcli` command uses `control, and password` as written in the source.
- Corrected from the official docs: the `/etc/passwd` example names the user `madbadm` with home directory `/home/mdbadm`, while the `/etc/group` example lists `mdbadm`; the page writes `mdbadm` in both. Source inconsistency: right after `SetDatabaseProperty` on the active node (`-host primary-host-name`) the test command uses `-host secondary-host-name`; that example is kept verbatim.
- Adapted from the official docs: the source only says to make sure that "MaxDB and `x_server` is stopped and `/sapdb` file system is unmounted"; deactivating the volume group with `vgchange -an` is added as standard Linux LVM usage before the disk is handed to the cluster's `gcp-pd-move` and `LVM-activate` (`vg_access_mode=system_id`) resources; the source does not state it. `pcs resource clear SAPMaxDB_Group` after `pcs resource move SAPMaxDB_Group` is added because the source says that `pcs resource clear` "removes the unwanted location constraint that the `pcs resource move` command created" (same page) and the troubleshooting guide says "After each command that you use to move or ban a resource, run the following command to remove all constraints" (https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha).
- Source inconsistency: the resource names differ across the source. The create commands use `sapdb_lvm` and `sapdb_FS`, and the health-check resource is `rsc_healthcheck_MDB` in the health check steps; the final `pcs status` output in the source shows `healthcheck_maxdb`, `sapdb_regpd`, `lvm_sapdb` and `sapdb_fs`. The status names above are quoted from that output; use the names you gave your own resources.
- The `saphostctrl` commands pass the `sapadm` and `SUPERDBA` passwords as the placeholders `password` on the command line, and the `dbmcli` command passes the `control` user's password the same way, where they can appear in shell history and process lists; SAP Note [2435938 - SAP Host Agent SAP MaxDB: DBCredentials for DB connect](https://me.sap.com/notes/2435938/E) describes the credentials.
- These commands run as root against a cluster that protects a production SAP system (`pcs resource move`, `ip link set eth0 down`, failover and fencing); test them in a non-production cluster first. The failover test takes the active node offline, and the source says to back up the system before the test.
- The Db2 high-availability deployment guide is not collected (its steps use Deployment Manager only and Deployment Manager is covered by the `gcp-iac` skill): https://docs.cloud.google.com/sap/docs/sap-ibm-db2-ha-deployment-guide
- Compute Engine regional disks and `gcloud compute` belong to `gcp-compute`.
- The source's example `pcs status` outputs for fencing and the failover are summarized in text; the output blocks are omitted.
- Corrected from the official docs: the `db_online` command's user argument `-u control, and password` is written as `-u control,password`, the form of the source's `db_state` command on the infrastructure page (https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel).

## Related

- [sap-maxdb-ha-config-rhel-infrastructure.md](./sap-maxdb-ha-config-rhel-infrastructure.md)
- [sap-maxdb-ha-config-rhel-load-balancer.md](./sap-maxdb-ha-config-rhel-load-balancer.md)
- [sap-maxdb-ha-config-rhel-pacemaker.md](./sap-maxdb-ha-config-rhel-pacemaker.md)
- [sap-maxdb-ha-config-rhel-health-check.md](./sap-maxdb-ha-config-rhel-health-check.md)
