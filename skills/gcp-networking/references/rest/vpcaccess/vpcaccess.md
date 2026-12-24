---
source:
  - https://vpcaccess.googleapis.com/$discovery/rest?version=v1
  - https://vpcaccess.googleapis.com/$discovery/rest?version=v1beta1
---

# Serverless VPC Access API REST API (vpcaccess)

## Signature / Usage

Base URL: `https://vpcaccess.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `vpcaccess.projects.locations.connectors.create`

- Versions: v1, v1beta1
- `POST https://vpcaccess.googleapis.com/v1/{+parent}/connectors`
- Creates a Serverless VPC Access connector, returns an operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Connector` (v1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector), [`Connector` (v1beta1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector-v1beta1); Response: `Operation`
- Output-only response fields that not every version has (Discovery documents): `createTime`, `lastRestartTime` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `vpcaccess.projects.locations.connectors.delete`

- Versions: v1, v1beta1
- `DELETE https://vpcaccess.googleapis.com/v1/{+name}`
- Deletes a Serverless VPC Access connector. Returns NOT_FOUND if the resource does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vpcaccess.projects.locations.connectors.get`

- Versions: v1, v1beta1
- `GET https://vpcaccess.googleapis.com/v1/{+name}`
- Gets a Serverless VPC Access connector. Returns NOT_FOUND if the resource does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Connector` (v1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector), [`Connector` (v1beta1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector-v1beta1)

### `vpcaccess.projects.locations.connectors.list`

- Versions: v1, v1beta1
- `GET https://vpcaccess.googleapis.com/v1/{+parent}/connectors`
- Lists Serverless VPC Access connectors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListConnectorsResponse`](../../rest-schemas/vpcaccess/vpcaccess.md#listconnectorsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `vpcaccess.projects.locations.connectors.patch`

- Versions: v1, v1beta1
- `PATCH https://vpcaccess.googleapis.com/v1/{+name}`
- Updates a Serverless VPC Access connector, returns an operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Connector` (v1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector), [`Connector` (v1beta1)](../../rest-schemas/vpcaccess/vpcaccess.md#connector-v1beta1); Response: `Operation`
- Output-only response fields that not every version has (Discovery documents): `createTime`, `lastRestartTime` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `vpcaccess.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://vpcaccess.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `vpcaccess.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://vpcaccess.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `vpcaccess.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://vpcaccess.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### Example request

Generated from the Discovery entry of `vpcaccess.projects.locations.connectors.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/connectors/CONNECTOR HTTP/1.1
Host: vpcaccess.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `vpcaccess.projects.locations.connectors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project ID and location in which the configuration should be created, specified in the format `projects/*/locations/*`. |
| `connectorId` | query | string | yes | Required. The ID to use for this connector. |

### `vpcaccess.projects.locations.connectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of a Serverless VPC Access connector to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |

### `vpcaccess.projects.locations.connectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of a Serverless VPC Access connector to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |

### `vpcaccess.projects.locations.connectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the routes should be listed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of functions to return per call. |
| `pageToken` | query | string | no | Continuation token. In the REST JSON response the field is `nextPageToken` (`ListConnectorsResponse`); pass its value as `pageToken`. |

### `vpcaccess.projects.locations.connectors.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name in the format `projects/*/locations/*/connectors/*`. |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update on the entry group. If absent or empty, all modifiable fields are updated. |

### `vpcaccess.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `vpcaccess.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `vpcaccess.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `vpcaccess` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vpcaccess.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260503) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vpcaccess.v1.json, v1beta1 (revision 20260503) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vpcaccess.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/vpcaccess/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Added to the Discovery description: the `pageToken` rows of `vpcaccess.projects.locations.list`, `vpcaccess.projects.locations.operations.list` and `vpcaccess.projects.locations.connectors.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions ("Continuation token." and the standard list page token text) do not say this.
- Source: https://vpcaccess.googleapis.com/$discovery/rest?version=v1, https://vpcaccess.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
