---
source: https://firebase.google.com/docs/crashlytics/bigquery-export
---

# Export Crashlytics data to BigQuery

Daily batch export, optional streaming, and optional sessions data, for mobile apps only.

## Signature / Usage

Query the realtime table that streaming export creates. Snippet taken from https://firebase.google.com/docs/crashlytics/bigquery-run-queries

```sql
SELECT
  issue_id,
  COUNT(DISTINCT event_id) AS events
FROM
  `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID_REALTIME`
WHERE
  DATE(event_timestamp) = CURRENT_DATE()
GROUP BY
  issue_id
ORDER BY
  events DESC
LIMIT
  5;
```

## Options / Props

| Console action (Settings, Integrations, BigQuery card) | Effect |
| --- | --- |
| Link | Starts the export; choose the apps and the dataset location |
| Manage, Include sessions | Exports Firebase sessions data |
| Manage, Include streaming | Adds realtime tables; needs the Blaze plan and is not available in the BigQuery sandbox |
| Manage, unlink | Stops the export for a project, a product, or an app |

| | Batch table | Realtime table |
| --- | --- | --- |
| Export | Once a day; the first one can take up to 48 hours | Continuous; starts up to 1 hour after enabling |
| Backfill | Past 30 days, but not before the export was enabled | None |
| Partition expiration | No default given | 30 days by default |
| Suited to | Long-term analysis | Live dashboards and alerts |

## Notes

- Web apps cannot export directly to BigQuery. Use a linked dataset or a log sink; see [Export data](./export-data-to-cloud.md).
- Unlinking the whole Firebase project stops the BigQuery export of every Firebase product, and of Google Analytics. Unlink only Crashlytics or a single app if that is what you want.
- Exported data stays after unlinking and can still cost money; delete the dataset yourself.
- Mobile apps added later are linked automatically. The dataset location cannot be changed after creation; copy or recreate the dataset instead.
- Do not schedule jobs by the exact time of the daily sync; it can change.
- Sessions data needs Crashlytics SDK Apple 10.8.0, Android 18.6.0 (BoM 32.6.0), Flutter 3.4.5, or Unity 11.7.0.
- Empty realtime table: send at least two events and wait a few minutes; check the Blaze plan; disable and enable streaming again; check that `service-PROJECT_NUMBER@gcp-sa-crashlytics.iam.gserviceaccount.com` has the role Firebase Crashlytics Service Agent.
- The Spark plan works with the BigQuery sandbox. On Blaze, BigQuery pricing applies.
- Source: https://firebase.google.com/docs/crashlytics/bigquery-export (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Dataset schema](./bigquery-dataset-schema.md)
- [Example queries](./bigquery-run-queries.md)
- [Custom dashboards](./bigquery-custom-dashboards.md)
