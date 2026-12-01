---
source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles
---

# Test failover, evaluate the workload, get support and post-deployment tasks

Test the cluster by simulating a failure on the primary host (this validates both failover and fencing), then evaluate the workload with Workload Manager, find troubleshooting and support information, and complete the post-deployment tasks. Applies to SLES and RHEL; only the cluster status command differs.

## Signature / Usage

### Test failover

Use a test system, or run the test on your production system before you release it for use. Back up the system before the test. You can simulate a failure with `HDB stop`, `HDB kill`, `iptables ... DROP` for instances with multiple network interfaces, or `echo c > /proc/sysrq-trigger`. The instructions use `iptables` to simulate a network disruption between the two hosts (use the `ip link` command on an instance with a single network interface, `iptables` on instances with one or more network interfaces): on the secondary host drop all incoming and outgoing traffic to the primary host's cluster IP, using the IP the primary host uses for cluster communication.

```console
# iptables -A INPUT -s PRIMARY_CLUSTER_IP -j DROP; iptables -A OUTPUT -d PRIMARY_CLUSTER_IP -j DROP
```

After the primary host is fenced and restarted, delete the added lines from `iptables` on the secondary host to re-initiate the traffic, reconnect with SSH as root and check the cluster status. Automatic restart is enabled in the cluster, so the stopped host restarts and assumes the role of secondary host; the primary is now active on the VM that used to contain the secondary host.

```console
# iptables -D INPUT -s PRIMARY_CLUSTER_IP -j DROP; iptables -D OUTPUT -d PRIMARY_CLUSTER_IP -j DROP
```

The status command is `crm status` on SLES and `pcs status` on RHEL.

### Evaluate your SAP HANA workload

To automate continuous validation checks of SAP HANA high-availability workloads running on Google Cloud, use Workload Manager (https://docs.cloud.google.com/workload-manager/docs/overview): it scans and evaluates the workloads against best practices from SAP, Google Cloud and OS vendors (SLES guide; the RHEL twin has no such section). Best practices: https://docs.cloud.google.com/workload-manager/docs/reference/best-practices. Creating and running an evaluation: https://docs.cloud.google.com/workload-manager/docs/create-evaluation.

### Troubleshooting and support

- Troubleshoot HA configurations for SAP HANA on SLES / RHEL: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha.
- To get help with HA clusters for SAP HANA on SLES / RHEL, gather the diagnostic information and contact Cloud Customer Care: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-sles (SLES) and https://docs.cloud.google.com/sap/docs/getting-support-diag-info-ha-rhel (RHEL).
- For issues with Google Cloud infrastructure or services, contact Customer Care (Support Overview page, https://console.cloud.google.com/support). If Customer Care determines the problem resides in your SAP systems, you are referred to SAP Support. For SAP product-related issues, log your request with SAP support (https://support.sap.com/support-programs-services/about/getting-started.html); SAP transfers a Google Cloud infrastructure issue to the component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`.
- Minimum support plan requirements: Getting support for SAP on Google Cloud (https://docs.cloud.google.com/sap/docs/getting-support) and SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites (https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required).
- If the host VMs have no external IP address, connect to the SAP HANA instances only through the bastion instance using SSH, or through the Windows server with SAP HANA Studio (connect with a remote desktop client, then install SAP HANA Studio manually: https://help.sap.com/hana/SAP_HANA_Studio_Installation_Update_Guide_en.pdf).

### Post-deployment tasks

Change the temporary passwords for the SAP HANA system administrator and database superuser, for example:

```bash
sudo passwd SID_LCadm
```

Reset the `SYSTEM` user password of the system database as described by SAP (https://help.sap.com/viewer/6b94445c94ae495c83a19646e7c3fd56/LATEST/en-US/6b13cdd1982f4aa6b90b443663d17d7e.html). Before using the SAP HANA instance, configure and back up the new SAP HANA database. If SAP HANA is deployed on a VirtIO network interface, set the TCP parameter `/proc/sys/net/ipv4/tcp_limit_output_bytes` to `1048576` to improve overall network throughput without affecting latency.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-ha-manual-config-sles and https://docs.cloud.google.com/sap/docs/sap-hana-ha-scaleout-config-rhel, retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- The failover test fences and restarts the primary host and drops cluster traffic with root `iptables` rules on a production SAP system; run it first in a non-production cluster, back up before testing, and delete the `DROP` rules afterwards as shown.
- More information (source "What's next"): https://access.redhat.com/articles/3004101 (Automated SAP HANA System Replication in Scale-Up in pacemaker cluster), https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide, https://docs.cloud.google.com/sap/docs/sap-hana-dr-planning-guide and https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide (backup and recovery: https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide#backup_and_recovery). SAP HANA installation: http://help.sap.com/hana/SAP_HANA_Server_Installation_Guide_en.pdf.
- Source inconsistency: the SLES "What's next" links "Automated SAP HANA System Replication in Scale-Up in pacemaker cluster" on access.redhat.com, although this guide covers a scale-out system.
- The source also shows example `crm status` / `pcs status` outputs after the failover (SLES 15 SP5 or earlier, SLES 15 SP6 or later, RHEL); not repeated here. The failover outputs in the source list `hana-ha-vm-mm` as the majority maker while earlier outputs use `sap-majoritymaker`.
- SAP Note numbers and links are copied as the source writes them; the note content needs an SAP user account.
- Boundary: Workload Manager evaluations are covered by `gcp-devops`; Customer Care and support plans are described in the sap-operations-support category of this skill.

## Related

- [hana-scaleout-ha-resources-sles.md](./hana-scaleout-ha-resources-sles.md)
- [hana-scaleout-ha-resources-rhel.md](./hana-scaleout-ha-resources-rhel.md)
- [hana-scaleout-ha-overview.md](./hana-scaleout-ha-overview.md)
