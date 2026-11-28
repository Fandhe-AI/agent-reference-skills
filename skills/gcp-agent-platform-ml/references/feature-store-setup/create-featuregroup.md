---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup
---

# Create a Feature Group

A feature group is a Feature Registry resource associated with a BigQuery table or view containing your feature data; it holds multiple features, each tied to a column. You can create one with the Console, the Vertex AI SDK for Python or the REST API.

## Signature / Usage

### Python

This sample creates a feature group with the default service account configuration.

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store
from typing import List


def create_feature_group_sample(
    project: str,
    location: str,
    feature_group_id: str,
    bq_table_uri: str,
    entity_id_columns: List[str],
):
    aiplatform.init(project=project, location=location)
    fg = feature_store.FeatureGroup.create(
        name=feature_group_id,
        source=feature_store.utils.FeatureGroupBigQuerySource(
            uri=bq_table_uri, entity_id_columns=entity_id_columns
        ),
    )
    return fg
```

### REST

Send a `POST` request with the `featureGroups.create` method (API version `v1`; the region in the host must match the location in the path):

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATUREGROUP_NAME
```

Request JSON body. It lists `time_series` and `static_data_source` together, which the source's own Cautions forbid, and `STATIC_DATA_SOURCE` / `DENSE` are unquoted boolean placeholders, so it is kept as `text`: keep only one of `time_series` and `static_data_source` and put `true` or `false` in place of the placeholders before sending it (see Notes).

Adapted (not in the official docs): `entity_id_columns` is an array (`["ENTITY_ID_COLUMN"]`) instead of the source's string `"ENTITY_ID_COLUMNS"` (`FeatureGroupBigQuery.entityIdColumns` is `array<string>` in the `aiplatform.v1` Discovery document); the trailing commas after `"input_uri": "BIGQUERY_SOURCE_URI"` and after the `timestamp_column` line were removed, the missing comma after the `big_query_source` object was added, and `""TIMESTAMP_COLUMN""` is `"TIMESTAMP_COLUMN"`.

```text
{
  "service_agent_type": "SERVICE_AGENT_TYPE",
  "big_query": {
    "entity_id_columns": ["ENTITY_ID_COLUMN"],
    "big_query_source": {
      "input_uri": "BIGQUERY_SOURCE_URI"
    },
    "time_series": {
      "timestamp_column": "TIMESTAMP_COLUMN"
    },
    "static_data_source": STATIC_DATA_SOURCE,
    "dense": DENSE
  }
}
```

Save the request body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups?feature_group_id=FEATUREGROUP_NAME"
```

You should receive a JSON response similar to the following:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateFeatureGroupOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T03:00:13.060636Z",
      "updateTime": "2023-09-18T03:00:13.060636Z"
    }
  }
}
```

## Options / Props

| Name | Applies to | Description |
|------|------------|-------------|
| `project` / `PROJECT_ID` | Python / REST | Your project ID |
| `location` / `LOCATION_ID` | Python / REST | Region for the feature group, such as `us-central1` |
| `feature_group_id` / `FEATUREGROUP_NAME` | Python / REST | Name of the new feature group |
| `bq_table_uri` / `BIGQUERY_SOURCE_URI` | Python / REST | URI of the BigQuery source table or view to register |
| `entity_id_columns` / `ENTITY_ID_COLUMN` | Python / REST | Column(s) with the entity IDs, as a list of column names even for one column: `["entity_id_column_name"]` or `["entity_id_column_1_name", "entity_id_column_2_name", ...]` |
| `SERVICE_AGENT_TYPE` | REST | Optional. Enter `SERVICE_AGENT_TYPE_FEATURE_GROUP` for a dedicated service account |
| `TIMESTAMP_COLUMN` | REST | Optional. Needed only for time-series data when the timestamp column isn't named `feature_timestamp` |
| `STATIC_DATA_SOURCE` | REST | Optional. `true` if the data isn't a time series; default `false`. Don't include `static_data_source` if you use `time_series`, and don't include `time_series` if `static_data_source` is `true` |
| `DENSE` | REST | Optional. `false` (default): serves only the latest non-null values, falling back to the most recent non-null historical value, or null if none. `true`: for scheduled data sync serves the latest values including null; for continuous data sync serves the latest non-null values (null if all are null) |

## Notes

- Prerequisites: at least one online store instance exists in the project (create one first in a new project); the BigQuery data follows the data source preparation guidelines; at least one entity ID column of `string` or `int` values.
- You must register a feature group (and features) to: use time-series historical data for training, aggregate features from multiple sources, serve null values (`dense` = `true`, plus Bigtable online serving and scheduled data sync), use continuous data sync (Bigtable online serving; BigQuery source located in `eu`, `us` or `us-central1`), and monitor features. Don't register them if you want to serve embeddings: attach the BigQuery table or view to the feature view directly.
- Associating a data source is optional at creation, but a BigQuery table or view must be associated before you create features.
- Access: control the `FeatureGroup` resource with an IAM policy. By default the project's default service account is used and is assigned the BigQuery Data Viewer role (`roles/bigquery.dataViewer`), so anyone who can create a feature group in the project can access the data source. For restriction use a dedicated service account (the REST API or the SDK only; not the Console); its email is shown by `featureGroups.list` or `featureGroups.get`.
- The source also shows Console steps and PowerShell. The Python sample imports `feature_store` from `vertexai.resources.preview`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source request body is not valid JSON: a trailing comma after `"input_uri": "BIGQUERY_SOURCE_URI",`, a missing comma after the `big_query_source` object, the doubled quotes in `"timestamp_column": ""TIMESTAMP_COLUMN"",` and a trailing comma after that line; they were fixed. The unquoted placeholders `STATIC_DATA_SOURCE` / `DENSE` (booleans) are kept. Before sending it, keep either `time_series` or `static_data_source` (the source's Cautions: "Don't include the `time_series` parameter if you set the `static_data_source` parameter to `true`." and "Don't include `static_data_source` parameter if you use the `time_series` parameter.").
- Corrected from the official docs: the source writes `"entity_id_columns": "ENTITY_ID_COLUMNS",` (a string) and describes `ENTITY_ID_COLUMNS` as one column `"entity_id_column_name"` or several `["entity_id_column_1_name", "entity_id_column_2_name", ...]`. In the `aiplatform.v1` Discovery document `GoogleCloudAiplatformV1FeatureGroupBigQuery.entityIdColumns` is an array of strings ("Optional. Columns to construct entity_id / row keys. If not provided defaults to `entity_id`."), so a single column is also given as a one-element array.

## Related

- [create-feature.md](./create-feature.md)
- [prepare-data-source.md](./prepare-data-source.md)
- [overview.md](./overview.md)
- [online-serving-types.md](./online-serving-types.md)
