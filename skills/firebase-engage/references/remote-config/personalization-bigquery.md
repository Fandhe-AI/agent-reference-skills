---
source: https://firebase.google.com/docs/remote-config/personalization/bigquery
---

# Personalization data in BigQuery

Query the `personalization_assignment` Analytics events that are logged when a user gets a personalized value.

## Signature / Usage

Complete events of one date shard:

```sql
# Select all personalization_assignment events
SELECT *
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

Expanded personalization parameters.

Adapted (not in the official docs): the dataset placeholder is the property ID, as in the first query, and optional trailing commas are removed.

```sql
# Expand nested personalization parameters
SELECT
 timestamp_micros(event_timestamp) AS event_time,
 user_pseudo_id,
 (
   SELECT event_params.value.string_value
   FROM UNNEST(event_params) event_params
   WHERE event_params.key = 'group'
 ) AS personalization_group,
 (
   SELECT event_params.value.string_value
   FROM UNNEST(event_params) event_params
   WHERE event_params.key = 'personalization_id'
 ) AS personalization_id,
 (
   SELECT event_params.value.string_value
   FROM UNNEST(event_params) event_params
   WHERE event_params.key = 'arm_key'
 ) AS arm_key,
 (
   SELECT event_params.value.string_value
   FROM UNNEST(event_params) event_params
   WHERE event_params.key = 'arm_value'
 ) AS arm_value,
 (
   SELECT event_params.value.int_value
   FROM UNNEST(event_params) event_params
   WHERE event_params.key = 'ga_session_id'
 ) AS ga_session_id
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

## Options / Props

| `event_params` key | Type | Description |
| --- | --- | --- |
| `personalization_id` | STRING | UUID of the personalization |
| `group` | STRING | `P13N` (personalized) or `BASELINE` |
| `arm_index` | INTEGER | Assigned alternative, 0 to 4 |
| `arm_key` | STRING | Parameter name |
| `arm_value` | STRING | Assigned value |
| `engaged_session_event` | INTEGER | Number of sessions the user is engaged in |
| `firebase_event_origin` | STRING | Always `fp` for these events |
| `firebase_screen_class` | STRING | Class name of the active screen |
| `firebase_screen_id` | INTEGER | ID of the active screen |
| `first_open_time` | STRING | First open, UTC milliseconds |
| `ga_session_id` | INTEGER | Session ID, for joining with other events |
| `ga_session_number` | INTEGER | Session number |

## Notes

- Enable the export in the Firebase console: Settings, Integrations, BigQuery card, Link (or Manage), then the Google Analytics toggle. No separate Remote Config export is needed. Tables can take up to a day to appear.
- The Spark plan can use the BigQuery sandbox, within its limits.
- Without streaming export, the data is updated once a day, so the console can be more current.
- `events_*` queries all daily tables. It is not recommended for large data sets; on a non-clustered table, a `LIMIT` clause does not reduce compute costs ([BigQuery cost control](https://docs.cloud.google.com/bigquery/docs/best-practices-costs)).
- Use `user_pseudo_id` to tell users apart.
- Source: https://firebase.google.com/docs/remote-config/personalization/bigquery (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Personalization](./personalization.md)
- [About personalization](./personalization-about.md)
