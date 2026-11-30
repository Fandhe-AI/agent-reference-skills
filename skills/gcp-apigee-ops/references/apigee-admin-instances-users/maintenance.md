---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/maintenance-windows
---

# Apigee maintenance and instance maintenance windows

This page applies to Apigee, but not to Apigee hybrid (Apigee Edge is documented separately). Apigee routinely performs maintenance (features, performance, security patches), usually seamlessly. You configure a maintenance window and an order of update per instance, and optionally opt in to email notifications.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

### Set a preferred maintenance window

Requires the Apigee Organization Admin role (`roles/apigee.admin`) or a role that includes the `apigee.instances.update` permission. `startTime` is configured in UTC.

```bash
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"
curl -X PATCH \
  -H "$AUTH" \
  -H "Content-Type: application/json" \
  -d '{
    "maintenanceUpdatePolicy": {
      "maintenanceWindows": [
        {
          "day": "SUNDAY",
          "startTime": {
            "hours": 23
          }
        }
      ],
      "maintenanceChannel": "WEEK1"
    }
  }' \
  "https://apigee.googleapis.com/v1/organizations/ORGANIZATION_ID/instances/INSTANCE_ID?updateMask=maintenanceUpdatePolicy.maintenanceWindows,maintenanceUpdatePolicy.maintenanceChannel"
```

### Find maintenance settings and schedule

Requires a role that includes the `apigee.instances.get` permission. Check the `maintenanceUpdatePolicy` and `scheduledMaintenance` fields.

```bash
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"
curl -H "$AUTH" \
  "https://apigee.googleapis.com/v1/organizations/ORGANIZATION_ID/instances/INSTANCE_ID"
```

Example output:

```text
{
  ...
  "scheduledMaintenance": {
    "startTime": "2025-01-28T23:00:00Z"
  },
  "maintenanceUpdatePolicy": {
    "maintenanceWindows": [
      {
        "day": "SUNDAY",
        "startTime": {
          "hours": 23
        }
      }
    ],
    "maintenanceChannel": "WEEK1"
  }
}
```

### Clear maintenance settings

Requires `roles/apigee.admin` or a role with `apigee.instances.update`.

```bash
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"
curl -X PATCH \
  -H "$AUTH" \
  -H "Content-Type: application/json" \
  -d '{
    "maintenanceUpdatePolicy": null
  }' \
  "https://apigee.googleapis.com/v1/organizations/ORGANIZATION_ID/instances/INSTANCE_ID?updateMask=maintenanceUpdatePolicy"
```

### Opt in to notifications

In the Google Cloud console, go to **User preferences > Communication**, and in the row for **Apigee, Maintenance window** turn **Email** on. Set a maintenance window first; each user who needs notifications must opt in separately.

## Options / Props

| Item | Description |
|---|---|
| `maintenanceWindows` | One window per instance (requests with more than one are rejected); updating overwrites the previous window. Keep at least 12 hours between windows of instances in the same organization. |
| `day`, `startTime.hours` | Day of the week and hour (UTC) at which maintenance is scheduled to start. |
| `maintenanceChannel` | Order of update: `WEEK1` or `WEEK2`. Week 2 instances are updated one week after Week 1 instances with the same window in the same region. |
| Notification lead time | At least 1 week (Week 1) or 2 weeks (Week 2) before maintenance. |
| Notification prerequisites | Set a window, opt in, and do both at least 7 days (Week 1) or 14 days (Week 2) before the event. |
| Notification email | Title "Upcoming maintenance for your Apigee resource [your-resource-name]"; sent to your Google account address only; one notification per resource for all resources with windows in the project. |
| Impact | Cannot create new instances, attach an environment to an instance, create an endpoint attachment, or do certain scaling activity during maintenance. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- "Week 1" / "Week 2" are rollout phases and notification lead times, not the first or second calendar week of the month.
- Maintenance typically takes several hours; without a configured window maintenance can begin at any time. Apigee makes a best effort to respect windows but may update outside them for compatibility and security, possibly without advance notice.
- Changes to or clearing of settings after maintenance is scheduled do not cancel or postpone the pending event. Customer-defined freeze or exclusion windows are not supported.
- Best practice from the source: set windows on production instances and leave non-production instances without windows, so they are updated first and the notification serves as a prompt to test. Its example: production Week 2 on Sundays from 12:00AM UTC, staging Week 1, development none. If maintenance on one resource fails, a Week 2 resource may receive it while the Week 1 resource stays on the previous release.
- Apigee does not roll out every runtime version to instances with windows; announcements are in the Apigee Release Notes.
- The source also shows the Console steps for opting in; maintenance logs are covered by a separate page (`view-maintenance-logs`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/maintenance-windows and https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/maintenance (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [instances.md](./instances.md)
- [multi-region.md](./multi-region.md)
