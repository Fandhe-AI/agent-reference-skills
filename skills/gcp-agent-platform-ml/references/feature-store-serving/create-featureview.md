---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview
---

# Create a Feature View

A feature view lives in an existing online store instance (Feature Store on Gemini Enterprise Agent Platform, formerly Vertex AI Feature Store). It is associated either with feature groups and features from the Feature Registry, or directly with a BigQuery source (table or view) that has at least one entity ID column. After creation, the latest feature values are synced from BigQuery; with the query parameter `run_sync_immediately=true` the sync runs at creation, otherwise it follows the feature view's sync schedule. This page covers sync, the service account, and feature views from feature groups; feature views from a BigQuery source are on the BigQuery-source page.

## Signature / Usage

### Create from feature groups (default service account)

The data source must have a `feature_timestamp` column and can contain historical data. Only the latest values by feature timestamp are served. Embedding management cannot be configured. Send a `POST` request with `featureViews.create`:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```

Request JSON body as the source shows it. `SYNC_CONFIG` stands for a JSON member, so the body is kept as `text` (see Options / Props):

```text
{
  "feature_registry_source": {
    "feature_groups": [
      {
        "feature_group_id": "FEATUREGROUP_NAME_A",
        "feature_ids": [ "FEATURE_ID_A1", "FEATURE_ID_A2" ]
      },
      {
        "feature_group_id": "FEATUREGROUP_NAME_B",
        "feature_ids": [ "FEATURE_ID_B1", "FEATURE_ID_B2" ]
      }
    ]
  },
  "sync_config": {
    SYNC_CONFIG
  }
}
```

Save the body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME"
```

You should receive a JSON response similar to the following:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureViewOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-15T02:11:29.458820Z",
      "updateTime": "2023-09-15T02:11:29.458820Z"
    }
  }
}
```

### Create from feature groups with a dedicated service account

Same request line and `curl` command. Request JSON body as the source shows it (kept as `text`; see Notes):

```text
{
  "feature_registry_source": {
    "feature_groups": [
      {
        "feature_group_id": "FEATUREGROUP_NAME_A",
        "feature_ids": [ "FEATURE_ID_A1", "FEATURE_ID_A2" ]
      },
      {
        "feature_group_id": "FEATUREGROUP_NAME_B",
        "feature_ids": [ "FEATURE_ID_B1", "FEATURE_ID_B2" ]
      }
    ]
  },
  "sync_config": {
    SYNC_CONFIG
  },
  "service_agent_type": "SERVICE_AGENT_TYPE",
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `LOCATION_ID` | Region where you want to create the feature view, such as `us-central1`. |
| `PROJECT_ID` | Your project ID. |
| `FEATUREONLINESTORE_NAME` | The name of the online store instance where you want to create the feature view. |
| `FEATUREVIEW_NAME` | The name of the new feature view instance that you want to create. |
| `FEATUREGROUP_NAME_A` and `FEATUREGROUP_NAME_B` | The names of the feature groups from which you want to add features to the feature view. |
| `FEATURE_ID_A1` and `FEATURE_ID_A2` | Feature IDs from the feature group `FEATUREGROUP_NAME_A` that you want to add to the feature view. |
| `FEATURE_ID_B1` and `FEATURE_ID_B2` | Feature IDs from the feature group `FEATUREGROUP_NAME_B` that you want to add to the feature view. |
| `SYNC_CONFIG` | Scheduled data sync: `"cron": "cron_schedule_expression"` (replace `cron_schedule_expression` with the cron schedule expression for the sync frequency). Continuous data sync: `"continuous": true`, only if the online store is configured for Bigtable online serving. |
| `SERVICE_AGENT_TYPE` | Service account configuration for the feature view. To use a dedicated service account for the feature view, enter `SERVICE_AGENT_TYPE_FEATURE_VIEW`. |

## Notes

- Data sync (`FeatureView.sync_config`): scheduled data sync can be chosen regardless of the online serving type, and a manual sync can skip the wait for the next scheduled sync. Continuous data sync refreshes the feature view whenever the BigQuery data changes, and can be chosen only if the online store uses Bigtable online serving, the feature view is associated with feature groups and features, and the BigQuery source is in `eu`, `us` or `us-central1`.
- Continuous data sync limitations: you can't update a feature view that uses it; only new feature records are synced (records updated or deleted in BigQuery are not); the feature group in the Feature Registry source must have a BigQuery table as its source.
- With Bigtable online serving, records deleted from the BigQuery source table are retained in the feature view even after sync; delete the feature view to remove them (try deletions in a disposable project first).
- To serve only the latest values including nulls: create the feature group with `dense` set to `true`, choose Bigtable online serving for the online store, and choose scheduled data sync.
- Scheduled sync costs (BigQuery resource usage): don't sync more often than the BigQuery data changes; include only the data needed for online serving; avoid complex aggregations (run `SELECT *` on the table or view to estimate volume and duration); set the online store's `max_node_count` high enough for sync load; schedule syncs of feature views in the same online store at different times; partition large historical tables by timestamp and specify a time range; for Bigtable online serving, schedule syncs during off-peak times because Bigtable utilization increases during sync.
- Service account: Feature Store assigns the BigQuery Data Viewer (`roles/bigquery.dataViewer`) IAM role to the feature view's service account. By default the project's service account is used, so any user with permission to create a feature view in the project can access the feature data in BigQuery. With `SERVICE_AGENT_TYPE_FEATURE_VIEW`, Feature Store sets up a dedicated service account with a unique email per feature view (shown by `featureViews.list` and `featureViews.get`), so you can restrict access to the feature data or grant it to additional users.
- The dedicated-service-account body has a trailing comma after `"service_agent_type": "SERVICE_AGENT_TYPE"`, and both bodies hold the `SYNC_CONFIG` member placeholder; replace `SYNC_CONFIG` and drop the trailing comma to get valid JSON.
- Vector retrieval (`FeatureView.index_config`) is configured only in online stores created for Optimized online serving, and only for feature views created from a BigQuery source URI, not from feature groups.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving, and using Vector Search to store and serve embeddings (Vector Search is covered by `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- The source also shows Console and PowerShell forms; each REST variant repeats the same `curl` command and operation response.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-featureview-bigquery.md](./create-featureview-bigquery.md)
- [serve-feature-values.md](./serve-feature-values.md)
- [featureview-direct-write.md](./featureview-direct-write.md)
