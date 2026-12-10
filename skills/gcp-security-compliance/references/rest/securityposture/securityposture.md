---
source: https://securityposture.googleapis.com/$discovery/rest?version=v1
---

# Security Posture API REST API (securityposture)

## Signature / Usage

Base URL: `https://securityposture.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `securityposture.organizations.locations.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `securityposture.organizations.locations.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the organization (`organizations/{organization}`, path pattern `^organizations/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `securityposture.organizations.locations.operations.cancel`

- Versions: v1
- `POST https://securityposture.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `securityposture.organizations.locations.operations.delete`

- Versions: v1
- `DELETE https://securityposture.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `securityposture.organizations.locations.operations.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `securityposture.organizations.locations.operations.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `securityposture.organizations.locations.postureDeployments.create`

- Versions: v1
- `POST https://securityposture.googleapis.com/v1/{+parent}/postureDeployments`
- Creates a new PostureDeployment in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PostureDeployment`; Response: `Operation`

### `securityposture.organizations.locations.postureDeployments.delete`

- Versions: v1
- `DELETE https://securityposture.googleapis.com/v1/{+name}`
- Deletes a PostureDeployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `securityposture.organizations.locations.postureDeployments.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets details for a PostureDeployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PostureDeployment`

### `securityposture.organizations.locations.postureDeployments.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+parent}/postureDeployments`
- Lists every PostureDeployment in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPostureDeploymentsResponse`

### `securityposture.organizations.locations.postureDeployments.patch`

- Versions: v1
- `PATCH https://securityposture.googleapis.com/v1/{+name}`
- Updates an existing PostureDeployment. To prevent concurrent updates from overwriting each other, always follow the read-modify-write pattern when you update a posture deployment: 1. Call GetPostureDeployment to get the current version of the deployment. 2. Update the fields in the deployment as needed. 3. Call UpdatePostureDeployment to update the deployment. Ensure that your request includes the `etag` value from the GetPostureDeployment response. \*\*Important:\*\* If you omit the `etag` when you call UpdatePostureDeployment, then the updated deployment unconditionally overwrites the existing deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PostureDeployment`; Response: `Operation`

### `securityposture.organizations.locations.postureTemplates.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets a single revision of a PostureTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PostureTemplate`

### `securityposture.organizations.locations.postureTemplates.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+parent}/postureTemplates`
- Lists every PostureTemplate in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPostureTemplatesResponse`

### `securityposture.organizations.locations.postures.create`

- Versions: v1
- `POST https://securityposture.googleapis.com/v1/{+parent}/postures`
- Creates a new Posture.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Posture`; Response: `Operation`

### `securityposture.organizations.locations.postures.delete`

- Versions: v1
- `DELETE https://securityposture.googleapis.com/v1/{+name}`
- Deletes all revisions of a Posture. You can only delete a posture if none of its revisions are deployed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `securityposture.organizations.locations.postures.extract`

- Versions: v1
- `POST https://securityposture.googleapis.com/v1/{+parent}/postures:extract`
- Extracts existing policies from an organization, folder, or project, and applies them to another organization, folder, or project as a Posture. If the other organization, folder, or project already has a posture, then the result of the long-running operation is an ALREADY_EXISTS error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExtractPostureRequest`; Response: `Operation`

### `securityposture.organizations.locations.postures.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets a single revision of a Posture.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Posture`

### `securityposture.organizations.locations.postures.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+parent}/postures`
- Lists the most recent revisions of all Posture resources in a specified organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPosturesResponse`

### `securityposture.organizations.locations.postures.listRevisions`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}:listRevisions`
- Lists all revisions of a single Posture.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPostureRevisionsResponse`

### `securityposture.organizations.locations.postures.patch`

- Versions: v1
- `PATCH https://securityposture.googleapis.com/v1/{+name}`
- Updates a revision of an existing Posture. If the posture revision that you update is currently deployed, then a new revision of the posture is created. To prevent concurrent updates from overwriting each other, always follow the read-modify-write pattern when you update a posture: 1. Call GetPosture to get the current version of the posture. 2. Update the fields in the posture as needed. 3. Call UpdatePosture to update the posture. Ensure that your request includes the `etag` value from the GetPosture response. \*\*Important:\*\* If you omit the `etag` when you call UpdatePosture, then the updated posture unconditionally overwrites the existing posture.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Posture`; Response: `Operation`

### `securityposture.organizations.locations.reports.createIaCValidationReport`

- Versions: v1
- `POST https://securityposture.googleapis.com/v1/{+parent}/reports:createIaCValidationReport`
- Validates a specified infrastructure-as-code (IaC) configuration, and creates a Report with the validation results. Only Terraform configurations are supported. Only modified assets are validated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateIaCValidationReportRequest`; Response: `Operation`

### `securityposture.organizations.locations.reports.get`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+name}`
- Gets details for a Report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Report`

### `securityposture.organizations.locations.reports.list`

- Versions: v1
- `GET https://securityposture.googleapis.com/v1/{+parent}/reports`
- Lists every Report in a given organization and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListReportsResponse`

### Example request

Generated from the Discovery entry of `securityposture.organizations.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION HTTP/1.1
Host: securityposture.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `securityposture.organizations.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |

### `securityposture.organizations.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `securityposture.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `securityposture.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `securityposture.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `securityposture.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `securityposture.organizations.locations.postureDeployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `postureDeploymentId` | query | string | yes | Required. An identifier for the posture deployment. |

### `securityposture.organizations.locations.postureDeployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the posture deployment, in the format `organizations/{organization}/locations/global/postureDeployments/{posture_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postureDeployments/{postureDeploymentsId}`. |
| `etag` | query | string | no | Optional. An opaque identifier for the current version of the posture deployment. If you provide this value, then it must match the existing value. If the values don't match, then the request fails with an ABORTED error. If you omit this value, then the posture deployment is deleted regardless of its current `etag` value. |

### `securityposture.organizations.locations.postureDeployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PostureDeployment, in the format `organizations/{organization}/locations/global/postureDeployments/{posture_deployment_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postureDeployments/{postureDeploymentsId}`. |

### `securityposture.organizations.locations.postureDeployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `filter` | query | string | no | Optional. A filter to apply to the list of postures, in the format defined in AIP-160: Filtering (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of posture deployments to return. The default value is `500`. If you exceed the maximum value of `1000`, then the service uses the maximum value. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous request to list posture deployments. Provide this token to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListPostureDeploymentsResponse`); pass its value as `pageToken`. |

### `securityposture.organizations.locations.postureDeployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The name of the posture deployment, in the format `organizations/{organization}/locations/global/postureDeployments/{deployment_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postureDeployments/{postureDeploymentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The fields in the PostureDeployment to update. You can update only the following fields: \* PostureDeployment.posture_id \* PostureDeployment.posture_revision_id |

### `securityposture.organizations.locations.postureTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PostureTemplate, in the format `organizations/{organization}/locations/global/postureTemplates/{posture_template}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postureTemplates/{postureTemplatesId}`. |
| `revisionId` | query | string | no | Optional. The posture template revision to retrieve. If not specified, the most recently updated revision is retrieved. |

### `securityposture.organizations.locations.postureTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `filter` | query | string | no | Optional. A filter to apply to the list of postures, in the format defined in AIP-160: Filtering (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of posture templates to return. The default value is `500`. If you exceed the maximum value of `1000`, then the service uses the maximum value. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous request to list posture templates. Provide this token to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListPostureTemplatesResponse`); pass its value as `pageToken`. |

### `securityposture.organizations.locations.postures.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `postureId` | query | string | yes | Required. An identifier for the posture. |

### `securityposture.organizations.locations.postures.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Posture, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postures/{posturesId}`. |
| `etag` | query | string | no | Optional. An opaque identifier for the current version of the posture. If you provide this value, then it must match the existing value. If the values don't match, then the request fails with an ABORTED error. If you omit this value, then the posture is deleted regardless of its current `etag` value. |

### `securityposture.organizations.locations.postures.extract` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |

### `securityposture.organizations.locations.postures.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Posture, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postures/{posturesId}`. |
| `revisionId` | query | string | no | Optional. The posture revision to retrieve. If not specified, the most recently updated revision is retrieved. |

### `securityposture.organizations.locations.postures.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `filter` | query | string | no | Optional. A filter to apply to the list of postures, in the format defined in AIP-160: Filtering (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of postures to return. The default value is `500`. If you exceed the maximum value of `1000`, then the service uses the maximum value. |
| `pageToken` | query | string | no | A pagination token returned from a previous request to list postures. Provide this token to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListPosturesResponse`); pass its value as `pageToken`. |

### `securityposture.organizations.locations.postures.listRevisions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Posture, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of posture revisions to return. The default value is `500`. If you exceed the maximum value of `1000`, then the service uses the maximum value. |
| `pageToken` | query | string | no | Optional. A pagination token from a previous request to list posture revisions. Provide this token to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListPostureRevisionsResponse`); pass its value as `pageToken`. |

### `securityposture.organizations.locations.postures.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The name of the posture, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/postures/{posturesId}`. |
| `revisionId` | query | string | yes | Required. The revision ID of the posture to update. If the posture revision that you update is currently deployed, then a new revision of the posture is created. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The fields in the Posture to update. You can update only the following fields: \* Posture.description \* Posture.policy_sets \* Posture.state |

### `securityposture.organizations.locations.reports.createIaCValidationReport` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |

### `securityposture.organizations.locations.reports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the report, in the format `organizations/{organization}/locations/global/reports/{report_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/reports/{reportsId}`. |

### `securityposture.organizations.locations.reports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, in the format `organizations/{organization}/locations/global`. |
| `filter` | query | string | no | Optional. A filter to apply to the list of reports, in the format defined in AIP-160: Filtering (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of reports to return. The default value is `500`. If you exceed the maximum value of `1000`, then the service uses the maximum value. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous request to list reports. Provide this token to retrieve the next page of results. In the REST JSON response the field is `nextPageToken` (`ListReportsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1 of `securityposture` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/securityposture.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260817) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/securityposture.v1.json). Resources on this page: organizations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/securityposture/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Source: https://securityposture.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
