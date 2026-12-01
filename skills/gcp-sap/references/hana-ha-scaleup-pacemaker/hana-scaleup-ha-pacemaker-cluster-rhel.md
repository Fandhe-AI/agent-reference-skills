---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel
---

# Install the cluster agents and create the Pacemaker cluster on RHEL

RHEL part of the cluster creation: install `pcs`, Pacemaker and the Google Cloud fence and resource agents, set up `pcsd` and `/etc/hosts`, authorize the `hacluster` user, create the cluster with `pcs`, and edit `corosync.conf` for fault-tolerance testing on Google Cloud. The procedure is based on Red Hat documentation (a Red Hat subscription is required): "Installing and Configuring a Red Hat Enterprise Linux 7.6 (and later) High-Availability Cluster on Google Compute Cloud" (https://access.redhat.com/articles/3479821) and "Automated SAP HANA System Replication in Scale-Up in pacemaker cluster" (https://access.redhat.com/articles/3004101).

## Signature / Usage

On both nodes as root, install the Pacemaker components (already installed on Google-provided RHEL-for-SAP images, but updates might be required) and set the `hacluster` password:

```console
# yum -y install pcs pacemaker fence-agents-gce resource-agents-gcp resource-agents-sap-hana
# yum update -y
```

```console
# passwd hacluster
```

The OS firewall service is active by default in RHEL images provided by Google Cloud; allow high-availability traffic, then start `pcsd` and enable it at boot:

```console
# firewall-cmd --permanent --add-service=high-availability
```

```console
# firewall-cmd --reload
```

```console
# systemctl start pcsd.service
# systemctl enable pcsd.service
```

```console
# systemctl status pcsd.service
```

In `/etc/hosts` add the full hostname and internal IP addresses of both hosts (Red Hat: https://access.redhat.com/solutions/81123):

```text
127.0.0.1   localhost localhost.localdomain localhost4 localhost4.localdomain4
::1         localhost localhost.localdomain localhost6 localhost6.localdomain6
10.0.0.40 example-ha-vm1.us-central1-a.c.example-project-123456.internal example-ha-vm1  # Added by Google
10.0.0.41 example-ha-vm2.us-central1-c.c.example-project-123456.internal example-ha-vm2
169.254.169.254 metadata.google.internal  # Added by Google
```

For SBD-based fencing install the required packages on the primary and secondary hosts:

```bash
sudo yum install iscsi-initiator-utils targetcli fence-agents-sbd
```

With SBD-based fencing, complete hana-scaleup-ha-sbd.md before this step (before `pcs cluster setup`).

Authorize the `hacluster` user as root on either node (enter the `hacluster` user name and password at the prompts). RHEL 8 and later:

```console
# pcs host auth primary-host-name secondary-host-name
```

RHEL 7:

```console
# pcs cluster auth primary-host-name secondary-host-name
```

Create the cluster. RHEL 8 and later:

```console
# pcs cluster setup cluster-name primary-host-name secondary-host-name
```

RHEL 7:

```console
# pcs cluster setup --name cluster-name primary-host-name secondary-host-name
```

Edit `/etc/corosync/corosync.conf` on either host (if the file is new or empty, use an example file in `/etc/corosync`) and add to the `totem` section. RHEL 8 and later: `transport: knet`, `token: 20000`, `token_retransmits_before_loss_const: 10`, `join: 60`, `max_messages: 20`:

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

Adapted (not in the official docs): RHEL 7 uses the same values with `transport: udpu`; `secauth: off` is left out, as above.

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

Sync the Corosync configuration across the HA cluster from the instance with the edited file. RHEL 8 and later:

```console
# pcs cluster sync corosync
```

RHEL 7:

```console
# pcs cluster sync
```

Configure the cluster to start automatically and confirm that the new Corosync settings are active:

```bash
pcs cluster enable --all
pcs cluster start --all
```

```bash
corosync-cmapctl
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- RHEL only; the SLES counterpart is the SLES part of the Pacemaker cluster page, and SBD setup is on the SBD page.
- The RHEL `corosync.conf` snippets keep the source's `...` line; the file keeps its other sections.
- The source gives no `hacluster` password value; you set it at the `passwd hacluster` prompt.
- Package installation, `passwd`, `pcs cluster setup` and `pcs cluster start --all` run as root and change a production cluster; test in a non-production cluster first.
- Adapted from the official docs: the source's `corosync.conf` `totem` block includes `secauth: off`; the line is left out of the block here so that cluster message authentication is not turned off.

## Related

- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-sbd.md](./hana-scaleup-ha-sbd.md)
- [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md)
