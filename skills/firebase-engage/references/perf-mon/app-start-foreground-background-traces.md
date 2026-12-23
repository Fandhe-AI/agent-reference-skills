---
source: https://firebase.google.com/docs/perf-mon/app-start-foreground-background-traces
---

# App start, foreground, and background traces

Automatic duration traces of Apple and Android apps. Not available on web.

## Signature / Usage

Average app start time by country, from the BigQuery export. Snippet taken from https://firebase.google.com/docs/perf-mon/bigquery-export

```sql
SELECT AVG(trace_info.duration_us), country
FROM `TABLE_NAME`
WHERE _PARTITIONTIME > TIMESTAMP("YYYY-MM-DD")
AND event_type = "DURATION_TRACE"
AND event_name = "_app_start"
GROUP BY 2;
```

## Options / Props

| Trace name | Apple: starts | Apple: stops |
| --- | --- | --- |
| `_app_start` | The app loads its first object | First run loop after `UIApplicationDidBecomeActiveNotification` |
| `_app_in_foreground` | `UIApplicationDidBecomeActiveNotification` | `UIApplicationWillResignActiveNotification` |
| `_app_in_background` | `UIApplicationWillResignActiveNotification` | `UIApplicationDidBecomeActiveNotification` |

## Notes

- The traces only have the metric duration, and cannot have custom metrics or attributes. They are listed in the **Custom traces** subtab.
- Replace `TABLE_NAME` and the date before you run the query.
- Source: https://firebase.google.com/docs/perf-mon/app-start-foreground-background-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [BigQuery export](./bigquery-export.md)
- [Alerts](./alerts.md)
