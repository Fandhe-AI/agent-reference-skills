---
source: https://workloadmanager.googleapis.com/$discovery/rest?version=v1
---

# Workload Manager API REST API (workloadmanager)

## Signature / Usage

Base URL: `https://workloadmanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `workloadmanager.projects.locations.deployments.actuations.create`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+parent}/actuations`
- Creates a new actuation for an existing Deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Actuation`; Response: `Operation`

### `workloadmanager.projects.locations.deployments.actuations.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Deletes a single Actuation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workloadmanager.projects.locations.deployments.actuations.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets details of a single Actuation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Actuation`

### `workloadmanager.projects.locations.deployments.actuations.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/actuations`
- Lists Actuations in the parent `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`, location and deployment. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListActuationsResponse`

### `workloadmanager.projects.locations.deployments.create`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+parent}/deployments`
- Creates a new Deployment in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Deployment`; Response: `Operation`

### `workloadmanager.projects.locations.deployments.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Deletes a single Deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workloadmanager.projects.locations.deployments.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets details of a single Deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Deployment`

### `workloadmanager.projects.locations.deployments.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/deployments`
- Lists Deployments in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDeploymentsResponse`

### `workloadmanager.projects.locations.discoveredprofiles.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets details of a discovered workload profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `WorkloadProfile`

### `workloadmanager.projects.locations.discoveredprofiles.health.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Get the health of a discovered workload profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `WorkloadProfileHealth`

### `workloadmanager.projects.locations.discoveredprofiles.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/discoveredprofiles`
- List discovered workload profiles
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDiscoveredProfilesResponse`

### `workloadmanager.projects.locations.evaluations.create`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+parent}/evaluations`
- Creates a new Evaluation in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Evaluation`; Response: `Operation`

### `workloadmanager.projects.locations.evaluations.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Deletes a single Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workloadmanager.projects.locations.evaluations.executions.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Deletes a single Execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workloadmanager.projects.locations.evaluations.executions.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets details of a single Execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Execution`

### `workloadmanager.projects.locations.evaluations.executions.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/executions`
- Lists Executions in the parent `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExecutionsResponse`

### `workloadmanager.projects.locations.evaluations.executions.results.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/results`
- Lists the result of a single evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExecutionResultsResponse`

### `workloadmanager.projects.locations.evaluations.executions.run`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+name}/executions:run`
- Creates a new Execution in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunEvaluationRequest`; Response: `Operation`

### `workloadmanager.projects.locations.evaluations.executions.scannedResources.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/scannedResources`
- List all scanned resources for a single Execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListScannedResourcesResponse`

### `workloadmanager.projects.locations.evaluations.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets details of a single Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Evaluation`

### `workloadmanager.projects.locations.evaluations.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/evaluations`
- Lists Evaluations in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationsResponse`

### `workloadmanager.projects.locations.evaluations.patch`

- Versions: v1
- `PATCH https://workloadmanager.googleapis.com/v1/{+name}`
- Updates the parameters of a single Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Evaluation`; Response: `Operation`

### `workloadmanager.projects.locations.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `workloadmanager.projects.locations.insights.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Delete the data insights from workload manager data warehouse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `workloadmanager.projects.locations.insights.writeInsight`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+location}/insights:writeInsight`
- Write the data insights to workload manager data warehouse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `WriteInsightRequest`; Response: `WriteInsightResponse`

### `workloadmanager.projects.locations.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `workloadmanager.projects.locations.operations.cancel`

- Versions: v1
- `POST https://workloadmanager.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `workloadmanager.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://workloadmanager.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `workloadmanager.projects.locations.operations.get`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workloadmanager.projects.locations.operations.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `workloadmanager.projects.locations.rules.list`

- Versions: v1
- `GET https://workloadmanager.googleapis.com/v1/{+parent}/rules`
- Lists rules in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRulesResponse`

### Example request

Generated from the Discovery entry of `workloadmanager.projects.locations.deployments.actuations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/deployments/DEPLOYMENT/actuations/ACTUATION HTTP/1.1
Host: workloadmanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `workloadmanager.projects.locations.deployments.actuations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Actuation location using the form: 'projects/{project_id}/locations/{location}/deployments/{deployment}'. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.deployments.actuations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the actuation to delete. projects/{project}/locations/{location}/deployments/{deployment}/actuations/{actuation}. |

### `workloadmanager.projects.locations.deployments.actuations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}/actuations/{actuationsId}`. |

### `workloadmanager.projects.locations.deployments.actuations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource prefix of the Actuation using the form: 'projects/{project_id}/locations/{location}/deployments/{deployment}'. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListActuationsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.deployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource prefix of the Deployment using the form: `projects/{project_id}/locations/{location_id}` |
| `deploymentId` | query | string | yes | Required. ID of the deployment. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.deployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`. |
| `force` | query | boolean | no | Optional. If set to true, any actuation will also be deleted. Follows the best practice from https://aip.dev/135#cascading-delete. |

### `workloadmanager.projects.locations.deployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. The format is 'projects/{project_id}/locations/{location_id}/deployments/{deployment_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/deployments/{deploymentsId}`. |

### `workloadmanager.projects.locations.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource prefix of the Deployment using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. Filter resource following https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListDeploymentsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.discoveredprofiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredprofiles/{discoveredprofilesId}`. |

### `workloadmanager.projects.locations.discoveredprofiles.health.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveredprofiles/{discoveredprofilesId}/health/{healthId}`. |

### `workloadmanager.projects.locations.discoveredprofiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListDiscoveredProfilesRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListDiscoveredProfilesResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.evaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource prefix of the evaluation location using the form: `projects/{project_id}/locations/{location_id}`. |
| `evaluationId` | query | string | yes | Required. Id of the requesting object. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.evaluations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}`. |
| `force` | query | boolean | no | Optional. Followed the best practice from https://aip.dev/135#cascading-delete. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.evaluations.executions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}/executions/{executionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.evaluations.executions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}/executions/{executionsId}`. |

### `workloadmanager.projects.locations.evaluations.executions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource prefix of the Execution using the form: `projects/{project}/locations/{location}/evaluations/{evaluation}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListExecutionsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.evaluations.executions.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The execution results. Format: {parent}/evaluations/\*/executions/\*/results. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}/executions/{executionsId}`. |
| `filter` | query | string | no | Filtering results. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListExecutionResultsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.evaluations.executions.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Evaluation using the form: `projects/{project}/locations/{location}/evaluations/{evaluation}`. |

### `workloadmanager.projects.locations.evaluations.executions.scannedResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent for ListScannedResourcesRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}/executions/{executionsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListScannedResourcesResponse`); pass its value as `pageToken`. |
| `rule` | query | string | no | Rule name. |

### `workloadmanager.projects.locations.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/evaluations/{evaluationsId}`. |

### `workloadmanager.projects.locations.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListEvaluationsRequest. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter to be applied when listing the evaluation results. |
| `orderBy` | query | string | no | Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListEvaluationsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.evaluations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of resource that has the form `projects/{project_id}/locations/{location_id}/evaluations/{evaluation_id}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the Evaluation resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. |

### `workloadmanager.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `workloadmanager.projects.locations.insights.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The system id of the SAP system resource to delete. Formatted as. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insights/{insightsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `workloadmanager.projects.locations.insights.writeInsight` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The GCP location. The format is: projects/{project}/locations/{location}. |

### `workloadmanager.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `workloadmanager.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `workloadmanager.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `workloadmanager.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `workloadmanager.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `workloadmanager.projects.locations.rules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The \[project\] on which to execute the request. The format is: projects/{project_id}/locations/{location} Currently, the pre-defined rules are global available to all projects and all regions. |
| `customRulesBucket` | query | string | no | The Cloud Storage bucket name for custom rules. |
| `evaluationType` | query | string enum | no | Optional. The evaluation type of the rules will be applied to. The Cloud Storage bucket name for custom rules. Values: `EVALUATION_TYPE_UNSPECIFIED`, `SAP`, `SQL_SERVER`, `OTHER`. |
| `filter` | query | string | no | Filter based on primary_category, secondary_category. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. |

## Notes

- Generated from the Discovery document(s) v1 of `workloadmanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/workloadmanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/workloadmanager.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/workloadmanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `workloadmanager.projects.locations.deployments.actuations.list` is "Lists Actuations in a given project, location and deployment.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/deployments/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `workloadmanager.projects.locations.evaluations.executions.list` is "Lists Executions in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/evaluations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `workloadmanager.projects.locations.rules.list` is "Lists rules in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://workloadmanager.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
