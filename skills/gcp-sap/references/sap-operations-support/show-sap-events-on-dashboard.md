---
source: https://docs.cloud.google.com/sap/docs/show-sap-events-on-dashboard
---

# Show SAP events on Cloud Monitoring dashboards

From version 3.7, Google Cloud's Agent for SAP tracks certain changes in SAP systems and the underlying infrastructure (for example SAP HANA stops or restarts, Compute Engine starts or restarts). Through its Cloud Logging and Monitoring integration these events can be shown as annotations on Monitoring or predefined observability dashboards.

## Signature / Usage

Make sure version 3.7 or later of Google Cloud's Agent for SAP is installed on the Compute Engine instances that host the SAP systems, then set the agent's `log_to_cloud` configuration property to `true`. Connect to the instance by SSH and run:

```bash
sudo /usr/bin/google_cloud_sap_agent configure -setting=log_to_cloud -enable
```

Then:

1. Enable collection of the metrics required by the event types you want (table below).
2. In the Google Cloud project, grant the IAM roles or permissions that users need to view and show events (see the "Before you begin" section of https://docs.cloud.google.com/monitoring/dashboards/show-events).
3. Configure the Monitoring or predefined observability dashboard to show the SAP events (the "Show events" section of the same page). Click **View** on an event for details ("View event details").

## Options / Props

### Supported SAP event types

| Event type | Description | Required metrics collected by the agent |
| --- | --- | --- |
| **SAP Availability** | Status of SAP HANA, SAP NetWeaver, and the nodes and resources in Pacemaker-managed Linux HA clusters whenever they stop, start, or face errors | Process Monitoring metrics `sap/hana/service`, `sap/hana/availability`, `sap/nw/service`, `sap/nw/availability`, `sap/cluster/nodes`, `sap/cluster/resources` |
| **SAP Backint** | Backint based backup and recovery operations | Backint metrics (see https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/backint-backup-recovery#backint_metrics_collection) |
| **SAP Operations** | Status of data replication in SAP HANA HA systems | Process Monitoring metric `sap/hana/ha/replication` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/show-sap-events-on-dashboard (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The agent installation is described at https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm and its update at https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-update (category `agent-for-sap-install` and `agent-for-sap-operations` of this skill).
- Example screenshots in the source show **SAP Availability** and **SAP Operations** events after an HA failover (database moved to the secondary, old primary reconnected as secondary, system replication re-enabled), and an **SAP Backint** event with throughput and size of a Backint backup of the SAP HANA data volume.
- Monitoring dashboards themselves belong to the `gcp-observability` skill.

## Related

- [alerting-policies.md](./alerting-policies.md)
