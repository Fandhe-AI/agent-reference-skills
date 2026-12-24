---
source:
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1
  - https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1
---

# Migration Center API REST API (migrationcenter)

## Signature / Usage

Base URL: `https://migrationcenter.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `migrationcenter.projects.locations.assets.aggregateValues`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/assets:aggregateValues`
- Aggregates the requested fields based on provided function.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AggregateAssetsValuesRequest`; Response: `AggregateAssetsValuesResponse`

### `migrationcenter.projects.locations.assets.batchDelete`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/assets:batchDelete`
- Deletes list of Assets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BatchDeleteAssetsRequest`; Response: `Empty`

### `migrationcenter.projects.locations.assets.batchUpdate`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/assets:batchUpdate`
- Updates the parameters of a list of assets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`BatchUpdateAssetsRequest`](../../rest-schemas/migrationcenter/migrationcenter-1.md#batchupdateassetsrequest) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`BatchUpdateAssetsResponse`](../../rest-schemas/migrationcenter/migrationcenter-1.md#batchupdateassetsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.assets.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes an asset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `migrationcenter.projects.locations.assets.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of an asset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Asset` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset), [`Asset` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset-v1alpha1)

### `migrationcenter.projects.locations.assets.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/assets`
- Lists all the assets in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListAssetsResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listassetsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.assets.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates the parameters of an asset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Asset` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset), [`Asset` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset-v1alpha1); Response: [`Asset` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset), [`Asset` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#asset-v1alpha1)
- Request body fields that not every version has (Discovery documents): `structuredAttributes` (v1alpha1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `awsApiGatewayRestApiDetails`, `awsAppSyncGraphqlApiDetails`, `awsApplicationLoadBalancerDetails`, `awsAthenaWorkGroupDetails`, `awsAutoscalingGroupDetails`, `awsBatchComputeEnvironmentDetails`, `awsCloudFrontDistributionDetails`, `awsDynamodbTableDetails`, `awsEbsVolumeDetails`, `awsEcrRepositoryDetails`, `awsEcsClusterDetails`, `awsEfsFileSystemDetails` and 19 more (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send them in a request body).

### `migrationcenter.projects.locations.assets.reportAssetFrames`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/assets:reportAssetFrames`
- Reports a set of frames.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Frames`](../../rest-schemas/migrationcenter/migrationcenter-1.md#frames) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `ReportAssetFramesResponse`

### `migrationcenter.projects.locations.assetsExportJobs.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/assetsExportJobs`
- Creates a new assets export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AssetsExportJob`; Response: `Operation`

### `migrationcenter.projects.locations.assetsExportJobs.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes an assets export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.assetsExportJobs.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of an assets export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AssetsExportJob`

### `migrationcenter.projects.locations.assetsExportJobs.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/assetsExportJobs`
- Lists all the assets export jobs in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAssetsExportJobsResponse`

### `migrationcenter.projects.locations.assetsExportJobs.run`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+name}:run`
- Runs an assets export job, returning an AssetsExportJobExecution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunAssetsExportJobRequest`; Response: `Operation`

### `migrationcenter.projects.locations.discoveryClients.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/discoveryClients`
- Creates a new discovery client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DiscoveryClient` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient), [`DiscoveryClient` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient-v1alpha1); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `recommendedVersions` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `migrationcenter.projects.locations.discoveryClients.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a discovery client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.discoveryClients.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of a discovery client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`DiscoveryClient` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient), [`DiscoveryClient` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient-v1alpha1)

### `migrationcenter.projects.locations.discoveryClients.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/discoveryClients`
- Lists all the discovery clients in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListDiscoveryClientsResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listdiscoveryclientsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.discoveryClients.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates a discovery client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DiscoveryClient` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient), [`DiscoveryClient` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#discoveryclient-v1alpha1); Response: `Operation`
- Output-only response field that not every version has (Discovery documents): `recommendedVersions` (v1alpha1 only; defined as `Output only` in the v1alpha1 schema, so do not send it in a request body).

### `migrationcenter.projects.locations.discoveryClients.sendHeartbeat`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+name}:sendHeartbeat`
- Sends a discovery client heartbeat. Healthy clients are expected to send heartbeats regularly (normally every few minutes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SendDiscoveryClientHeartbeatRequest`; Response: `Operation`

### `migrationcenter.projects.locations.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `migrationcenter.projects.locations.getSettings`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of regional settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Settings` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#settings), [`Settings` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#settings-v1alpha1)

### `migrationcenter.projects.locations.groups.addAssets`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+group}:addAssets`
- Adds assets to a group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AddAssetsToGroupRequest`; Response: `Operation`

### `migrationcenter.projects.locations.groups.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/groups`
- Creates a new group in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Group`; Response: `Operation`

### `migrationcenter.projects.locations.groups.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.groups.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of a group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Group`

### `migrationcenter.projects.locations.groups.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/groups`
- Lists all groups in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGroupsResponse`

### `migrationcenter.projects.locations.groups.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates the parameters of a group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Group`; Response: `Operation`

### `migrationcenter.projects.locations.groups.removeAssets`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+group}:removeAssets`
- Removes assets from a group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RemoveAssetsFromGroupRequest`; Response: `Operation`

### `migrationcenter.projects.locations.importJobs.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/importJobs`
- Creates an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ImportJob` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importjob), [`ImportJob` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#importjob-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `gcsPayload`, `inlinePayload` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.importJobs.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.importJobs.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ImportJob` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importjob), [`ImportJob` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#importjob-v1alpha1)

### `migrationcenter.projects.locations.importJobs.importDataFiles.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/importDataFiles`
- Creates an import data file.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ImportDataFile` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importdatafile), [`ImportDataFile` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importdatafile-v1alpha1); Response: `Operation`

### `migrationcenter.projects.locations.importJobs.importDataFiles.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Delete an import data file.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.importJobs.importDataFiles.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets an import data file.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ImportDataFile` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importdatafile), [`ImportDataFile` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importdatafile-v1alpha1)

### `migrationcenter.projects.locations.importJobs.importDataFiles.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/importDataFiles`
- List import data files.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListImportDataFilesResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listimportdatafilesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.importJobs.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/importJobs`
- Lists all import jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListImportJobsResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listimportjobsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.importJobs.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ImportJob` (v1)](../../rest-schemas/migrationcenter/migrationcenter-1.md#importjob), [`ImportJob` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#importjob-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `gcsPayload`, `inlinePayload` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.importJobs.run`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+name}:run`
- Runs an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunImportJobRequest`; Response: `Operation`

### `migrationcenter.projects.locations.importJobs.validate`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+name}:validate`
- Validates an import job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ValidateImportJobRequest`; Response: `Operation`

### `migrationcenter.projects.locations.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `migrationcenter.projects.locations.operations.cancel`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `migrationcenter.projects.locations.operations.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `migrationcenter.projects.locations.operations.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.operations.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `migrationcenter.projects.locations.preferenceSets.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/preferenceSets`
- Creates a new preference set in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`PreferenceSet` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset), [`PreferenceSet` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `databasePreferences`, `regionPreferences` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.preferenceSets.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a preference set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.preferenceSets.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of a preference set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`PreferenceSet` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset), [`PreferenceSet` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset-v1alpha1)

### `migrationcenter.projects.locations.preferenceSets.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/preferenceSets`
- Lists all the preference sets in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListPreferenceSetsResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listpreferencesetsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.preferenceSets.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates the parameters of a preference set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`PreferenceSet` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset), [`PreferenceSet` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#preferenceset-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `databasePreferences`, `regionPreferences` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.relations.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of an relation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Relation`

### `migrationcenter.projects.locations.relations.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/relations`
- Lists all the relations in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListRelationsResponse`

### `migrationcenter.projects.locations.reportConfigs.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/reportConfigs`
- Creates a report configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReportConfig`; Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a ReportConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets details of a single ReportConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ReportConfig`

### `migrationcenter.projects.locations.reportConfigs.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/reportConfigs`
- Lists ReportConfigs in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListReportConfigsResponse`

### `migrationcenter.projects.locations.reportConfigs.reports.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/reports`
- Creates a report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Report`](../../rest-schemas/migrationcenter/migrationcenter-2.md#report) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.reports.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.reports.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets details of a single Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Report`](../../rest-schemas/migrationcenter/migrationcenter-2.md#report) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.reportConfigs.reports.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/reports`
- Lists Reports in a given ReportConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListReportsResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listreportsresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.create`

- Versions: v1alpha1
- `POST https://migrationcenter.googleapis.com/v1alpha1/{+parent}/reportExportJobs`
- Export a Report into a supported destination.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ReportExportJob`; Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.delete`

- Versions: v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1alpha1/{+name}`
- Deletes an report export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.get`

- Versions: v1alpha1
- `GET https://migrationcenter.googleapis.com/v1alpha1/{+name}`
- Gets the details of a report export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ReportExportJob`

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.list`

- Versions: v1alpha1
- `GET https://migrationcenter.googleapis.com/v1alpha1/{+parent}/reportExportJobs`
- Lists all the report export jobs for a given report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListReportExportJobsResponse`

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.run`

- Versions: v1alpha1
- `POST https://migrationcenter.googleapis.com/v1alpha1/{+name}:run`
- Runs a report export job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunReportExportJobRequest`; Response: `Operation`

### `migrationcenter.projects.locations.sources.create`

- Versions: v1, v1alpha1
- `POST https://migrationcenter.googleapis.com/v1/{+parent}/sources`
- Creates a new source in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Source` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source), [`Source` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `managed` (v1 only); `isManaged` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.sources.delete`

- Versions: v1, v1alpha1
- `DELETE https://migrationcenter.googleapis.com/v1/{+name}`
- Deletes a source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `migrationcenter.projects.locations.sources.errorFrames.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of an error frame.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ErrorFrame`](../../rest-schemas/migrationcenter/migrationcenter-1.md#errorframe) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.sources.errorFrames.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/errorFrames`
- Lists all error frames in a given source and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListErrorFramesResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listerrorframesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.sources.get`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+name}`
- Gets the details of a source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Source` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source), [`Source` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source-v1alpha1)

### `migrationcenter.projects.locations.sources.list`

- Versions: v1, v1alpha1
- `GET https://migrationcenter.googleapis.com/v1/{+parent}/sources`
- Lists all the sources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSourcesResponse`](../../rest-schemas/migrationcenter/migrationcenter-2.md#listsourcesresponse) (same fields in v1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `migrationcenter.projects.locations.sources.patch`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates the parameters of a source.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Source` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source), [`Source` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#source-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `managed` (v1 only); `isManaged` (v1alpha1 only). Send only the fields of the version you call.

### `migrationcenter.projects.locations.updateSettings`

- Versions: v1, v1alpha1
- `PATCH https://migrationcenter.googleapis.com/v1/{+name}`
- Updates the regional-level project settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Settings` (v1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#settings), [`Settings` (v1alpha1)](../../rest-schemas/migrationcenter/migrationcenter-2.md#settings-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `customerConsentForGoogleSalesToAccessMigrationCenter` (v1alpha1 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `migrationcenter.projects.locations.assets.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/assets/ASSET HTTP/1.1
Host: migrationcenter.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `migrationcenter.projects.locations.assets.aggregateValues` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `AggregateAssetsValuesRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `migrationcenter.projects.locations.assets.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for batch asset delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `migrationcenter.projects.locations.assets.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for batch asset update. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `migrationcenter.projects.locations.assets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assets/{assetsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.assets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assets/{assetsId}`. |
| `view` | query | string enum | no | View of the assets. Defaults to BASIC. Values: `ASSET_VIEW_UNSPECIFIED`, `ASSET_VIEW_BASIC`, `ASSET_VIEW_FULL`, `ASSET_VIEW_STANDARD`, `ASSET_VIEW_UI`, `ASSET_VIEW_LABELS`. Values only in some versions: `ASSET_VIEW_LABELS` (v1), `ASSET_VIEW_UI` (v1). |

### `migrationcenter.projects.locations.assets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListAssetsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAssetsResponse`); pass its value as `pageToken`. |
| `showHidden` | query | boolean | no | Optional. When this value is set to 'true,' the response will include all assets, including those that are hidden. |
| `view` | query | string enum | no | View of the assets. Defaults to BASIC. Values: `ASSET_VIEW_UNSPECIFIED`, `ASSET_VIEW_BASIC`, `ASSET_VIEW_FULL`, `ASSET_VIEW_STANDARD`, `ASSET_VIEW_UI`, `ASSET_VIEW_LABELS`. Values only in some versions: `ASSET_VIEW_LABELS` (v1), `ASSET_VIEW_UI` (v1). |

### `migrationcenter.projects.locations.assets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The full name of the asset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assets/{assetsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Asset` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.assets.reportAssetFrames` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `source` | query | string | yes | Required. Reference to a source. |

### `migrationcenter.projects.locations.assetsExportJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the assts export job will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `assetsExportJobId` | query | string | yes | Required. The ID to use for the asset export job. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.assetsExportJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assets export job to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assetsExportJobs/{assetsExportJobsId}`. |

### `migrationcenter.projects.locations.assetsExportJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assetsExportJobs/{assetsExportJobsId}`. |

### `migrationcenter.projects.locations.assetsExportJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server may return fewer items than requested. If unspecified, the server will pick an appropriate default value. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server should return. In the REST JSON response the field is `nextPageToken` (`ListAssetsExportJobsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.assetsExportJobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assetsExportJobs/{assetsExportJobsId}`. |

### `migrationcenter.projects.locations.discoveryClients.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `discoveryClientId` | query | string | yes | Required. User specified ID for the discovery client. It will become the last component of the discovery client name. The ID must be unique within the project, is restricted to lower-cased letters and has a maximum length of 63 characters. The ID must match the regular expression: `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.discoveryClients.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The discovery client name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryClients/{discoveryClientsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.discoveryClients.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The discovery client name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryClients/{discoveryClientsId}`. |

### `migrationcenter.projects.locations.discoveryClients.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter expression to filter results by. |
| `orderBy` | query | string | no | Optional. Field to sort by. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. The server may return fewer items than requested. If unspecified, the server will pick an appropriate default value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDiscoveryClients` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDiscoveryClients` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDiscoveryClientsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.discoveryClients.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. Full name of this discovery client. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryClients/{discoveryClientsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Update mask is used to specify the fields to be overwritten in the `DiscoveryClient` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.discoveryClients.sendHeartbeat` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The discovery client name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/discoveryClients/{discoveryClientsId}`. |

### `migrationcenter.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `migrationcenter.projects.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. |

### `migrationcenter.projects.locations.groups.addAssets` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `group` | path | string | yes | Required. Group reference. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `migrationcenter.projects.locations.groups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `groupId` | query | string | yes | Required. User specified ID for the group. It will become the last component of the group name. The ID must be unique within the project, must conform with RFC-1034, is restricted to lower-cased letters, and has a maximum length of 63 characters. The ID must match the regular expression: `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.groups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the group resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `migrationcenter.projects.locations.groups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListGroupsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListGroupsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.groups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The name of the group. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Group` resource by the update. The values specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.groups.removeAssets` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `group` | path | string | yes | Required. Group reference. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/groups/{groupsId}`. |

### `migrationcenter.projects.locations.importJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `importJobId` | query | string | yes | Required. ID of the import job. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.importJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |
| `force` | query | boolean | no | Optional. If set to `true`, any `ImportDataFiles` of this job will also be deleted If set to `false`, the request only works if the job has no data files. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.importJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |
| `view` | query | string enum | no | Optional. The level of details of the import job. Default value is FULL. Values: `IMPORT_JOB_VIEW_UNSPECIFIED`, `IMPORT_JOB_VIEW_BASIC`, `IMPORT_JOB_VIEW_FULL`. |

### `migrationcenter.projects.locations.importJobs.importDataFiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent of the ImportDataFile. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |
| `importDataFileId` | query | string | yes | Required. The ID of the new data file. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.importJobs.importDataFiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ImportDataFile to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}/importDataFiles/{importDataFilesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.importJobs.importDataFiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the ImportDataFile. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}/importDataFiles/{importDataFilesId}`. |

### `migrationcenter.projects.locations.importJobs.importDataFiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent of the `ImportDataFiles` resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | The maximum number of data files to return. The service may return fewer than this value. If unspecified, at most 500 data files will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListImportDataFiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListImportDataFiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListImportDataFilesResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.importJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListImportJobsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListImportJobsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The level of details of each import job. Default value is BASIC. Values: `IMPORT_JOB_VIEW_UNSPECIFIED`, `IMPORT_JOB_VIEW_BASIC`, `IMPORT_JOB_VIEW_FULL`. |

### `migrationcenter.projects.locations.importJobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The full name of the import job. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Asset` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.importJobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the import job to run. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |

### `migrationcenter.projects.locations.importJobs.validate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the import job to validate. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/importJobs/{importJobsId}`. |

### `migrationcenter.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `migrationcenter.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `migrationcenter.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `migrationcenter.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `migrationcenter.projects.locations.preferenceSets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `preferenceSetId` | query | string | yes | Required. User specified ID for the preference set. It will become the last component of the preference set name. The ID must be unique within the project, must conform with RFC-1034, is restricted to lower-cased letters, and has a maximum length of 63 characters. The ID must match the regular expression `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.preferenceSets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the group resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/preferenceSets/{preferenceSetsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.preferenceSets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/preferenceSets/{preferenceSetsId}`. |

### `migrationcenter.projects.locations.preferenceSets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListPreferenceSetsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, at most 500 preference sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListPreferenceSetsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.preferenceSets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the preference set. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/preferenceSets/{preferenceSetsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `PreferenceSet` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.relations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/relations/{relationsId}`. |

### `migrationcenter.projects.locations.relations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListRelationsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListRelationsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.reportConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `reportConfigId` | query | string | yes | Required. User specified ID for the report config. It will become the last component of the report config name. The ID must be unique within the project, must conform with RFC-1034, is restricted to lower-cased letters, and has a maximum length of 63 characters. The ID must match the regular expression: `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}`. |
| `force` | query | boolean | no | Optional. If set to `true`, any child `Reports` of this entity will also be deleted. If set to `false`, the request only works if the resource has no children. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}`. |

### `migrationcenter.projects.locations.reportConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListReportConfigsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListReportConfigsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.reportConfigs.reports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}`. |
| `reportId` | query | string | yes | Required. User specified id for the report. It will become the last component of the report name. The id must be unique within the project, must conform with RFC-1034, is restricted to lower-cased letters, and has a maximum length of 63 characters. The id must match the regular expression: `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.reports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.reports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}`. |
| `view` | query | string enum | no | Determines what information to retrieve for the Report. Values: `REPORT_VIEW_UNSPECIFIED`, `REPORT_VIEW_BASIC`, `REPORT_VIEW_FULL`, `REPORT_VIEW_STANDARD`. |

### `migrationcenter.projects.locations.reportConfigs.reports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListReportsRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server may return fewer items than requested. If unspecified, the server will pick an appropriate default value. |
| `pageToken` | query | string | no | A token identifying a page of results that the server should return. In the REST JSON response the field is `nextPageToken` (`ListReportsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Determines what information to retrieve for each Report. Values: `REPORT_VIEW_UNSPECIFIED`, `REPORT_VIEW_BASIC`, `REPORT_VIEW_FULL`, `REPORT_VIEW_STANDARD`. |

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this export job will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}`. |
| `reportExportJobId` | query | string | yes | Required. The ID to use for the report export job. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}/reportExportJobs/{reportExportJobsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}/reportExportJobs/{reportExportJobsId}`. |

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent report owning the export jobs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server may return fewer items than requested. If unspecified, the server will pick an appropriate default value. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server should return. In the REST JSON response the field is `nextPageToken` (`ListReportExportJobsResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.reportConfigs.reports.reportExportJobs.run` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reportConfigs/{reportConfigsId}/reports/{reportsId}/reportExportJobs/{reportExportJobsId}`. |

### `migrationcenter.projects.locations.sources.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `sourceId` | query | string | yes | Required. User specified ID for the source. It will become the last component of the source name. The ID must be unique within the project, must conform with RFC-1034, is restricted to lower-cased letters, and has a maximum length of 63 characters. The ID must match the regular expression: `[a-z]([a-z0-9-]{0,61}[a-z0-9])?`. |

### `migrationcenter.projects.locations.sources.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `migrationcenter.projects.locations.sources.errorFrames.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the frame to retrieve. Format: projects/{project}/locations/{location}/sources/{source}/errorFrames/{error_frame} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}/errorFrames/{errorFramesId}`. |
| `view` | query | string enum | no | Optional. An optional view mode to control the level of details for the frame. The default is a basic frame view. Values: `ERROR_FRAME_VIEW_UNSPECIFIED`, `ERROR_FRAME_VIEW_BASIC`, `ERROR_FRAME_VIEW_FULL`. |

### `migrationcenter.projects.locations.sources.errorFrames.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value (the source) for `ListErrorFramesRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListErrorFramesResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. An optional view mode to control the level of details of each error frame. The default is a BASIC frame view. Values: `ERROR_FRAME_VIEW_UNSPECIFIED`, `ERROR_FRAME_VIEW_BASIC`, `ERROR_FRAME_VIEW_FULL`. |

### `migrationcenter.projects.locations.sources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |

### `migrationcenter.projects.locations.sources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for `ListSourcesRequest`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results. |
| `orderBy` | query | string | no | Field to sort by. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Requested page size. The server may return fewer items than requested. If unspecified, the server will pick an appropriate default value. |
| `pageToken` | query | string | no | A token identifying a page of results that the server should return. In the REST JSON response the field is `nextPageToken` (`ListSourcesResponse`); pass its value as `pageToken`. |

### `migrationcenter.projects.locations.sources.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The full name of the source. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sources/{sourcesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Source` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

### `migrationcenter.projects.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the `Settings` resource by the update. The values specified in the `update_mask` field are relative to the resource, not the full request. A field will be overwritten if it is in the mask. A single \* value in the mask lets you to overwrite all fields. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `migrationcenter` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/migrationcenter.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1.json, v1alpha1 (revision 20260730) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/migrationcenter.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/migrationcenter/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `migrationcenter.projects.locations.assets.patch`, `name` in `migrationcenter.projects.locations.discoveryClients.patch`, `name` in `migrationcenter.projects.locations.groups.patch`, `name` in `migrationcenter.projects.locations.importJobs.patch`, `name` in `migrationcenter.projects.locations.preferenceSets.patch`, `name` in `migrationcenter.projects.locations.sources.patch`, `name` in `migrationcenter.projects.locations.updateSettings`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://migrationcenter.googleapis.com/$discovery/rest?version=v1, https://migrationcenter.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
