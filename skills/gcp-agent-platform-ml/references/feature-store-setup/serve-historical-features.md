---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features
---

# Serve Historical Features (Offline Serving)

Preview. Offline serving fetches current and historical feature values from BigQuery, the offline store, for example the values at specific timestamps to train a model. The Python sample fetches values of features for multiple entity IDs and timestamps.

## Signature / Usage

```python
import bigframes
import bigframes.pandas
import pandas as pd
from google.cloud import bigquery
from vertexai.resources.preview.feature_store import (Feature, FeatureGroup, offline_store)
from vertexai.resources.preview.feature_store import utils as fs_utils

fg = FeatureGroup("FEATURE_GROUP_NAME")
f1 = fg.get_feature("FEATURE_NAME_1")
f2 = fg.get_feature("FEATURE_NAME_2")

entity_df = pd.DataFrame(
  data={
    "ENTITY_ID_COLUMN": [
      "ENTITY_ID_1",
      "ENTITY_ID_2",
    ],
    "timestamp": [
      pd.Timestamp("FEATURE_TIMESTAMP_1"),
      pd.Timestamp("FEATURE_TIMESTAMP_2"),
    ],
  },
)

offline_store.fetch_historical_feature_values(
  entity_df=entity_df,
  features=[f1,f2],
)
```

## Options / Props

| Name | Description |
|------|-------------|
| `FEATURE_GROUP_NAME` | Existing feature group containing the features |
| `FEATURE_NAME_1`, `FEATURE_NAME_2` | Registered features whose values you retrieve |
| `ENTITY_ID_COLUMN` | Column with the entity IDs; a name is allowed only if it's registered in the feature group |
| `ENTITY_ID_1`, `ENTITY_ID_2` | Entity IDs to fetch; repeat an entity ID once per timestamp to fetch values at different timestamps |
| `FEATURE_TIMESTAMP_1`, `FEATURE_TIMESTAMP_2` | Timestamps of the historical values; `FEATURE_TIMESTAMP_1` belongs to `ENTITY_ID_1`, and so on; datetime format, for example `2024-05-01T12:00:00` |

## Notes

- Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Prerequisites: register the BigQuery data source by creating feature groups and features, and every row with the same entity ID must have a different timestamp (see the data source preparation page).
- Local development needs the gcloud CLI and Application Default Credentials (`gcloud auth application-default login`; not needed in Cloud Shell).
- The code is copied as in the source: `FEATURE_*` and `ENTITY_*` names are placeholders to replace, and the imports `Feature`, `fs_utils`, `bigframes`, `bigquery` are not used by the sample.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-featuregroup.md](./create-featuregroup.md)
- [prepare-data-source.md](./prepare-data-source.md)
- [overview.md](./overview.md)
