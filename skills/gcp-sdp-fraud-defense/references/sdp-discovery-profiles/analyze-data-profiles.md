---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles
---

# Analyze Data Profiles

If the discovery scan configuration saves data profiles to BigQuery, you can query them with SQL and visualize them in Data Studio, either with a premade report or your own. The table containing the exported profiles is the output table; a prefiltered `latest` view is created next to it.

## Signature / Usage

### Latest view name

```text
PROJECT_ID.DATASET_ID.OUTPUT_TABLE_latest_VERSION
```

The source's example: output table `table-profile` gives view `table-profile_latest_v1`, used as `myproject.mydataset.table-profile_latest_v1`.

### Columns with a high free-text score and other infoType matches

```sql
SELECT
  column_profile.table_full_resource,
  column_profile.COLUMN,
  other_matches.info_type.name,
  column_profile.profile_last_generated
FROM
   `TABLE_OR_VIEW`
  LEFT JOIN UNNEST(column_profile.other_matches) AS other_matches
WHERE
  column_profile.free_text_score = 1
  AND ( column_profile.column_info_type.info_type.name>""
    OR ARRAY_LENGTH(column_profile.other_matches)>0 )
```

### Tables containing a column of credit card numbers

```sql
SELECT
  column_profile.table_full_resource,
  column_profile.profile_last_generated
FROM
  `TABLE_OR_VIEW`
WHERE
  column_profile.column_info_type.info_type.name="CREDIT_CARD_NUMBER"
```

### Tables with credit card numbers, US Social Security numbers, and person names

```sql
SELECT
  table_full_resource,
  COUNT(*) AS count_findings
FROM (
  SELECT
    DISTINCT column_profile.table_full_resource,
    column_profile.column_info_type.info_type.name
  FROM
    `TABLE_OR_VIEW`
  WHERE
    column_profile.column_info_type.info_type.name IN ('PERSON_NAME',
      'CREDIT_CARD_NUMBER',
      'US_SOCIAL_SECURITY_NUMBER')
  ORDER BY
    column_profile.table_full_resource ) ot1
GROUP BY
  table_full_resource
  #increase this number to match the total distinct infoTypes that must be present
HAVING
  count_findings>=3
```

### View of sample findings from only the latest table data profiles

```sql
CREATE OR REPLACE VIEW
  `PROJECT_ID.DATASET_ID.VIEW_ID` AS
SELECT
  findings_table.*
FROM
  `FINDINGS_TABLE_PROJECT_ID.FINDINGS_TABLE_DATASET_ID.FINDINGS_TABLE_ID` AS findings_table
INNER JOIN
  `PROFILES_TABLE_PROJECT_ID.PROFILES_TABLE_DATASET_ID.PROFILES_TABLE_ID_latest_v1` AS profiles_table
ON
  findings_table.data_profile_resource_name = profiles_table.table_profile.name
  AND findings_table.timestamp.timestamp = profiles_table.table_profile.profile_last_generated.timestamp
;
```

### View of sample findings from only the latest file store data profiles

```sql
CREATE OR REPLACE VIEW
  `PROJECT_ID.DATASET_ID.VIEW_ID` AS
SELECT
  findings_table.*
FROM
  `FINDINGS_TABLE_PROJECT_ID.FINDINGS_TABLE_DATASET_ID.FINDINGS_TABLE_ID` AS findings_table
INNER JOIN
  `PROFILES_TABLE_PROJECT_ID.PROFILES_TABLE_DATASET_ID.PROFILES_TABLE_ID_latest_v1` AS profiles_table
ON
  findings_table.data_profile_resource_name = profiles_table.file_store_profile.name
  AND findings_table.timestamp.timestamp = profiles_table.file_store_profile.profile_last_generated.timestamp
;
```

### Premade Data Studio report (recommended version)

```text
https://lookerstudio.google.com/c/u/0/reporting/create?c.reportId=c9826374-e016-4c96-a495-7281328375c6&ds.connector=BIG_QUERY&ds.projectId=PROJECT_ID&ds.datasetId=DATASET_ID&ds.tableId=TABLE_OR_VIEW&ds.type=TABLE&ds.useFreshSchema=false
```

### Earlier version of the premade report

```text
https://lookerstudio.google.com/c/u/0/reporting/create?c.reportId=907a2b73-ffe4-40b2-b9a1-c2aa0bbd69fd&ds.connector=BIG_QUERY&ds.projectId=PROJECT_ID&ds.datasetId=DATASET_ID&ds.tableId=TABLE_OR_VIEW&ds.type=TABLE&ds.useFreshSchema=false
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Requires the **Save data profile copies to BigQuery** action in the discovery scan configuration.
- Output table or `latest` view: the `latest` view includes only the latest data profile snapshots and has the same schema as the output table (useful when assets have been reprofiled and you want the current state); the output table has all snapshots, including outdated ones, for example multiple column data profiles for the same column (useful for a historical view, such as whether your organization has ever stored a particular infoType).
- `TABLE_OR_VIEW` is the output table (for example `myproject.mydataset.table-profile`) or its `latest` view (for example `myproject.mydataset.table-profile_latest_v1`); in either case include the project ID and the dataset ID. In the report URL, `PROJECT_ID` and `DATASET_ID` are the project and dataset that contain the output table.
- Queries over file store (Cloud Storage bucket) profiles are on [analyze-data-profiles-file-stores.md](./analyze-data-profiles-file-stores.md).
- The output table uses `DataProfileBigQueryRowSchema`, which can change as Sensitive Data Protection adds features; make workflows tolerate unknown fields (for example by ignoring them).
- Sensitive Data Protection creates the `latest` view automatically in the same location as the output table. Do not edit or delete it, to avoid failures when loading data into Data Studio.
- Data Studio report: in the source's step-by-step example, add dimension `column_profile.column_info_type.info_type.name` or `file_store_profile.file_cluster_summaries.file_store_info_type_summaries.info_type.name` and metric **Record Count**. Accessing BigQuery through Data Studio incurs BigQuery usage costs.
- Premade report troubleshooting: if connected to the output table, confirm it is attached to an active discovery scan configuration; if connected to the `latest` view, confirm the view still exists, try changing it or connect to a copy. Otherwise contact Cloud Customer Care.
- By default the `latest` view of the sample findings table retains findings from an earlier profile when the new profile has none; the custom views above show only the latest profile per asset. The view's dataset and the referenced tables' datasets must be in the same location.
- The source's SQL uses `#` for an inline SQL comment in the third query; kept verbatim.
- Distance: BigQuery querying and Data Studio are not covered here (`gcp-bigquery` covers BigQuery).
- The source also shows Data Studio click-by-click steps and screenshots.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [analyze-data-profiles-file-stores.md](./analyze-data-profiles-file-stores.md)
- [data-profiles.md](./data-profiles.md)
- [profile-project.md](./profile-project.md)
- [manage-data-profiles.md](./manage-data-profiles.md)
- [sensitivity-risk-calculation.md](./sensitivity-risk-calculation.md)
