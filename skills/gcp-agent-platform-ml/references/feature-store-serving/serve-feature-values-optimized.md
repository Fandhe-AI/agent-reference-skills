---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values
---

# Serve Feature Values with Optimized Online Serving

Online stores configured for Optimized online serving (Deprecated) serve feature values from a public endpoint or from a dedicated serving endpoint over Private Service Connect. Use these samples only if the online store is configured for Optimized online serving.

## Signature / Usage

### Public endpoint, step 1: get the public endpoint domain name

Send a `GET` request with `featureOnlineStores.get`:

```text
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME"
```

You should receive a JSON response similar to the following; you need `PUBLIC_ENDPOINT_DOMAIN_NAME` in the next step:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME_1",
  "createTime": "2023-09-06T23:25:04.256314Z",
  "updateTime": "2023-09-06T23:25:04.256314Z",
  "etag": "AMEw9yMgoV0bAsYuKwVxz4Y7lOmxV7riNVHg217KaQAKORqvdqGCrQ1DIt8yHgoGXf8=",
  "state": "STABLE",
  "dedicatedServingEndpoint": {
    "publicEndpointDomainName": "PUBLIC_ENDPOINT_DOMAIN_NAME"
  },
  "optimized": {}
}
```

### Public endpoint, step 2: fetch feature values for an entity ID (REST)

Send a `POST` request with `featureViews.fetchFeatureValues` to the public endpoint domain:

```text
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```

Adapted (not in the official docs): quoted the field names `data_key`, `key` and `data_format` so the body is valid JSON.

```json
{
  "data_key": { "key": "ENTITY_ID" },
  "data_format": "FORMAT"
}
```

### Public endpoint, step 2: fetch feature values for an entity ID (Python)

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"PUBLIC_ENDPOINT_DOMAIN_NAME"}
)
data_client.fetch_feature_values(
  request=feature_online_store_service_pb2.FetchFeatureValuesRequest(
    feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
    data_key=feature_online_store_service_pb2.FeatureViewDataKey(key=f"ENTITY_ID"),
    data_format=feature_online_store_service_pb2.FeatureViewDataFormat.FORMAT,
  )
)
```

### Private Service Connect

Steps in the source: retrieve the service attachment string from the online store details (the same `featureOnlineStores.get` request as above; the response holds `serviceAttachment: "SERVICE_ATTACHMENT_STRING"`), create a Private Service Connect endpoint in the Google Cloud console with `SERVICE_ATTACHMENT_STRING` as the **Target service**, note the endpoint's IP address (in the **IP addresses** column of the **Connected endpoints** tab on the **Private Service Connect** page), then connect over gRPC:

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.services.feature_online_store_service.transports.grpc import FeatureOnlineStoreServiceGrpcTransport
import grpc

data_client = FeatureOnlineStoreServiceClient(
  transport = FeatureOnlineStoreServiceGrpcTransport(
    # Add the IP address of the Endpoint you just created.
    channel = grpc.insecure_channel("ENDPOINT_IP:10002")
  )
)
```

## Options / Props

| Name | Description |
|------|-------------|
| `PUBLIC_ENDPOINT_DOMAIN_NAME` | The public endpoint domain name for the online store instance that you retrieved using the `featureOnlineStores.get` method. |
| `LOCATION_ID` | Region where the online store is located, such as `us-central1`. |
| `PROJECT_ID` | Your project ID. |
| `FEATUREONLINESTORE_NAME` | The name of the online store containing the feature view. |
| `FEATUREVIEW_NAME` | The name of the feature view from which you want to serve feature values. |
| `ENTITY_ID` | The value of the ID column in the feature record from which you want to serve the latest feature values. |
| `FORMAT` | Optional. The format used to fetch the feature values: `KEY_VALUE` or `PROTO_STRUCT`. The proto `Struct` format doesn't support the bytes feature value type; to fetch bytes values, use JSON as the response format. |
| `ENDPOINT_IP` | The IP address of the endpoint in the **IP addresses** column on the **Private Service Connect** page. |

## Notes

- Corrected from the official docs: the source REST body `{ data_key: { key: "ENTITY_ID" }, data_format: "FORMAT" }` uses unquoted field names, which are not valid JSON; the field names are kept in snake_case as the source writes them.
- Left out: the source's Private Service Connect fetch sample (`data_client.fetch_feature_values(request=feature_online_store_service_pb2.FetchFeatureValuesRequest(... data_key=feature_online_store_service_pb2.FeatureViewDataKey(ENTITY_ID), data_format=feature_online_store_service_pb2.FeatureViewDataFormat.PROTO_STRUCT, ...))`). It uses `feature_online_store_service_pb2`, which the connection sample doesn't import, and passes `ENTITY_ID` positionally where the other samples use `FeatureViewDataKey(key=...)`. The public-endpoint Python sample above shows the same `fetch_feature_values` call with its import.
- The source connects to the Private Service Connect endpoint with `grpc.insecure_channel("ENDPOINT_IP:10002")`, as shown.
- If you encounter a serving error following a failed sync, the source says to contact Support.
- Deprecated: "Gemini Enterprise Agent Platform Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." The source recommends migrating to Bigtable online serving, and using Vector Search to store and serve embeddings (Vector Search is covered by `gcp-agent-platform`).
- Source inconsistency: the deprecations table (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28) gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- The source also shows PowerShell forms and a sample response.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [serve-feature-values.md](./serve-feature-values.md)
- [create-featureview.md](./create-featureview.md)
