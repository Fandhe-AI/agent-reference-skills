---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/workload-manager-evaluation
---

# Workload Manager evaluation metrics

On Linux, Google Cloud's Agent for SAP (version 3.x) collects Workload Manager evaluation metrics, which let Workload Manager check the configuration and settings of your SAP applications, databases, and high-availability configurations. From agent version 3.2 the collection is enabled by default for new agent installations on Compute Engine instances or Bare Metal Solution servers. The collection is supported only on Linux, not on Windows.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/configure-workload-manager-evaluation, which enables the collection explicitly:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -feature=workload_evaluation -enable
```

## Options / Props

The metric strings must be prefixed with `workload.googleapis.com/`.

| Category | Metric | Description |
| --- | --- | --- |
| System | `sap/validation/system` | OS and guest level information about the compute instance: instance name, OS name and version, agent version. |
| Corosync | `sap/validation/corosync` | Information about the Corosync configuration for an HA cluster: configuration set in `/etc/corosync/corosync.conf` and runtime configuration retrieved using `corosync-cmapctl`. |
| Pacemaker | `sap/validation/pacemaker` | Information about the Pacemaker configuration for an HA cluster: configuration set in the Pacemaker XML config and the `maintenance_mode` setting for the Pacemaker cluster. |
| SAP HANA | `sap/validation/hana` | Information about the configuration of the SAP HANA system: configuration set in the `global.ini` file and information about the disks hosting the SAP HANA data and log volumes. |
| SAP HANA insights and security | `sap/validation/hanasecurity` | Settings and configuration of the SAP HANA database: best practice recommendations for database password settings, for data and log backups, and for scale-out and high-availability cluster settings. To collect this metric you must allow access to the SAP HANA database by configuring the `workload_validation_db_metrics_config` section (see configure-workload-manager-evaluation.md). |
| SAP NetWeaver | `sap/validation/netweaver` | Information about the configuration of the SAP NetWeaver system. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/workload-manager-evaluation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Pricing: from version 3.2, you don't incur any additional cost for using the agent to collect the Workload Manager evaluation metrics, or to store these metrics in Workload Manager.
- After enabling the collection you can enable Workload Manager services for your SAP workloads. Workload Manager evaluations themselves are covered by the gcp-devops skill; the best-practice list is at https://docs.cloud.google.com/workload-manager/docs/reference/best-practices.

## Related

- [configure-workload-manager-evaluation.md](./configure-workload-manager-evaluation.md)
- [process-monitoring.md](./process-monitoring.md)
