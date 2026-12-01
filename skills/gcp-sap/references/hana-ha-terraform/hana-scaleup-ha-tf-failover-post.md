---
source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment
---

# SAP HANA scale-up HA cluster with Terraform: failover test, agent validation and post-deployment

After verifying the deployment, simulate a failure of the primary host, confirm the roles switch, validate Google Cloud's Agent for SAP, and complete the post-deployment tasks.

## Signature / Usage

### Perform a failover test

1. Connect to the primary VM by SSH (Compute Engine VM instances page or your preferred method).
2. As root, enter the following command. It simulates a kernel panic and forces a hard, immediate restart:

```bash
echo c > /proc/sysrq-trigger
```

3. Reconnect to either host by SSH and change to the root user.
4. Confirm that the primary host is now active on the VM that used to contain the secondary host, with `pcs status` (RHEL) or `crm status` (SLES). Automatic restart is enabled in the cluster, so the stopped host restarts and assumes the secondary role. The roles on each host are switched in the source's examples (`example-ha-vm2` becomes primary).
5. On the Load balancer details page, the new active primary instance shows "1/1" in the Healthy column (refresh if necessary).
6. In SAP HANA Studio, refresh the system information and open System Replication Status to confirm the primary and secondary hosts have switched and are active.

### Verify that Google Cloud's Agent for SAP is running

Connect by SSH to the Compute Engine instance and run:

```bash
systemctl status google-cloud-sap-agent
```

If the agent functions properly, the output contains `active (running)`:

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; enabled; vendor preset: disabled)
Active:  active (running)  since Fri 2022-12-02 07:21:42 UTC; 4 days ago
Main PID: 1337673 (google-cloud-sa)
Tasks: 9 (limit: 100427)
Memory: 22.4 M (max: 1.0G limit: 1.0G)
CGroup: /system.slice/google-cloud-sap-agent.service
       └─1337673 /usr/bin/google-cloud-sap-agent
```

If the agent is not running, restart it (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

## Options / Props

### SAP Host Agent metrics check (transaction `ST06`)

| Field in the overview pane | Expected value |
|---|---|
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

### Post-deployment tasks

| Task | Condition |
|---|---|
| Change the temporary passwords | For the SAP HANA system administrator and database superuser. |
| Update SAP HANA | Apply the latest patches. |
| `/proc/sys/net/ipv4/tcp_limit_output_bytes` | If the system is deployed on a VirtIO network interface, ensure the value is `1048576`; this improves overall network throughput without affecting latency. |
| Additional components | Install components such as Application Function Libraries (AFL) or Smart Data Access (SDA). |
| Configure and back up | Configure and back up the new SAP HANA database (SAP HANA operations guide, backup and recovery). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-ha-tf-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The failover test crashes the primary host. It runs as root against a production SAP system's cluster; test it in a non-production cluster first.
- Omitted blocks: the RHEL, SLES for SAP 15 SP5 or earlier, 15 SP6 or SP7 and 16 or later `crm status` / `pcs status` outputs after failover, and the Console / SAP HANA Studio screenshots.
- Monitoring: from Agent for SAP version 2.0 you can configure the agent to collect SAP HANA monitoring metrics and send them to Cloud Monitoring. To monitor an HA cluster, follow https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/monitoring-sap-hana#high-availability_configuration_for_the_agent; metric collection is described at https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#sap_hana_monitoring_metrics. Cloud Monitoring itself is covered by the gcp-observability skill.
- Connecting: these instructions use no external IP address for SAP HANA, so you can only connect to the instances through a bastion instance by SSH, or through a Windows Server by SAP HANA Studio (remote desktop client, then install SAP HANA Studio).
- HANA Active/Active (Read Enabled) can be configured in a Pacemaker cluster starting with SAP HANA 2.0 SPS1: https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-sles#configure_hana_activeactive_read_enabled (SUSE) and https://docs.cloud.google.com/sap/docs/sap-hana-ha-config-rhel#configure_hana_activeactive_read_enabled (Red Hat). Those pages are Deployment Manager based guides that are not collected; the Pacemaker configuration is covered by the gcp-sap Pacemaker categories.
- Workload Manager can continuously evaluate SAP HANA HA workloads against best practices from SAP, Google Cloud and OS vendors: https://docs.cloud.google.com/workload-manager/docs/reference/best-practices and https://docs.cloud.google.com/workload-manager/docs/create-evaluation (gcp-devops skill).
- What's next in the source: for SLES for SAP 15 SP4 or SP5, upgrading `SAPHanaSR` to `SAPHanaSR-angi` in a scale-up HA cluster (https://docs.cloud.google.com/sap/docs/upgrade-suse-scale-up-to-angi); Google Cloud NetApp Volumes for `/hana/shared` or `/hanabackup` (SAP HANA planning guide, NetApp Volumes section); the SAP HANA operations guide (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide).

## Related

- [hana-scaleup-ha-tf-overview.md](./hana-scaleup-ha-tf-overview.md)
- [hana-scaleup-ha-tf-deploy.md](./hana-scaleup-ha-tf-deploy.md)
- [hana-scaleup-ha-tf-verify.md](./hana-scaleup-ha-tf-verify.md)
