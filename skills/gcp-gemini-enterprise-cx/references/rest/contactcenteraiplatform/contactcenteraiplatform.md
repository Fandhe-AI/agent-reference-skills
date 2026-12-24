---
source: https://contactcenteraiplatform.googleapis.com/$discovery/rest?version=v1alpha1
---

# Contact Center AI Platform API REST API (contactcenteraiplatform)

## Signature / Usage

Base URL: `https://contactcenteraiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1alpha1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `contactcenteraiplatform.projects.locations.contactCenters.create`

- Versions: v1alpha1
- `POST https://contactcenteraiplatform.googleapis.com/v1alpha1/{+parent}/contactCenters`
- Creates a new ContactCenter in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ContactCenter`; Response: `Operation`

### `contactcenteraiplatform.projects.locations.contactCenters.delete`

- Versions: v1alpha1
- `DELETE https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Deletes a single ContactCenter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `contactcenteraiplatform.projects.locations.contactCenters.get`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Gets details of a single ContactCenter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ContactCenter`

### `contactcenteraiplatform.projects.locations.contactCenters.list`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+parent}/contactCenters`
- Lists ContactCenters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListContactCentersResponse`

### `contactcenteraiplatform.projects.locations.contactCenters.patch`

- Versions: v1alpha1
- `PATCH https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Updates the parameters of a single ContactCenter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ContactCenter`; Response: `Operation`

### `contactcenteraiplatform.projects.locations.contactCenters.phoneNumbers.list`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+parent}/phoneNumbers`
- Lists phone numbers allocated to a single ContactCenter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPhoneNumbersResponse`

### `contactcenteraiplatform.projects.locations.generateShifts`

- Versions: v1alpha1
- `POST https://contactcenteraiplatform.googleapis.com/v1alpha1/{+parent}:generateShifts`
- Generates shifts constrained by various parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateShiftsRequest`; Response: `Operation`

### `contactcenteraiplatform.projects.locations.get`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `contactcenteraiplatform.projects.locations.list`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `contactcenteraiplatform.projects.locations.operations.cancel`

- Versions: v1alpha1
- `POST https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `contactcenteraiplatform.projects.locations.operations.delete`

- Versions: v1alpha1
- `DELETE https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `contactcenteraiplatform.projects.locations.operations.get`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `contactcenteraiplatform.projects.locations.operations.list`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `contactcenteraiplatform.projects.locations.queryContactCenterQuota`

- Versions: v1alpha1
- `GET https://contactcenteraiplatform.googleapis.com/v1alpha1/{+parent}:queryContactCenterQuota`
- Queries the contact center quota, an aggregation over all the projects, that belongs to the billing account, which the input project belongs to.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ContactCenterQuota`

### Example request

Generated from the Discovery entry of `contactcenteraiplatform.projects.locations.contactCenters.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. This block shows the HTTP form only and is not a runnable command. The guides have no curl example for this API; to call it from a shell, use the token handling of the curl example on `api-access.md` in the cx-agent-studio-deploy-evaluate-access category (`set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`), and change the HTTP method and the URL. This `GET` has no request body, so remove `-d @request.json` and the `Content-Type` header. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1alpha1/projects/PROJECT/locations/LOCATION/contactCenters/CONTACT_CENTER HTTP/1.1
Host: contactcenteraiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `contactcenteraiplatform.projects.locations.contactCenters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `contactCenterId` | query | string | yes | Required. Id of the requesting object; send it in the request (an API implementer note on the Create RPC is omitted; see Notes). |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `contactcenteraiplatform.projects.locations.contactCenters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contactCenters/{contactCentersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `contactcenteraiplatform.projects.locations.contactCenters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contactCenters/{contactCentersId}`. |

### `contactcenteraiplatform.projects.locations.contactCenters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListContactCentersRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filtering results |
| `orderBy` | query | string | no | Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListContactCentersResponse`); pass its value as `pageToken`. |

### `contactcenteraiplatform.projects.locations.contactCenters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | name of resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/contactCenters/{contactCentersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the ContactCenter resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. Send a mask that names only the fields to change: this description both requires a mask and describes omitting it (source inconsistency; see Notes). |

### `contactcenteraiplatform.projects.locations.contactCenters.phoneNumbers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent ContactCenter resource name. Format: projects/{project}/locations/{location}/contactCenters/{contact_center} |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The maximum value is 1000; values above 1000 will be coerced to 1000. If unspecified, the default page size is 500. |
| `pageToken` | query | string | no | Optional. Page token from a previous ListPhoneNumbers call. In the REST JSON response the field is `nextPageToken` (`ListPhoneNumbersResponse`); pass its value as `pageToken`. |

### `contactcenteraiplatform.projects.locations.generateShifts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent resource associated with the request. Format: projects/{project}/locations/{location} |

### `contactcenteraiplatform.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenteraiplatform.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `contactcenteraiplatform.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `contactcenteraiplatform.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `contactcenteraiplatform.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `contactcenteraiplatform.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `contactcenteraiplatform.projects.locations.queryContactCenterQuota` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent project resource id. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

## Notes

- Generated from the Discovery document(s) v1alpha1 of `contactcenteraiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/contactcenteraiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1alpha1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/contactcenteraiplatform.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/contactcenteraiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `contactcenteraiplatform.projects.locations.contactCenters.list`, `contactcenteraiplatform.projects.locations.contactCenters.phoneNumbers.list`, `contactcenteraiplatform.projects.locations.list` and `contactcenteraiplatform.projects.locations.operations.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the `contactCenterId` description of `contactCenters.create` reads "Required. Id of the requesting object If auto-generating Id server-side, remove this field and contact_center_id from the method_signature of Create RPC". The second sentence is a note for whoever implements the API, so the table keeps only "Required." The Discovery `required` flag is not set on this parameter and `googleapis/googleapis` has no proto for this API, so whether the server accepts a request without it is not confirmed.
- Source inconsistency: the Discovery description of `updateMask` on `contactCenters.patch` starts with "Required." and also says "If the user does not provide a mask then all fields will be overwritten." The Discovery document does not say which applies, and `googleapis/googleapis` has no proto for this API, so this page keeps the text and tells you to send a mask.
- Source: https://contactcenteraiplatform.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
