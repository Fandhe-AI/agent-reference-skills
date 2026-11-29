---
source: https://docs.cloud.google.com/vision/product-search/docs/operation-status
---

# Getting operation status

Several Product Search requests are long-running: product set creation via bulk import, purging a product set, and purging orphaned products. They return a JSON with an operation ID that you can use to get the status of the operation.

## Signature / Usage

A batch delete (`purge`) request returns the following JSON; the operation ID here is `bc4e1d412863e626`:

```json
{
"name": "projects/project-id/locations/location-id/operations/bc4e1d412863e626"
}
```

### Get operation status (REST)

HTTP method and URL:

```text
GET https://vision.googleapis.com/v1/locations/location-id/operations/operation-id
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: project-id" \
     "https://vision.googleapis.com/v1/locations/location-id/operations/operation-id"
```

Output for a completed product set purge operation:

```json
{
  "name": "locations/location-id/operations/operation-id",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.BatchOperationMetadata",
    "state": "SUCCESSFUL",
    "submitTime": "2019-09-04T15:58:39.131591882Z",
    "endTime": "2019-09-04T15:58:43.099020580Z"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.PurgeProductsRequest",
    "parent": "projects/project-id/locations/location-id",
    "productSetPurgeConfig": {
      "productSetId": "project-set-id"
    },
    "force": true
  }
}
```

Output for a completed purge orphaned products operation:

```json
{
  "name": "locations/location-id/operations/operation-id",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.BatchOperationMetadata",
    "state": "SUCCESSFUL",
    "submitTime": "2019-09-04T16:08:38.278197397Z",
    "endTime": "2019-09-04T16:08:45.075778639Z"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.PurgeProductsRequest",
    "parent": "projects/project-id/locations/location-id",
    "deleteOrphanProducts": true,
    "force": true
  }
}
```

## Notes

- Replacements: `PROJECT_ID` is your Google Cloud project ID; `LOCATION_ID` is a valid location identifier (`us-west1`, `us-east1`, `europe-west1`, and `asia-east1`); `OPERATION_ID` is the ID of your operation, the last element of its name (operation name `projects/PROJECT_ID/locations/LOCATION_ID/operations/bc4e1d412863e626`, operation id `bc4e1d412863e626`). The examples write these values in lower case (`project-id`, `location-id`, `operation-id`).
- Source inconsistency: the purge response example shows the name `projects/project-id/locations/location-id/operations/bc4e1d412863e626`, while the GET URL and the status outputs use `locations/location-id/operations/operation-id`. Use the last element of the operation name as the operation ID, as the source says.
- The status outputs show `type.googleapis.com/google.cloud.vision.v1.PurgeProductsRequest` as the `response` `@type`. In the Discovery document `PurgeProductsRequest` is the request schema of the `PurgeProducts` method, and the `products.purge` description names only `BatchOperationMetadata` (for `Operation.metadata`) and no response type; this `@type` is not confirmed in the official docs, and the outputs are kept verbatim as the source writes them.
- Purge operations delete products: according to the Discovery description of `products.purge`, it deletes all products in a product set or all products that are in no product set, and the deletion cannot be undone (the sample responses show `"force": true`). Try them in a disposable project first.
- The source also shows a PowerShell form of the request.
- Source: https://docs.cloud.google.com/vision/product-search/docs/operation-status (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-product-set-search-products.md](./create-product-set-search-products.md)
- [csv-format.md](./csv-format.md)
