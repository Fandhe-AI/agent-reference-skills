---
source: https://docs.cloud.google.com/sap/docs/manage-host-errors
---

# Manage host errors for SAP workloads

How to detect host hardware errors on Google Cloud and protect SAP workloads from them. Hardware errors can terminate Compute Engine instances; memory-optimized machine types have many memory modules, so failures are more often memory related.

## Signature / Usage

To detect host errors on M2, M3, or M4 instances that run SAP workloads, configure log-based alerting policies (https://docs.cloud.google.com/logging/docs/alerting/log-based-alerts) with the predefined queries below. For the predefined Host Memory Alert policy of Google Cloud's Agent for SAP, the optional per-instance filter is:

```text
resource.labels.instance_id = "INSTANCE_ID"
```

### Protect SAP workloads from host errors

- Keep [automatic restart](https://docs.cloud.google.com/compute/docs/instances/host-maintenance-overview#autorestart) set on the Compute Engine instances. It is enabled by default and the source recommends that you do not turn it off.
- Deploy SAP HANA and SAP NetWeaver in a high availability (HA) configuration to protect from single-instance failures.
- Implement the SAP HANA HA/DR provider hooks (https://help.sap.com/docs/SAP_HANA_PLATFORM/6b94445c94ae495c83a19646e7c3fd56/1367c8fdefaa4808a7485b09815ae0f3.html) and enable SAP HANA Fast Restart to protect from termination of any SAP HANA process.
- On X4 memory-optimized bare metal machine types, the instance is restarted automatically on a healthy host as soon as an uncorrectable memory error is detected.
- For **Compute Engine Host Memory Alert** (`compute.instances.host_event_notify`) events on M2, M3, or M4:
  1. If the VM cannot handle the uncorrectable error, it restarts automatically (automatic restart policy). In an HA cluster the secondary node takes over; no further action is required.
  2. If the VM handles the error and does not crash: if the affected instance is the current primary in the HA cluster, initiate a manual failover to the secondary; stop the affected instance to release the affected virtual memory pages; then start it.
  3. If you cannot stop and start the VM, applications may keep running until they read the affected pages, which can take a number of hours; restart the VM at your earliest convenience.

## Options / Props

### Memory error types

| Type | Description |
| --- | --- |
| Correctable memory errors | Corrected by built-in hardware and software mechanisms such as ECC memory; no impact on the Compute Engine instance. |
| Uncorrectable memory errors | Cannot be corrected; rare, random, unpredictable. Access to the affected memory area signals the OS, which terminates the instance or passes a Machine check exception (MCE) to it. The application that reads the area terminates; the OS by default prevents the affected pages from being re-allocated. Termination of the application is unavoidable. |

### Predefined detection queries (M2, M3, M4)

| Query / filter name | Description |
| --- | --- |
| **Compute Engine Host Error** (`compute.instances.hostError`) | A hardware error occurred that required the instance to be terminated. See https://docs.cloud.google.com/compute/docs/logging/audit-logging#queries. |
| **Compute Engine Host Memory Alert** (`compute.instances.hostEventNotify`) | A hardware error associated with memory modules (permanent component failures, or transient events such as high energy particles or cosmic rays). For SAP workloads you can also import the predefined Host Memory Alert policy of Google Cloud's Agent for SAP. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/manage-host-errors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/create-metric-based-alerting (the optional per-instance log filter for the Host Memory Alert policy; it narrows a policy to one instance and is not the full detection query; the source page has no code of its own).
- Source inconsistency: the source writes the event as `compute.instances.hostEventNotify` in the table and `compute.instances.host_event_notify` in the protection list; both spellings are kept as written.
- Failover, stop and start of a production SAP HANA instance changes a production system; test the procedure in a non-production cluster first.
- Compute Engine live migration, machine types, and instance restart policies belong to the `gcp-compute` skill.
- Planning guides referenced: https://docs.cloud.google.com/sap/docs/sap-hana-ha-planning-guide and https://docs.cloud.google.com/sap/docs/netweaver-ha-planning-guide (other categories of this skill).

## Related

- [alerting-policies.md](./alerting-policies.md)
- [known-issues.md](./known-issues.md)
