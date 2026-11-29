---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/querying-findings
---

# Query findings exported to BigQuery

Example queries for analyzing Sensitive Data Protection findings that an inspection job or job trigger saved to BigQuery (new or existing table). Columns are based on the attributes of the `Finding` object.

## Signature / Usage

Replace `PROJECT_ID` (project identifier), `DATASET` (BigQuery dataset name) and `TABLE_ID` (table ID) in each query.

### Count of each infoType

```sql
SELECT info_type.name,
COUNT(info_type.name) AS count
FROM `PROJECT_ID.DATASET.TABLE_ID`
GROUP BY info_type.name
ORDER BY count DESC;
```

```bash
bq query --use_legacy_sql=false ' SELECT info_type.name,
COUNT(info_type.name) AS count
FROM `PROJECT_ID.DATASET.TABLE_ID`
GROUP BY info_type.name ORDER BY count DESC;'
```

### Count of each infoType by day

```sql
SELECT info_type.name, cast(TIMESTAMP_SECONDS(create_time.seconds) as date) as day,
COUNT(locations.container_name) AS count
FROM `PROJECT_ID.DATASET.TABLE_ID`,
UNNEST(location.content_locations) AS locations
GROUP BY info_type.name, day
ORDER BY count DESC;
```

### Count of each infoType in each container

```sql
SELECT info_type.name, locations.container_name,
COUNT(locations.container_name) AS count
FROM `PROJECT_ID.DATASET.TABLE_ID`,
UNNEST(location.content_locations) AS locations
GROUP BY locations.container_name, info_type.name
ORDER BY count DESC;
```

### Finding types found for each column of a table

Groups findings by column name for BigQuery inspection jobs, to identify likely types for a column. Adjust the `WHERE` and `HAVING` clauses, for example to limit to one job run or one table.

```sql
SELECT
  table_counts.field_name,
  STRING_AGG( CONCAT(" ",table_counts.name," [count: ",CAST(table_counts.count_total AS String),"]")
  ORDER BY
    table_counts.count_total DESC) AS infoTypes
FROM (
  SELECT
    locations.record_location.field_id.name AS field_name,
    info_type.name,
    COUNT(*) AS count_total
  FROM
    `PROJECT_ID.DATASET.TABLE_ID`,
    UNNEST(location.content_locations) AS locations
  WHERE
    (likelihood = 'LIKELY'
      OR likelihood = 'VERY_LIKELY'
      OR likelihood = 'POSSIBLE')
  GROUP BY
    locations.record_location.field_id.name,
    info_type.name
  HAVING
    count_total>200 ) AS table_counts
GROUP BY
  table_counts.field_name
ORDER BY
  table_counts.field_name
```

## Options / Props

### Sample result of the per-column query

| field_name | infoTypes |
|---|---|
| `field1` | `CUSTOM_USER_US [count: 7004]`, `CUSTOM_USER_EU [count: 2996]` |
| `field2` | `US_VEHICLE_IDENTIFICATION_NUMBER [count: 9597]` |
| `field3` | `EMAIL_ADDRESS [count: 10000]` |
| `field4` | `IP_ADDRESS [count: 10000]` |
| `field5` | `PHONE_NUMBER [count: 7815]` |
| `field6` | `US_SOCIAL_SECURITY_NUMBER [count: 10000]` |
| `field7` | `CREDIT_CARD_NUMBER [count: 10000]` |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Link findings back to rows: when configuring inspection of a BigQuery table, set the columns that uniquely identify each row (the columns that serve the purpose of a primary key) in the **Identifying fields (comma separated)** field of the Google Cloud console, or in the `identifyingFields` property (`InspectJobConfig` BigQueryOptions) of the DLP API. Each exported finding then contains the values of those columns in `location.content_locations.record_location.record_key.id_values`.
- The `rowIndex` property is not intended for use in BigQuery inspection jobs.
- The queries can also be used in a visualization tool such as Data Studio. They are provided to help you get started.
- The source also shows `bq query` command-line forms of the other three queries (omitted). BigQuery itself is documented in `gcp-bigquery`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/querying-findings (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-actions.md](./concepts-actions.md)
- [concepts-job-triggers.md](./concepts-job-triggers.md)
