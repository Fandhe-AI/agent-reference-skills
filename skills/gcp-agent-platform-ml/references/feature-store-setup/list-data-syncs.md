---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-data-syncs
---

# List Data Syncs in a Feature View

List the data sync operations executed for a feature view to check whether data is being synced from the BigQuery data source or whether a sync is in progress, with the `featureViewSyncs.list` REST method.

## Signature / Usage

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs"
```

Response:

```json
{
  "featureViewSyncs": [
    {
      "name": "PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID_1",
      "createTime": "2023-09-11T15:33:24.906716Z",
      "dataTransfer": {
        "endTime": "2023-09-11T15:33:43.615598Z"
      },
      "finalStatus": {
        "code": 13
      },
      "runTime": {
        "endTime": "2023-09-11T15:33:43.615598Z"
      }
    },
    {
      "name": "PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID_2",
      "createTime": "2023-09-06T23:48:00.670844Z",
      "dataTransfer": {
        "endTime": "2023-09-06T23:48:19.086848Z"
      },
      "finalStatus": {
        "code": 13
      },
      "runTime": {
        "endTime": "2023-09-06T23:48:19.086848Z"
      }
    }
  ]
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `LOCATION_ID` | Region where the online store is located, such as `us-central1` |
| `PROJECT_ID` | Your project ID |
| `FEATUREONLINESTORE_NAME` | The online store containing the feature view |
| `FEATUREVIEW_NAME` | The feature view whose data sync operations you list |

## Notes

- The sample response shows `finalStatus.code` as `13` in both entries; the source doesn't explain the code.
- The source also shows PowerShell.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/list-data-syncs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sync-data.md](./sync-data.md)
- [online-serving-types.md](./online-serving-types.md)
