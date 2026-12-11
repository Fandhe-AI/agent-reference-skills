---
source:
  - https://ondemandscanning.googleapis.com/$discovery/rest?version=v1
  - https://ondemandscanning.googleapis.com/$discovery/rest?version=v1beta1
---

# On-Demand Scanning API REST API (ondemandscanning)

## Signature / Usage

Base URL: `https://ondemandscanning.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `ondemandscanning.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://ondemandscanning.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ondemandscanning.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://ondemandscanning.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ondemandscanning.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://ondemandscanning.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `ondemandscanning.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://ondemandscanning.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `ondemandscanning.projects.locations.operations.wait`

- Versions: v1, v1beta1
- `POST https://ondemandscanning.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `ondemandscanning.projects.locations.scans.analyzePackages`

- Versions: v1, v1beta1
- `POST https://ondemandscanning.googleapis.com/v1/{+parent}/scans:analyzePackages`
- Initiates an analysis of the provided packages.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AnalyzePackagesRequestV1` (v1)](../../rest-schemas/ondemandscanning/ondemandscanning.md#analyzepackagesrequestv1), [`AnalyzePackagesRequest` (v1beta1)](../../rest-schemas/ondemandscanning/ondemandscanning.md#analyzepackagesrequest); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `includeOsvData` (v1 only). Send only the fields of the version you call.

### `ondemandscanning.projects.locations.scans.vulnerabilities.list`

- Versions: v1, v1beta1
- `GET https://ondemandscanning.googleapis.com/v1/{+parent}/vulnerabilities`
- Lists vulnerabilities resulting from a successfully completed scan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListVulnerabilitiesResponseV1` (v1)](../../rest-schemas/ondemandscanning/ondemandscanning.md#listvulnerabilitiesresponsev1), [`ListVulnerabilitiesResponse` (v1beta1)](../../rest-schemas/ondemandscanning/ondemandscanning.md#listvulnerabilitiesresponse)

### Example request

Generated from the Discovery entry of `ondemandscanning.projects.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: ondemandscanning.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `ondemandscanning.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ondemandscanning.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ondemandscanning.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ondemandscanning.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `ondemandscanning.projects.locations.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `ondemandscanning.projects.locations.scans.analyzePackages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the resource for which analysis is requested. Format: projects/\[project_name\]/locations/\[location\] |

### `ondemandscanning.projects.locations.scans.vulnerabilities.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the collection of Vulnerabilities being requested. Format: projects/\[project_name\]/locations/\[location\]/scans/\[scan_id\] |
| `pageSize` | query | integer (int32) | no | The number of vulnerabilities to retrieve. |
| `pageToken` | query | string | no | The page token, resulting from a previous call to ListVulnerabilities. In the REST JSON response the field is `nextPageToken` (`ListVulnerabilitiesResponseV1`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `ondemandscanning` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/ondemandscanning.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261030) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ondemandscanning.v1.json, v1beta1 (revision 20261030) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ondemandscanning.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/ondemandscanning/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://ondemandscanning.googleapis.com/$discovery/rest?version=v1, https://ondemandscanning.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
