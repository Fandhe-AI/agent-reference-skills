---
source: https://firebase.google.com/docs/crashlytics/bigquery-custom-dashboards
---

# Dashboards with Data Studio

Build a dashboard from the exported BigQuery tables with the Crashlytics template of Data Studio (formerly Looker Studio).

## Signature / Usage

Data for a chart of events per day. Snippet taken from https://firebase.google.com/docs/crashlytics/bigquery-run-queries

```sql
SELECT
  COUNT(DISTINCT event_id) AS number_of_crashes,
  FORMAT_TIMESTAMP("%F", event_timestamp) AS date_of_crashes
FROM
 `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
GROUP BY
  date_of_crashes
ORDER BY
  date_of_crashes DESC
LIMIT 30;
```

## Options / Props

| Step | Action |
| --- | --- |
| 1 | Open the [Crashlytics dashboard template](https://datastudio.google.com/c/reporting/10TMAKxL0ZxcNGTLDQy1LAF5V7uNDYxRC/page/1xZU/preview) and click Use Template |
| 2 | New Data Source: Create New Data Source, then select the BigQuery card |
| 3 | Select My Projects, your project, `firebase_crashlytics`, and the batch or realtime table |
| 4 | Configuration: set Crashlytics Template level to Default |
| 5 | Click Connect, Add to Report, and Create Report |

## Notes

- The Realtime trends page of the template needs streaming export.
- Datasets linked before December 6, 2018 are named `crashlytics`.
- Web apps: use [Cloud Logging dashboards](./cloud-logging-custom-dashboards.md) or a linked BigQuery dataset; the template expects the schema of the direct export.
- Source: https://firebase.google.com/docs/crashlytics/bigquery-custom-dashboards (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Export to BigQuery](./bigquery-export.md)
- [Example queries](./bigquery-run-queries.md)
