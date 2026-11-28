---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/featureview-direct-write
---

# Write Features Directly to a Feature View

Preview. If the online store uses Bigtable online serving, you can write feature values directly to a feature view without updating the BigQuery data source: update values for an existing entity ID or add a new entity ID with its values. Use it to write faster than batch sync while keeping data freshness at 100 ms or less, or to retrieve the timestamp at which a feature was written to the online store. This is Feature Store on Gemini Enterprise Agent Platform (formerly Vertex AI Feature Store).

## Signature / Usage

### Write features to an entity (REST, v1beta1)

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:directWrite
```

Adapted (not in the official docs): changed the `feature_view` value from `LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/...` to the resource name format `projects/...` given by the Discovery document, and wrapped the `data_key_and_feature_values` object in an array (`"data_key_and_feature_values": [{ ... }]`), the type the Discovery document gives the field.

```json
[
  {
      "feature_view": "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      "data_key_and_feature_values": [{
        "data_key": {
          "key": "ENTITY_ID"
        },
        "features": [{
          "name": "FEATURE_1",
          "value_and_timestamp": {
            "value": {
              "string_value": "FEATURE_1_VALUE"
            }
          }
        },
        {
          "name": "FEATURE_2",
          "value_and_timestamp": {
            "value": {
              "string_value": "FEATURE_2_VALUE"
            }
          }
        }
      ]
    }]
  }
]
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:directWrite"
```

You should receive a JSON response similar to the following:

```json
{
  "status": {},
  "writeResponses": [
    {
      "dataKey": {
        "key": "ENTITY_ID"
      },
      "onlineStoreWriteTime": "2025-04-01T01:30:09.525061Z"
    }
  ]
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `LOCATION_ID` | Region for the feature view where you want to write the features, such as `us-central1`. |
| `PROJECT_ID` | Your project ID. |
| `FEATUREONLINESTORE_NAME` | Online store instance containing the feature view. |
| `FEATUREVIEW_NAME` | Feature view to write to. |
| `ENTITY_ID` | Entity ID for which to add feature values. |
| `FEATURE_1`, `FEATURE_2` | Features to add. |
| `FEATURE_1_VALUE`, `FEATURE_2_VALUE` | Their values. |

## Notes

- Preview: "subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Requires Bigtable online serving. If the online store is configured for Optimized online serving (Deprecated), you can't write features directly to a feature view within that online store.
- Deprecated: "Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- Source inconsistency: the deprecations table gives February 17, 2026 as the deprecation date and February 17, 2027 as the shutdown date for this row, while the notice says "Beginning on May 17, 2026, no new features will be added"; both are kept as written.
- The BigQuery data source is not updated by direct writes. During data sync, the feature view takes the value with the most recent timestamp: if you write directly and later update the same feature in BigQuery, the next sync applies the BigQuery value.
- If a feature column is used in several feature views, write the same update to each feature view separately.
- Direct write cannot add or remove feature columns, and cannot delete existing feature values or entity IDs.
- The source's REST method is `featureViews.directWrite` in `v1beta1`; the Discovery document describes it as "Bidirectional streaming RPC to directly write to feature values in a feature view. Requests may not have a one-to-one mapping to responses and responses may be returned out-of-order to reduce latency." Its request schema (`GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequest`) lists only `dataKeyAndFeatureValues`, because the feature view is bound to the path parameter `featureView`. The proto definition shows the rest of the shape the source uses: the RPC takes a stream of requests (`rpc FeatureViewDirectWrite(stream FeatureViewDirectWriteRequest) returns (stream FeatureViewDirectWriteResponse)`, HTTP `post: "/v1beta1/{feature_view=projects/*/locations/*/featureOnlineStores/*/featureViews/*}:directWrite"`, `body: "*"`), which matches the source's JSON array of request messages, and `FeatureViewDirectWriteRequest` has the field `string feature_view = 1` next to `repeated DataKeyAndFeatureValues data_key_and_feature_values = 2` (`google/cloud/aiplatform/v1beta1/feature_online_store_service.proto`, https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/feature_online_store_service.proto, retrieved 2026-11-28).
- Corrected from the official docs: the source body sets `"feature_view": "LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"`; the Discovery document gives the feature view format `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` (pattern `^projects/[^/]+/locations/[^/]+/featureOnlineStores/[^/]+/featureViews/[^/]+$`), the form the serve-feature-values page uses.
- Corrected from the official docs: the source body sets `"data_key_and_feature_values": {` to a single object; in the `aiplatform.v1beta1` Discovery document `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequest.dataKeyAndFeatureValues` is an array of `GoogleCloudAiplatformV1beta1FeatureViewDirectWriteRequestDataKeyAndFeatureValues` ("Required. The data keys and associated feature values."), so the object is given as a one-element array.
- The source also shows a PowerShell form.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/featureview-direct-write (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-featureview.md](./create-featureview.md)
- [serve-feature-values.md](./serve-feature-values.md)
