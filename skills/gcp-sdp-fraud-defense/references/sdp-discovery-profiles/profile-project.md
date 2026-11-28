---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project
---

# Profile BigQuery Data in a Single Project

How to create a project-level discovery scan configuration for BigQuery. If active, the configuration instructs Sensitive Data Protection to profile your data on a schedule. For an organization or folder, the source points to the organization / folder variant of this task.

## Signature / Usage

### Before you begin

1. If you have an organization-level discovery subscription (including one through Security Command Center), this project-level configuration is not included in it and is billed separately. Use an organization-level configuration instead.
2. Make sure the Cloud Data Loss Prevention API is enabled on the project.
3. Have the IAM permissions needed to configure data profiles at the project level.
4. Have an inspection template in each region with data to profile (or one in `global`). This task can create an inspection template in the `global` region only; create regional templates beforehand.
5. Optional: create a Pub/Sub topic for notifications.
6. Optional: for automatic tagging, first complete the tasks in "Control IAM access to resources based on data sensitivity".

### Create a scan configuration (Console steps)

Go to the **Create scan configuration** page, select your project, and work through the sections, clicking **Continue** after each: discovery type (**BigQuery**), scope (**Scan one table** or **Scan selected project**), schedules, inspection template, actions, location, review and create.

### Inspection template resource name

```text
projects/PROJECT_ID/locations/REGION/inspectTemplates/TEMPLATE_ID
```

### Pub/Sub topic name format

```text
projects/PROJECT_ID/topics/TOPIC_ID
```

### Example query: sample findings joined to table data profiles

Requires both **Save data profile copies to BigQuery** and **Save sample discovery findings to BigQuery**.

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

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the source names the "Cloud Data Loss Prevention API". The API stays `dlp.googleapis.com`.
- Scope: **Scan one table** (for each table you can have only one single-resource scan configuration) or **Scan selected project** (standard project-level profiling).
- Schedule filters: specify at least one of a project ID, dataset ID or table ID, or a regular expression for each (RE2 syntax). A table is in a schedule's scope if it matches at least one filter; to match a filter it must meet all the regular expressions within that filter.
- Schedule frequency: turn off **Profile the tables** to never profile; leave it on to profile at least once. **When schema changes** sets how often to check for schema changes (only tables with schema changes are reprofiled); **Types of schema change** is **New columns** or **Removed columns**; **When table changes** sets how often to check for any table change (for example row deletions and schema changes) and must be the same as, or less frequent than, **When schema changes**; **When inspect template changes** sets whether and how often to reprofile when the inspection template is updated. A template change is detected when the template name in the scan configuration changes or the template's `updateTime` changes; for a template in `us-west1`, only data in `us-west1` is reprofiled.
- Conditions: **Minimum conditions** (minimum row count or duration before a table is profiled) and **Time condition** (tables created on or before the chosen date and time are excluded). If both are set, a table must meet both types. Example in the source: minimum row count 10 rows, minimum duration 24 hours, timestamp 5/4/22, 11:59 PM; tables created on or before May 4, 2022, 11:59 PM are excluded, and of the rest only tables that either have 10 rows or are at least 24 hours old are profiled.
- **Tables to profile**: **Profile all tables** (unsupported table types get partially populated profiles with errors; a newly supported type is fully reprofiled during the next scheduled run), **Profile supported tables**, or **Profile specific table types** (newly supported types aren't profiled until you edit the scan configuration). If you don't select an option, only BigQuery tables are profiled and errors are shown for unsupported tables. Pricing varies with the types of tables profiled.
- Schedule order: if a table matches the filters of two schedules, the schedule higher in the list dictates its profiling frequency. In subscription mode, under-provisioned capacity can mean the frequencies aren't followed, and a backlog is processed in random order. The last schedule is the catch-all schedule, which covers tables that match no custom schedule and follows the system default frequency; edit it or turn off **Profile the resources that don't match any custom schedule**.
- Publish to Security Command Center: Security Command Center must be activated at the organization level (works in all service tiers); otherwise findings won't appear.
- Save data profile copies to BigQuery: without table details, a dataset `sensitive_data_protection_discovery` and table `discovery_profiles` are created in the project. The output schema is `DataProfileBigQueryRowSchema`, which can change; make sure workflows handle schema changes (for example by ignoring unknown fields). Only successfully generated profiles are exported, starting from the time you turn the option on. The service agent must have write access on the table.
- Save sample discovery findings to BigQuery: normally around 10 sample findings per table (the number can vary for each discovery run), each with the detected string (quote) and its exact location. The schema is `DataProfileFinding`. The table must differ from the one used for profile copies; the project and dataset must exist, and the table is created if it doesn't exist. The service agent must have write access on the table.
- Attach tags to resources: enter the tag value path for each sensitivity level (high, moderate, low, unknown); a skipped level gets no tag. **When a tag is applied to a resource, lower the data risk of its profile to LOW** overrides the calculated data risk level. Choose tagging when a resource is first profiled and/or when its profile is updated; the update option overwrites the tag on later runs (so a principal's access changes automatically as the sensitivity level changes) and can overwrite your manual updates.
- Publish to Pub/Sub: select the events, a topic for each, whether to include the full table profile or only the full resource name of the table, the minimum data risk and sensitivity levels, and whether one or both conditions (`AND`) must be met. The service agent must have publishing access on the topic (for example the Pub/Sub Publisher role `roles/pubsub.publisher`).
- Send to Knowledge Catalog as aspects: attaches the `Sensitive Data Protection profile` aspect to the Knowledge Catalog entry of each new or updated table; existing profiles that aren't updated aren't sent. The option label in the source is **Send to Dataplex Catalog as aspects**.
- Caution from the source: with an organization-level discovery subscription, use an organization-level configuration even to profile one project; a project-level configuration is billed separately.
- Resource location: all configurations are stored in the same location; once one exists the location cannot be changed. To change it, delete and recreate all configurations.
- **Create scan in paused mode** lets you grant the service agent write access to the BigQuery tables, publishing access on the topic, or access to the sensitivity tag before profiling starts.
- If Pub/Sub has configuration or permission issues, Sensitive Data Protection retries for up to two weeks, then discards the notification.
- Detection algorithm improvements may regenerate profiles and redo actions without Sensitive Data Protection charges, but other services may charge.
- Distance: BigQuery is covered by `gcp-bigquery`; Security Command Center by `gcp-security-compliance`; Knowledge Catalog by `gcp-knowledge-catalog`; Pub/Sub by `gcp-messaging-workflows`.
- The source also shows Console click-paths, a video and screenshots.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-profiles.md](./data-profiles.md)
- [manage-data-profiles.md](./manage-data-profiles.md)
- [analyze-data-profiles.md](./analyze-data-profiles.md)
- [troubleshoot-data-profiles.md](./troubleshoot-data-profiles.md)
