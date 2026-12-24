---
source: https://firebase.google.com/docs/projects/cloud-logging-export
---

# Export Firebase data to Cloud Logging

Send logs of Firebase products to Cloud Logging to search them, build log-based metrics and dashboards, and set alerts.

## Signature / Usage

### Set up

Firebase console > **Settings** > **Integrations** > **Cloud Logging** > **Link**. The workflow shows the estimated data volume from the last 30 days.

### Query

In the [Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface), filter by the resource type. For Hosting web requests:

Adapted (not in the official docs): the resource type that the official [Hosting page](../hosting/web-request-logs-and-metrics.md) names, written as a query.

```text
resource.type="firebase_domain"
```

### Unlink

**Settings** > **Integrations** > **Cloud Logging** > **Manage**, then choose a product, or one backend, site, or app.

> [!CAUTION]
> The button at the bottom of the page unlinks the **whole project** and stops the export of all products except Cloud Functions.

## Options / Props

| Product | Setup | Can be stopped |
| --- | --- | --- |
| Crashlytics | Link | Yes |
| Hosting | Link | Yes |
| App Hosting | Automatic | Yes |
| Cloud Functions | Automatic | No |

## Notes

- New Crashlytics events appear within a few minutes; Hosting requests usually within 30 minutes.
- Unlinking stops new logs only. Exported logs stay until their retention ends and can still cost money. Logs that you routed to other services, such as BigQuery, follow the terms of those services.
- Logs are deleted after 30 days by default. You can set a [custom retention](https://docs.cloud.google.com/logging/docs/buckets#custom-retention).
- Cloud Logging has a no-cost monthly volume per project, shared by all products. To reduce the volume, use [exclusion filters](https://docs.cloud.google.com/logging/docs/routing/overview#exclusions).
- Entries can be delayed or dropped, so logs can differ from the usage in your bill.
- Source: https://firebase.google.com/docs/projects/cloud-logging-export (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Hosting web request logs](../hosting/web-request-logs-and-metrics.md)
- [App Hosting logs](../app-hosting/logging.md)
- [Write and view function logs](../functions/writing-and-viewing-logs.md)
- [Export to BigQuery](./bigquery-export.md)
