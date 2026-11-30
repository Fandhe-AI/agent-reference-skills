---
source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/export-data
---

# Export analytics data

Export analytics data (CSV or newline-delimited JSON) from Apigee Analytics to Cloud Storage or BigQuery. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Steps: configure the repository, create a datastore, export (asynchronous), check the export status, read the data.

## Signature / Usage

### Test a datastore configuration

POST to `/organizations/{org}/analytics/datastores:test` before creating the datastore; Apigee does not validate the configuration at creation.

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/analytics/datastores:test" \
  -X POST \
  -H "Content-type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d \
  '{
    "displayName": "My Cloud Storage datastore",
    "targetType": "gcs",
    "datastoreConfig": {
      "projectId": "my-project",
      "bucketName": "my-bucket",
      "path": "my/analytics/path"
    }
  }'
```

### Create a Cloud Storage datastore

POST to `/organizations/{org}/analytics/datastores` (same body).

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/analytics/datastores" \
  -X POST \
  -H "Content-type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d \
  '{
    "displayName": "My Cloud Storage datastore",
    "targetType": "gcs",
    "datastoreConfig": {
      "projectId": "my-project",
      "bucketName": "my-bucket",
      "path": "my/analytics/path"
    }
  }'
```

### Create a BigQuery datastore

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/analytics/datastores" \
  -X POST \
  -H "Content-type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d \
  '{
    "displayName": "My BigQuery datastore",
    "targetType": "bigquery",
    "datastoreConfig": {
      "projectId": "my-project",
      "datasetName": "mybigquery",
      "tablePrefix": "bqprefix"
    }
  }'
```

### Export to Cloud Storage

POST to `/organizations/{org}/environments/{env}/analytics/exports`; the response has `state` `enqueued` and a `self` URL.

Adapted (not in the official docs): `datastoreName` is changed to "My Cloud Storage datastore", the `displayName` of the datastore created above.

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/analytics/exports" \
  -X POST \
  -H "Content-type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d \
  '{
    "name": "Export raw results to Cloud Storage",
    "description": "Export raw results to Cloud Storage for last 24 hours",
    "dateRange": {
      "start": "2020-06-08",
      "end": "2020-06-09"
    },
    "outputFormat": "json",
    "datastoreName": "My Cloud Storage datastore"
  }'
```

### Export to BigQuery (CSV)

Adapted (not in the official docs): `datastoreName` is changed to "My BigQuery datastore", the `displayName` of the datastore created above.

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/analytics/exports" \
  -X POST \
  -H "Content-type:application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d \
  '{
    "name": "Export query results to BigQuery",
    "description": "One-time export to BigQuery",
    "dateRange": {
      "start": "2018-06-08",
      "end": "2018-06-09"
    },
    "outputFormat": "csv",
    "csvDelimiter": ",",
    "datastoreName": "My BigQuery datastore"
  }'
```

The exported CSV creates a BigQuery table with this prefix:

```text
<PREFIX>_<EXPORT_DATE>_api_<UUID>_from_<FROM_DATE>_to_<TO_DATE>
```

### Check export status

GET `/organizations/{org}/environments/{env}/analytics/exports/{exportId}` (list all: omit `{exportId}`).

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/analytics/exports/4d6d94ad-a33b-4572-8dba-8677c9c4bd98" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

### Delete a datastore

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/analytics/datastores/c7d3b5aq-1c64-3389-9c43-b211b60de35b" \
  -X DELETE \
  -H "Authorization: Bearer $TOKEN"
```

## Options / Props

### Datastore properties

| Datastore | Property | Required |
|---|---|---|
| Cloud Storage | Project ID (`projectId`), Bucket Name (`bucketName`, must exist), Path (`path`) | Yes |
| BigQuery | Project ID (`projectId`), Dataset Name (`datasetName`, must exist), Table Prefix (`tablePrefix`) | Yes |

### Export request properties

| Property | Description | Required? |
|---|---|---|
| `name` | Name of the export request. | Yes |
| `description` | Description of the export request. | No |
| `dateRange` | `start` and `end` in `yyyy-mm-dd`; can only span one day; begins 00:00:00 UTC on `start` and ends 00:00:00 UTC on `end`. | Yes |
| `outputFormat` | `json` or `csv`. | Yes |
| `csvDelimiter` | Delimiter if `outputFormat` is `csv`; default comma; supported: comma, pipe (`\|`), tab (`\t`). | No |
| `datastoreName` | Name of the datastore containing the definition of your datastore. | Yes |

### Required IAM

| Repository | Service agent roles | Alternative permissions |
|---|---|---|
| Cloud Storage | BigQuery Job User, Storage Admin | `bigquery.jobs.create`, `storage.objects.create`, `storage.objects.delete`, `storage.objects.list` |
| BigQuery | BigQuery Job User, BigQuery Data Editor | `bigquery.datasets.create`, `bigquery.datasets.get`, `bigquery.jobs.create`, `bigquery.tables.create`, `bigquery.tables.get`, `bigquery.tables.updateData` |

## Notes

- Free and trial accounts cannot export. Pay-as-you-go: the Apigee API Analytics add-on must be enabled; if it is disabled for more than 30 days the API is inaccessible. You need Apigee Analytics Editor and Apigee Org Administrator permissions; the export API requires an organization administrator.
- The service account is the Apigee Service Agent `service-project-number@gcp-sa-apigee.iam.gserviceaccount.com`; the Cloud Storage export also needs the BigQuery API enabled. Storage Admin is broad: the source lists narrower permissions above for a custom role, and changes take a minute or more to take effect.
- BigQuery for US or EU analytics regions: the dataset Data location must be `us` or `eu` multi-region; to use an individual region export to a Cloud Storage bucket in that region and load it into BigQuery.
- Quota: 500 calls per day per organization on the exports API; exceeding it returns HTTP 429. Exporting over 100 GBs to BigQuery may take up to 3 to 4 minutes.
- `state` values: `enqueued`, `running`, `completed`, `failed`; `executionTime` is "0 seconds" when no data is exported.
- Deleting a datastore is irreversible; try it in a disposable project first.
- Corrected from the official docs: `"datastoreName": "My Cloud Storage data repository"` and `"datastoreName": "My BigQuery data repository"`. The datastores are created with `displayName` "My Cloud Storage datastore" / "My BigQuery datastore", and `datastoreName` is the "Name of the preconfigured datastore" (Apigee v1 Discovery document, `GoogleCloudApigeeV1ExportRequest`); the source's own request-body example also uses `"datastoreName": "My Cloud Storage datastore"`.
- Source inconsistency: the source marks `outputFormat` as required, while the Apigee v1 Discovery document marks it optional (default `json`).
- Omitted: datastore update (PUT), list/get datastore and list-exports calls and response examples, and the Console steps. `$TOKEN` is an OAuth 2.0 access token.
- Distance: Cloud Storage and BigQuery themselves are covered by `gcp-storage` and `gcp-bigquery`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/analytics/export-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [analytics-services-overview.md](./analytics-services-overview.md)
- [create-custom-reports.md](./create-custom-reports.md)
