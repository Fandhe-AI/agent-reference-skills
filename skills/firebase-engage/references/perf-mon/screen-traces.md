---
source: https://firebase.google.com/docs/perf-mon/screen-traces
---

# Screen rendering traces

Slow and frozen frames for each screen of Apple and Android apps. Not available on web.

## Signature / Usage

Frozen frames by screen and radio type, from the BigQuery export. Snippet taken from https://firebase.google.com/docs/perf-mon/bigquery-export

```sql
SELECT
  AVG(trace_info.duration_us / 1000000) AS seconds_on_screen,
  AVG(trace_info.screen_info.frozen_frame_ratio) AS frozen_frame_ratio,
  event_name,
  radio_type
FROM `TABLE_NAME`
WHERE _PARTITIONTIME > TIMESTAMP("YYYY-MM-DD")
AND event_type = "SCREEN_TRACE"
GROUP BY event_name, radio_type
ORDER BY event_name, radio_type;
```

## Options / Props

| Metric | Percentage of screen instances in which |
| --- | --- |
| Slow rendering | More than 50% of the frames took longer than 16 ms |
| Frozen frames | More than 0.1% of the frames took longer than 700 ms |

## Notes

- The SDK assumes a refresh rate of 60 Hz. Lower rates report more slow frames, higher rates fewer.
- These traces cannot have custom metrics or attributes.
- On Apple platforms, a trace runs from `viewDidAppear:` to `viewDidDisappear:`; container view controllers are not included.
- Source: https://firebase.google.com/docs/perf-mon/screen-traces (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [BigQuery export](./bigquery-export.md)
