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

The `high-availability` service covers only the cluster's own traffic. SAP HANA SQL clients, system replication between the two hosts, and the health check port (see the VIP and health check page) need their own firewalld rules on both hosts; take the ports for your instance number and tenant databases from SAP's [TCP/IP Ports of All SAP Products](https://help.sap.com/viewer/575a9f0e56f34c6e8138439eefc32b16/2.0/en-US/616a3c0b1cc748238de9c0341b15c63c.html) and allow them only from the other cluster host and the client networks that need them.

Adapted (not in the official docs): an example firewalld rich rule that allows one SAP HANA port range from one source range; repeat it per source range and port range. The system replication ports must already be allowed before system replication is enabled (see the system replication page); add here only the ranges that are still missing, such as client networks.

```console
# firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="SOURCE_CIDR" port port="HANA_PORT_RANGE" protocol="tcp" accept'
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

Configure the cluster to start automatically and confirm that the new Corosync settings are active. With SBD-based fencing the SBD page delays the Corosync start by 120 seconds, so add `--request-timeout 165` to `pcs cluster start --all`, as the fencing page does:

```bash
pcs cluster enable --all
pcs cluster start --all
```

```bash
corosync-cmapctl
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0.
- RHEL only; the SLES counterpart is the SLES part of the Pacemaker cluster page, and SBD setup is on the SBD page.
- The RHEL `corosync.conf` snippets keep the source's `...` line; the file keeps its other sections.
- The source gives no `hacluster` password value; you set it at the `passwd hacluster` prompt.
- Package installation, `passwd`, `pcs cluster setup` and `pcs cluster start --all` run as root and change a production cluster; test in a non-production cluster first.
- Adapted from the official docs: the source's `corosync.conf` `totem` block includes `secauth: off`; the line is left out of the block here. Leaving it out does not by itself turn on authentication: the `secauth` default depends on the Corosync version (corosync.conf(5): on in 2.4.5, https://raw.githubusercontent.com/corosync/corosync/v2.4.5/man/corosync.conf.5; off in 3.1.0 to 3.1.9, https://raw.githubusercontent.com/corosync/corosync/v3.1.9/man/corosync.conf.5). Keep any `crypto_cipher` / `crypto_hash` lines already in the file, and check the active values with `corosync-cmapctl`.
- Adapted from the official docs: the RHEL guide's step "In the RHEL images provided by Google Cloud, the OS firewall service is active by default. Configure the firewall service to allow high-availability traffic" runs only `firewall-cmd --permanent --add-service=high-availability`, which does not include SAP HANA SQL or system replication ports; the page points to SAP's port list (linked from the Google Cloud SAP deployment guides) and shows a firewalld rich rule limited to a source range. The port numbers depend on the instance number and tenants and are not listed here.

## Related

- [hana-scaleup-ha-pacemaker-cluster.md](./hana-scaleup-ha-pacemaker-cluster.md)
- [hana-scaleup-ha-sbd.md](./hana-scaleup-ha-sbd.md)
- [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md)
- [hana-scaleup-ha-system-replication.md](./hana-scaleup-ha-system-replication.md)
