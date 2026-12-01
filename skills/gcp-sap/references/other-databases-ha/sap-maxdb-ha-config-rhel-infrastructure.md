---
source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
---

# SAP MaxDB RHEL HA cluster: prerequisites, VMs and MaxDB installation

This guide deploys an SAP MaxDB system in a Red Hat Enterprise Linux (RHEL) high-availability cluster on Google Cloud, with an active/passive cluster configuration. It is intended for advanced SAP MaxDB users who are familiar with Linux HA configurations for SAP systems. This page covers the prerequisites, networking, the two VMs, the regional disk, file systems, LVM settings and the MaxDB installation. To deploy a single-node SAP MaxDB system on Linux, the source says to contact Customer Care. A high-availability installation of SAP NetWeaver is not covered.

## Signature / Usage

### What the guide deploys

- Two Compute Engine VMs in different zones, able to run an instance of SAP MaxDB.
- A Regional Persistent Disk for the installation of SAP MaxDB.
- The Pacemaker high-availability cluster resource manager and a STONITH fencing mechanism.
- An internal passthrough Network Load Balancer that reroutes traffic in the event of a failure.

### Network and firewall (gcloud)

Create a custom mode network (do not use the default VPC network) and a subnetwork:

```bash
gcloud compute networks create NETWORK_NAME --subnet-mode custom
```

```bash
gcloud compute networks subnets create SUBNETWORK_NAME \
    --network NETWORK_NAME --region REGION --range RANGE
```

Create a firewall rule for SAP ports and for connections from your network:

Adapted (not in the official docs): a line continuation `\` is added after `firewall-name` so the command is one command.

```console
$ gcloud compute firewall-rules create firewall-name \
--direction=INGRESS --priority=1000 \
--network=network-name --action=ALLOW --rules=protocol:port \
--source-ranges ip-range --target-tags=network-tags
```

### Create the VMs and the regional disk

Create two VMs in separate zones (zonal resilience), each with: instance name, zone, machine type based on sizing, the subnet created for the region; a service account with at least the access scopes listed in Options / Props; and an additional disk of at least 20 GB for `/usr/sap`. Create one regional disk for the MaxDB files in `/sapdb`, with replication zones matching the zones of the two VMs, and attach it to the VM where you perform the MaxDB installation.

### Create file systems

Connect to both instances by SSH and create the mount points (the source shows a `#` prompt before `sudo`):

```console
# sudo mkdir -p /usr/sap/SID
# sudo mkdir -p /sapdb
```

Create the file systems on the two additional disks with `mkfs` (the `/sapdb` file system is created once, because the regional disk is attached to only one VM), edit `/etc/fstab` on both nodes to always mount `/usr/sap/SID` at reboot, and manually mount `/sapdb` on the node where you install MaxDB.

### Modify the LVM configuration

On both nodes, as root, edit `/etc/lvm/lvm.conf` and change `system_id_source` from `none` to `uname` so the shared volume group is attached and accessible by only one node. Check the result:

```console
# grep -i system_id_source /etc/lvm/lvm.conf
```

```text
# Configuration option global/system_id_source.
        system_id_source = "uname"
```

To prevent VMs from activating cluster-managed VGs on reboot, maintain `auto_activation_volume_list` in `/etc/lvm/lvm.conf` with comma-separated full names of VGs that are not managed by the cluster. By default no value is maintained: go to the section that describes the parameter and add it. When `usrsap` is a VG not managed by the cluster:

```text
auto_activation_volume_list = [ usrsap ]
```

When there are no VGs that are not managed by the cluster, add the parameter with empty values:

```text
auto_activation_volume_list = [  ]
```

### Install SAP MaxDB and SAP Host Agent

Install on the VM with the regional disk attached (once only). Download SWPM, the SAP product installation media and the MaxDB installation media, install the SAP product and MaxDB according to the SAP installation guides, then check the MaxDB status as the `sidadm` user:

```console
# dbmcli -d  SID -u control,password db_state
```

Check `x_server` and the SAP Host Agent:

```console
# x_server
```

```console
# ps -ef | grep -i hostctrl
```

Once the installation is verified, stop the MaxDB instance and `x_server`:

```console
# dbmcli -d SID -u control, and password db_offline
# x_server stop
```

Post-installation: update SAP MaxDB with the latest patches, install additional components, and configure and back up the database. Then define and configure the HA cluster.

## Options / Props

### Minimum service account access scopes

| Scope |
| --- |
| `https://www.googleapis.com/auth/compute` |
| `https://www.googleapis.com/auth/servicecontrol` |
| `https://www.googleapis.com/auth/service.management.readonly` |
| `https://www.googleapis.com/auth/logging.write` |
| `https://www.googleapis.com/auth/monitoring.write` |
| `https://www.googleapis.com/auth/trace.append` |
| `https://www.googleapis.com/auth/devstorage.read_write` |

### Prerequisites

| Requirement | Detail |
| --- | --- |
| Planning | You have read the SAP MaxDB planning guide |
| Subscription | A Red Hat subscription |
| Google Cloud | A Google Cloud account and a project for the SAP MaxDB deployment |
| Assured Workloads | Required if the workload must comply with data residency, access control, support personnel or regulatory requirements |
| OS Login | If enabled in project metadata, disable it temporarily until deployment is complete: the procedure configures SSH keys in instance metadata, and with OS Login enabled metadata-based SSH keys are disabled and the deployment fails |
| Machine types | Regional Persistent Disk supports only the E2, N1, N2 and N2D machine types |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the firewall command is shown as `$ gcloud compute firewall-rules create firewall-name` followed by a line `--direction=INGRESS --priority=1000 \` with no continuation after `firewall-name`.
- Source inconsistency: the file system step says only to create the file systems "using `mkfs`" and to mount `/sapdb`, and the guide has no `pvcreate`, `vgcreate` or `lvcreate` step; the LVM settings below it, the cluster's `LVM-activate` resource (`vgname=sapdb`) and the `Filesystem` resource (`device=/dev/mapper/sapdb-sapdblv`) on the cluster resources page assume that `/sapdb` is on a logical volume in its own volume group.
- Source inconsistency: the source writes the `dbmcli` user argument as `-u control,password` in the `db_state` command and as `-u control, and password` in the `db_offline` command (the cluster resources page has the same variant); both are kept verbatim. The first form is the usual `user,password` argument; the source does not explain the second.
- `$` and `#` at the start of a line are prompts in the source, not part of the command. The source uses `#` also before the `sudo mkdir` commands and before the `dbmcli ... db_state` check that it says to run as the `sidadm` user, so the prompt does not always mean root.
- To avoid unintentionally exposing VMs to the internet, the source recommends a NAT gateway, firewall rules that block all external access you do not require, a network tag per VM for routing and firewall rules, and creating the VMs without an external IP. Compute Engine instances typically need internet access to download Google Cloud's Agent for SAP; use Cloud NAT with at least 160 minimum ports per compute instance.
- The sample command `dbmcli -d SID -u control,password db_state` and the `db_offline` command pass the `control` user's password on the command line, which can appear in shell history and process lists; the source's example output with a sample password is omitted.
- These steps run as root against SAP systems; test the HA configuration in a non-production cluster first. SAP Note [1020175 - FAQ: SAP MaxDB installation, upgrade or applying a patch](https://launchpad.support.sap.com/#/notes/0001020175); machine types: [SAP Note 2456432 - SAP Applications on Google Cloud: Supported Products and Google Cloud machine types](https://launchpad.support.sap.com/#/notes/2456432); RHEL: [3562909 - Red Hat Enterprise Linux 10.x: Installation and Configuration](https://me.sap.com/notes/3562909), [3108316 - Red Hat Enterprise Linux 9.x: Installation and Configuration](https://me.sap.com/notes/3108316), [2772999 - Red Hat Enterprise Linux 8.x: Installation and Configuration](https://me.sap.com/notes/2772999) (OS preparation on both nodes).
- The Db2 high-availability deployment guide is not collected (its steps use Deployment Manager only and Deployment Manager is covered by the `gcp-iac` skill): https://docs.cloud.google.com/sap/docs/sap-ibm-db2-ha-deployment-guide
- `gcloud compute` commands and Regional Persistent Disk belong to `gcp-compute`; VPC / firewall / Cloud NAT to `gcp-networking`.
- The source also shows the Console steps for the network and the firewall rule; they are omitted.

## Related

- [sap-maxdb-ha-config-rhel-load-balancer.md](./sap-maxdb-ha-config-rhel-load-balancer.md)
- [sap-maxdb-ha-config-rhel-pacemaker.md](./sap-maxdb-ha-config-rhel-pacemaker.md)
- [sap-maxdb-ha-config-rhel-health-check.md](./sap-maxdb-ha-config-rhel-health-check.md)
- [sap-maxdb-ha-config-rhel-cluster-resources.md](./sap-maxdb-ha-config-rhel-cluster-resources.md)
