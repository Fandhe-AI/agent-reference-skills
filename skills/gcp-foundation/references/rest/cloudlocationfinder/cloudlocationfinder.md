---
source:
  - https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1
  - https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1alpha
---

# Cloud Location Finder API REST API (cloudlocationfinder)

## Signature / Usage

Base URL: `https://cloudlocationfinder.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudlocationfinder.projects.locations.cloudLocations.get`

- Versions: v1, v1alpha
- `GET https://cloudlocationfinder.googleapis.com/v1/{+name}`
- Retrieves a resource containing information about a cloud location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CloudLocation`

### `cloudlocationfinder.projects.locations.cloudLocations.list`

- Versions: v1, v1alpha
- `GET https://cloudlocationfinder.googleapis.com/v1/{+parent}/cloudLocations`
- Lists cloud locations under a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCloudLocationsResponse`

### `cloudlocationfinder.projects.locations.cloudLocations.search`

- Versions: v1, v1alpha
- `GET https://cloudlocationfinder.googleapis.com/v1/{+parent}/cloudLocations:search`
- Searches for cloud locations from a given source location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SearchCloudLocationsResponse`

### `cloudlocationfinder.projects.locations.get`

- Versions: v1, v1alpha
- `GET https://cloudlocationfinder.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `cloudlocationfinder.projects.locations.list`

- Versions: v1, v1alpha
- `GET https://cloudlocationfinder.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### Example request

Generated from the Discovery entry of `cloudlocationfinder.projects.locations.cloudLocations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/cloudLocations/CLOUD_LOCATION HTTP/1.1
Host: cloudlocationfinder.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudlocationfinder.projects.locations.cloudLocations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cloudLocations/{cloudLocationsId}`. |

### `cloudlocationfinder.projects.locations.cloudLocations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of cloud locations. Format: projects/{project}/locations/{location} |
| `filter` | query | string | no | Optional. A filter expression that filters resources listed in the response. The expression is in the form of field=value. For example, 'cloud_location_type=CLOUD_LOCATION_TYPE_REGION'. Multiple filter queries are space-separated. For example, 'cloud_location_type=CLOUD_LOCATION_TYPE_REGION territory_code="US"' By default, each expression is an AND expression. However, you can include AND and OR expressions explicitly. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of cloud locations to return per page. The service might return fewer cloud locations than this value. If unspecified, at most 500 cloud locations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Provide page token returned by a previous 'ListCloudLocations' call to retrieve the next page of results. When paginating, all other parameters provided to 'ListCloudLocations' must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListCloudLocationsResponse`); pass its value as `pageToken`. |

### `cloudlocationfinder.projects.locations.cloudLocations.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of cloud locations. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of cloud locations to return. The service might return fewer cloud locations than this value. If unspecified, at most 500 cloud locations will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Provide Page token returned by a previous 'ListCloudLocations' call to retrieve the next page of results. When paginating, all other parameters provided to 'ListCloudLocations' must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`SearchCloudLocationsResponse`); pass its value as `pageToken`. |
| `query` | query | string | no | Optional. The query string in search query syntax. While filter is used to filter the search results by attributes, query is used to specify the search requirements. |
| `sourceCloudLocation` | query | string | yes | Required. The source cloud location to search from. Example search can be searching nearby cloud locations from the source cloud location by latency. |

### `cloudlocationfinder.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `cloudlocationfinder.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `cloudlocationfinder` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudlocationfinder.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260930) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudlocationfinder.v1.json, v1alpha (revision 20260930) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudlocationfinder.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudlocationfinder/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `cloudlocationfinder.projects.locations.cloudLocations.list`, `cloudlocationfinder.projects.locations.cloudLocations.search` and `cloudlocationfinder.projects.locations.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1, https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
