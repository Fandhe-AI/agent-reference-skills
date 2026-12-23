---
source: https://firebase.google.com/docs/crashlytics/bigquery-run-queries
---

# BigQuery example queries

SQL for the exported Crashlytics and sessions data of a mobile app. For an Apple app, use the bundle ID and `IOS` in the table name.

## Signature / Usage

### Crash-free users per day for one version

Adapted (not in the official docs): each table is aggregated by day before the join.

```sql
WITH all_users AS (
  SELECT
    DATE(event_timestamp) AS event_date,
    COUNT(DISTINCT instance_id) AS users
  FROM
    `PROJECT_ID.firebase_sessions.PACKAGE_NAME_ANDROID`
  WHERE
    application.display_version = "APP_VERSION"
  GROUP BY
    event_date
),
crashed_users AS (
  SELECT
    DATE(event_timestamp) AS event_date,
    COUNT(DISTINCT installation_uuid) AS users
  FROM
    `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
  WHERE
    error_type = "FATAL"
    AND application.display_version = "APP_VERSION"
  GROUP BY
    event_date
)
SELECT
  event_date,
  1 - COALESCE(crashed_users.users, 0) / all_users.users AS CFU
FROM
  all_users
LEFT JOIN
  crashed_users
USING
  (event_date)
ORDER BY
  event_date
```

For crash-free sessions, count `session_id` in the sessions table and `firebase_session_id` in the Crashlytics table.

### Events per day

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

### Most frequent issues of the past week

```sql
SELECT
  DISTINCT issue_id,
  COUNT(DISTINCT event_id) AS number_of_crashes,
  COUNT(DISTINCT installation_uuid) AS number_of_impacted_user,
  blame_frame.file,
  blame_frame.line
FROM
  `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
WHERE
  event_timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(),INTERVAL 168 HOUR)
  AND event_timestamp < CURRENT_TIMESTAMP()
GROUP BY
  issue_id,
  blame_frame.file,
  blame_frame.line
ORDER BY
  number_of_crashes DESC
LIMIT 10;
```

### Filter by custom key

Adapted (not in the official docs): `CROSS JOIN` is added before `UNNEST`; the official query has a syntax error there.

```sql
SELECT
  COUNT(DISTINCT event_id) AS num_of_crashes,
  value
FROM
  `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
CROSS JOIN
  UNNEST(custom_keys)
WHERE
  key = "current_level"
GROUP BY
  key,
  value
ORDER BY
  num_of_crashes DESC
```

### Users who had a specific issue

```sql
SELECT user.id as user_id
FROM
  `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
WHERE
  issue_id = "ISSUE_ID"
  AND application.display_version = "APP_VERSION"
  AND user.id != ""
ORDER BY
  user.id;
```

### Affected users by country, with Google Analytics data

Adapted (not in the official docs): `c.user.id` is removed from `GROUP BY`; with it, every count is 1.

```sql
SELECT c.issue_id, a.geo.country, COUNT(DISTINCT c.user.id) as num_users_impacted
FROM `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID` c
INNER JOIN  `PROJECT_ID.analytics_TABLE_NAME.events_*` a on c.user.id = a.user_id
WHERE
  c.issue_id = "ISSUE_ID"
  AND a._TABLE_SUFFIX BETWEEN '20190101'
  AND '20200101'
GROUP BY
  c.issue_id,
  a.geo.country
```

### Top issues since a date, batch and realtime tables combined

```sql
SELECT
  issue_id,
  COUNT(DISTINCT event_id) AS events
FROM (
  SELECT
    issue_id,
    event_id,
    event_timestamp
  FROM
    `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID_REALTIME`
  UNION ALL
  SELECT
    issue_id,
    event_id,
    event_timestamp
  FROM
    `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`)
WHERE
  event_timestamp >= PARSE_TIMESTAMP("%Y_%m_%d", "YYYY_MM_DD")
GROUP BY
  issue_id
ORDER BY
  events DESC
LIMIT
  5;
```

## Options / Props

| Placeholder | Value |
| --- | --- |
| `PACKAGE_NAME_ANDROID` | Package name with underscores instead of periods, plus the platform, such as `com_google_test_ANDROID` |
| `APP_VERSION` | `application.display_version` |
| `YYYY_MM_DD` | Start date, such as `2026_12_01` |
| `analytics_TABLE_NAME` | Your Google Analytics dataset |

## Notes

- Web apps have no `firebase_crashlytics` dataset. Run SQL in Log Analytics or on a linked dataset, with the [web log schema](./cloud-logging-schema.md).
- The tables contain crashes, non-fatal errors, and ANRs. Add `error_type = "FATAL"` to count only crashes; the official "crashes" queries do not do this.
- Tables ending in `_REALTIME` need streaming export. `event_id` identifies an event, so `COUNT(DISTINCT event_id)` removes duplicates between the tables.
- The country query needs the same user ID in the Analytics and the Crashlytics SDK. A user with events in several countries counts in each of them.
- Official example corrections: the crash-free queries filter the joined Crashlytics columns in `WHERE`, which removes days without crashes despite the `LEFT JOIN`, and the sessions query uses `_PARTITIONTIME` without a table alias in a join of two tables.
- `is_fatal` is deprecated; use `error_type`.
- BigQuery charges for queried data. Filter by time where possible.
- The adapted queries were checked against the dataset schema but not run.
- Source: https://firebase.google.com/docs/crashlytics/bigquery-run-queries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Dataset schema](./bigquery-dataset-schema.md)
- [Export to BigQuery](./bigquery-export.md)
- [Crash-free metrics](./crash-free-metrics.md)
