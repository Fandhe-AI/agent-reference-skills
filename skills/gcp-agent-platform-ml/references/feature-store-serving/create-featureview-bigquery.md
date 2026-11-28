---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview
---

# Create a Feature View from a BigQuery Source

To serve features online without registering the BigQuery data source as feature groups and features, create the feature view by specifying the URI of the BigQuery table or view. The table or view can't include a `feature_timestamp` column or historical feature values; every row must contain a unique entity ID. Embedding management is available only on this path, and only in online stores created for Optimized online serving (Deprecated).

## Signature / Usage

### Default service account, without embeddings (Python)

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store
from typing import List


def create_feature_view_from_bq_source(
    project: str,
    location: str,
    existing_feature_online_store_id: str,
    feature_view_id: str,
    bq_table_uri: str,
    entity_id_columns: List[str],
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore(existing_feature_online_store_id)
    fv = fos.create_feature_view(
        name=feature_view_id,
        source=feature_store.utils.FeatureViewBigQuerySource(
            uri=bq_table_uri, entity_id_columns=entity_id_columns
        ),
    )
    return fv
```

### Default service account, without embeddings (REST)

Send a `POST` request with `featureViews.create`:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews?feature_view_id=FEATUREVIEW_NAME
```

Request JSON body (save it as `request.json` and send it with the same `curl` command as on the feature view page):

Adapted (not in the official docs): `entity_id_columns` is an array (`["ENTITY_ID_COLUMN"]`) instead of the source's string `"ENTITY_ID_COLUMNS"`; `FeatureViewBigQuerySource.entityIdColumns` is `array<string>` in the `aiplatform.v1` Discovery document.

```json
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": ["ENTITY_ID_COLUMN"]
  },
  "sync_config": {
    "cron": "CRON"
  }
}
```

### Default service account, with embeddings (Python)

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store
from typing import List


def create_feature_view_from_bq_source_with_embedding_management(
    project: str,
    location: str,
    existing_feature_online_store_id: str,
    feature_view_id: str,
    bq_table_uri: str,
    entity_id_columns: List[str],
    embedding_column: str,
    embedding_dimensions: int,
):
    aiplatform.init(project=project, location=location)

    fos = feature_store.FeatureOnlineStore(existing_feature_online_store_id)

    bigquery_source = feature_store.utils.FeatureViewBigQuerySource(
        uri=bq_table_uri,
        entity_id_columns=entity_id_columns,
    )
    index_config = feature_store.utils.IndexConfig(
        embedding_column=embedding_column,
        dimensions=embedding_dimensions,
        algorithm_config=feature_store.utils.TreeAhConfig(),
    )
    fv = fos.create_feature_view(
        name=feature_view_id,
        source=bigquery_source,
        index_config=index_config,
    )
    return fv
```

### Dedicated service account, with embeddings (REST)

Same request line. `EMBEDDING_DIMENSION` is a numeric placeholder (replace it with a number), so the body is kept as `text`.

Adapted (not in the official docs): `entity_id_columns` is an array (`["ENTITY_ID_COLUMN"]`) instead of the source's string `"ENTITY_ID_COLUMNS"` (`FeatureViewBigQuerySource.entityIdColumns` is `array<string>` in the `aiplatform.v1` Discovery document), and the comma missing after `"embedding_dimension": EMBEDDING_DIMENSION` was added.

```text
{
  "big_query_source": {
    "uri": "bq://PROJECT_NAME.DATASET_NAME.TABLE_NAME",
    "entity_id_columns": ["ENTITY_ID_COLUMN"]
  },
  "sync_config": {
    "cron": "CRON"
  },
  "service_agent_type": "SERVICE_AGENT_TYPE",
  "index_config": {
    "embedding_column": "EMBEDDING_COLUMN",
    "filter_columns": ["FILTER_COLUMN_1", "FILTER_COLUMN_2"],
    "crowding_column": "CROWDING_COLUMN",
    "embedding_dimension": EMBEDDING_DIMENSION,
    "tree_ah_config": {}
  }
}
```

## Options / Props

| Python / REST | Description |
|---------------|-------------|
| `project` / `PROJECT_ID` | Your project ID. |
| `location` / `LOCATION_ID` | Region where you want to create the feature view, such as `us-central1`. |
| `existing_feature_online_store_id` / `FEATUREONLINESTORE_NAME` | The name of the online store instance where you want to create the feature view. |
| `feature_view_id` / `FEATUREVIEW_NAME` | The name of the new feature view that you want to create. |
| `bq_table_uri` / `PROJECT_NAME`, `DATASET_NAME`, `TABLE_NAME` | URI of the BigQuery source table or view / your project name, BigQuery dataset name, and the table from the dataset. |
| `entity_id_columns` / `ENTITY_ID_COLUMN` | The column(s) containing the entity IDs, as a list of column names even for one column: `["entity_id_column_name"]` or `["entity_id_column_1_name", "entity_id_column_2_name", ...]`. |
| `CRON` | Cron schedule expression representing the frequency for syncing data to the feature view. |
| `SERVICE_AGENT_TYPE` | Service account configuration for the feature view. To use a dedicated service account for the feature view, enter `SERVICE_AGENT_TYPE_FEATURE_VIEW`. |
| `embedding_column` / `EMBEDDING_COLUMN` | The name of the column containing the source data to create the index for vector search. Required only if you want to manage embeddings with the feature view. |
| `FILTER_COLUMN_1` and `FILTER_COLUMN_2` | Optional. The names of the columns used to filter the vector search results. |
| `CROWDING_COLUMN` | Optional. The name of the column containing the crowding attributes. |
| `embedding_dimensions` / `EMBEDDING_DIMENSION` | Optional. The size, expressed as number of dimensions, of an embedding in the embedding column. |

## Notes

- Corrected from the official docs: both REST bodies write `"entity_id_columns": "ENTITY_ID_COLUMNS"` (a string), and the source describes `ENTITY_ID_COLUMNS` as one column `"entity_id_column_name"` or several `["entity_id_column_1_name", "entity_id_column_2_name", ...]`. In the `aiplatform.v1` Discovery document `GoogleCloudAiplatformV1FeatureViewBigQuerySource.entityIdColumns` is an array of strings ("Required. Columns to construct entity_id / row keys."), so a single column is also given as a one-element array.
- Corrected from the official docs: the embeddings REST body has no comma after `"embedding_dimension": EMBEDDING_DIMENSION`; it was added. Put a number in place of `EMBEDDING_DIMENSION` to get valid JSON.
- The source also has REST variants with the default service account and embeddings (the body above without `service_agent_type`), and with a dedicated service account without embeddings (the BigQuery body above plus `"service_agent_type": "SERVICE_AGENT_TYPE",`); they are not copied. Console and PowerShell forms are omitted; each REST variant uses the same `curl` command and returns an operation.
- Embedding management uses `FeatureView.index_config` and works only if the online store is configured for Optimized online serving.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving, and using Vector Search to store and serve embeddings (Vector Search is covered by `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-featureview.md](./create-featureview.md)
- [serve-feature-values.md](./serve-feature-values.md)
