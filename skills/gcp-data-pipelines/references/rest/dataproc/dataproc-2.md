---
source: https://dataproc.googleapis.com/$discovery/rest?version=v1
---

# Cloud Dataproc API REST API (dataproc) (part 2/2)

## Signature / Usage

Base URL: `https://dataproc.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dataproc.projects.regions.jobs.submit`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs:submit`
- Submits a job to a cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SubmitJobRequest`; Response: `Job`

### `dataproc.projects.regions.jobs.submitAsOperation`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/projects/{projectId}/regions/{region}/jobs:submitAsOperation`
- Submits job to a cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SubmitJobRequest`; Response: `Operation`

### `dataproc.projects.regions.jobs.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.regions.operations.cancel`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.regions.operations.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.regions.operations.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `Operation`

### `dataproc.projects.regions.operations.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.operations.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListOperationsResponse`

### `dataproc.projects.regions.operations.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.operations.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.regions.workflowTemplates.create`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates`
- Creates new workflow template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `WorkflowTemplate`

### `dataproc.projects.regions.workflowTemplates.delete`

- Versions: v1
- `DELETE https://dataproc.googleapis.com/v1/{+name}`
- Deletes a workflow template. It does not cancel in-progress workflows.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: —; Response: `Empty`

### `dataproc.projects.regions.workflowTemplates.get`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+name}`
- Retrieves the latest workflow template.Can retrieve previously instantiated template by specifying optional version parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `WorkflowTemplate`

### `dataproc.projects.regions.workflowTemplates.getIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.workflowTemplates.instantiate`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+name}:instantiate`
- Instantiates a template and begins execution.The returned Operation can be used to track execution of workflow by polling operations.get. The Operation will complete when entire workflow is finished.The running workflow can be aborted via operations.cancel. This will cause any inflight jobs to be cancelled and workflow-owned clusters to be deleted.The Operation.metadata will be WorkflowMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#workflowmetadata). Also see Using WorkflowMetadata (https://cloud.google.com/dataproc/docs/concepts/workflows/debugging#using_workflowmetadata).On successful completion, Operation.response will be Empty.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `InstantiateWorkflowTemplateRequest`; Response: `Operation`

### `dataproc.projects.regions.workflowTemplates.instantiateInline`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates:instantiateInline`
- Instantiates a template and begins execution.This method is equivalent to executing the sequence CreateWorkflowTemplate, InstantiateWorkflowTemplate, DeleteWorkflowTemplate.The returned Operation can be used to track execution of workflow by polling operations.get. The Operation will complete when entire workflow is finished.The running workflow can be aborted via operations.cancel. This will cause any inflight jobs to be cancelled and workflow-owned clusters to be deleted.The Operation.metadata will be WorkflowMetadata (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#workflowmetadata). Also see Using WorkflowMetadata (https://cloud.google.com/dataproc/docs/concepts/workflows/debugging#using_workflowmetadata).On successful completion, Operation.response will be Empty.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `Operation`

### `dataproc.projects.regions.workflowTemplates.list`

- Versions: v1
- `GET https://dataproc.googleapis.com/v1/{+parent}/workflowTemplates`
- Lists workflows that match the specified filter in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`, `https://www.googleapis.com/auth/dataproc.read-only`
- Request: —; Response: `ListWorkflowTemplatesResponse`

### `dataproc.projects.regions.workflowTemplates.setIamPolicy`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `dataproc.projects.regions.workflowTemplates.testIamPermissions`

- Versions: v1
- `POST https://dataproc.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `dataproc.projects.regions.workflowTemplates.update`

- Versions: v1
- `PUT https://dataproc.googleapis.com/v1/{+name}`
- Updates (replaces) workflow template. The updated template must contain version that matches the current server version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dataproc`
- Request: `WorkflowTemplate`; Response: `WorkflowTemplate`

### Example request

Generated from the Discovery entry of `dataproc.projects.regions.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/regions/REGION/operations/OPERATION HTTP/1.1
Host: dataproc.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dataproc.projects.regions.jobs.submit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |

### `dataproc.projects.regions.jobs.submitAsOperation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Google Cloud Platform project that the job belongs to. |
| `region` | path | string | yes | Required. The Dataproc region in which to handle the request. |

### `dataproc.projects.regions.jobs.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/jobs/{jobsId}`. |

### `dataproc.projects.regions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.operations.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be true when reading across collections. This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `dataproc.projects.regions.operations.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.operations.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/operations/{operationsId}`. |

### `dataproc.projects.regions.workflowTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.create, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.create, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}`. |

### `dataproc.projects.regions.workflowTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.delete, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |
| `version` | query | integer (int32) | no | Optional. The version of workflow template to delete. If specified, will only delete the template if the current server version matches specified version. |

### `dataproc.projects.regions.workflowTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.get, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.get, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |
| `version` | query | integer (int32) | no | Optional. The version of workflow template to retrieve. Only previously instantiated versions can be retrieved.If unspecified, retrieves the current version. |

### `dataproc.projects.regions.workflowTemplates.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.regions.workflowTemplates.instantiate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates.instantiate, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.regions.workflowTemplates.instantiateInline` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates,instantiateinline, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.instantiateinline, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}`. |
| `requestId` | query | string | no | Optional. A tag that prevents multiple concurrent workflow instances with the same tag from running. This mitigates risk of concurrent instances started due to retries.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The tag must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `dataproc.projects.regions.workflowTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the region or location, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates,list, the resource name of the region has the following format: projects/{project_id}/regions/{region} For projects.locations.workflowTemplates.list, the resource name of the location has the following format: projects/{project_id}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return in each response. |
| `pageToken` | query | string | no | Optional. The page token, returned by a previous call, to request the next page of results. In the REST JSON response the field is `nextPageToken` (`ListWorkflowTemplatesResponse`); pass its value as `pageToken`. |

### `dataproc.projects.regions.workflowTemplates.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.regions.workflowTemplates.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |

### `dataproc.projects.regions.workflowTemplates.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} Format for this method (from its `flatPath`): `projects/{projectsId}/regions/{regionsId}/workflowTemplates/{workflowTemplatesId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `dataproc` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataproc.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataproc.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dataproc/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `dataproc.projects.regions.workflowTemplates.update`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery document (`dataproc` v1, revision 20261201) also lists 46 endpoints of the form `https://dataproc.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://dataproc.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dataproc.europe-west3.rep.googleapis.com/`) and keep the path.
- Source: https://dataproc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` method marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-"." On this route the example value does not match the method's `flatPath` (the form of `name` in the table), and the Discovery document does not say whether this route supports reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise.

## Related

- [README.md](./README.md)
