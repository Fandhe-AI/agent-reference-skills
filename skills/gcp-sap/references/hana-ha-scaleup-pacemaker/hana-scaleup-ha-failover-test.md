---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles
---

# Test failover of the SAP HANA scale-up HA cluster

Test the cluster by simulating a failure on the primary host, on a test system or on the production system before you release it. Back up the system before the test. The test validates both failover and fencing: `iptables` on the secondary host drops all traffic to and from the primary's cluster IP to simulate a network connection loss (use `ip link` on an instance with a single network interface and `iptables` on instances with one or more network interfaces; with multiple network interfaces, drop traffic based on the IP the primary uses for cluster communication).

## Signature / Usage

On the secondary host as root, drop all incoming and outgoing traffic to the primary host:

```console
# iptables -A INPUT -s PRIMARY_CLUSTER_IP -j DROP; iptables -A OUTPUT -d PRIMARY_CLUSTER_IP -j DROP
```

Once the primary host is fenced and restarted, delete the added rules on the secondary host to re-initiate traffic to the primary: reconnect to the secondary host by SSH (the rules exist only there) and change to root:

```console
# iptables -D INPUT -s PRIMARY_CLUSTER_IP -j DROP; iptables -D OUTPUT -d PRIMARY_CLUSTER_IP -j DROP
```

Confirm that the primary site is now active on the compute instance that used to be the secondary. Automatic restart is enabled in the cluster, so the stopped instance restarts and takes the secondary role.

SLES:

```console
# crm status
```

RHEL:

```console
# pcs status
```

## Options / Props

| Method to simulate a failure | Note |
| --- | --- |
| `HDB stop` | SAP HANA stop |
| `HDB kill` | SAP HANA kill |
| `iptables ... DROP` | For instances with multiple network interfaces; the guide's test |
| `echo c > /proc/sysrq-trigger` | Kernel crash trigger |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-scaleup-ha-manual-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Merged SLES / RHEL page. The SLES guide shows `crm status` output for 15 SP5 or earlier, 15 SP6 or SP7 and 16 or later (and a variant for SBD-based fencing); the RHEL guide shows `pcs status`. Example outputs are omitted.
- This test fences the primary host (the VM is rebooted) and moves the primary role: run it only after a backup, on a test system or before the production release, as the source states.
- On SLES after the cluster is configured, also verify the HA/DR hook during a failover test (see the hooks page).
- Corrected from the official docs: the source says to "Reconnect to either host" before deleting the `iptables` rules, but the rules are added on the secondary host and must be deleted there; the step names the secondary host.

## Related

- [hana-scaleup-ha-cluster-resources.md](./hana-scaleup-ha-cluster-resources.md)
- [hana-scaleup-ha-hadr-hooks.md](./hana-scaleup-ha-hadr-hooks.md)
- [hana-scaleup-ha-active-active.md](./hana-scaleup-ha-active-active.md)
