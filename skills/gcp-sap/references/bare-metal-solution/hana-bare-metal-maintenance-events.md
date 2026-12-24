---
source: https://docs.cloud.google.com/sap/docs/manage-maintenance-events-for-bare-metal-instances
---

# Manage host maintenance events for bare metal instances running SAP HANA

How to manage and monitor host maintenance events for Compute Engine bare metal instances (X4 or X5 machine types) that run SAP HANA workloads. Unlike other Compute Engine machine types, X4 and X5 do not support live migration during maintenance events (https://docs.cloud.google.com/compute/docs/instances/live-migration-process), so Google must stop and update the underlying host servers, which makes the events disruptive to SAP HANA workloads.

## Signature / Usage

### View information about a maintenance event

For each event Google sends an advance notification: 60 days for a planned event and 28 days for an emergent event. All planned host maintenance events for bare metal instances are classified as `SCHEDULED`, and all emergent events as `UNSCHEDULED`. View an event by querying the instance with the Google Cloud CLI (`gcloud compute instances describe` shows `"maintenanceStatus": "PENDING"` while pending and `ONGOING` during maintenance), the REST API, the metadata server, or Cloud Logging; roles and permissions are in https://docs.cloud.google.com/compute/docs/instances/monitor-plan-host-maintenance-event . Filter for your instance with the `machineType` metadata field. In the Logs Explorer an entry looks like this:

```text
metadata: {
  canReschedule: true
  latestWindowStartTime: "2025-07-21T00:00:01Z"
  machineType: "x4-1920-32t-metal"
  maintenanceStatus: "PENDING"
  type: "SCHEDULED"
  windowEndTime: "2025-07-21T04:00:00Z"
  windowStartTime: "2025-07-21T00:00:00Z"
}
methodName: "compute.instances.upcomingMaintenance"
```

### Trigger a maintenance event

You can trigger a host maintenance event at any time before the advance notification period ends, by using the gcloud CLI or the REST API (https://docs.cloud.google.com/compute/docs/instances/trigger-host-maintenance-event). The source's customer-triggered example runs the `gcloud compute instances perform-maintenance` command.

- Don't trigger a host maintenance event with the gcloud CLI or REST API resources that stop and start instances: it doesn't guarantee that the instance restarts on an updated host, and the instance might fail to start if host capacity is temporarily unavailable.
- Before triggering an emergent maintenance, back up any data or configuration stored locally on the bare metal instance, because the instance is moved to a different, healthy host.

### Simulate a maintenance event

To observe the end-to-end process or test your integration and automation, simulate an event with the gcloud CLI or REST API (https://docs.cloud.google.com/compute/docs/instances/simulating-host-maintenance#test-terminate). On a bare metal instance the instance terminates and restarts, because the `onHostMaintenance` property of bare metal instances is `TERMINATE` (https://docs.cloud.google.com/compute/docs/instances/setting-vm-host-options#available_host_maintenance_properties).

### Verify completion

Query the instance with the gcloud CLI or REST API: the response no longer includes the `upcomingMaintenance` field. In Cloud Logging you see a message similar to:

```text
Maintenance window is completed for this instance. All maintenance notifications on the instance has been removed.
```

### Monitor maintenance events

- Set up a log-based alerting policy that searches for specific maintenance notifications and alerts through a notification channel; filter by `machineType`, for example `x4-960-16t-metal` or `x5-488-12t-metal` (https://docs.cloud.google.com/compute/docs/instances/monitor-plan-host-maintenance-event#alerts).
- Create a monitoring dashboard by importing the `maintenance-system-events.json` template from the `GoogleCloudPlatform/sapagent` repository (https://github.com/GoogleCloudPlatform/sapagent/tree/main/observability/dashboards); see https://docs.cloud.google.com/monitoring/dashboards/dashboard-templates#install-templates .

## Options / Props

### Types of host maintenance events

| Type | Notification | Description |
| --- | --- | --- |
| Planned maintenance | 60 days in advance | Scheduled activity (`SCHEDULED`) |
| Emergent maintenance (unplanned) | 28-day window to start it yourself | Needed for medium to high severity security, hardware or software issues with a high potential for outages; the instance is moved to a different, healthy host (`UNSCHEDULED`) |
| Critical maintenance (unplanned) | None | Critical security update or a host error (https://docs.cloud.google.com/compute/docs/instances/host-maintenance-overview#hosterror) that crashed the instance |

### Maintenance lifecycle

| Aspect | Behavior |
| --- | --- |
| Triggering | During the notification period you can trigger a planned or emergent event; otherwise Google triggers it on the planned start date at the planned start time or within a few minutes of it |
| Duration | Typically up to 2 hours; Google stops and restarts the instance if needed |
| Frequency | After a planned maintenance completes, the next planned maintenance notification comes at least 30 days later; emergent or unplanned maintenance can still occur in that period |
| Zonal isolation | Events respect zonal isolation: instances in different zones of a region do not see an event in the same time window |

### Examples in the source

| Sequence | Trigger | Days |
| --- | --- | --- |
| Customer-triggered planned event | Deploy on day 0; notified on day 36 (`PENDING`); the 60-day window runs between day 36 and 96; you trigger it on day 70 after a backup; Google powers down the instance (`ONGOING`, about 2 hours), restarts it if needed, and notifies about the next event at least 30 days later | 36 / 70 / 96 |
| Google-triggered planned event | Deploy on day 0; notified on day 45 (`PENDING`); Google triggers it on day 105 (the planned start date, `ONGOING`); the next event follows the same constraints | 45 / 105 |

## Notes

- For emergent events the same sequences apply with a 28-day notification period.
- Source: https://docs.cloud.google.com/sap/docs/manage-maintenance-events-for-bare-metal-instances (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Changed on 2026-11-19: "The advance notification period for emergent host maintenance events on Compute Engine X4 and X5 bare metal instances has increased from 14 days to 28 days." This is about Compute Engine X4 and X5 instances, not Bare Metal Solution servers.
- Source: https://docs.cloud.google.com/sap/docs/release-notes (November 19, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The previous version of the source (retrieved 2026-11-30) told X4 users to stop and start the instance to trigger maintenance; the current source says not to, for trigger purposes. The "no longer applicable" note below is about an instance that you stop and start during the notification period.
- Maintenance event no longer applicable: if an unplanned issue migrates the instance to a different, healthy host, or if you stop and start the instance during the notification period and it is provisioned on a host that runs the latest firmware, the previously notified event is automatically resolved, potentially saving downtime for your SAP HANA workload. In rare scenarios an event you were notified about can become inapplicable.
- The source also shows two diagrams of the customer-triggered and Google-triggered sequences.
- Triggering, stopping, or simulating a maintenance event restarts a production SAP HANA instance; plan failover and back up first, and test the simulation on a non-production instance.
- Compute Engine bare metal maintenance, `gcloud compute instances describe`, and instance stop and start belong to the `gcp-compute` skill; log-based alerts and dashboards belong to `gcp-observability`.

## Related

- [hana-bare-metal-backup-recovery.md](./hana-bare-metal-backup-recovery.md)
- [migrate-hana-to-bare-metal.md](./migrate-hana-to-bare-metal.md)
