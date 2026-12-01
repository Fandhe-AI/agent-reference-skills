---
source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel
---

# SAP MaxDB RHEL HA cluster: Pacemaker cluster and fencing

This procedure configures the Red Hat implementation of a Pacemaker cluster on Compute Engine VMs for SAP MaxDB. It is based on Red Hat's "Installing and Configuring a Red Hat Enterprise Linux 7.6 (and later) High-Availability Cluster on Google Cloud" article. It covers the cluster agents, cluster creation, `corosync.conf` settings, `fence_gce` fencing and the Corosync restart delay. The HAProxy health check and the cluster defaults are on the sibling health-check page.

## Signature / Usage

`#` at the start of a line is the root prompt in the source.

### Install the cluster agents on both nodes

As root. If you use a Google-provided RHEL-for-SAP image, the packages are already installed but some updates might be required.

```console
# yum -y install pcs pacemaker fence-agents-gce resource-agents-gcp resource-agents-sap-hana
# yum update -y
```

Set the password of the `hacluster` user (specify a password at the prompts):

```console
# passwd hacluster
```

The OS firewall service is active by default in Google-provided RHEL images; allow high-availability traffic:

```console
# firewall-cmd --permanent --add-service=high-availability
```

```console
# firewall-cmd --reload
```

Start the pcs service and enable it at boot, check it, and enable all required HA services:

```console
# systemctl start pcsd.service
# systemctl enable pcsd.service
```

```console
# systemctl status pcsd.service
```

```console
# systemctl enable pcsd.service pacemaker.service corosync.service
```

In `/etc/hosts`, add the full hostname and the internal IP address of both hosts, for example:

```text
127.0.0.1   localhost localhost.localdomain localhost4 localhost4.localdomain4
::1         localhost localhost.localdomain localhost6 localhost6.localdomain6
10.0.0.40 maxdb-ha-vm-1.us-central1-a.c.example-project-123456.internal maxdb-ha-vm-1  # Added by Google
10.0.0.41 maxdb-ha-vm-2.us-central1-c.c.example-project-123456.internal maxdb-ha-vm-2
169.254.169.254 metadata.google.internal  # Added by Google
```

### Create the cluster

Authorize the `hacluster` user as root on either node (enter the `hacluster` username and password at the prompts).

#### RHEL 8 and later

```console
# pcs host auth primary-host-name secondary-host-name
```

```console
# pcs cluster setup cluster-name primary-host-name secondary-host-name
```

#### RHEL 7

```console
# pcs cluster auth primary-host-name secondary-host-name
```

```console
# pcs cluster setup --name cluster-name primary-host-name secondary-host-name
```

### Edit the corosync.conf default settings

On either host, as root, open `/etc/corosync/corosync.conf` in a text editor (if it is new or empty, check `/etc/corosync/` for an example file).

In the `totem` section add the properties below. RHEL 8 and later:

Adapted (not in the official docs): the source's block also sets `secauth: off`, which turns off authentication and encryption of cluster messages; that line is left out, so the setting keeps the Corosync default. Review cluster message authentication and encryption with your OS vendor's documentation.

```text
totem {
version: 2
cluster_name: hacluster
transport: knet
token: 20000
token_retransmits_before_loss_const: 10
join: 60
max_messages: 20
}
...
```

Adapted (not in the official docs): RHEL 7, with `secauth: off` left out as above:

```text
totem {
version: 2
cluster_name: hacluster
transport: udpu
token: 20000
token_retransmits_before_loss_const: 10
join: 60
max_messages: 20
}
...
```

From the host with the edited file, sync the corosync configuration (run the command for your RHEL version only):

#### RHEL 8 and later

```console
# pcs cluster sync corosync
```

#### RHEL 7

```console
# pcs cluster sync
```

Set the cluster to start automatically, then confirm the new settings with `corosync-cmapctl`:

```console
# pcs cluster enable --all
```

```console
# pcs cluster start --all
```

```console
# corosync-cmapctl
```

### Set up fencing

Google-provided RHEL images include the `fence_gce` fencing agent; use it to create a fence device for each host VM (`fence_gce -h` lists all options). On the primary host as root:

```console
# pcs stonith create primary-fence-name fence_gce \
  port=primary-host-name \
  zone=primary-host-zone \
  project=project-id \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 pcmk_delay_max=30 \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s"
# pcs stonith create secondary-fence-name fence_gce \
  port=secondary-host-name \
  zone=secondary-host-zone \
  project=project-id \
  pcmk_reboot_timeout=300 pcmk_monitor_retries=4 \
  op monitor interval="300s" timeout="120s" \
  op start interval="0" timeout="60s"
```

Constrain each fence device to the other host VM:

```console
# pcs constraint location primary-fence-name avoids primary-host-name
# pcs constraint location secondary-fence-name avoids secondary-host-name
```

Test the secondary fence device from the primary host (the secondary VM shuts down and appears stopped in the console), then restart it. Repeat from the secondary host with the primary's values.

```console
# fence_gce -o off -n secondary-host-name --zone=secondary-host-zone
```

```console
# fence_gce -o on -n secondary-host-name --zone=secondary-host-zone
```

Check the cluster status; the STONITH resources appear in the resources section:

```console
# pcs status
```

### Set a delay for the restart of Corosync

On both hosts as root, create a `systemd` drop-in file that delays the startup of Corosync so events occur in the proper sequence after a fenced VM reboots:

```bash
systemctl edit corosync.service
```

Add these lines to the file, then save and exit:

```text
[Service]
ExecStartPre=/bin/sleep 60
```

```bash
systemctl daemon-reload
```

Confirm the drop-in file was created (the output shows a `Drop-In: /etc/systemd/system/corosync.service.d` line):

```bash
service corosync status
```

## Options / Props

### Settings in the source

| Setting | Value |
| --- | --- |
| `transport` (RHEL 8 and later / RHEL 7) | `knet` / `udpu` |
| `token` | `20000` |
| `token_retransmits_before_loss_const` | `10` |
| `join` | `60` |
| `max_messages` | `20` |
| Fence device | `pcmk_reboot_timeout=300`, `pcmk_monitor_retries=4`, primary also `pcmk_delay_max=30`; monitor `interval="300s"` `timeout="120s"`; start `timeout="60s"` |
| Corosync start delay | `ExecStartPre=/bin/sleep 60` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). The fence-device steps assume that host names are the same as the VM instance names; otherwise see the Red Hat article. These steps run as root against a cluster that protects a production SAP system: `fence_gce -o off` shuts down a VM, and `pcs stonith`, fencing and `pcs cluster start --all` change failover behaviour. Test them in a non-production cluster first.
- Compute Engine VM names, zones and `gcloud compute` belong to `gcp-compute`. The source's example `pcs status` output for the fence resources is omitted.
- Adapted from the official docs: the source's RHEL 8 and RHEL 7 `totem` blocks include `secauth: off` (https://docs.cloud.google.com/sap/docs/sap-maxdb-ha-config-rhel); the line is left out of both blocks here, so they do not set `secauth`. The source's step to open the file shows only the path as a root command (`# /etc/corosync/corosync.conf`); the page says to open it in a text editor instead.
- Source inconsistency: the `totem` examples set `cluster_name: hacluster`, while `pcs cluster setup` takes the placeholder `cluster-name`; `hacluster` is also the name of the cluster user.

## Related

- [sap-maxdb-ha-config-rhel-infrastructure.md](./sap-maxdb-ha-config-rhel-infrastructure.md)
- [sap-maxdb-ha-config-rhel-load-balancer.md](./sap-maxdb-ha-config-rhel-load-balancer.md)
- [sap-maxdb-ha-config-rhel-health-check.md](./sap-maxdb-ha-config-rhel-health-check.md)
- [sap-maxdb-ha-config-rhel-cluster-resources.md](./sap-maxdb-ha-config-rhel-cluster-resources.md)
