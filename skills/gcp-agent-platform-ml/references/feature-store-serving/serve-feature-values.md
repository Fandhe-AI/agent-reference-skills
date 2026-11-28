---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values
---

# Serve Feature Values Online

Online serving fetches feature values in real time from a feature view in an online store (Feature Store on Gemini Enterprise Agent Platform, formerly Vertex AI Feature Store). A feature view must be synced at least once before serving. For feature-group-based views, the latest values for an entity ID are returned (the most recent non-null values by `feature_timestamp` when several records share an ID). For views tied directly to a BigQuery source, all values are returned and every row must have a unique ID. The method depends on the online store's serving type; this page covers Bigtable online serving, and the Optimized online serving page covers Optimized online serving (Deprecated).

## Signature / Usage

### Single entity ID, one entity ID column (REST)

Send a `POST` request with `featureViews.fetchFeatureValues`:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```

Adapted (not in the official docs): quoted the field names `data_key`, `key` and `data_format` so the body is valid JSON.

```json
{
  "data_key": { "key": "ENTITY_ID" },
  "data_format": "FORMAT"
}
```

Save the body as `request.json` and send it:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
```

Start of the sample response:

```text
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
```

### Single entity ID, one entity ID column (Python)

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read("ENTITY_ID")
```

### Single entity ID, multiple entity ID columns

Same request line and `curl` command as above.

Adapted (not in the official docs): quoted the field names `data_key`, `composite_key`, `parts` and `data_format` so the body is valid JSON.

```json
{
  "data_key": { "composite_key": { "parts": ["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"] } },
  "data_format": "FORMAT"
}
```

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read(["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"])
```

### A set of entities (Preview, `v1beta1`)

Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support. Send a `POST` request with `featureViews.streamingFetchFeatureValues` in `v1beta1`:

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues
```

Adapted (not in the official docs): quoted the field names `data_keys`, `key` and `feature_view` so the body is valid JSON.

```json
[
  {
    "data_keys": [{"key": "ENTITY_ID_1"}, {"key": "ENTITY_ID_2"}],
    "feature_view": "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  },
  {
    "data_keys": [{"key": "ENTITY_ID_3"}, {"key": "ENTITY_ID_4"}],
    "feature_view": "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  }
]
```

Python:

```python
from google.cloud.aiplatform_v1beta1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1beta1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"LOCATION_ID-aiplatform.googleapis.com"}
)

feature_view = "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"

keys_list=[
    ["ENTITY_ID_1","ENTITY_ID_2"],
    ["ENTITY_ID_3","ENTITY_ID_4"]
  ]

requests = []

for keys in keys_list:
  requests.append(
    feature_online_store_service_pb2.StreamingFetchFeatureValuesRequest(
      feature_view=feature_view,
      data_keys=[
          feature_online_store_service_pb2.FeatureViewDataKey(key=key)
          for key in keys
      ]
    )
  )

responses = data_client.streaming_fetch_feature_values(
    requests=iter(requests)
)
responses = [response for response in responses]
```

## Options / Props

| Name | Description |
|------|-------------|
| `LOCATION_ID` | Region where the online store is located, such as `us-central1`. |
| `PROJECT_ID` | Your project ID. |
| `FEATUREONLINESTORE_NAME` | The name of the online store containing the feature view. |
| `FEATUREVIEW_NAME` | The name of the feature view from which you want to serve feature values. |
| `ENTITY_ID` | The value of the ID column in the feature record from which you want to serve the latest feature values. |
| `ENTITY_ID_PART_1`, `ENTITY_ID_PART_2`, and `ENTITY_ID_PART_3` | The parts of the entity ID in the entity ID columns configured for the feature view. These parts constitute the unique entity ID for the feature record. |
| `ENTITY_ID_1`, `ENTITY_ID_2`, `ENTITY_ID_3`, and `ENTITY_ID_4` | The entity IDs from which you want to serve the latest feature values. Grouping the entity IDs as multiple nested lists in a request can help reduce latency, as Feature Store performs a separate read operation for each nested list of IDs. |
| `FORMAT` | Optional. The format in which you want to fetch the feature values: `KEY_VALUE` or `PROTO_STRUCT`. |

## Notes

- Use Bigtable online serving samples only if the online store is configured for Bigtable online serving.
- Corrected from the official docs: the source REST bodies `{ data_key: { key: "ENTITY_ID" }, data_format: "FORMAT" }`, `{ data_key: { composite_key: { parts: [...] } }, data_format: "FORMAT" }` and `[ { data_keys: [{key: "ENTITY_ID_1"}, ...], feature_view: "projects/..." }, ... ]` use unquoted field names, which are not valid JSON; the field names themselves are kept in snake_case as the source writes them.
- The Discovery document (`aiplatform.v1beta1`, `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesRequest`) gives the request fields `dataKeys` and `dataFormat` and takes the feature view as the path parameter `featureView`; the source's JSON array of requests with an in-body `feature_view` is kept as written and is not confirmed in the official docs.
- The source also shows PowerShell forms and full multi-feature response samples; the streaming response is a list of `data { key_values { ... } data_key { key: ... } }` entries.
- The Python samples need the latest Python SDK; the source says to run `pip3 install --upgrade --quiet google-cloud-aiplatform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [serve-feature-values-optimized.md](./serve-feature-values-optimized.md)
- [create-featureview.md](./create-featureview.md)
- [featureview-direct-write.md](./featureview-direct-write.md)
