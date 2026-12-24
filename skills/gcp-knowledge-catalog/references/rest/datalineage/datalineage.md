---
source: https://datalineage.googleapis.com/$discovery/rest?version=v1
---

# Data Lineage API REST API (datalineage)

## Signature / Usage

Base URL: `https://datalineage.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datalineage.folders.locations.config.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Get the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.folders.locations.config.patch`

- Versions: v1
- `PATCH https://datalineage.googleapis.com/v1/{+name}`
- Update the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.organizations.locations.config.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Get the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.organizations.locations.config.patch`

- Versions: v1
- `PATCH https://datalineage.googleapis.com/v1/{+name}`
- Update the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.projects.locations.batchSearchLinkProcesses`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}:batchSearchLinkProcesses`
- Retrieve information about LineageProcesses associated with specific links. LineageProcesses are transformation pipelines that result in data flowing from \*\*source\*\* to \*\*target\*\* assets. Links between assets represent this operation. If you have specific link names, you can use this method to verify which LineageProcesses contribute to creating those links. See the SearchLinks method for more information on how to retrieve link name. You can retrieve the LineageProcess information in every project where you have the `datalineage.events.get` permission. The project provided in the URL is used for Billing and Quota.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: `GoogleCloudDatacatalogLineageV1BatchSearchLinkProcessesRequest`; Response: `GoogleCloudDatacatalogLineageV1BatchSearchLinkProcessesResponse`

### `datalineage.projects.locations.config.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Get the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.projects.locations.config.patch`

- Versions: v1
- `PATCH https://datalineage.googleapis.com/v1/{+name}`
- Update the Config for a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`; Response: `GoogleCloudDatacatalogLineageConfigmanagementV1Config`

### `datalineage.projects.locations.operations.cancel`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `datalineage.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://datalineage.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalineage.projects.locations.operations.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `datalineage.projects.locations.operations.list`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `datalineage.projects.locations.processOpenLineageRunEvent`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}:processOpenLineageRunEvent`
- Creates new lineage events together with their parents: process and run. Updates the process and run if they already exist. Mapped from Open Lineage specification: https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.json.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleCloudDatacatalogLineageV1ProcessOpenLineageRunEventResponse`

### `datalineage.projects.locations.processes.create`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}/processes`
- Creates a new process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: `GoogleCloudDatacatalogLineageV1Process`; Response: `GoogleCloudDatacatalogLineageV1Process`

### `datalineage.projects.locations.processes.delete`

- Versions: v1
- `DELETE https://datalineage.googleapis.com/v1/{+name}`
- Deletes the process with the specified name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `datalineage.projects.locations.processes.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Gets the details of the specified process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1Process`

### `datalineage.projects.locations.processes.list`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+parent}/processes`
- List processes in the given project and location. List order is descending by insertion time.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1ListProcessesResponse`

### `datalineage.projects.locations.processes.patch`

- Versions: v1
- `PATCH https://datalineage.googleapis.com/v1/{+name}`
- Updates a process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: `GoogleCloudDatacatalogLineageV1Process`; Response: `GoogleCloudDatacatalogLineageV1Process`

### `datalineage.projects.locations.processes.runs.create`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}/runs`
- Creates a new run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: `GoogleCloudDatacatalogLineageV1Run`; Response: `GoogleCloudDatacatalogLineageV1Run`

### `datalineage.projects.locations.processes.runs.delete`

- Versions: v1
- `DELETE https://datalineage.googleapis.com/v1/{+name}`
- Deletes the run with the specified name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `datalineage.projects.locations.processes.runs.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Gets the details of the specified run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1Run`

### `datalineage.projects.locations.processes.runs.lineageEvents.create`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}/lineageEvents`
- Creates a new lineage event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: `GoogleCloudDatacatalogLineageV1LineageEvent`; Response: `GoogleCloudDatacatalogLineageV1LineageEvent`

### `datalineage.projects.locations.processes.runs.lineageEvents.delete`

- Versions: v1
- `DELETE https://datalineage.googleapis.com/v1/{+name}`
- Deletes the lineage event with the specified name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalineage.projects.locations.processes.runs.lineageEvents.get`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+name}`
- Gets details of a specified lineage event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1LineageEvent`

### `datalineage.projects.locations.processes.runs.lineageEvents.list`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+parent}/lineageEvents`
- Lists lineage events in the parent `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. The list order is not defined. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1ListLineageEventsResponse`

### `datalineage.projects.locations.processes.runs.list`

- Versions: v1
- `GET https://datalineage.googleapis.com/v1/{+parent}/runs`
- Lists runs in the parent `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. List order is descending by `start_time`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: —; Response: `GoogleCloudDatacatalogLineageV1ListRunsResponse`

### `datalineage.projects.locations.processes.runs.patch`

- Versions: v1
- `PATCH https://datalineage.googleapis.com/v1/{+name}`
- Updates a run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`
- Request: `GoogleCloudDatacatalogLineageV1Run`; Response: `GoogleCloudDatacatalogLineageV1Run`

### `datalineage.projects.locations.searchLineageStreaming`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}:searchLineageStreaming`
- Retrieves a streaming response of lineage links connected to the requested assets by performing a breadth-first search in the given direction. Links represent the data flow between \*\*source\*\* (upstream) and \*\*target\*\* (downstream) assets in transformation pipelines. Links are stored in the same project as the Lineage Events that create them. This method retrieves links from all valid locations provided in the request. This method supports Column-Level Lineage (CLL) along with wildcard support to retrieve all CLL for an Entity FQN. Following permissions are required to retrieve links: \* `datalineage.events.get` permission for the project where the link is stored for entity-level lineage. \* `datalineage.events.getFields` permission for the project where the link is stored for column-level lineage. This method also returns processes that created the links if explicitly requested by setting \[max_process_per_link\](google.cloud.datacatalog.lineage.v1.SearchLineageStreamingRequest.limits.max_process_per_link) is non-zero and full process details are requested via `links.processes.process` in the FieldMask (https://developers.google.com/workspace/docs/api/how-tos/field-masks#read_with_a_field_mask). Permission required to retrieve processes: \* `datalineage.processes.get` permission for the project where the process is stored.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: `GoogleCloudDatacatalogLineageV1SearchLineageStreamingRequest`; Response: `GoogleCloudDatacatalogLineageV1SearchLineageStreamingResponse`

### `datalineage.projects.locations.searchLinks`

- Versions: v1
- `POST https://datalineage.googleapis.com/v1/{+parent}:searchLinks`
- Retrieve a list of links connected to a specific asset. Links represent the data flow between \*\*source\*\* (upstream) and \*\*target\*\* (downstream) assets in transformation pipelines. Links are stored in the same project as the Lineage Events that create them. You can retrieve links in every project where you have the `datalineage.events.get` permission. The project provided in the URL is used for Billing and Quota.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datalineage.read-write`, `https://www.googleapis.com/auth/datalineage.readonly`
- Request: `GoogleCloudDatacatalogLineageV1SearchLinksRequest`; Response: `GoogleCloudDatacatalogLineageV1SearchLinksResponse`

### Example request

Generated from the Discovery entry of `datalineage.folders.locations.config.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/locations/LOCATION/config HTTP/1.1
Host: datalineage.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datalineage.folders.locations.config.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. REQUIRED: The resource name of the config to be fetched. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/config`. In the text, `organizations/{organization_id}/locations/global/config` (route of `datalineage.organizations.locations.config.get`), `projects/{project_id}/locations/global/config` (route of `datalineage.projects.locations.config.get`), `projects/{project_number}/locations/global/config` (route of `datalineage.projects.locations.config.get`) name other routes, not this method (see Notes). |

### `datalineage.folders.locations.config.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the config. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/config`. In the text, `organizations/{organization_id}/locations/global/config` (route of `datalineage.organizations.locations.config.patch`), `projects/{project_id}/locations/global/config` (route of `datalineage.projects.locations.config.patch`), `projects/{project_number}/locations/global/config` (route of `datalineage.projects.locations.config.patch`) name other routes, not this method (see Notes). |

### `datalineage.organizations.locations.config.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. REQUIRED: The resource name of the config to be fetched. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/config`. In the text, `folders/{folder_id}/locations/global/config` (route of `datalineage.folders.locations.config.get`), `projects/{project_id}/locations/global/config` (route of `datalineage.projects.locations.config.get`), `projects/{project_number}/locations/global/config` (route of `datalineage.projects.locations.config.get`) name other routes, not this method (see Notes). |

### `datalineage.organizations.locations.config.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the config. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/config`. In the text, `folders/{folder_id}/locations/global/config` (route of `datalineage.folders.locations.config.patch`), `projects/{project_id}/locations/global/config` (route of `datalineage.projects.locations.config.patch`), `projects/{project_number}/locations/global/config` (route of `datalineage.projects.locations.config.patch`) name other routes, not this method (see Notes). |

### `datalineage.projects.locations.batchSearchLinkProcesses` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location where you want to search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `datalineage.projects.locations.config.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. REQUIRED: The resource name of the config to be fetched. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/config`. In the text, `organizations/{organization_id}/locations/global/config` (route of `datalineage.organizations.locations.config.get`), `folders/{folder_id}/locations/global/config` (route of `datalineage.folders.locations.config.get`) name other routes, not this method (see Notes). |

### `datalineage.projects.locations.config.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the config. Format: `organizations/{organization_id}/locations/global/config` `folders/{folder_id}/locations/global/config` `projects/{project_id}/locations/global/config` `projects/{project_number}/locations/global/config` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/config`. In the text, `organizations/{organization_id}/locations/global/config` (route of `datalineage.organizations.locations.config.patch`), `folders/{folder_id}/locations/global/config` (route of `datalineage.folders.locations.config.patch`) name other routes, not this method (see Notes). |

### `datalineage.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datalineage.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datalineage.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `datalineage.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `datalineage.projects.locations.processOpenLineageRunEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project and its location that should own the process, run, and lineage event. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is idempotent only if a `request_id` is provided. |

### `datalineage.projects.locations.processes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project and its location that should own the process. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is idempotent only if a `request_id` is provided. |

### `datalineage.projects.locations.processes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the process to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true and the process is not found, the request succeeds but the server doesn't perform any actions. |

### `datalineage.projects.locations.processes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the process to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. |

### `datalineage.projects.locations.processes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project and its location that owns this collection of processes. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of processes to return. The service may return fewer than this value. If unspecified, at most 50 processes are returned. The maximum value is 100; values greater than 100 are cut to 100. |
| `pageToken` | query | string | no | Optional. The page token received from a previous `ListProcesses` call. Specify it to get the next page. When paginating, all other parameters specified in this call must match the parameters of the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatacatalogLineageV1ListProcessesResponse`); pass its value as `pageToken`. |

### `datalineage.projects.locations.processes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the lineage process. Format: `projects/{project}/locations/{location}/processes/{process}`. Can be specified or auto-assigned. {process} must be not longer than 200 characters and only contain characters in a set: `a-zA-Z0-9_-:.` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true and the process is not found, the request inserts it. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is idempotent only if a `request_id` is provided. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Currently not used. The whole message is updated. |

### `datalineage.projects.locations.processes.runs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the process that should own the run. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is idempotent only if a `request_id` is provided. |

### `datalineage.projects.locations.processes.runs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the run to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true and the run is not found, the request succeeds but the server doesn't perform any actions. |

### `datalineage.projects.locations.processes.runs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the run to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. |

### `datalineage.projects.locations.processes.runs.lineageEvents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the run that should own the lineage event. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is idempotent only if a `request_id` is provided. |

### `datalineage.projects.locations.processes.runs.lineageEvents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the lineage event to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}/lineageEvents/{lineageEventsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true and the lineage event is not found, the request succeeds but the server doesn't perform any actions. |

### `datalineage.projects.locations.processes.runs.lineageEvents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the lineage event to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}/lineageEvents/{lineageEventsId}`. |

### `datalineage.projects.locations.processes.runs.lineageEvents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the run that owns the collection of lineage events to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of lineage events to return. The service may return fewer events than this value. If unspecified, at most 50 events are returned. The maximum value is 100; values greater than 100 are cut to 100. |
| `pageToken` | query | string | no | Optional. The page token received from a previous `ListLineageEvents` call. Specify it to get the next page. When paginating, all other parameters specified in this call must match the parameters of the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatacatalogLineageV1ListLineageEventsResponse`); pass its value as `pageToken`. |

### `datalineage.projects.locations.processes.runs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of process that owns this collection of runs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of runs to return. The service may return fewer than this value. If unspecified, at most 50 runs are returned. The maximum value is 100; values greater than 100 are cut to 100. |
| `pageToken` | query | string | no | Optional. The page token received from a previous `ListRuns` call. Specify it to get the next page. When paginating, all other parameters specified in this call must match the parameters of the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatacatalogLineageV1ListRunsResponse`); pass its value as `pageToken`. |

### `datalineage.projects.locations.processes.runs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the run. Format: `projects/{project}/locations/{location}/processes/{process}/runs/{run}`. Can be specified or auto-assigned. {run} must be not longer than 200 characters and only contain characters in a set: `a-zA-Z0-9_-:.` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processes/{processesId}/runs/{runsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true and the run is not found, the request creates it. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Currently not used. The whole message is updated. |

### `datalineage.projects.locations.searchLineageStreaming` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to initiate the search from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `datalineage.projects.locations.searchLinks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location you want search in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `datalineage` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/datalineage.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/datalineage.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datalineage/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `datalineage.projects.locations.processes.runs.lineageEvents.list` is "Lists lineage events in the given project and location. The list order is not defined.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/processes/[^/]+/runs/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `datalineage.projects.locations.processes.runs.list` is "Lists runs in the given project and location. List order is descending by `start_time`.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/processes/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery document (`datalineage` v1, revision 20261202) also lists 49 endpoints of the form `https://datalineage.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `asia-southeast4`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://datalineage.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://datalineage.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- The request body of `datalineage.projects.locations.processOpenLineageRunEvent` is the OpenLineage run event itself: the Discovery document gives it no named type (an object with any fields), and the source proto maps the body to the field `open_lineage` ("Required. OpenLineage message following OpenLineage format: https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.json", a `google.protobuf.Struct`; `body: "open_lineage"` in `ProcessOpenLineageRunEvent`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/cloud/datacatalog/lineage/v1/lineage.proto, commit `5ce0245`, retrieved 2026-11-19). An example request with `eventTime`, `eventType`, `run`, `job`, `inputs` and `outputs` is in [open-lineage.md](../../data-lineage/open-lineage.md).
- Source: https://datalineage.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
