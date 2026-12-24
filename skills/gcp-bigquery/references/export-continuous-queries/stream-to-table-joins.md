---
source: https://docs.cloud.google.com/bigquery/docs/continuous-query-stream-to-table-joins
---

# Stream-to-table joins in continuous queries

A continuous query can (Preview) join live events against a slowly changing dimension table through the `SNAPSHOT` table-valued function, without lookup caches or query restarts. Each event joins the latest available snapshot at processing time; no time-range join predicate is needed.

## Signature / Usage

```sql
SNAPSHOT(
  TABLE TABLE_NAME,
  max_staleness => INTERVAL MAX_STALENESS_INTERVAL
)
```

Enrich a stream, keeping unmatched events with `NULL` columns:

```sql
INSERT INTO `my_project.analytics.enriched_watch_events` (
  event_time,
  user_id,
  video_id,
  user_tier,
  country)
SELECT
  events.event_time,
  events.user_id,
  events.video_id,
  profiles.subscription_tier AS user_tier,
  profiles.country
FROM APPENDS(TABLE `my_project.raw.watch_events`) AS events
LEFT OUTER JOIN
  SNAPSHOT(
    TABLE `my_project.dimensions.user_profiles`,
    max_staleness => INTERVAL 1 HOUR)
  AS profiles
  ON events.user_id = profiles.user_id;
```

## Options / Props

| Argument | Description |
| --- | --- |
| `TABLE_NAME` | Base BigQuery dimension table. Views, materialized views, subqueries, and Pub/Sub external tables aren't supported; Apache Iceberg managed tables are |
| `max_staleness` | Constant `INTERVAL` literal of at least five minutes, without year, month, or nanosecond components |

### Join rules

| Item | Rule |
| --- | --- |
| Sides | Stream on the left, `SNAPSHOT` table on the right |
| Supported | `INNER JOIN`, `LEFT OUTER JOIN` |
| Not supported | `RIGHT OUTER JOIN`, `FULL OUTER JOIN`, aggregations on the dimension table before the join, joins between multiple dimension tables |
| Allowed on the snapshot before the join | `EXISTS` / `NOT EXISTS` subqueries, `WHERE`, `SELECT`, `UNNEST` |

### Errors

| Error | Fix |
| --- | --- |
| `SNAPSHOT TVF is only supported over a base table. Received a non-table expression.` | Reference a base table inside the function; filter and project outside it |
| `max_staleness must be at least 5m` | Use `INTERVAL 5 MINUTE` or greater |
| `max_staleness with months precision is not allowed` / `... nanoseconds precision is not allowed` | Express the interval in days, hours, minutes, or seconds |
| `The left input to a stream-table join MUST be a stream` | Move the stream to the left side |
| `Stream-table joins only support INNER, LEFT OUTER, and LEFT SEMI/ANTI joins` | Rewrite as `INNER` or `LEFT OUTER JOIN` with the stream on the left |
| `Continuous query contains unsupported operations on the static table input of a stream-table join` | Only scan, filter, project, or unnest one `SNAPSHOT` table, or pre-materialize the aggregation |
| `Watermark lag increases periodically on a stream-to-table join` | Increase `max_staleness`, filter the snapshot input, or add reservation slots |

## Notes

- Preview: subject to the Pre-GA Offerings Terms. All continuous query limitations apply, and `SNAPSHOT` returns an error in a non-continuous query.
- BigQuery captures an initial snapshot before returning rows and refreshes it in the background within `max_staleness`; if a refresh is late and the limit is reached, incoming events are buffered until the new snapshot is ready.
- Dimension changes affect only later events. Incompatible schema changes, such as dropping a referenced column, cancel the query.
- Joins with change data capture tables don't include streamed row modifications that a background job hasn't applied yet.
- `SNAPSHOT` scans and state consume slots of the same `CONTINUOUS` reservation; longer intervals reduce slot use.
- The official join type list names only `INNER JOIN` and `LEFT OUTER JOIN` as supported, while one error message also mentions left semi and anti joins.
- The unsupported "joins between multiple dimension tables" are read here as joins among dimension tables before the stream join (an interpretation, not stated in the source), because the official "Filtered multi-table stream enrichment" example joins the stream to two `SNAPSHOT` tables (products and stores) one after the other.
- Source: https://docs.cloud.google.com/bigquery/docs/continuous-query-stream-to-table-joins (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [continuous-queries-introduction.md](./continuous-queries-introduction.md)
