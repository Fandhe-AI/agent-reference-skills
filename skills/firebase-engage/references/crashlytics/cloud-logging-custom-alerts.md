---
source: https://firebase.google.com/docs/crashlytics/cloud-logging-custom-alerts
---

# Custom alerts with Cloud Monitoring

Alert on error spikes of web apps or on the crash-free rate of mobile apps, and send the alert to any notification channel.

## Signature / Usage

Web, filter for a counter metric such as `web_crashlytics_errors`:

```text
logName="projects/PROJECT_ID/logs/firebasetelemetry.googleapis.com%2Fevents"
severity=ERROR
```

Mobile, PromQL condition for a crash-free rate below 70%:

```text
1 - (sum by (project_id) (rate({__name__="logging.googleapis.com/user/firebase/crashlytics_events", errorType="FATAL"}[5m])) /
sum by (project_id) (rate({__name__="logging.googleapis.com/user/firebase/session_events", eventType="SESSION_START"}[5m]))
) < 0.7
```

## Options / Props

| Alert type | Where to create it |
| --- | --- |
| Log-based | Logs Explorer: run a query, then Add alert |
| SQL-based | Log Analytics: run a query, then Add alert |
| Metric threshold | Policy configuration tool, Builder |
| PromQL | Policy configuration tool, PromQL |

| Step for web error spikes | Setting |
| --- | --- |
| 1. Logging, Log-based Metrics, Create Metric | Type Counter, the filter above |
| 2. Actions menu of the metric, Create alert from metric | Rolling window, for example 5 min; function `rate` or `count` |
| 3. Condition | Above threshold, with your value |
| 4. Notification channels | Email, Slack, PagerDuty, or webhooks |

## Notes

- Prerequisites: Blaze plan, logs in Cloud Logging (automatic for web apps), and notification channels in Cloud Monitoring. Alerting policies can cost money.
- The PromQL example needs the two metrics from [Filters and log-based metrics](./cloud-logging-filtering-and-log-based-metrics.md), with their labels, and exported sessions data. Web apps have no sessions data of this kind, so use the error count.
- The threshold `0.7` is only an example; many apps need a much higher value.
- With few sessions in 5 minutes, a single crash can trigger the alert. Use a longer window for apps with little traffic.
- Source: https://firebase.google.com/docs/crashlytics/cloud-logging-custom-alerts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Alerts](./alerts.md)
- [Advanced alerts](./alerts-advanced.md)
- [Custom dashboards](./cloud-logging-custom-dashboards.md)
