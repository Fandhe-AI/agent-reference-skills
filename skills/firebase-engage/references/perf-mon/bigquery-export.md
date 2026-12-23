---
source: https://firebase.google.com/docs/perf-mon/bigquery-export
---

# BigQuery export

Export performance events of Apple and Android apps to BigQuery. Web apps are not supported.

## Signature / Usage

Match the numbers of the console, which uses Los Angeles time.

Adapted (not in the official docs): the date format is `%Y-%m-%d` instead of `%Y%m%d`, so that it fits the `YYYY-MM-DD` placeholder.

```sql
SELECT
  DATE(event_timestamp, 'America/Los_Angeles') AS daily_date,
  APPROX_QUANTILES(trace_info.duration_us, 100)[OFFSET(90)] / 1000000 AS p90_seconds,
FROM `TABLE_NAME`
WHERE
  DATE(event_timestamp, 'America/Los_Angeles')
    >= DATE_SUB( PARSE_DATE('%Y-%m-%d', 'YYYY-MM-DD'), INTERVAL 7 DAY)
  AND DATE(event_timestamp, 'America/Los_Angeles')
    <= PARSE_DATE('%Y-%m-%d', 'YYYY-MM-DD')
  AND event_name = '_app_start'
GROUP BY 1
ORDER BY 1 DESC;
```

Cache hit rate from a custom metric and a custom attribute:

```sql
SELECT AVG(trace_info.metric_info.metric_value) AS cache_hit_rate
FROM `TABLE_NAME`
WHERE _PARTITIONTIME > TIMESTAMP("YYYY-MM-DD")
AND event_type = "TRACE_METRIC"
AND event_name = "cache-hit"
AND parent_trace_name = "loadFromDisk"
AND STRUCT("file-extension", "png") IN UNNEST(custom_attributes);
```

Requests by hour of the day (UTC):

```sql
SELECT
  count(1) AS hourly_count,
  EXTRACT(HOUR FROM event_timestamp) AS hour_of_day
FROM `TABLE_NAME`
WHERE _PARTITIONTIME > TIMESTAMP("YYYY-MM-DD")
AND event_type = "NETWORK_REQUEST"
AND country = "US"
GROUP BY 2 ORDER BY 2;
```

## Options / Props

| `event_type` | `event_name` | Details in |
| --- | --- | --- |
| `DURATION_TRACE` | Trace name | `trace_info` |
| `TRACE_METRIC` | Metric name; the trace is in `parent_trace_name` | `trace_info.metric_info.metric_value` |
| `SCREEN_TRACE` | `_st_` and the screen name | `trace_info.screen_info` |
| `NETWORK_REQUEST` | URL pattern | `network_info` |

| Columns of every event | Type |
| --- | --- |
| `event_timestamp` | timestamp |
| `app_display_version`, `app_build_version`, `os_version`, `device_name`, `country`, `carrier`, `radio_type` | string |
| `custom_attributes` | array of `key`, `value` |

| Detail column | Meaning |
| --- | --- |
| `trace_info.duration_us` | Duration in microseconds |
| `trace_info.screen_info.slow_frame_ratio`, `.frozen_frame_ratio` | Between 0 and 1 |
| `network_info.response_code`, `.response_mime_type`, `.request_http_method` | Response and request |
| `network_info.request_payload_bytes`, `.response_payload_bytes` | Bytes |
| `network_info.request_completed_time_us`, `.response_initiated_time_us`, `.response_completed_time_us` | Microseconds after `event_timestamp` |

## Notes

- Link the project under **Integrations > BigQuery**. The first export can take 48 hours; afterwards the data of a day arrives 12 to 24 hours after its end (Pacific Time). Backfills go back 30 days at most.
- All apps of the project, including later ones, are linked by default. The location of an existing dataset cannot be changed, but the dataset can be copied to, or recreated in, another location.
- The attribute name `file-extension` in the official example breaks the [naming rules](./attributes.md), which allow only letters and `_`. Use your own attribute name.
- The export is free of charge, but BigQuery storage and queries beyond the no-cost limits are not. Keep the `_PARTITIONTIME` filter to limit the scanned data.
- The queries were not run.
- Source: https://firebase.google.com/docs/perf-mon/bigquery-export (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [App start traces](./app-start-foreground-background-traces.md)
- [Screen rendering traces](./screen-traces.md)
