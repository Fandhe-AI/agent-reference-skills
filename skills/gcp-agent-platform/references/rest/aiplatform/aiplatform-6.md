---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 6/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.featureOnlineStores.featureViews.searchNearestEntities`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+featureView}:searchNearestEntities`
- Search the nearest entities under a FeatureView. Search only works for indexable feature view; if a feature view isn't indexable, returns Invalid argument response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SearchNearestEntitiesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1searchnearestentitiesrequest), [`GoogleCloudAiplatformV1beta1SearchNearestEntitiesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1searchnearestentitiesrequest); Response: [`GoogleCloudAiplatformV1SearchNearestEntitiesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1searchnearestentitiesresponse), [`GoogleCloudAiplatformV1beta1SearchNearestEntitiesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1searchnearestentitiesresponse)

### `aiplatform.projects.locations.featureOnlineStores.featureViews.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featureOnlineStores.featureViews.streamingFetchFeatureValues`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+featureView}:streamingFetchFeatureValues`
- Bidirectional streaming RPC to fetch feature values under a FeatureView. Requests may not have a one-to-one mapping to responses and responses may be returned out-of-order to reduce latency.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesRequest`; Response: `GoogleCloudAiplatformV1beta1StreamingFetchFeatureValuesResponse`

### `aiplatform.projects.locations.featureOnlineStores.featureViews.sync`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+featureView}:sync`
- Triggers on-demand sync for the FeatureView.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SyncFeatureViewRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1syncfeatureviewrequest), [`GoogleCloudAiplatformV1beta1SyncFeatureViewRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1syncfeatureviewrequest); Response: [`GoogleCloudAiplatformV1SyncFeatureViewResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1syncfeatureviewresponse), [`GoogleCloudAiplatformV1beta1SyncFeatureViewResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1syncfeatureviewresponse)

### `aiplatform.projects.locations.featureOnlineStores.featureViews.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.featureOnlineStores.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of a single FeatureOnlineStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1FeatureOnlineStore` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1featureonlinestore), [`GoogleCloudAiplatformV1beta1FeatureOnlineStore` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1featureonlinestore)

### `aiplatform.projects.locations.featureOnlineStores.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featureOnlineStores.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/featureOnlineStores`
- Lists FeatureOnlineStores in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListFeatureOnlineStoresResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listfeatureonlinestoresresponse), [`GoogleCloudAiplatformV1beta1ListFeatureOnlineStoresResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listfeatureonlinestoresresponse)

### `aiplatform.projects.locations.featureOnlineStores.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featureOnlineStores.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featureOnlineStores.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.featureOnlineStores.operations.listWait`

- Versions: v1
- `GET https://aiplatform.googleapis.com/v1/{+name}:wait`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.featureOnlineStores.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featureOnlineStores.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the parameters of a single FeatureOnlineStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1FeatureOnlineStore` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1featureonlinestore), [`GoogleCloudAiplatformV1beta1FeatureOnlineStore` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1featureonlinestore); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `embeddingManagement` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.featureOnlineStores.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featureOnlineStores.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.featurestores.batchReadFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+featurestore}:batchReadFeatureValues`
- Batch reads Feature values from a Featurestore. This API enables batch reading Feature values, where each read instance in the batch may read Feature values of entities from one or more EntityTypes. Point-in-time correctness is guaranteed for Feature values of each read instance as of each instance's read timestamp.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchReadFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchreadfeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1BatchReadFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchreadfeaturevaluesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/featurestores`
- Creates a new Featurestore in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Featurestore` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1featurestore), [`GoogleCloudAiplatformV1beta1Featurestore` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1featurestore); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a single Featurestore. The Featurestore must not contain any EntityTypes or `force` must be set to true for the request to succeed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/entityTypes`
- Creates a new EntityType in a given Featurestore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1EntityType` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1entitytype), [`GoogleCloudAiplatformV1beta1EntityType` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1entitytype); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a single EntityType. The EntityType must not have any Features or `force` must be set to true for the request to succeed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.deleteFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:deleteFeatureValues`
- Delete Feature values from Featurestore. The progress of the deletion is tracked by the returned operation. The deleted feature values are guaranteed to be invisible to subsequent read operations after the operation is marked as successfully done. If a delete feature values operation fails, the feature values returned from reads and exports may be inconsistent. If consistency is required, the caller must retry the same delete request again and wait till the new operation returned is marked as successfully done.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DeleteFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1deletefeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1DeleteFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1deletefeaturevaluesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.exportFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:exportFeatureValues`
- Exports Feature values from all the entities of a target EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExportFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1exportfeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1ExportFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1exportfeaturevaluesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.features.batchCreate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/features:batchCreate`
- Creates a batch of Features in a given EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchCreateFeaturesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcreatefeaturesrequest), [`GoogleCloudAiplatformV1beta1BatchCreateFeaturesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcreatefeaturesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.features.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/features`
- Creates a new Feature in a given EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Feature` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1feature), [`GoogleCloudAiplatformV1beta1Feature` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1feature); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `monitoringConfig` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `featureStatsAndAnomaly`, `monitoringStats` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `aiplatform.projects.locations.featurestores.entityTypes.features.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a single Feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.features.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of a single Feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Feature` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1feature), [`GoogleCloudAiplatformV1beta1Feature` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1feature)

### `aiplatform.projects.locations.featurestores.entityTypes.features.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/features`
- Lists Features in a given EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListFeaturesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listfeaturesresponse), [`GoogleCloudAiplatformV1beta1ListFeaturesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listfeaturesresponse)

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.features.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the parameters of a single Feature.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Feature` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1feature), [`GoogleCloudAiplatformV1beta1Feature` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1feature); Response: [`GoogleCloudAiplatformV1Feature` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1feature), [`GoogleCloudAiplatformV1beta1Feature` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1feature)
- Request body fields that not every version has (Discovery documents): `monitoringConfig` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `featureStatsAndAnomaly`, `monitoringStats` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `aiplatform.projects.locations.featurestores.entityTypes.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of a single EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1EntityType` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1entitytype), [`GoogleCloudAiplatformV1beta1EntityType` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1entitytype)

### `aiplatform.projects.locations.featurestores.entityTypes.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featurestores.entityTypes.importFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:importFeatureValues`
- Imports Feature values into the Featurestore from a source storage. The progress of the import is tracked by the returned operation. The imported features are guaranteed to be visible to subsequent read operations after the operation is marked as successfully done. If an import operation fails, the Feature values returned from reads and exports may be inconsistent. If consistency is required, the caller must retry the same import request again and wait till the new operation returned is marked as successfully done. There are also scenarios where the caller can cause inconsistency. - Source data for import contains multiple distinct Feature values for the same entity ID and timestamp. - Source is modified during an import. This includes adding, updating, or removing source data and/or metadata. Examples of updating metadata include but are not limited to changing storage location, storage class, or retention policy. - Online serving cluster is under-provisioned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ImportFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1importfeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1ImportFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1importfeaturevaluesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/entityTypes`
- Lists EntityTypes in a given Featurestore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListEntityTypesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listentitytypesresponse), [`GoogleCloudAiplatformV1beta1ListEntityTypesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listentitytypesresponse)

### `aiplatform.projects.locations.featurestores.entityTypes.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.entityTypes.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.entityTypes.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.featurestores.entityTypes.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.entityTypes.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the parameters of a single EntityType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1EntityType` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1entitytype), [`GoogleCloudAiplatformV1beta1EntityType` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1entitytype); Response: [`GoogleCloudAiplatformV1EntityType` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1entitytype), [`GoogleCloudAiplatformV1beta1EntityType` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1entitytype)

### `aiplatform.projects.locations.featurestores.entityTypes.readFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:readFeatureValues`
- Reads Feature values of a specific entity of an EntityType. For reading feature values of multiple entities of an EntityType, please use StreamingReadFeatureValues.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReadFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readfeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1ReadFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readfeaturevaluesrequest); Response: [`GoogleCloudAiplatformV1ReadFeatureValuesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readfeaturevaluesresponse), [`GoogleCloudAiplatformV1beta1ReadFeatureValuesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readfeaturevaluesresponse)

### `aiplatform.projects.locations.featurestores.entityTypes.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featurestores.entityTypes.streamingReadFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:streamingReadFeatureValues`
- Reads Feature values for multiple entities. Depending on their size, data for different entities may be broken up across multiple responses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StreamingReadFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamingreadfeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1StreamingReadFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamingreadfeaturevaluesrequest); Response: [`GoogleCloudAiplatformV1ReadFeatureValuesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readfeaturevaluesresponse), [`GoogleCloudAiplatformV1beta1ReadFeatureValuesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readfeaturevaluesresponse)

### `aiplatform.projects.locations.featurestores.entityTypes.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.featurestores.entityTypes.writeFeatureValues`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+entityType}:writeFeatureValues`
- Writes Feature values of one or more entities of an EntityType. The Feature values are merged into existing entities if any. The Feature values to be written must have timestamp within the online storage retention.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1WriteFeatureValuesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writefeaturevaluesrequest), [`GoogleCloudAiplatformV1beta1WriteFeatureValuesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writefeaturevaluesrequest); Response: [`GoogleCloudAiplatformV1WriteFeatureValuesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writefeaturevaluesresponse), [`GoogleCloudAiplatformV1beta1WriteFeatureValuesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writefeaturevaluesresponse)

### `aiplatform.projects.locations.featurestores.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of a single Featurestore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Featurestore` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1featurestore), [`GoogleCloudAiplatformV1beta1Featurestore` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1featurestore)

### `aiplatform.projects.locations.featurestores.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: — (v1), [`GoogleIamV1GetIamPolicyRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googleiamv1getiampolicyrequest); Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featurestores.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/featurestores`
- Lists Featurestores in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListFeaturestoresResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listfeaturestoresresponse), [`GoogleCloudAiplatformV1beta1ListFeaturestoresResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listfeaturestoresresponse)

### `aiplatform.projects.locations.featurestores.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.featurestores.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.featurestores.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the parameters of a single Featurestore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Featurestore` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1featurestore), [`GoogleCloudAiplatformV1beta1Featurestore` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1featurestore); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.featurestores.searchFeatures`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+location}/featurestores:searchFeatures`
- Searches Features matching a query in a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SearchFeaturesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1searchfeaturesresponse), [`GoogleCloudAiplatformV1beta1SearchFeaturesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1searchfeaturesresponse)

### `aiplatform.projects.locations.featurestores.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.featurestores.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: — (v1), [`GoogleIamV1TestIamPermissionsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googleiamv1testiampermissionsrequest); Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.generateInstanceRubrics`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+location}:generateInstanceRubrics`
- Generates rubrics for a given prompt. A rubric represents a single testable criterion for evaluation. One input prompt could have multiple rubrics This RPC allows users to get suggested rubrics based on provided prompt, which can then be reviewed and used for subsequent evaluations.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateInstanceRubricsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateinstancerubricsrequest), [`GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateinstancerubricsrequest); Response: [`GoogleCloudAiplatformV1GenerateInstanceRubricsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateinstancerubricsresponse), [`GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateinstancerubricsresponse)

### `aiplatform.projects.locations.generateLossClusters`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+location}:generateLossClusters`
- Generates loss clusters from evaluation results. This is a statelss API method that would not modify the EvaluationSet resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateLossClustersRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatelossclustersrequest), [`GoogleCloudAiplatformV1beta1GenerateLossClustersRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatelossclustersrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.generateSyntheticData`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+location}:generateSyntheticData`
- Generates synthetic (artificial) data based on a description
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateSyntheticDataRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatesyntheticdatarequest), [`GoogleCloudAiplatformV1beta1GenerateSyntheticDataRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatesyntheticdatarequest); Response: [`GoogleCloudAiplatformV1GenerateSyntheticDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatesyntheticdataresponse), [`GoogleCloudAiplatformV1beta1GenerateSyntheticDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatesyntheticdataresponse)

### `aiplatform.projects.locations.generateUserScenarios`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+location}:generateUserScenarios`
- Generates user scenarios for agent evaluation.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateUserScenariosRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateuserscenariosrequest), [`GoogleCloudAiplatformV1beta1GenerateUserScenariosRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateuserscenariosrequest); Response: [`GoogleCloudAiplatformV1GenerateUserScenariosResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateuserscenariosresponse), [`GoogleCloudAiplatformV1beta1GenerateUserScenariosResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateuserscenariosresponse)

### `aiplatform.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationLocation`

### `aiplatform.projects.locations.getRagEngineConfig`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a RagEngineConfig.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1RagEngineConfig` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragengineconfig), [`GoogleCloudAiplatformV1beta1RagEngineConfig` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragengineconfig)

### `aiplatform.projects.locations.getSemanticGovernancePolicyEngine`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a SemanticGovernancePolicyEngine. A SemanticGovernancePolicyEngine is a singleton resource that is created when its parent is created, and deleted when its parent is deleted. This method retrieves the current state of the Semantic Governance Policy Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SemanticGovernancePolicyEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1semanticgovernancepolicyengine), [`GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1semanticgovernancepolicyengine)

### `aiplatform.projects.locations.hyperparameterTuningJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a HyperparameterTuningJob. Starts asynchronous cancellation on the HyperparameterTuningJob. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use JobService.GetHyperparameterTuningJob or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the HyperparameterTuningJob is not deleted; instead it becomes a job with a HyperparameterTuningJob.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`, and HyperparameterTuningJob.state is set to `CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelHyperparameterTuningJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelhyperparametertuningjobrequest), [`GoogleCloudAiplatformV1beta1CancelHyperparameterTuningJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelhyperparametertuningjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.hyperparameterTuningJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/hyperparameterTuningJobs`
- Creates a HyperparameterTuningJob
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1HyperparameterTuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1hyperparametertuningjob), [`GoogleCloudAiplatformV1beta1HyperparameterTuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1hyperparametertuningjob); Response: [`GoogleCloudAiplatformV1HyperparameterTuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1hyperparametertuningjob), [`GoogleCloudAiplatformV1beta1HyperparameterTuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1hyperparametertuningjob)

### `aiplatform.projects.locations.hyperparameterTuningJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a HyperparameterTuningJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.hyperparameterTuningJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a HyperparameterTuningJob
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1HyperparameterTuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1hyperparametertuningjob), [`GoogleCloudAiplatformV1beta1HyperparameterTuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1hyperparametertuningjob)

### `aiplatform.projects.locations.hyperparameterTuningJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/hyperparameterTuningJobs`
- Lists HyperparameterTuningJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListHyperparameterTuningJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listhyperparametertuningjobsresponse), [`GoogleCloudAiplatformV1beta1ListHyperparameterTuningJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listhyperparametertuningjobsresponse)

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/indexEndpoints`
- Creates an IndexEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1IndexEndpoint` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1indexendpoint), [`GoogleCloudAiplatformV1beta1IndexEndpoint` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1indexendpoint); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes an IndexEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.deployIndex`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+indexEndpoint}:deployIndex`
- Deploys an Index into this IndexEndpoint, creating a DeployedIndex within it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DeployIndexRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1deployindexrequest), [`GoogleCloudAiplatformV1beta1DeployIndexRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1deployindexrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.findNeighbors`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+indexEndpoint}:findNeighbors`
- Finds the nearest neighbors of each vector within the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1FindNeighborsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1findneighborsrequest), [`GoogleCloudAiplatformV1beta1FindNeighborsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1findneighborsrequest); Response: [`GoogleCloudAiplatformV1FindNeighborsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1findneighborsresponse), [`GoogleCloudAiplatformV1beta1FindNeighborsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1findneighborsresponse)

### `aiplatform.projects.locations.indexEndpoints.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets an IndexEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1IndexEndpoint` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1indexendpoint), [`GoogleCloudAiplatformV1beta1IndexEndpoint` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1indexendpoint)

### `aiplatform.projects.locations.indexEndpoints.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/indexEndpoints`
- Lists IndexEndpoints in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListIndexEndpointsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listindexendpointsresponse), [`GoogleCloudAiplatformV1beta1ListIndexEndpointsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listindexendpointsresponse)

### `aiplatform.projects.locations.indexEndpoints.mutateDeployedIndex`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+indexEndpoint}:mutateDeployedIndex`
- Update an existing DeployedIndex under an IndexEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DeployedIndex` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1deployedindex), [`GoogleCloudAiplatformV1beta1DeployedIndex` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1deployedindex); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.indexEndpoints.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.indexEndpoints.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.indexEndpoints.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexEndpoints.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates an IndexEndpoint.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1IndexEndpoint` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1indexendpoint), [`GoogleCloudAiplatformV1beta1IndexEndpoint` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1indexendpoint); Response: [`GoogleCloudAiplatformV1IndexEndpoint` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1indexendpoint), [`GoogleCloudAiplatformV1beta1IndexEndpoint` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1indexendpoint)

### `aiplatform.projects.locations.indexEndpoints.readIndexDatapoints`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+indexEndpoint}:readIndexDatapoints`
- Reads the datapoints/vectors of the given IDs. A maximum of 1000 datapoints can be retrieved in a batch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReadIndexDatapointsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readindexdatapointsrequest), [`GoogleCloudAiplatformV1beta1ReadIndexDatapointsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readindexdatapointsrequest); Response: [`GoogleCloudAiplatformV1ReadIndexDatapointsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readindexdatapointsresponse), [`GoogleCloudAiplatformV1beta1ReadIndexDatapointsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readindexdatapointsresponse)

### `aiplatform.projects.locations.indexEndpoints.undeployIndex`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+indexEndpoint}:undeployIndex`
- Undeploys an Index from an IndexEndpoint, removing a DeployedIndex from it, and freeing all resources it's using.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1UndeployIndexRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1undeployindexrequest), [`GoogleCloudAiplatformV1beta1UndeployIndexRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1undeployindexrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/indexes`
- Creates an Index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Index` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1index), [`GoogleCloudAiplatformV1beta1Index` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1index); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes an Index. An Index can only be deleted when all its DeployedIndexes had been undeployed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets an Index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Index` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1index), [`GoogleCloudAiplatformV1beta1Index` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1index)

### `aiplatform.projects.locations.indexes.import`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:import`
- Imports an Index from an external source (e.g., BigQuery).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ImportIndexRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/indexes`
- Lists Indexes in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListIndexesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listindexesresponse), [`GoogleCloudAiplatformV1beta1ListIndexesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listindexesresponse)

### `aiplatform.projects.locations.indexes.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.indexes.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.indexes.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.indexes.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates an Index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Index` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1index), [`GoogleCloudAiplatformV1beta1Index` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1index); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.indexes.removeDatapoints`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+index}:removeDatapoints`
- Remove Datapoints from an Index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RemoveDatapointsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1removedatapointsrequest), [`GoogleCloudAiplatformV1beta1RemoveDatapointsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1removedatapointsrequest); Response: [`GoogleCloudAiplatformV1RemoveDatapointsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1removedatapointsresponse), [`GoogleCloudAiplatformV1beta1RemoveDatapointsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1removedatapointsresponse)

### `aiplatform.projects.locations.indexes.upsertDatapoints`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+index}:upsertDatapoints`
- Add/update Datapoints into an Index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1UpsertDatapointsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1upsertdatapointsrequest), [`GoogleCloudAiplatformV1beta1UpsertDatapointsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1upsertdatapointsrequest); Response: [`GoogleCloudAiplatformV1UpsertDatapointsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1upsertdatapointsresponse), [`GoogleCloudAiplatformV1beta1UpsertDatapointsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1upsertdatapointsresponse)

### `aiplatform.projects.locations.interactions.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/interactions:create`
- Creates an interaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GenaiVertexV1CreateInteractionRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1createinteractionrequest), [`GenaiVertexV1beta1CreateInteractionRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1createinteractionrequest); Response: [`GenaiVertexV1Interaction` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1interaction), [`GenaiVertexV1beta1Interaction` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1interaction)

### `aiplatform.projects.locations.interactions.createStream`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/interactions:createStream`
- Creates an interaction and streams the response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GenaiVertexV1CreateInteractionRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1createinteractionrequest), [`GenaiVertexV1beta1CreateInteractionRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1createinteractionrequest); Response: [`GenaiVertexV1InteractionStreamingEvent` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1interactionstreamingevent), [`GenaiVertexV1beta1InteractionStreamingEvent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1interactionstreamingevent)

### `aiplatform.projects.locations.interactions.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes an interaction.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GenaiVertexV1DeleteInteractionResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1deleteinteractionresponse), [`GenaiVertexV1beta1DeleteInteractionResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1deleteinteractionresponse)

### `aiplatform.projects.locations.interactionsHttp.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}/cancel`
- Cancels an interaction by id. This only applies to background interactions that are still running.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.interactionsHttp.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/interactionsHttp`
- Creates a new interaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GenaiVertexV1CreateInteractionHttpRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1createinteractionhttprequest), [`GenaiVertexV1beta1CreateInteractionHttpRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1createinteractionhttprequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.interactionsHttp.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Retrieves the full details of a single interaction based on its `Interaction.id`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.learningSets.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.learningSets.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.learningSets.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.learningSets.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.learningSets.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `aiplatform.projects.locations.memoryBanks.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memoryBanks`
- Create a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1MemoryBank`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.memoryBanks.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Delete a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.memoryBanks.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Get a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1MemoryBank`

### `aiplatform.projects.locations.memoryBanks.ingestEvents`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:ingestEvents`
- Ingests events for a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1IngestEventsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1ingesteventsrequest), [`GoogleCloudAiplatformV1beta1IngestEventsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1ingesteventsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.memoryBanks.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/memoryBanks`
- List Memory Banks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListMemoryBanksResponse`

### `aiplatform.projects.locations.memoryBanks.memories.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories`
- Create a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Memory` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memory), [`GoogleCloudAiplatformV1beta1Memory` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memory); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `memoryType`, `structuredContent` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.memoryBanks.memories.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Delete a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.memoryBanks.memories.generate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories:generate`
- Generate memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateMemoriesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatememoriesrequest), [`GoogleCloudAiplatformV1beta1GenerateMemoriesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatememoriesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.memoryBanks.memories.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Get a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Memory` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memory), [`GoogleCloudAiplatformV1beta1Memory` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memory)

### `aiplatform.projects.locations.memoryBanks.memories.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/memories`
- List Memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListMemoriesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listmemoriesresponse), [`GoogleCloudAiplatformV1beta1ListMemoriesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listmemoriesresponse)

### `aiplatform.projects.locations.memoryBanks.memories.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.featureOnlineStores.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/featureOnlineStores/FEATURE_ONLINE_STORE HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.featureOnlineStores.featureViews.searchNearestEntities` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `featureView` | path | string | yes | Required. FeatureView resource format `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |

### `aiplatform.projects.locations.featureOnlineStores.featureViews.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/featureViews/{featureViewsId}`. |

### `aiplatform.projects.locations.featureOnlineStores.featureViews.streamingFetchFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `featureView` | path | string | yes | Required. FeatureView resource format `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |

### `aiplatform.projects.locations.featureOnlineStores.featureViews.sync` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `featureView` | path | string | yes | Required. Format: `projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |

### `aiplatform.projects.locations.featureOnlineStores.featureViews.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/featureViews/{featureViewsId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.featureOnlineStores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the FeatureOnlineStore resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |

### `aiplatform.projects.locations.featureOnlineStores.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.featureOnlineStores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list FeatureOnlineStores. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Lists the FeatureOnlineStores that match the filter expression. The following fields are supported: \* `create_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `update_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `labels`: Supports key-value equality and key presence. Examples: \* `create_time > "2020-01-01" OR update_time > "2020-01-01"` FeatureOnlineStores created or updated after 2020-01-01. \* `labels.env = "prod"` FeatureOnlineStores with label "env" set to "prod". |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported Fields: \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | The maximum number of FeatureOnlineStores to return. The service may return fewer than this value. If unspecified, at most 100 FeatureOnlineStores will be returned. The maximum value is 100; any value greater than 100 will be coerced to 100. |
| `pageToken` | query | string | no | A page token, received from a previous FeatureOnlineStoreAdminService.ListFeatureOnlineStores call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to FeatureOnlineStoreAdminService.ListFeatureOnlineStores must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListFeatureOnlineStoresResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.featureOnlineStores.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featureOnlineStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featureOnlineStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.featureOnlineStores.operations.listWait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/operations/{operationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.featureOnlineStores.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.featureOnlineStores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the FeatureOnlineStore. Format: `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the FeatureOnlineStore resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the non-empty fields present in the request will be overwritten. Set the update_mask to `*` to override all fields. Updatable fields: \* `labels` \* `description` \* `bigtable` \* `bigtable.auto_scaling` \* `bigtable.enable_multi_region_replica`. In the REST URL, send each path in lowerCamelCase: `bigtable.autoScaling`, `bigtable.enableMultiRegionReplica` (see Notes). |

### `aiplatform.projects.locations.featureOnlineStores.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |

### `aiplatform.projects.locations.featureOnlineStores.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featureOnlineStores/{featureOnlineStoresId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.featurestores.batchReadFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `featurestore` | path | string | yes | Required. The resource name of the Featurestore from which to query Feature values. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` |

### `aiplatform.projects.locations.featurestores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create Featurestores. Format: `projects/{project}/locations/{location}` |
| `featurestoreId` | query | string | yes | Required. The ID to use for this Featurestore, which will become the final component of the Featurestore's resource name. This value may be up to 60 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number. The value must be unique within the project and location. |

### `aiplatform.projects.locations.featurestores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Featurestore to be deleted. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |
| `force` | query | boolean | no | If set to true, any EntityTypes and Features for this Featurestore will also be deleted. (Otherwise, the request will only work if the Featurestore has no EntityTypes.) |

### `aiplatform.projects.locations.featurestores.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Featurestore to create EntityTypes. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `entityTypeId` | query | string | yes | Required. The ID to use for the EntityType, which will become the final component of the EntityType's resource name. This value may be up to 60 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number. The value must be unique within a featurestore. |

### `aiplatform.projects.locations.featurestores.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the EntityType to be deleted. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |
| `force` | query | boolean | no | If set to true, any Features for this EntityType will also be deleted. (Otherwise, the request will only work if the EntityType has no Features.) |

### `aiplatform.projects.locations.featurestores.entityTypes.deleteFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the EntityType grouping the Features for which values are being deleted from. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` |

### `aiplatform.projects.locations.featurestores.entityTypes.exportFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the EntityType from which to export Feature values. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` |

### `aiplatform.projects.locations.featurestores.entityTypes.features.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the EntityType/FeatureGroup to create the batch of Features under. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` `projects/{project}/locations/{location}/featureGroups/{feature_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}` (route of `aiplatform.projects.locations.featureGroups.features.batchCreate`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.featurestores.entityTypes.features.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the EntityType or FeatureGroup to create a Feature. Format for entity_type as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for feature_group as parent: `projects/{project}/locations/{location}/featureGroups/{feature_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}` (route of `aiplatform.projects.locations.featureGroups.features.create`) names another route, not this method (see Notes). |
| `featureId` | query | string | yes | Required. The ID to use for the Feature, which will become the final component of the Feature's resource name. This value may be up to 128 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number. The value must be unique within an EntityType/FeatureGroup. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Features to be deleted. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` (route of `aiplatform.projects.locations.featureGroups.features.delete`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.featurestores.entityTypes.features.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Feature resource. Format for entity_type as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for feature_group as parent: `projects/{project}/locations/{location}/featureGroups/{feature_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}` (route of `aiplatform.projects.locations.featureGroups.get`) names another route, not this method (see Notes). The `featurestores/{featurestore}/entityTypes/{entity_type}` form in the text also ends before `/features/{feature}`, so it is the parent collection, not the name of this method; neither form in the text ends with `/features/{feature}`. |
| `featureStatsAndAnomalySpec.latestStatsCount` | query | integer (int32) | no | Optional. If set, returns the most recent count of stats. Valid value is \[0, 100\]. If stats_time_range is set, return most recent count of stats within the stats_time_range. Only in v1beta1 (not in v1). |
| `featureStatsAndAnomalySpec.statsTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. Only in v1beta1 (not in v1). |
| `featureStatsAndAnomalySpec.statsTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. Only in v1beta1 (not in v1). |

### `aiplatform.projects.locations.featurestores.entityTypes.features.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list Features. Format for entity_type as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for feature_group as parent: `projects/{project}/locations/{location}/featureGroups/{feature_group}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}` (route of `aiplatform.projects.locations.featureGroups.features.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Lists the Features that match the filter expression. The following filters are supported: \* `value_type`: Supports = and != comparisons. \* `create_time`: Supports =, !=, <, >, >=, and <= comparisons. Values must be in RFC 3339 format. \* `update_time`: Supports =, !=, <, >, >=, and <= comparisons. Values must be in RFC 3339 format. \* `labels`: Supports key-value equality as well as key presence. Examples: \* `value_type = DOUBLE` --> Features whose type is DOUBLE. \* `create_time > \"2020-01-31T15:30:00.000000Z\" OR update_time > \"2020-01-31T15:30:00.000000Z\"` --> EntityTypes created or updated after 2020-01-31T15:30:00.000000Z. \* `labels.active = yes AND labels.env = prod` --> Features having both (active: yes) and (env: prod) labels. \* `labels.env: *` --> Any Feature which has a label with 'env' as the key. |
| `latestStatsCount` | query | integer (int32) | no | Only applicable for Vertex AI Feature Store (Legacy). If set, return the most recent ListFeaturesRequest.latest_stats_count of stats for each Feature in response. Valid value is \[0, 10\]. If number of stats exists < ListFeaturesRequest.latest_stats_count, return all existing stats. |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `feature_id` \* `value_type` (Not supported for FeatureRegistry Feature) \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | The maximum number of Features to return. The service may return fewer than this value. If unspecified, at most 1000 Features will be returned. The maximum value is 1000; any value greater than 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous FeaturestoreService.ListFeatures call or FeatureRegistryService.ListFeatures call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to FeaturestoreService.ListFeatures or FeatureRegistryService.ListFeatures must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListFeaturesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.featurestores.entityTypes.features.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.featurestores.entityTypes.features.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Name of the Feature. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` The last part feature is assigned by the client. The feature can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given an entity type. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/features/{featuresId}`. In the text, `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` (route of `aiplatform.projects.locations.featureGroups.features.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Features resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the non-empty fields present in the request will be overwritten. Set the update_mask to `*` to override all fields. Updatable fields: \* `description` \* `labels` \* `disable_monitoring` (Not supported for FeatureRegistryService Feature) \* `point_of_contact` (Not supported for FeaturestoreService FeatureStore) In the REST URL, send each path in lowerCamelCase: `disableMonitoring`, `pointOfContact` (see Notes). |

### `aiplatform.projects.locations.featurestores.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the EntityType resource. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.featurestores.entityTypes.importFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the EntityType grouping the Features for which values are being imported. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` |

### `aiplatform.projects.locations.featurestores.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Featurestore to list EntityTypes. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `filter` | query | string | no | Lists the EntityTypes that match the filter expression. The following filters are supported: \* `create_time`: Supports `=`, `!=`, `<`, `>`, `>=`, and `<=` comparisons. Values must be in RFC 3339 format. \* `update_time`: Supports `=`, `!=`, `<`, `>`, `>=`, and `<=` comparisons. Values must be in RFC 3339 format. \* `labels`: Supports key-value equality as well as key presence. Examples: \* `create_time > \"2020-01-31T15:30:00.000000Z\" OR update_time > \"2020-01-31T15:30:00.000000Z\"` --> EntityTypes created or updated after 2020-01-31T15:30:00.000000Z. \* `labels.active = yes AND labels.env = prod` --> EntityTypes having both (active: yes) and (env: prod) labels. \* `labels.env: *` --> Any EntityType which has a label with 'env' as the key. |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `entity_type_id` \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | The maximum number of EntityTypes to return. The service may return fewer than this value. If unspecified, at most 1000 EntityTypes will be returned. The maximum value is 1000; any value greater than 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous FeaturestoreService.ListEntityTypes call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to FeaturestoreService.ListEntityTypes must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListEntityTypesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.featurestores.entityTypes.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.featurestores.entityTypes.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.featurestores.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Name of the EntityType. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` The last part entity_type is assigned by the client. The entity_type can be up to 64 characters long and can consist only of ASCII Latin letters A-Z and a-z and underscore(\_), and ASCII digits 0-9 starting with a letter. The value will be unique given a featurestore. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the EntityType resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the non-empty fields present in the request will be overwritten. Set the update_mask to `*` to override all fields. Updatable fields: \* `description` \* `labels` \* `monitoring_config.snapshot_analysis.disabled` \* `monitoring_config.snapshot_analysis.monitoring_interval_days` \* `monitoring_config.snapshot_analysis.staleness_days` \* `monitoring_config.import_features_analysis.state` \* `monitoring_config.import_features_analysis.anomaly_detection_baseline` \* `monitoring_config.numerical_threshold_config.value` \* `monitoring_config.categorical_threshold_config.value` \* `offline_storage_ttl_days`. In the REST URL, send each path in lowerCamelCase: `monitoringConfig.snapshotAnalysis.disabled`, `monitoringConfig.snapshotAnalysis.monitoringIntervalDays`, `monitoringConfig.snapshotAnalysis.stalenessDays`, `monitoringConfig.importFeaturesAnalysis.state`, `monitoringConfig.importFeaturesAnalysis.anomalyDetectionBaseline`, `monitoringConfig.numericalThresholdConfig.value`, `monitoringConfig.categoricalThresholdConfig.value`, `offlineStorageTtlDays` (see Notes). |

### `aiplatform.projects.locations.featurestores.entityTypes.readFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the EntityType for the entity being read. Value format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`. For example, for a machine learning model predicting user clicks on a website, an EntityType ID could be `user`. |

### `aiplatform.projects.locations.featurestores.entityTypes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |

### `aiplatform.projects.locations.featurestores.entityTypes.streamingReadFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the entities' type. Value format: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`. For example, for a machine learning model predicting user clicks on a website, an EntityType ID could be `user`. |

### `aiplatform.projects.locations.featurestores.entityTypes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/entityTypes/{entityTypesId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.featurestores.entityTypes.writeFeatureValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `entityType` | path | string | yes | Required. The resource name of the EntityType for the entities being written. Value format: `projects/{project}/locations/{location}/featurestores/ {featurestore}/entityTypes/{entityType}`. For example, for a machine learning model predicting user clicks on a website, an EntityType ID could be `user`. |

### `aiplatform.projects.locations.featurestores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Featurestore resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |

### `aiplatform.projects.locations.featurestores.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). Only in v1 (not in v1beta1). |

### `aiplatform.projects.locations.featurestores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list Featurestores. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Lists the featurestores that match the filter expression. The following fields are supported: \* `create_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `update_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `online_serving_config.fixed_node_count`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. \* `labels`: Supports key-value equality and key presence. Examples: \* `create_time > "2020-01-01" OR update_time > "2020-01-01"` Featurestores created or updated after 2020-01-01. \* `labels.env = "prod"` Featurestores with label "env" set to "prod". |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported Fields: \* `create_time` \* `update_time` \* `online_serving_config.fixed_node_count` |
| `pageSize` | query | integer (int32) | no | The maximum number of Featurestores to return. The service may return fewer than this value. If unspecified, at most 100 Featurestores will be returned. The maximum value is 100; any value greater than 100 will be coerced to 100. |
| `pageToken` | query | string | no | A page token, received from a previous FeaturestoreService.ListFeaturestores call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to FeaturestoreService.ListFeaturestores must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListFeaturestoresResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.featurestores.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.featurestores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.featurestores.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.featurestores.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the Featurestore. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Featurestore resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the non-empty fields present in the request will be overwritten. Set the update_mask to `*` to override all fields. Updatable fields: \* `labels` \* `online_serving_config.fixed_node_count` \* `online_serving_config.scaling` \* `online_storage_ttl_days`. In the REST URL, send each path in lowerCamelCase: `onlineServingConfig.fixedNodeCount`, `onlineServingConfig.scaling`, `onlineStorageTtlDays` (see Notes). |

### `aiplatform.projects.locations.featurestores.searchFeatures` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The resource name of the Location to search Features. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | The maximum number of Features to return. The service may return fewer than this value. If unspecified, at most 100 Features will be returned. The maximum value is 100; any value greater than 100 will be coerced to 100. |
| `pageToken` | query | string | no | A page token, received from a previous FeaturestoreService.SearchFeatures call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to FeaturestoreService.SearchFeatures, except `page_size`, must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1SearchFeaturesResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `query` | query | string | no | Query string that is a conjunction of field-restricted queries and/or field-restricted filters. Field-restricted queries and filters can be combined using `AND` to form a conjunction. A field query is in the form FIELD:QUERY. This implicitly checks if QUERY exists as a substring within Feature's FIELD. The QUERY and the FIELD are converted to a sequence of words (i.e. tokens) for comparison. This is done by: \* Removing leading/trailing whitespace and tokenizing the search value. Characters that are not one of alphanumeric `[a-zA-Z0-9]`, underscore `_`, or asterisk `*` are treated as delimiters for tokens. `*` is treated as a wildcard that matches characters within a token. \* Ignoring case. \* Prepending an asterisk to the first and appending an asterisk to the last token in QUERY. A QUERY must be either a singular token or a phrase. A phrase is one or multiple words enclosed in double quotation marks ("). With phrases, the order of the words is important. Words in the phrase must be matching in order and consecutively. Supported FIELDs for field-restricted queries: \* `feature_id` \* `description` \* `entity_type_id` Examples: \* `feature_id: foo` --> Matches a Feature with ID containing the substring `foo` (eg. `foo`, `foofeature`, `barfoo`). \* `feature_id: foo*feature` --> Matches a Feature with ID containing the substring `foo*feature` (eg. `foobarfeature`). \* `feature_id: foo AND description: bar` --> Matches a Feature with ID containing the substring `foo` and description containing the substring `bar`. Besides field queries, the following exact-match filters are supported. The exact-match filters do not support wildcards. Unlike field-restricted queries, exact-match filters are case-sensitive. \* `feature_id`: Supports = comparisons. \* `description`: Supports = comparisons. Multi-token filters should be enclosed in quotes. \* `entity_type_id`: Supports = comparisons. \* `value_type`: Supports = and != comparisons. \* `labels`: Supports key-value equality as well as key presence. \* `featurestore_id`: Supports = comparisons. Examples: \* `description = "foo bar"` --> Any Feature with description exactly equal to `foo bar` \* `value_type = DOUBLE` --> Features whose type is DOUBLE. \* `labels.active = yes AND labels.env = prod` --> Features having both (active: yes) and (env: prod) labels. \* `labels.env: *` --> Any Feature which has a label with `env` as the key. |

### `aiplatform.projects.locations.featurestores.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |

### `aiplatform.projects.locations.featurestores.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/featurestores/{featurestoresId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). Only in v1 (not in v1beta1). |

### `aiplatform.projects.locations.generateInstanceRubrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The resource name of the Location to generate rubrics from. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.generateLossClusters` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The resource name of the Location. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.generateSyntheticData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The geographic location where the synthetic data generation request is processed. This should be in the format `projects/{project}/locations/{location}`. For example, `projects/my-project/locations/us-central1`. |

### `aiplatform.projects.locations.generateUserScenarios` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The resource name of the Location to run the job. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `aiplatform.projects.locations.getRagEngineConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagEngineConfig resource. Format: `projects/{project}/locations/{location}/ragEngineConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig`. |

### `aiplatform.projects.locations.getSemanticGovernancePolicyEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SemanticGovernancePolicyEngine to retrieve. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicyEngine`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the HyperparameterTuningJob to cancel. Format: `projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the HyperparameterTuningJob in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.hyperparameterTuningJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the HyperparameterTuningJob resource to be deleted. Format: `projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the HyperparameterTuningJob resource. Format: `projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the HyperparameterTuningJobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `state` supports `=`, `!=` comparisons. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job\_\*"` * `state!="JOB_STATE_FAILED" OR display_name="my_job"` * `NOT display_name="my_job"` * `create_time>"2021-05-18T00:00:00Z"` * `labels.keyA=valueA` * `labels.keyB:\*\` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListHyperparameterTuningJobsResponse.next_page_token of the previous JobService.ListHyperparameterTuningJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListHyperparameterTuningJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.hyperparameterTuningJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/hyperparameterTuningJobs/{hyperparameterTuningJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.indexEndpoints.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the IndexEndpoint in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.indexEndpoints.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the IndexEndpoint resource to be deleted. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}`. |

### `aiplatform.projects.locations.indexEndpoints.deployIndex` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `indexEndpoint` | path | string | yes | Required. The name of the IndexEndpoint resource into which to deploy an Index. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `aiplatform.projects.locations.indexEndpoints.findNeighbors` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `indexEndpoint` | path | string | yes | Required. The name of the index endpoint. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `aiplatform.projects.locations.indexEndpoints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the IndexEndpoint resource. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}`. |

### `aiplatform.projects.locations.indexEndpoints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the IndexEndpoints. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. For field names both snake_case and camelCase are supported. \* `index_endpoint` supports = and !=. `index_endpoint` represents the IndexEndpoint ID, ie. the last segment of the IndexEndpoint's resourcename. \* `display_name` supports =, != and regex() (uses re2 (https://github.com/google/re2/wiki/Syntax) syntax) \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* or labels:key - key existence A key including a space must be quoted. `labels."a key"`. Some examples: * `index_endpoint="1"` * `display_name="myDisplayName"` * `regex(display_name, "^A") -> The display name starts with an A. \* `labels.myKey="myValue"` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListIndexEndpointsResponse.next_page_token of the previous IndexEndpointService.ListIndexEndpoints call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListIndexEndpointsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to read. |

### `aiplatform.projects.locations.indexEndpoints.mutateDeployedIndex` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `indexEndpoint` | path | string | yes | Required. The name of the IndexEndpoint resource into which to deploy an Index. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask applies to the resource. The supported paths are `automatic_resources`, `dedicated_resources`, `enable_access_logging` and `deployed_index_auth_config`. When omitted, the service will perform a full update of all fields. See google.protobuf.FieldMask. In the REST URL, send each path in lowerCamelCase: `automaticResources`, `dedicatedResources`, `enableAccessLogging`, `deployedIndexAuthConfig` (see Notes). |

### `aiplatform.projects.locations.indexEndpoints.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexEndpoints.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexEndpoints.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexEndpoints.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.indexEndpoints.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.indexEndpoints.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the IndexEndpoint. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexEndpoints/{indexEndpointsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. See google.protobuf.FieldMask. |

### `aiplatform.projects.locations.indexEndpoints.readIndexDatapoints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `indexEndpoint` | path | string | yes | Required. The name of the index endpoint. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `aiplatform.projects.locations.indexEndpoints.undeployIndex` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `indexEndpoint` | path | string | yes | Required. The name of the IndexEndpoint resource from which to undeploy an Index. Format: `projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

### `aiplatform.projects.locations.indexes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the Index in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.indexes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Index resource to be deleted. Format: `projects/{project}/locations/{location}/indexes/{index}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}`. |

### `aiplatform.projects.locations.indexes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Index resource. Format: `projects/{project}/locations/{location}/indexes/{index}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}`. |

### `aiplatform.projects.locations.indexes.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Index resource to import data to. Format: `projects/{project}/locations/{location}/indexes/{index}` |

### `aiplatform.projects.locations.indexes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the Indexes. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListIndexesResponse.next_page_token of the previous IndexService.ListIndexes call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListIndexesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.indexes.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexes.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexes.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.indexes.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.indexes.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.indexes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the Index. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/indexes/{indexesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. For the `FieldMask` definition, see google.protobuf.FieldMask. |

### `aiplatform.projects.locations.indexes.removeDatapoints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `index` | path | string | yes | Required. The name of the Index resource to be updated. Format: `projects/{project}/locations/{location}/indexes/{index}` |

### `aiplatform.projects.locations.indexes.upsertDatapoints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `index` | path | string | yes | Required. The name of the Index resource to be updated. Format: `projects/{project}/locations/{location}/indexes/{index}` |

### `aiplatform.projects.locations.interactions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectsId` | path | string | yes | — |
| `locationsId` | path | string | yes | — |

### `aiplatform.projects.locations.interactions.createStream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectsId` | path | string | yes | — |
| `locationsId` | path | string | yes | — |

### `aiplatform.projects.locations.interactions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the interaction to delete. Format: interactions/{interaction} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/interactions/{interactionsId}`. |

### `aiplatform.projects.locations.interactionsHttp.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the interaction to cancel. Format: `interactions/{interaction}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/interactionsHttp/{interactionsHttpId}`. |

### `aiplatform.projects.locations.interactionsHttp.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this interaction will be created. Format: `projects/{project}/locations/{location}` Supported only by the Vertex API only. |

### `aiplatform.projects.locations.interactionsHttp.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the interaction to retrieve. Format: interactions/{interaction} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/interactionsHttp/{interactionsHttpId}`. |
| `lastEventId` | query | string | no | If set, resumes the interaction stream from the chunk after the event marked by the event id. Can only be used if `stream` is true. |
| `stream` | query | boolean | no | If true, streams the interaction events as Server-Sent Events. |
| `includeInput` | query | boolean | no | If true, includes the input in the response. Only in v1beta1 (not in v1). |

### `aiplatform.projects.locations.learningSets.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/learningSets/{learningSetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.learningSets.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/learningSets/{learningSetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.learningSets.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/learningSets/{learningSetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.learningSets.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/learningSets/{learningSetsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.learningSets.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/learningSets/{learningSetsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.memoryBanks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `aiplatform.projects.locations.memoryBanks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. |
| `force` | query | boolean | no | Optional. If set to `true`, child resources of this Memory Bank will also be deleted. Otherwise, the request will fail with `FAILED_PRECONDITION` error when the Memory Bank has undeleted child resources. |

### `aiplatform.projects.locations.memoryBanks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. |

### `aiplatform.projects.locations.memoryBanks.ingestEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to ingest events to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.memoryBanks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of MemoryBanks to return. The service may return fewer than this value. If unspecified, at most 100 MemoryBanks will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListMemoryBanksResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.memoryBanks.memories.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to create the Memory under. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `memoryId` | query | string | no | Optional. The user defined ID to use for memory, which will become the final component of the memory resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first character must be a letter, and the last character must be a letter or number. |

### `aiplatform.projects.locations.memoryBanks.memories.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.memoryBanks.memories.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to generate memories for. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.memoryBanks.memories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.memoryBanks.memories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to list the Memories under. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `scope` (as a JSON string with equality match only) \* `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`) |
| `orderBy` | query | string | no | Optional. The standard list order by string. If not specified, the default order is `create_time desc`. If specified, the default sorting order of provided fields is ascending. More detail in AIP-132 (https://google.aip.dev/132). Supported fields: \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListMemoriesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.memoryBanks.memories.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/memoryBanks/{memoryBanksId}/memories/{memoriesId}/operations/{operationsId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `aiplatform.projects.locations.interactions.delete`. Avoid them in new code.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `aiplatform.projects.locations.featurestores.patch`, `name` in `aiplatform.projects.locations.indexEndpoints.patch`, `name` in `aiplatform.projects.locations.indexes.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `parent` in `aiplatform.projects.locations.memoryBanks.ingestEvents` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.projects.locations.memoryBanks.memories.create` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.memoryBanks.memories.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.projects.locations.memoryBanks.memories.generate` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.memoryBanks.memories.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.projects.locations.memoryBanks.memories.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/memoryBanks/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 20 methods (`aiplatform.projects.locations.featureOnlineStores.list` … `aiplatform.projects.locations.memoryBanks.memories.list`) contain the sentence "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
