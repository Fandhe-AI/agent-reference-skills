---
source: https://docs.cloud.google.com/netapp/volumes/docs/monitor/maintenance-events
---

# Monitor and plan for maintenance events

NetApp Volumes reports planned maintenance of storage pools through Unified Maintenance (Cloud Hub and Cloud Logging) for the Flex Unified, Flex File, Standard, Premium and Extreme service levels. Unplanned incidents appear in Personalized Service Health.

## Signature / Usage

Logs Explorer filter for maintenance events of storage pools:

```text
log_id("maintenance.googleapis.com/maintenance_events") AND
jsonPayload.resource.type="netapp.googleapis.com/StoragePool"
```

Filter by state:

```text
log_id("maintenance.googleapis.com/maintenance_events") AND
jsonPayload.resource.type="netapp.googleapis.com/StoragePool" AND
jsonPayload.state="STATE"
```

## Options / Props

| `STATE` | Meaning |
|---|---|
| `SCHEDULED` | Maintenance is scheduled for a future window |
| `RUNNING` | Maintenance is in progress |
| `SUCCEEDED` | Maintenance is complete |
| `CANCELLED` | Maintenance is canceled |

| Where | What it shows |
|---|---|
| Cloud Hub **Maintenance** page | Scheduled and ongoing events, and completed or canceled events of the past 30 days (**Maintenance history**), with affected pools, locations and progress |
| Cloud Logging | Event logs that Unified Maintenance writes automatically; use them for alerts (email, Pub/Sub, PagerDuty, Slack, SMS, webhooks) |
| NetApp Volumes maintenance Google group | Email notifications, only through December 31, 2026 |
| Personalized Service Health | Active and past unplanned service incidents |

### Reschedule a planned window

To change a scheduled disruptive maintenance window, open a Cloud Customer Care case at least five business days before the scheduled start. Include: request type `RESCHEDULE`, consumer project ID and region, storage pool ID, maintenance name (Cloud Hub, or `jsonPayload.maintenance.maintenanceName` in the logs), current and requested start and end times in UTC, and the business justification. Certain routine or mandatory region-wide infrastructure updates might not be eligible.

## Notes

- After December 31, 2026, NetApp Volumes no longer sends email to the Google group, and Unified Maintenance is the only source of planned maintenance notifications (release notes, November 23, 2026). Set up alerts in Cloud Logging before then.
- Not every maintenance event or incident puts a pool in the `DEGRADED` state. Pool states and I/O pauses are in [storage-pools-overview.md](./storage-pools-overview.md).
- Alert setup: https://docs.cloud.google.com/unified-maintenance/docs/configure-alerts-and-notifications. Log fields: https://docs.cloud.google.com/unified-maintenance/docs/log-schema.
- Source: https://docs.cloud.google.com/netapp/volumes/docs/monitor/maintenance-events (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/netapp/volumes/docs/release-notes (November 23, 2026 entries; retrieved 2026-12-24)

## Related

- [storage-pools-overview.md](./storage-pools-overview.md)
- [service-levels.md](./service-levels.md)
- [overview.md](./overview.md)
