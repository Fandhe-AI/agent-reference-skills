---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore
---

# Create an Online Store Instance

An online store (`FeatureOnlineStore`) is the online serving cluster you create first, for Bigtable online serving or Optimized online serving (Deprecated). After it exists you add feature views that point at BigQuery feature data.

## Signature / Usage

### Bigtable online serving (Python)

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store


def create_bigtable_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_bigtable_store(
        feature_online_store_id
    )
    return fos
```

### Bigtable online serving (REST)

Send a `POST` request with `featureOnlineStores.create` (API version `v1`):

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```

Request JSON body (save it as `request.json`):

```json
{
  "bigtable": {
    "auto_scaling": {
      "min_node_count": 1,
      "max_node_count": 3,
      "cpu_utilization_target": 50
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

You should receive a JSON response similar to the following:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

### Bigtable online serving with a CMEK (REST body)

First use Cloud KMS to configure customer-managed encryption keys. The request line and `curl` command are the same as above; the body adds `encryption_spec`:

```json
{
  "bigtable": {
    "auto_scaling": {
      "min_node_count": 1,
      "max_node_count": 3,
      "cpu_utilization_target": 50
    }
  },
  "encryption_spec": {
    "kms_key_name": "KEY_NAME"
  }
}
```

### Optimized online serving, public endpoint (Python)

```python
from google.cloud import aiplatform
from vertexai.resources.preview import feature_store


def create_optimized_public_feature_online_store_sample(
    project: str,
    location: str,
    feature_online_store_id: str,
):
    aiplatform.init(project=project, location=location)
    fos = feature_store.FeatureOnlineStore.create_optimized_store(
        feature_online_store_id
    )
    return fos
```

### Optimized online serving, Private Service Connect (REST body)

Same request line and `curl` command as above:

```json
{
  "optimized": {},
  "dedicated_serving_endpoint": {
    "private_service_connect_config": {
      "enable_private_service_connect": true,
      "project_allowlist": ["PROJECT_NAMES"]
    }
  }
}
```

## Options / Props

| Name | Applies to | Description |
|------|------------|-------------|
| `project` / `PROJECT_ID` | Python / REST | Your project ID |
| `location` / `LOCATION_ID` | Python / REST | Region for the online store, such as `us-central1` |
| `feature_online_store_id` / `FEATUREONLINESTORE_NAME` | Python / REST | Name of the new `FeatureOnlineStore` |
| Minimum node count, Maximum node count, CPU utilization target | Console / REST | Bigtable autoscaling settings (example body: 1, 3, 50) |
| `KEY_NAME` | REST | Name of the Cloud KMS encryption key |
| `project_allowlist` / `PROJECT_NAMES` | Python / REST | Projects allowlisted for Private Service Connect |
| `enable_private_service_connect` | Python | `True` to create a Private Service Connect endpoint |

## Notes

- You can't change the online serving type after the store is created; the serving endpoint configuration of an Optimized store can be changed.
- Only Bigtable online serving supports CMEK. The source says a CMEK "can involve additional usage costs, depending on the type of key being used" (see Cloud KMS pricing).
- Bigtable online serving doesn't support embeddings. Use Vector Search instead (the generative-AI side is in `gcp-agent-platform`).
- Source inconsistency: the REST replacement list names an optional `BOOLEAN` to enable embedding management, but it appears in no request body and the page states Bigtable doesn't support embeddings; it is not copied.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving, and using Vector Search to store and serve embeddings (Vector Search is covered by `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- The Python Private Service Connect sample (`create_optimized_store(name=..., enable_private_service_connect=True, project_allowlist=...)`), the Optimized public REST body `{"optimized": {}}`, Console steps and PowerShell are in the source but not copied. Each create call returns an operation (`.../operations/OPERATION_ID`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [online-serving-types.md](./online-serving-types.md)
- [create-featuregroup.md](./create-featuregroup.md)
- [sync-data.md](./sync-data.md)
- [overview.md](./overview.md)
