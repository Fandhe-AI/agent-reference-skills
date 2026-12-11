---
source: https://parametermanager.googleapis.com/$discovery/rest?version=v1
---

# Parameter Manager API REST API (parametermanager)

## Signature / Usage

Base URL: `https://parametermanager.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `parametermanager.projects.locations.get`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `parametermanager.projects.locations.list`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `parametermanager.projects.locations.parameters.create`

- Versions: v1
- `POST https://parametermanager.googleapis.com/v1/{+parent}/parameters`
- Creates a new Parameter in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Parameter`; Response: `Parameter`

### `parametermanager.projects.locations.parameters.delete`

- Versions: v1
- `DELETE https://parametermanager.googleapis.com/v1/{+name}`
- Deletes a single Parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `parametermanager.projects.locations.parameters.get`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}`
- Gets details of a single Parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Parameter`

### `parametermanager.projects.locations.parameters.list`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+parent}/parameters`
- Lists Parameters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListParametersResponse`

### `parametermanager.projects.locations.parameters.patch`

- Versions: v1
- `PATCH https://parametermanager.googleapis.com/v1/{+name}`
- Updates a single Parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Parameter`; Response: `Parameter`

### `parametermanager.projects.locations.parameters.versions.create`

- Versions: v1
- `POST https://parametermanager.googleapis.com/v1/{+parent}/versions`
- Creates a new ParameterVersion in the parent `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`, location, and parameter. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ParameterVersion`; Response: `ParameterVersion`

### `parametermanager.projects.locations.parameters.versions.delete`

- Versions: v1
- `DELETE https://parametermanager.googleapis.com/v1/{+name}`
- Deletes a single ParameterVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `parametermanager.projects.locations.parameters.versions.get`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}`
- Gets details of a single ParameterVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ParameterVersion`

### `parametermanager.projects.locations.parameters.versions.list`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+parent}/versions`
- Lists ParameterVersions in the parent `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`, location, and parameter. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListParameterVersionsResponse`

### `parametermanager.projects.locations.parameters.versions.patch`

- Versions: v1
- `PATCH https://parametermanager.googleapis.com/v1/{+name}`
- Updates a single ParameterVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ParameterVersion`; Response: `ParameterVersion`

### `parametermanager.projects.locations.parameters.versions.render`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}:render`
- Gets rendered version of a ParameterVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RenderParameterVersionResponse`

### `parametermanager.projects.locations.templates.create`

- Versions: v1
- `POST https://parametermanager.googleapis.com/v1/{+parent}/templates`
- Creates a new Template in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Template`; Response: `Template`

### `parametermanager.projects.locations.templates.delete`

- Versions: v1
- `DELETE https://parametermanager.googleapis.com/v1/{+name}`
- Deletes a single Template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `parametermanager.projects.locations.templates.get`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}`
- Gets details of a single Template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Template`

### `parametermanager.projects.locations.templates.list`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+parent}/templates`
- Lists Templates in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTemplatesResponse`

### `parametermanager.projects.locations.templates.patch`

- Versions: v1
- `PATCH https://parametermanager.googleapis.com/v1/{+name}`
- Updates a single Template.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Template`; Response: `Template`

### `parametermanager.projects.locations.templates.versions.create`

- Versions: v1
- `POST https://parametermanager.googleapis.com/v1/{+parent}/versions`
- Creates a new TemplateVersion in the parent `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`, location, and template. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TemplateVersion`; Response: `TemplateVersion`

### `parametermanager.projects.locations.templates.versions.delete`

- Versions: v1
- `DELETE https://parametermanager.googleapis.com/v1/{+name}`
- Deletes a single TemplateVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `parametermanager.projects.locations.templates.versions.get`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}`
- Gets details of a single TemplateVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TemplateVersion`

### `parametermanager.projects.locations.templates.versions.list`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+parent}/versions`
- Lists TemplateVersions in the parent `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`, location, and template. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTemplateVersionsResponse`

### `parametermanager.projects.locations.templates.versions.patch`

- Versions: v1
- `PATCH https://parametermanager.googleapis.com/v1/{+name}`
- Updates a single TemplateVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TemplateVersion`; Response: `TemplateVersion`

### `parametermanager.projects.locations.templates.versions.render`

- Versions: v1
- `GET https://parametermanager.googleapis.com/v1/{+name}:render`
- Gets rendered version of a TemplateVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `RenderTemplateVersionResponse`

### Example request

Generated from the Discovery entry of `parametermanager.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: parametermanager.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `parametermanager.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `parametermanager.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `parametermanager.projects.locations.parameters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent in the format `projects/*/locations/*`. |
| `parameterId` | query | string | yes | Required. Id of the Parameter resource |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.parameters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/parameters/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.parameters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/parameters/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`. |

### `parametermanager.projects.locations.parameters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListParametersRequest in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListParameters` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListParameters` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListParametersResponse`); pass its value as `pageToken`. |

### `parametermanager.projects.locations.parameters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Parameter in the format `projects/*/locations/*/parameters/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Parameter resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A mutable field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `parametermanager.projects.locations.parameters.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent in the format `projects/*/locations/*/parameters/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`. |
| `parameterVersionId` | query | string | yes | Required. Id of the ParameterVersion resource |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.parameters.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/parameters/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}/versions/{versionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.parameters.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/parameters/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}/versions/{versionsId}`. |
| `view` | query | string enum | no | Optional. View of the ParameterVersion. In the default FULL view, all metadata & payload associated with the ParameterVersion will be returned. Values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `parametermanager.projects.locations.parameters.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListParameterVersionsRequest in the format `projects/*/locations/*/parameters/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListParameterVersions` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListParameterVersions` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListParameterVersionsResponse`); pass its value as `pageToken`. |

### `parametermanager.projects.locations.parameters.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ParameterVersion in the format `projects/*/locations/*/parameters/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}/versions/{versionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ParameterVersion resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A mutable field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `parametermanager.projects.locations.parameters.versions.render` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/parameters/{parametersId}/versions/{versionsId}`. |

### `parametermanager.projects.locations.templates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent in the format `projects/*/locations/*`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `templateId` | query | string | yes | Required. Id of the Template resource |

### `parametermanager.projects.locations.templates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/templates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.templates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/templates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`. |

### `parametermanager.projects.locations.templates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListTemplatesRequest in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListTemplates` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTemplates` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListTemplatesResponse`); pass its value as `pageToken`. |

### `parametermanager.projects.locations.templates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Template in the format `projects/*/locations/*/templates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Template resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A mutable field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `parametermanager.projects.locations.templates.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Value for parent in the format `projects/*/locations/*/templates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `templateVersionId` | query | string | yes | Required. Id of the TemplateVersion resource |

### `parametermanager.projects.locations.templates.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/templates/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}/versions/{versionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `parametermanager.projects.locations.templates.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource in the format `projects/*/locations/*/templates/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}/versions/{versionsId}`. |
| `view` | query | string enum | no | Optional. Specifies the view of the TemplateVersion to return. In the default FULL view, all metadata & payload associated with the TemplateVersion will be returned. Values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `parametermanager.projects.locations.templates.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListTemplateVersionsRequest in the format `projects/*/locations/*/templates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListTemplateVersions` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTemplateVersions` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListTemplateVersionsResponse`); pass its value as `pageToken`. |

### `parametermanager.projects.locations.templates.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the TemplateVersion in the format `projects/*/locations/*/templates/*/versions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}/versions/{versionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the TemplateVersion resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A mutable field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `parametermanager.projects.locations.templates.versions.render` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/templates/{templatesId}/versions/{versionsId}`. |
| `parameterVersion` | query | string | yes | Required. Parameter version used to render the template version. |

## Notes

- Generated from the Discovery document(s) v1 of `parametermanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/parametermanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260923) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/parametermanager.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/parametermanager/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `parametermanager.projects.locations.parameters.versions.create` is "Creates a new ParameterVersion in a given project, location, and parameter.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/parameters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `parametermanager.projects.locations.parameters.versions.list` is "Lists ParameterVersions in a given project, location, and parameter.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/parameters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `parametermanager.projects.locations.templates.versions.create` is "Creates a new TemplateVersion in a given project, location, and template.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/templates/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `parametermanager.projects.locations.templates.versions.list` is "Lists TemplateVersions in a given project, location, and template.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/templates/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery document (`parametermanager` v1, revision 20260923) also lists 46 endpoints of the form `https://parametermanager.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `australia-southeast1`, `australia-southeast2`, `ca`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://parametermanager.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://parametermanager.us-central1.rep.googleapis.com/`) and keep the path.
- Source: https://parametermanager.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
