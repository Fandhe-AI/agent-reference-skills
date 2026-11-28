---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/enable-discovery-actions
---

# Enable Discovery Actions

Actions tell Sensitive Data Protection what to do after it profiles a resource, so that insights from data profiles reach other Google Cloud services. You enable them in the **Add actions** section when you create or edit a discovery scan configuration. Inspection and risk analysis operations have a different set of actions.

## Signature / Usage

### Analyze exported sample findings (BigQuery, file store profiles)

Requires both **Save data profile copies to BigQuery** and **Save sample discovery findings to BigQuery** to be enabled. The query joins the exported profiles table and the exported sample findings table.

```sql
SELECT
 findings_table.quote,
 findings_table.infotype.name,
 findings_table.location.container_name,
 profiles_table.file_store_profile.file_store_path as bucket_name,
 profiles_table.file_store_profile.sensitivity_score as bucket_sensitivity_score
FROM
 `FINDINGS_TABLE_PROJECT_ID.FINDINGS_TABLE_DATASET_ID.FINDINGS_TABLE_ID_latest_v1` AS findings_table
INNER JOIN
 `PROFILES_TABLE_PROJECT_ID.PROFILES_TABLE_DATASET_ID.PROFILES_TABLE_ID_latest_v1` AS profiles_table
ON
 findings_table.data_profile_resource_name=profiles_table.file_store_profile.name
 AND findings_table.timestamp.timestamp=profiles_table.file_store_profile.profile_last_generated.timestamp
```

### Analyze exported sample findings (BigQuery, table profiles)

```sql
SELECT
 findings_table.quote,
 findings_table.infotype.name,
 findings_table.location.container_name,
 findings_table.location.data_profile_finding_record_location.field.name AS field_name,
 profiles_table.table_profile.dataset_project_id AS project_id,
 profiles_table.table_profile.dataset_id AS dataset_id,
 profiles_table.table_profile.table_id AS table_id,
 profiles_table.table_profile.sensitivity_score AS table_sensitivity_score
 FROM
 `FINDINGS_TABLE_PROJECT_ID.FINDINGS_TABLE_DATASET_ID.FINDINGS_TABLE_ID_latest_v1` AS findings_table
INNER JOIN
 `PROFILES_TABLE_PROJECT_ID.PROFILES_TABLE_DATASET_ID.PROFILES_TABLE_ID_latest_v1` AS profiles_table
ON
 findings_table.data_profile_resource_name=profiles_table.table_profile.name
 AND findings_table.timestamp.timestamp=profiles_table.table_profile.profile_last_generated.timestamp
```

## Options / Props

### Supported actions by discovery type

|   | Publish to Google Security Operations | Publish to Security Command Center | Save data profile copies to BigQuery | Save sample discovery findings to BigQuery | Attach tags to resources | Publish to Pub/Sub | Send to Knowledge Catalog as aspects |
|---|---|---|---|---|---|---|---|
| Amazon S3 | ✓ | ✓ | ✓ | ✓ |   | ✓ |   |
| Azure Blob Storage | ✓ | ✓ | ✓ | ✓ |   | ✓ |   |
| BigQuery | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Cloud SQL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Cloud Storage | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |   |
| Vertex AI | ✓ | ✓ | ✓ | ✓ |   | ✓ | ✓ |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- **Publish to Google Security Operations**: metrics gathered from data profiles add context to Google Security Operations findings. If the organization has no Google Security Operations instance (through the standalone product or through Security Command Center Enterprise), turning on this option has no effect.
- **Publish to Security Command Center**: findings from data profiles provide context when you triage vulnerability and threat findings. Security Command Center must be activated at the organization level (Sensitive Data Protection works with it in all service tiers); otherwise the findings won't appear there.
- **Save data profile copies to BigQuery**: saves a copy of each generated data profile in a BigQuery table. If you don't provide a table, Sensitive Data Protection creates a dataset and table in the service agent container, by default the dataset `sensitive_data_protection_discovery` and the table `discovery_profiles`. The output schema is `DataProfileBigQueryRowSchema`. Only successfully generated profiles are exported (failed profiling is retried periodically), and exporting starts when you turn on the option; earlier profiles aren't saved.
- **Save sample discovery findings to BigQuery**: adds sample findings (a subset of all findings that might not represent all infoTypes; normally around 10 per resource, varying per run) to a table of your choice, with schema `DataProfileFinding`. Each finding includes the actual string (the quote) that was detected and its exact location. The table must be different from the one used for **Save data profile copies to BigQuery**; enter **Project ID** (an existing project), **Dataset ID** (an existing dataset) and **Table ID** (created if it doesn't exist).
- **Attach tags to resources**: turn on **Tag resources** and enter the tag value path for each sensitivity level (high, moderate, low, and unknown); a skipped level gets no tag. It requires the tasks in "Control IAM access to resources based on data sensitivity" first. **When a tag is applied to a resource, lower the data risk of its profile to LOW** overrides the calculated data risk level; **Tag a resource when its profile is updated** can overwrite manual updates to the tag values.
- **Publish to Pub/Sub**: select the events that trigger a notification; for each, enter the topic name in the format `projects/PROJECT_ID/topics/TOPIC_ID`, choose the full resource profile or just the full resource name, set the minimum data risk and sensitivity levels, and choose whether one or both conditions must be met (`AND` requires both).
- **Send to Knowledge Catalog as aspects** (toggle **Send to Dataplex Catalog as aspects**): attaches the `Sensitive Data Protection profile` aspect to the Knowledge Catalog entry of each new or updated profiled resource; existing profiles that aren't updated aren't sent.
- Both BigQuery output schemas (`DataProfileBigQueryRowSchema`, `DataProfileFinding`) can change as Sensitive Data Protection adds features; make workflows handle schema changes, for example by ignoring unknown fields.
- The service agent needs write access on the BigQuery tables and publishing access on the Pub/Sub topic (for example Pub/Sub Publisher, `roles/pubsub.publisher`). If there are configuration or permission issues with the topic, Sensitive Data Protection retries the notification for up to two weeks, then discards it.
- Other Google Cloud services may charge for configured actions; see the exporting-profiles pricing page.
- Distance: Security Command Center is covered by `gcp-security-compliance`, Knowledge Catalog by `gcp-knowledge-catalog`, BigQuery by `gcp-bigquery`, Pub/Sub by `gcp-messaging-workflows`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/enable-discovery-actions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [send-profiles-to-scc.md](./send-profiles-to-scc.md)
- [add-aspects.md](./add-aspects.md)
- [control-access-based-on-data-sensitivity.md](./control-access-based-on-data-sensitivity.md)
