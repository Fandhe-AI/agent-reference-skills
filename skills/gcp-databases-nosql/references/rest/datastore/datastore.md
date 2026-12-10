---
source:
  - https://datastore.googleapis.com/$discovery/rest?version=v1
  - https://datastore.googleapis.com/$discovery/rest?version=v1beta3
  - https://datastore.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Datastore API REST API (datastore)

## Signature / Usage

Base URL: `https://datastore.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datastore.projects.allocateIds`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:allocateIds`
- Allocates IDs for the given keys, which is useful for referencing an entity before it is inserted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`AllocateIdsRequest` (v1)](../../rest-schemas/datastore/datastore.md#allocateidsrequest), [`AllocateIdsRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#allocateidsrequest-v1beta3); Response: [`AllocateIdsResponse`](../../rest-schemas/datastore/datastore.md#allocateidsresponse) (same fields in v1, v1beta3; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.beginTransaction`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:beginTransaction`
- Begins a new transaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`BeginTransactionRequest` (v1)](../../rest-schemas/datastore/datastore.md#begintransactionrequest), [`BeginTransactionRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#begintransactionrequest-v1beta3); Response: `BeginTransactionResponse`
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.commit`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:commit`
- Commits a transaction, optionally creating, deleting or modifying some entities.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`CommitRequest` (v1)](../../rest-schemas/datastore/datastore.md#commitrequest), [`CommitRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#commitrequest-v1beta3); Response: [`CommitResponse`](../../rest-schemas/datastore/datastore.md#commitresponse) (same fields in v1, v1beta3; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions`, `singleUseTransaction` (v1 only). Send only the fields of the version you call.

### `datastore.projects.export`

- Versions: v1, v1beta1
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:export`
- Exports a copy of all or a subset of entities from Google Cloud Datastore to another storage system, such as Google Cloud Storage. Recent updates to entities may not be reflected in the export. The export occurs in the background and its progress can be monitored and managed via the Operation resource that is created. The output of an export may only be used once the associated operation is done. If an export operation is cancelled before completion it may leave partial data behind in Google Cloud Storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleDatastoreAdminV1ExportEntitiesRequest` (v1)](../../rest-schemas/datastore/datastore.md#googledatastoreadminv1exportentitiesrequest), [`GoogleDatastoreAdminV1beta1ExportEntitiesRequest` (v1beta1)](../../rest-schemas/datastore/datastore.md#googledatastoreadminv1beta1exportentitiesrequest); Response: `GoogleLongrunningOperation`

### `datastore.projects.import`

- Versions: v1, v1beta1
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:import`
- Imports entities into Google Cloud Datastore. Existing entities with the same key are overwritten. The import occurs in the background and its progress can be monitored and managed via the Operation resource that is created. If an ImportEntities operation is cancelled, it is possible that a subset of the data has already been imported to Cloud Datastore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleDatastoreAdminV1ImportEntitiesRequest` (v1)](../../rest-schemas/datastore/datastore.md#googledatastoreadminv1importentitiesrequest), [`GoogleDatastoreAdminV1beta1ImportEntitiesRequest` (v1beta1)](../../rest-schemas/datastore/datastore.md#googledatastoreadminv1beta1importentitiesrequest); Response: `GoogleLongrunningOperation`

### `datastore.projects.indexes.create`

- Versions: v1
- `POST https://datastore.googleapis.com/v1/projects/{projectId}/indexes`
- Creates the specified index. A newly created index's initial state is `CREATING`. On completion of the returned google.longrunning.Operation, the state will be `READY`. If the index already exists, the call will return an `ALREADY_EXISTS` status. During index creation, the process could result in an error, in which case the index will move to the `ERROR` state. The process can be recovered by fixing the data that caused the error, removing the index with delete, then re-creating the index with create. Indexes with a single property cannot be created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleDatastoreAdminV1Index`; Response: `GoogleLongrunningOperation`

### `datastore.projects.indexes.delete`

- Versions: v1
- `DELETE https://datastore.googleapis.com/v1/projects/{projectId}/indexes/{indexId}`
- Deletes an existing index. An index can only be deleted if it is in a `READY` or `ERROR` state. On successful execution of the request, the index will be in a `DELETING` state. And on completion of the returned google.longrunning.Operation, the index will be removed. During index deletion, the process could result in an error, in which case the index will move to the `ERROR` state. The process can be recovered by fixing the data that caused the error, followed by calling delete again.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningOperation`

### `datastore.projects.indexes.get`

- Versions: v1
- `GET https://datastore.googleapis.com/v1/projects/{projectId}/indexes/{indexId}`
- Gets an index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleDatastoreAdminV1Index`

### `datastore.projects.indexes.list`

- Versions: v1
- `GET https://datastore.googleapis.com/v1/projects/{projectId}/indexes`
- Lists the indexes that match the specified filters. Datastore uses an eventually consistent query to fetch the list of indexes and may occasionally return stale results.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleDatastoreAdminV1ListIndexesResponse`

### `datastore.projects.lookup`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:lookup`
- Looks up entities by key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`LookupRequest` (v1)](../../rest-schemas/datastore/datastore.md#lookuprequest), [`LookupRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#lookuprequest-v1beta3); Response: [`LookupResponse` (v1)](../../rest-schemas/datastore/datastore.md#lookupresponse), [`LookupResponse` (v1beta3)](../../rest-schemas/datastore/datastore.md#lookupresponse-v1beta3)
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.operations.cancel`

- Versions: v1
- `POST https://datastore.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `datastore.projects.operations.delete`

- Versions: v1
- `DELETE https://datastore.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `datastore.projects.operations.get`

- Versions: v1
- `GET https://datastore.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningOperation`

### `datastore.projects.operations.list`

- Versions: v1
- `GET https://datastore.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `datastore.projects.reserveIds`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:reserveIds`
- Prevents the supplied keys' IDs from being auto-allocated by Cloud Datastore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`ReserveIdsRequest` (v1)](../../rest-schemas/datastore/datastore.md#reserveidsrequest), [`ReserveIdsRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#reserveidsrequest-v1beta3); Response: `ReserveIdsResponse`
- Request body fields that not every version has (Discovery documents): `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.rollback`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:rollback`
- Rolls back a transaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`RollbackRequest` (v1)](../../rest-schemas/datastore/datastore.md#rollbackrequest), [`RollbackRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#rollbackrequest-v1beta3); Response: `RollbackResponse`
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.runAggregationQuery`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:runAggregationQuery`
- Runs an aggregation query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`RunAggregationQueryRequest` (v1)](../../rest-schemas/datastore/datastore.md#runaggregationqueryrequest), [`RunAggregationQueryRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#runaggregationqueryrequest-v1beta3); Response: [`RunAggregationQueryResponse` (v1)](../../rest-schemas/datastore/datastore.md#runaggregationqueryresponse), [`RunAggregationQueryResponse` (v1beta3)](../../rest-schemas/datastore/datastore.md#runaggregationqueryresponse-v1beta3)
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### `datastore.projects.runQuery`

- Versions: v1, v1beta3
- `POST https://datastore.googleapis.com/v1/projects/{projectId}:runQuery`
- Queries for entities.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`RunQueryRequest` (v1)](../../rest-schemas/datastore/datastore.md#runqueryrequest), [`RunQueryRequest` (v1beta3)](../../rest-schemas/datastore/datastore.md#runqueryrequest-v1beta3); Response: [`RunQueryResponse` (v1)](../../rest-schemas/datastore/datastore.md#runqueryresponse), [`RunQueryResponse` (v1beta3)](../../rest-schemas/datastore/datastore.md#runqueryresponse-v1beta3)
- Request body fields that not every version has (Discovery documents): `databaseId`, `requestOptions` (v1 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `datastore.projects.indexes.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT_ID/indexes/INDEX_ID HTTP/1.1
Host: datastore.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datastore.projects.allocateIds` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.beginTransaction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.commit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. Project ID against which to make the request. |

### `datastore.projects.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. Project ID against which to make the request. |

### `datastore.projects.indexes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Project ID against which to make the request. |

### `datastore.projects.indexes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Project ID against which to make the request. |
| `indexId` | path | string | yes | The resource ID of the index to delete. |

### `datastore.projects.indexes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Project ID against which to make the request. |
| `indexId` | path | string | yes | The resource ID of the index to get. |

### `datastore.projects.indexes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Project ID against which to make the request. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. If zero, then all results will be returned. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleDatastoreAdminV1ListIndexesResponse`); pass its value as `pageToken`. |

### `datastore.projects.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datastore.projects.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datastore.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datastore.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `datastore.projects.reserveIds` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.runAggregationQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

### `datastore.projects.runQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the project against which to make the request. |

## Notes

- Generated from the Discovery document(s) v1, v1beta3, v1beta1 of `datastore` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datastore.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260818) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datastore.v1.json, v1beta3 (revision 20260323) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datastore.v1beta3.json, v1beta1 (revision 20260323) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datastore.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datastore/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`datastore` v1 revision 20260818, v1beta3 revision 20260323, v1beta1 revision 20260323) each list 90 endpoints of the form `https://datastore.LOCATION.rep.googleapis.com/` (Regional Endpoint) and `https://batch-datastore.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://datastore.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://datastore.africa-south1.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Source: https://datastore.googleapis.com/$discovery/rest?version=v1, https://datastore.googleapis.com/$discovery/rest?version=v1beta3, https://datastore.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
