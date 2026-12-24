---
source:
  - https://workflows.googleapis.com/$discovery/rest?version=v1
  - https://workflows.googleapis.com/$discovery/rest?version=v1beta
---

# Workflows API REST API (workflows)

## Signature / Usage

Base URL: `https://workflows.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `workflows.projects.locations.get`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `workflows.projects.locations.list`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `workflows.projects.locations.operations.delete`

- Versions: v1, v1beta
- `DELETE https://workflows.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `workflows.projects.locations.operations.get`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workflows.projects.locations.operations.list`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `workflows.projects.locations.workflows.create`

- Versions: v1, v1beta
- `POST https://workflows.googleapis.com/v1/{+parent}/workflows`
- Creates a new workflow. If a workflow with the specified name already exists in the specified project and location, the long running operation returns a ALREADY_EXISTS error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Workflow` (v1)](../../rest-schemas/workflows/workflows.md#workflow), [`Workflow` (v1beta)](../../rest-schemas/workflows/workflows.md#workflow-v1beta); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `callLogLevel`, `cryptoKeyName`, `executionHistoryLevel`, `tags`, `userEnvVars` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `allKmsKeys`, `allKmsKeysVersions`, `cryptoKeyVersion`, `stateError` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### `workflows.projects.locations.workflows.delete`

- Versions: v1, v1beta
- `DELETE https://workflows.googleapis.com/v1/{+name}`
- Deletes a workflow with the specified name. This method also cancels and deletes all running executions of the workflow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `workflows.projects.locations.workflows.get`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+name}`
- Gets details of a single workflow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Workflow` (v1)](../../rest-schemas/workflows/workflows.md#workflow), [`Workflow` (v1beta)](../../rest-schemas/workflows/workflows.md#workflow-v1beta)

### `workflows.projects.locations.workflows.list`

- Versions: v1, v1beta
- `GET https://workflows.googleapis.com/v1/{+parent}/workflows`
- Lists workflows in a given project and location. The default order is not specified.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListWorkflowsResponse`](../../rest-schemas/workflows/workflows.md#listworkflowsresponse) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `workflows.projects.locations.workflows.listRevisions`

- Versions: v1
- `GET https://workflows.googleapis.com/v1/{+name}:listRevisions`
- Lists revisions for a given workflow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListWorkflowRevisionsResponse`

### `workflows.projects.locations.workflows.patch`

- Versions: v1, v1beta
- `PATCH https://workflows.googleapis.com/v1/{+name}`
- Updates an existing workflow. Running this method has no impact on already running executions of the workflow. A new revision of the workflow might be created as a result of a successful update operation. In that case, the new revision is used in new workflow executions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Workflow` (v1)](../../rest-schemas/workflows/workflows.md#workflow), [`Workflow` (v1beta)](../../rest-schemas/workflows/workflows.md#workflow-v1beta); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `callLogLevel`, `cryptoKeyName`, `executionHistoryLevel`, `tags`, `userEnvVars` (v1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `allKmsKeys`, `allKmsKeysVersions`, `cryptoKeyVersion`, `stateError` (v1 only; defined as `Output only` in the v1 schema, so do not send them in a request body).

### Example request

Generated from the Discovery entry of `workflows.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: workflows.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `workflows.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `workflows.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `workflows.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `workflows.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `workflows.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `workflows.projects.locations.workflows.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location in which the workflow should be created. Format: projects/{project}/locations/{location} |
| `workflowId` | query | string | yes | Required. The ID of the workflow to be created. It has to fulfill the following requirements: \* Must contain only letters, numbers, underscores and hyphens. \* Must start with a letter. \* Must be between 1-64 characters. \* Must end with a number or a letter. \* Must be unique within the customer project and location. |

### `workflows.projects.locations.workflows.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the workflow to be deleted. Format: projects/{project}/locations/{location}/workflows/{workflow} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflows/{workflowsId}`. |

### `workflows.projects.locations.workflows.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the workflow for which information should be retrieved. Format: projects/{project}/locations/{location}/workflows/{workflow} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/workflows/{workflowsId}`. |
| `revisionId` | query | string | no | Optional. The revision of the workflow to retrieve. If the revision_id is empty, the latest revision is retrieved. The format is "000001-a4d", where the first six characters define the zero-padded decimal revision number. They are followed by a hyphen and three hexadecimal characters. Only in v1 (not in v1beta). |

### `workflows.projects.locations.workflows.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project and location from which the workflows should be listed. Format: projects/{project}/locations/{location} |
| `filter` | query | string | no | Filter to restrict results to specific workflows. For details, see AIP-160. For example, if you are using the Google APIs Explorer: `state="SUCCEEDED"` or `createTime>"2023-08-01" AND state="FAILED"` |
| `orderBy` | query | string | no | Comma-separated list of fields that specify the order of the results. Default sorting order for a field is ascending. To specify descending order for a field, append a "desc" suffix. If not specified, the results are returned in an unspecified order. |
| `pageSize` | query | integer (int32) | no | Maximum number of workflows to return per call. The service might return fewer than this value even if not at the end of the collection. If a value is not specified, a default value of 500 is used. The maximum permitted value is 1000 and values greater than 1000 are coerced down to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListWorkflows` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListWorkflows` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListWorkflowsResponse`); pass its value as `pageToken`. |

### `workflows.projects.locations.workflows.listRevisions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Workflow for which the revisions should be listed. Format: projects/{project}/locations/{location}/workflows/{workflow} |
| `pageSize` | query | integer (int32) | no | The maximum number of revisions to return per page. If a value is not specified, a default value of 20 is used. The maximum permitted value is 100. Values greater than 100 are coerced down to 100. |
| `pageToken` | query | string | no | The page token, received from a previous ListWorkflowRevisions call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListWorkflowRevisionsResponse`); pass its value as `pageToken`. |

### `workflows.projects.locations.workflows.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the workflow. Format: projects/{project}/locations/{location}/workflows/{workflow}. This is a workflow-wide field and is not tied to a specific revision. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. If not present, the entire workflow will be updated. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `workflows` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/workflows.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260819) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/workflows.v1.json, v1beta (revision 20260819) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/workflows.v1beta.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/workflows/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`workflows` v1 revision 20260819, v1beta revision 20260819) each list 36 endpoints of the form `https://workflows.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `asia-south1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://workflows.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://workflows.asia-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://workflows.googleapis.com/$discovery/rest?version=v1, https://workflows.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
