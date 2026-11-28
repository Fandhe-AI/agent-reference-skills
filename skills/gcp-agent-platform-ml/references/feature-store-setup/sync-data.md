---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data
---

# Manually Start a Data Sync

For a feature view configured for scheduled data sync you can skip the wait for the next scheduled sync by starting a data sync manually with the `featureViews.sync` REST method.

## Signature / Usage

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:sync"
```

Response:

```json
{
  "featureViewSync": "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME/featureViewSyncs/OPERATION_ID"
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `LOCATION_ID` | Region where the online store is located, such as `us-central1` |
| `PROJECT_ID` | Your project ID |
| `FEATUREONLINESTORE_NAME` | The online store containing the feature view |
| `FEATUREVIEW_NAME` | The feature view whose data sync you start |

## Notes

- You can't manually trigger a data sync if the feature view uses continuous data sync; the data is then refreshed whenever the BigQuery data source is updated.
- Only one data sync operation can be active at a time for a feature view; a manual sync started during another sync starts after the ongoing one ends.
- To sync the data of a whole online store, sync every feature view in it.
- Data sync might involve costs for BigQuery resource usage; see "Optimize costs during sync" in the create-feature-view page.
- The source also shows PowerShell. The response gives the name of the `featureViewSync` resource; you can check it with the list data syncs page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [list-data-syncs.md](./list-data-syncs.md)
- [online-serving-types.md](./online-serving-types.md)
- [prepare-data-source.md](./prepare-data-source.md)
