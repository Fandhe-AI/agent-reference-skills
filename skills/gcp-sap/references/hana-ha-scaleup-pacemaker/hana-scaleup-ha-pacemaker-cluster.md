---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Install the HA packages and create the Pacemaker cluster on SLES

SLES part of the cluster creation: install the `SAPHanaSR-angi` or `SAPHanaSR` resource agent package on both nodes, write `/etc/corosync/corosync.conf`, initialize the cluster with `crm` and join the second node. For more information about configuring high-availability clusters on SLES see the SUSE Linux Enterprise High Availability Extension documentation for your SLES version (https://documentation.suse.com/#sle-ha). The RHEL counterpart (`pcs`) is on its own page.

## Signature / Usage

On the primary and secondary nodes as root install the resource agent package: `SAPHanaSR-angi` for SLES for SAP 15 SP6 or later (recommended), `SAPHanaSR` for SLES for SAP 15 SP5 or earlier:

```bash
sudo zypper install SAPHanaSR
```

For `SAPHanaSR-angi`, if the `SAPHanaSR` or `SAPHanaSR-doc` packages are installed, remove them first:

```bash
sudo zypper remove SAPHanaSR SAPHanaSR-doc
```

```bash
sudo zypper install SAPHanaSR-angi
```

For SBD-based fencing install `open-iscsi` on all compute instances in the cluster:

```bash
sudo zypper install open-iscsi
```

Create the Corosync configuration file on the primary compute instance (then repeat on the secondary):

```bash
vi /etc/corosync/corosync.conf
```

SLES for SAP 15 SP5 or earlier (the SLES for SAP 15 SP6 or SP7 block in the source is identical apart from whitespace indentation):

Adapted (not in the official docs): the source's block also sets `secauth: off`, which turns off authentication and encryption of cluster messages; that line is left out, so the setting keeps the Corosync default. Review cluster message authentication and encryption with your OS vendor's documentation.

```text
totem {
  version: 2
  crypto_hash: sha1
  crypto_cipher: aes256
  cluster_name: hacluster
  clear_node_high_bit: yes
  token: 20000
  token_retransmits_before_loss_const: 10
  join: 60
  max_messages:   20
  transport: udpu
  interface {
     ringnumber: 0
     Bindnetaddr: STATIC_IP_OF_HDB_ON_PRIMARY_INSTANCE
     mcastport: 5405
     ttl: 1
  }
}
logging {
  fileline: off
  to_stderr: no
  to_logfile: no
  logfile: /var/log/cluster/corosync.log
  to_syslog: yes
  debug: off
  timestamp: on
  logger_subsys {
    subsys: QUORUM
    debug: off
  }
}
nodelist {
  node {
     ring0_addr: PRIMARY_INSTANCE_HOSTNAME
     nodeid: 1
  }
  node {
     ring0_addr: SECONDARY_INSTANCE_HOSTNAME
     nodeid: 2
  }
}
quorum {
  provider: corosync_votequorum
  expected_votes: 2
  two_node: 1
}
```

SLES for SAP 16 or later:

```text
totem {
  version: 2
  crypto_hash: sha256
  crypto_cipher: aes256
  cluster_name: hacluster
  clear_node_high_bit: yes
  token: 20000
  token_retransmits_before_loss_const: 10
  join: 60
  max_messages: 20
  transport: knet
}
logging {
  fileline: off
  to_stderr: no
  to_logfile: no
  logfile: /var/log/cluster/corosync.log
  to_syslog: yes
  debug: off
  timestamp: on
  logger_subsys {
    subsys: QUORUM
    debug: off
  }
}
nodelist {
  node {
    ring0_addr: PRIMARY_INSTANCE_HOSTNAME
    nodeid: 1
  }
  node {
    ring0_addr: SECONDARY_INSTANCE_HOSTNAME
    nodeid: 2
  }
}
quorum {
  provider: corosync_votequorum
  expected_votes: 2
  two_node: 1
}
```

With SBD-based fencing, complete hana-scaleup-ha-sbd.md before this step.

Initialize the cluster on the primary compute instance as root (change the `hacluster` password first), then start Pacemaker:

```console
# passwd hacluster
```

```console
# corosync-keygen
# crm cluster init --yes ssh
# crm cluster init -y csync2
```

```console
# systemctl enable pacemaker
# systemctl start pacemaker
```

On the secondary compute instance as root (change the `hacluster` password, join the cluster initialized on the primary, then enable and start Pacemaker with the same two `systemctl` commands):

```console
# passwd hacluster
```

```console
# crm cluster join --yes ssh
# crm cluster join -y -c primary-host-name csync2
```

On either instance as root confirm that the cluster shows both nodes (expected output `CLUSTER OK: 2 nodes online, 0 resources configured`):

```console
# crm_mon -s
```

## Options / Props

| Item | SLES | RHEL |
| --- | --- | --- |
| Cluster shell | `crm` (`crm cluster init` / `join`, `crm_mon -s`) | `pcs` (`pcs host auth`, `pcs cluster setup`) |
| Agent packages | `SAPHanaSR-angi` (15 SP6 or later) or `SAPHanaSR` (15 SP5 or earlier) via `zypper` | `pcs pacemaker fence-agents-gce resource-agents-gcp resource-agents-sap-hana` via `yum` |
| Corosync transport | `udpu` (15 SP5 or earlier, 15 SP6 or SP7); `knet` (16 or later) | `knet` (RHEL 8 and later); `udpu` (RHEL 7) |
| SBD packages | `open-iscsi` | `iscsi-initiator-utils targetcli fence-agents-sbd` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0. The RHEL column of the table is from https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel.
- The SLES `corosync.conf` is the same on both hosts except for the static IP of the HDB on the `Bindnetaddr` property (SLES 15 only) and the order of hostnames in `nodelist`.
- The source gives no `hacluster` password value; you set it at the `passwd hacluster` prompt.
- Package installation, `passwd`, `crm cluster init` / `join` and Pacemaker start run as root and change a production cluster; test in a non-production cluster first.
- Adapted from the official docs: the source's `corosync.conf` `totem` block includes `secauth: off`; the line is left out of the block here, and authentication and encryption are set by the explicit `crypto_hash` / `crypto_cipher` lines; the `secauth` default depends on the Corosync version (corosync.conf(5): on in 2.4.5, https://raw.githubusercontent.com/corosync/corosync/v2.4.5/man/corosync.conf.5; off in 3.1.0 to 3.1.9, https://raw.githubusercontent.com/corosync/corosync/v3.1.9/man/corosync.conf.5).

## Related

- [hana-scaleup-ha-pacemaker-cluster-rhel.md](./hana-scaleup-ha-pacemaker-cluster-rhel.md)
- [hana-scaleup-ha-sbd.md](./hana-scaleup-ha-sbd.md)
- [hana-scaleup-ha-fencing.md](./hana-scaleup-ha-fencing.md)
