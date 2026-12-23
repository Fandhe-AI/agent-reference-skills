---
source: https://firebase.google.com/docs/crashlytics/cloud-logging-custom-dashboards
---

# Dashboards from Cloud Logging data

Show log-based metrics of Crashlytics on a dashboard in Cloud Logging or Cloud Monitoring.

## Signature / Usage

Filter for a metric that you can chart, here the errors of web apps. Snippet taken from https://firebase.google.com/docs/crashlytics/cloud-logging-custom-alerts

```text
logName="projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents"
severity=ERROR
```

## Options / Props

| Step | Action in the Google Cloud console |
| --- | --- |
| 1 | Create a log-based metric with the filter |
| 2 | Logging, Dashboards, Create custom dashboard |
| 3 | Add widget; select the metric, the aggregation, and the display options |
| 4 | Save the chart and the dashboard |

| Tool | Use |
| --- | --- |
| Metrics Explorer | Temporary charts; can be saved to a dashboard |
| Cloud Monitoring dashboards | Permanent, long-term monitoring |

## Notes

- Cloud Logging has no predefined dashboard for Crashlytics.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-custom-dashboards (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Filters and log-based metrics](./cloud-logging-filtering-and-log-based-metrics.md)
- [Custom alerts](./cloud-logging-custom-alerts.md)
