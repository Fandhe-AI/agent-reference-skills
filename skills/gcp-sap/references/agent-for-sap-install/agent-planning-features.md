---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning
---

# Google Cloud's Agent for SAP planning: features, pricing and resource use

Planning guide for version 3.16 (latest) of Google Cloud's Agent for SAP, which provides support and monitoring for SAP workloads on Compute Engine instances and Bare Metal Solution servers. The agent is the successor of Google Cloud's monitoring agent for SAP NetWeaver version 2, the monitoring agent for SAP HANA version 2 and the Cloud Storage Backint agent for SAP HANA, so it also includes the optional Backint based backup and recovery for SAP HANA feature.

## Signature / Usage

Default configuration of version 3.16 (latest) on a Compute Engine instance; SAP Host Agent metrics collection and Workload Manager evaluation metrics collection are enabled by default.

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": false,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": false
  },
  "discovery_configuration": {
    "enable_discovery": true,
    "enable_workload_discovery": true
  },
  "hana_monitoring_configuration": {
    "enabled": false
  }
}
```

## Options / Props

### Documentation map (agent landing page)

| Area | Pages |
|------|-------|
| Planning | Planning for Agent for SAP; Process monitoring; Workload Manager evaluation; SAP HANA monitoring; Backint backup and recovery; Disk snapshot backup and recovery |
| Installation | Install on a compute instance; Install and manage on a fleet of VMs; Install on a Bare Metal Solution server |
| Configuration | Process monitoring; Agent health metrics; Workload Manager evaluation; SAP HANA monitoring; Backint backup and recovery |
| Operations | Operations guide; Perform disk snapshot backup and recovery; Configure guest OS on bare metal instances; Troubleshooting guide |

### Supported features (version 3.16 (latest))

| Feature | Notes |
|---------|-------|
| SAP Host Agent metrics collection | On by default on Compute Engine and Bare Metal Solution; mandated by SAP. Metrics: CPU, Persistent Disk storage, memory, networks and host configuration; the metric definitions are in SAP Note [2469354 - Key Monitoring Metrics for SAP on IaaS Infrastructure](https://launchpad.support.sap.com/#/notes/2469354). IAM permissions: `compute.instances.get`, `compute.instances.list`, `monitoring.metricDescriptors.get`, `monitoring.metricDescriptors.list`. |
| SAP system discovery | Always enabled, cannot be turned off. Collects Google Cloud resources (instances, disks, networks, Cloud Load Balancing load balancers, Filestore instances), connections between applications and databases, and optionally SAP product names and versions. `enable_workload_discovery` (default `true`) controls product names and versions; `enable_discovery` (default `true`) controls sending to Cloud Logging and, if the Workload Manager API is enabled, to Workload Manager. |
| SAP system discovery IAM permissions | The SAP system discovery feature requires these IAM permissions: `compute.addresses.get`, `compute.addresses.list`, `compute.disks.get`, `compute.forwardingRules.get`, `compute.forwardingRules.list`, `compute.globalAddresses.get`, `compute.globalAddresses.list`, `compute.healthChecks.get`, `compute.instanceGroups.get`, `compute.instances.get`, `compute.instances.list`, `compute.regionBackendServices.get`, `file.instances.get`, `file.instances.list`, `workloadmanager.insights.write`. |
| Agent health metrics | Linux only (not Windows). Optional. `sap/agent/health` (`true` running, `false` not), `sap/agent/cpu/utilization`, `sap/agent/memory/utilization`, each prefixed `workload.googleapis.com/`. |
| Process Monitoring metrics | Linux only. Optional. Fast-changing metrics collected every 30 seconds by default (`sap/hana/availability`, `sap/hana/ha/availability`, `sap/nw/availability`); slow-changing metrics every 120 seconds. |
| Workload Manager evaluation metrics | Linux only. Enabled by default for new installations from agent version 3.2; slow-changing, collected every 5 minutes; no additional cost from version 3.2. |
| SAP HANA monitoring metrics | Linux only. Optional, successor of monitoring agent for SAP HANA version 2; collected every 5 minutes by default once enabled. |
| Backint based backup and recovery for SAP HANA | Systems on Google Cloud, Bare Metal Solution, on premises or other cloud providers. |
| Disk snapshot based backup and recovery | GA for scale-up systems with `/hana/data` on a single disk; Preview for scale-up with striped disks and scale-out without host auto-failover (contact Customer Care). |
| Workload performance diagnostics | From version 3.4; produces a ZIP file for Customer Care. |

### Workload performance diagnostics

| Diagnostic | Mode | Description |
|------------|------|-------------|
| Input/output diagnostics | On-demand | Flexible I/O tester (FIO) stress test of storage systems (disks, network file system). |
| Backup diagnostics | On-demand | Tests Backint backup and recovery performance, the network connection and bucket access (self diagnostics), and runs the `gsutil perfdiag` diagnostic. |
| Guest OS diagnostics | Default | For Compute Engine bare metal instances, checks the guest OS with `configureinstance -check`. |

### Monthly cost estimates (Monitoring prices as of December, 2022, illustrative)

| Feature | Type | Number of Compute Engine instances | Cost ($) |
|---------|------|------------------------------------|----------|
| SAP Host Agent metrics collection | Required | 100 | $209 |
| Process Monitoring metrics collection | Optional | 100 | $202.70 |
| SAP HANA monitoring metrics collection | Optional | 500 | $280.30 |

Basis of the examples: about 43,800 minutes per month; 5 API read calls per minute per instance (1,000,000 free reads, then $0.01 per 1,000 reads); 44 Process Monitoring metrics (40 slow, 4 fast; 8 bytes per data point); 12 built-in SAP HANA queries every 300 seconds generating 37 metrics; free allotment 150 MiB per month, then $0.258 per MiB.

### Resources consumed (n2-highmem-64, `pd-ssd`, one SAP HANA and two SAP NetWeaver instances; indicative)

| | Example 1 | Example 2 | Example 3 | Example 4 |
|-|-----------|-----------|-----------|-----------|
| SAP Host Agent metrics | Yes | Yes | No | No |
| Process Monitoring metrics | Yes (30 s fast / 120 s slow) | Yes (30 s fast / 120 s slow) | No | No |
| Workload Manager evaluation metrics | Yes | Yes | Yes | No |
| SAP HANA monitoring metrics | Yes | No | No | Yes (300 s) |
| CPU usage | < 520 ms per minute of a vCPU | < 500 ms | < 30 ms | < 20 ms |
| Memory | < 40 MB | < 50 MB | < 40 MB | < 29 MB |
| Disk writes | < 70 KB per minute | < 70 KB per minute | < 6 KB per minute | < 5 KB per minute |
| Disk reads | Zero | Zero | Zero | Zero |
| Network (steady state) | < 2 MB per minute | < 2 MB per minute | < 600 bytes per minute | < 1 MB per minute |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning and https://docs.cloud.google.com/sap/docs/agent-for-sap/latest (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm (the planning page has no code of its own).
- Requirement: as mandated by SAP, install the agent on all Compute Engine instances and Bare Metal Solution servers that run any SAP system (SAP Note [2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406)). SAP Host Agent with the `saposcol` program is required on any host that runs an SAP system; it is installed automatically with new SAP system instances on SAP kernel 7.20 or higher. The sample table in the source disables SAP Host Agent metrics only to test resource use; do not disable it, because SAP mandates it.
- On Bare Metal Solution the agent is required for SAP NetWeaver connected to SAP ASE, SAP MaxDB or IBM Db2. Oracle databases are not supported with the agent on Bare Metal Solution servers.
- With "for SAP" images: RHEL all "for SAP" images and SLES 15 SP4 for SAP and later include the agent. Terraform deployments provided by Google Cloud install the agent automatically.
- The agent is free; you pay for Cloud Monitoring reads and ingested bytes. Prices are not copied; see the Monitoring pricing page and SAP observability overview (Workload Manager).
- Lifecycle: "[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025." and "[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support." (https://docs.cloud.google.com/sap/docs/release-notes, retrieved 2026-11-30)
- Workload Manager evaluations and Guided Deployment belong to the gcp-devops skill; Cloud Monitoring to gcp-observability.

## Related

- [agent-planning-access.md](./agent-planning-access.md)
- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
