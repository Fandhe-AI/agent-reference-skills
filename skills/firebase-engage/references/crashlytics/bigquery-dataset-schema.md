---
source: https://firebase.google.com/docs/crashlytics/bigquery-dataset-schema
---

# BigQuery dataset schema

Tables and columns of the `firebase_crashlytics` and `firebase_sessions` datasets for mobile apps.

## Signature / Usage

Read nested columns with dot notation. Snippet taken from https://firebase.google.com/docs/crashlytics/bigquery-run-queries

```sql
SELECT
  device.model,
COUNT(DISTINCT event_id) AS number_of_crashes
FROM
  `PROJECT_ID.firebase_crashlytics.PACKAGE_NAME_ANDROID`
WHERE
  event_timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 168 HOUR)
  AND event_timestamp < CURRENT_TIMESTAMP()
GROUP BY
  device.model
ORDER BY
  number_of_crashes DESC
LIMIT 10;
```

## Options / Props

### Crashlytics columns

| Column | Type | Description |
| --- | --- | --- |
| `event_id`, `event_timestamp` | STRING, TIMESTAMP | Unique ID and time of the event |
| `issue_id`, `variant_id` | STRING | Issue and, if any, its variant |
| `error_type` | STRING | `FATAL`, `NON_FATAL`, `ANR`, and so on |
| `is_fatal` | BOOLEAN | Deprecated; use `error_type` |
| `platform` | STRING | `IOS` or `ANDROID` |
| `bundle_identifier` | STRING | Bundle ID or package name |
| `application.build_version`, `.display_version` | STRING | App version |
| `crashlytics_sdk_versions` | STRING | SDK version that created the event |
| `installation_uuid` | STRING | Unique app and device installation |
| `firebase_session_id` | STRING | Firebase session of the event |
| `user.id` | STRING | Your user ID; `user.email` and `user.name` are deprecated |
| `custom_keys` | REPEATED RECORD | `key`, `value` (STRING) |
| `logs` | REPEATED RECORD | `message`, `timestamp` |
| `breadcrumbs` | REPEATED RECORD | `name`, `timestamp`, `params` (repeated `key`, `value`) |
| `device.architecture`, `.manufacturer`, `.model` | STRING | Device |
| `device_orientation`, `app_orientation` | STRING | `PORTRAIT`, `LANDSCAPE`, `FACE_UP`, `FACE_DOWN`, and so on |
| `memory.free`, `.used`, `storage.free`, `.used` | INT64 | Bytes |
| `operating_system.name`, `.display_version`, `.device_type`, `.modification_state`, `.type` | STRING | Operating system; `type` only for Apple apps |
| `process_state` | STRING | `BACKGROUND` or `FOREGROUND` |
| `blame_frame` | RECORD | Frame identified as the root cause |
| `exceptions` | REPEATED RECORD | Android only: `type`, `exception_message`, `title`, `subtitle`, `nested`, `blamed`, `frames` |
| `error` | REPEATED RECORD | Apple only, non-fatal errors: `code`, `queue_name`, `title`, `subtitle`, `blamed`, `frames` |
| `threads` | REPEATED RECORD | `thread_name`, `title`, `subtitle`, `crashed`, `blamed`, `crash_address`, `signal_name`, `signal_code`, `frames`; for Apple also `code`, `queue_name` |
| `unity_metadata.*` | STRING, INT64, BOOLEAN | Unity version, graphics device, processor, screen, memory |

Columns of `blame_frame` and of each `frames` record: `file`, `symbol`, `library`, `owner` (`DEVELOPER`, `VENDOR`, `RUNTIME`, `PLATFORM`, `SYSTEM`), `line`, `offset`, `address`, `blamed`.

### Sessions columns

| Column | Type | Description |
| --- | --- | --- |
| `instance_id` | STRING | Firebase installation ID |
| `session_id`, `first_session_id` | STRING | This session, and the first one since the cold start |
| `session_index` | INTEGER | Order since the cold start, from 0 |
| `event_type` | STRING | For example `SESSION_START` |
| `event_timestamp`, `received_timestamp` | TIMESTAMP | Time on the device and on the server |
| `performance_data_collection_enabled`, `crashlytics_data_collection_enabled` | BOOLEAN | Collection state of the SDKs |
| `application`, `device`, `operating_system` | RECORD | As above; `device.manufacturer` is `NULL` for Apple |

## Notes

- One table per app: identifier with underscores plus `_IOS` or `_ANDROID`, for example `com_google_test_ANDROID`. Streaming adds a table with the suffix `_REALTIME` and the same columns.
- Each row is one event; crashes, non-fatal errors, and ANRs have the same columns.
- Nested exceptions are in reverse order: the last record is the first exception thrown.
- Web apps are not exported to these datasets; see [Cloud Logging schema](./cloud-logging-schema.md).
- The official description of `modification_state` says that a rooted app is `UNMODIFIED`. That contradicts the purpose of the field, so check real data before you rely on it.
- Source: https://firebase.google.com/docs/crashlytics/bigquery-dataset-schema (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Example queries](./bigquery-run-queries.md)
- [Export to BigQuery](./bigquery-export.md)
