---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature
---

# Create a Feature

You create a feature in a feature group that already has a BigQuery table or view associated; each feature maps to one column of that data source. For example, feature `feature_1` in `featuregroup1` (source table `datasource_1`) can map to column `fval1`.

## Signature / Usage

### Python

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store


def create_feature_sample(
    project: str,
    location: str,
    existing_feature_group_id: str,
    feature_id: str,
    version_column_name: str,
):
    aiplatform.init(project=project, location=location)
    feature_group = feature_store.FeatureGroup(existing_feature_group_id)
    feature = feature_group.create_feature(
        name=feature_id, version_column_name=version_column_name
    )
    return feature
```

### REST

Send a `POST` request with the `features.create` method (API version `v1`):

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features?feature_id=FEATURE_NAME
```

Request JSON body (save it as `request.json`):

```json
{
  "version_column_name": "VERSION_COLUMN_NAME"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features?feature_id=FEATURE_NAME"
```

You should receive a JSON response similar to the following:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureGroups/FEATUREGROUP_NAME/features/FEATURE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UpdateFeatureOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T02:36:22.870679Z",
      "updateTime": "2023-09-18T02:36:22.870679Z"
    }
  }
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `project` / `PROJECT_ID` | Your project ID |
| `location` / `LOCATION_ID` | Region where the feature group is located, such as `us-central1` |
| `existing_feature_group_id` / `FEATUREGROUP_NAME` | The existing feature group in which to create the feature |
| `feature_id` / `FEATURE_NAME` | Name of the new feature |
| `version_column_name` / `VERSION_COLUMN_NAME` | Optional. The BigQuery column associated with the feature; defaults to the feature name |

## Notes

- A feature group must have a BigQuery data source before features can be created; if it has none, associate one by updating the feature group first.
- Registering features is mandatory, optional or inadvisable depending on the scenario (see "Why use feature groups and features?" and "When not to use feature groups and features" in the create-feature-group page).
- The response is an operation (`.../operations/OPERATION_ID`) with `UpdateFeatureOperationMetadata`.
- The source also shows Console steps and PowerShell. The Python sample imports `feature_store` from `vertexai.resources.preview`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-featuregroup.md](./create-featuregroup.md)
- [prepare-data-source.md](./prepare-data-source.md)
- [online-serving-types.md](./online-serving-types.md)
