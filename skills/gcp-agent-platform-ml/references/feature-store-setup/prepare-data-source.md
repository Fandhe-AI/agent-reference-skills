---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source
---

# Prepare a BigQuery Data Source

Before serving features online you set up the feature data in a BigQuery table or view. Each column is a feature, each row is a complete record of feature values for an entity ID, and no import or copy to an offline store is needed.

## Signature / Usage

Two ways to connect the data source to online serving resources:

- Register the data source by creating feature groups and features (time series with a feature timestamp column, or without one: Feature Store manages the timestamps and serves the latest values per entity ID).
- Serve directly from the data source by specifying its URI in the feature view. The data can't be a time series and can't hold historical data: each row must hold the latest values for a unique ID, and repeated entity IDs in different rows are not supported.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup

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

## Options / Props

| Column | Required | Details |
|--------|----------|---------|
| Entity ID column(s) | Yes (at least one) | `string` or `int` values; default name `entity_id`; each value must be less than 4 KB; with multiple ID columns each name must be unique and feature groups (or feature views) construct the entity ID from them |
| Feature timestamp | Optional | Type `timestamp`; default name `feature_timestamp`; use the `time_series` parameter of the feature group for another name; not required when a BigQuery source is attached directly to a feature view (then include only the latest values) |
| `embedding` | Optional | Array of type `float`; only for Optimized online serving (Deprecated) |
| Filtering columns | Optional | One or more of type `string` or `string` array (Optimized online serving only) |
| Crowding column | Optional | Type `int` (Optimized online serving only) |

## Notes

- Each row in the data source is a complete record of feature values for an entity ID; a feature value missing in a column is a null value.
- Each column of the BigQuery table or view represents a feature; with feature groups, associate each column with a separate feature.
- Supported data types for feature values: `bool`, `int`, `float`, `string`, `timestamp`, arrays of these data types, and bytes. During data sync, `timestamp` values are converted to `int64`.
- Location: the data source must be in the same region as the online store instance, or in a multi-region that includes or overlaps with it (online store in `us-central` allows the BigQuery source in `us-central` or `US`).
- Sync the data in a feature view before online serving; with scheduled data sync you might need to sync manually, while "if you're using continuous data sync with Optimized online serving, then you don't need to manually sync the data".
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup
- Deprecated: "Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- Source inconsistency: the deprecations table gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- Source inconsistency: this page mentions "continuous data sync with Optimized online serving", while the online serving types page says Optimized online serving doesn't support continuous data sync (only scheduled).
- The source page also says the feature data can be loaded by creating a BigQuery dataset, creating a table and loading the data.

## Related

- [create-featuregroup.md](./create-featuregroup.md)
- [create-feature.md](./create-feature.md)
- [online-serving-types.md](./online-serving-types.md)
- [sync-data.md](./sync-data.md)
