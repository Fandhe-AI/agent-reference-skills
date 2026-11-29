---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles
---

# Analyze File Store Data Profiles

Example SQL queries over exported file store data profiles (Cloud Storage buckets) in the output table or its `latest` view. The output table, the `latest` view, table and column queries, sample findings views and Data Studio reports are on [analyze-data-profiles.md](./analyze-data-profiles.md).

## Signature / Usage

### Buckets where the sensitivity score is `SENSITIVITY_HIGH`

```sql
SELECT file_store_profile.file_store_path, file_store_profile.resource_visibility, file_store_profile.sensitivity_score
FROM `TABLE_OR_VIEW`
WHERE file_store_profile.sensitivity_score.score ='SENSITIVITY_HIGH'
;
```

### Bucket paths, clusters, and file extensions where sensitivity is `SENSITIVITY_HIGH`

```sql
SELECT file_store_profile.file_store_path, summaries.file_cluster_type.cluster, STRING_AGG(scanned_file_extensions.file_extension) AS scanned_extensions, file_store_profile.profile_last_generated.timestamp
FROM `TABLE_OR_VIEW`
LEFT JOIN UNNEST(file_store_profile.file_cluster_summaries) as summaries
LEFT JOIN UNNEST(summaries.file_store_info_type_summaries) as info_types
LEFT JOIN UNNEST(summaries.file_extensions_scanned) as scanned_file_extensions
WHERE file_store_profile.data_source_type.data_source = 'google/storage/bucket'
AND summaries.sensitivity_score.score ='SENSITIVITY_HIGH'
GROUP BY 1, 2, 4
;
```

### Bucket paths, clusters, and file extensions where credit card numbers were detected

```sql
SELECT file_store_profile.file_store_path, summaries.file_cluster_type.cluster, STRING_AGG(scanned_file_extensions.file_extension) AS scanned_extensions
FROM `TABLE_OR_VIEW`
LEFT JOIN UNNEST(file_store_profile.file_cluster_summaries) as summaries
LEFT JOIN UNNEST(summaries.file_store_info_type_summaries) as info_types
LEFT JOIN UNNEST(summaries.file_extensions_scanned) as scanned_file_extensions
WHERE file_store_profile.data_source_type.data_source = 'google/storage/bucket'
AND info_types.info_type.name='CREDIT_CARD_NUMBER'
GROUP BY 1, 2
;
```

### Bucket paths where a credit card number, person name, or US Social Security number was detected

```sql
SELECT file_store_profile.file_store_path, summaries.file_cluster_type.cluster, STRING_AGG(scanned_file_extensions.file_extension) AS scanned_extensions
FROM `TABLE_OR_VIEW`
LEFT JOIN UNNEST(file_store_profile.file_cluster_summaries) as summaries
LEFT JOIN UNNEST(summaries.file_store_info_type_summaries) as info_types
LEFT JOIN UNNEST(summaries.file_extensions_scanned) as scanned_file_extensions
WHERE file_store_profile.data_source_type.data_source = 'google/storage/bucket'
AND info_types.info_type.name IN ('CREDIT_CARD_NUMBER', 'PERSON_NAME', 'US_SOCIAL_SECURITY_NUMBER')
GROUP BY 1, 2
;
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Replace `TABLE_OR_VIEW` with the output table (for example `myproject.mydataset.table-profile`) or its `latest` view (for example `myproject.mydataset.table-profile_latest_v1`); include the project ID and the dataset ID.
- The output table uses `DataProfileBigQueryRowSchema`, which can change as Sensitive Data Protection adds features; make sure your workflows can handle schema changes, for example by ignoring unknown fields.
- Distance: BigQuery itself is covered by `gcp-bigquery`; Cloud Storage by `gcp-storage`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [analyze-data-profiles.md](./analyze-data-profiles.md)
- [data-profiles.md](./data-profiles.md)
- [sensitivity-risk-calculation.md](./sensitivity-risk-calculation.md)
