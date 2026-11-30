---
source:
  - https://apigateway.googleapis.com/$discovery/rest?version=v1
  - https://apigateway.googleapis.com/$discovery/rest?version=v1beta
---

# API Gateway API REST API (apigateway)

## Signature / Usage

Base URL: `https://apigateway.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apigateway.projects.locations.apis.configs.create`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+parent}/configs`
- Creates a new ApiConfig in the parent `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ApigatewayApiConfig` (v1)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig), [`ApigatewayApiConfig` (v1beta)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig-v1beta); Response: `ApigatewayOperation`
- Request body fields that not every version has (Discovery documents): `gatewayConfig` (v1beta only). Send only the fields of the version you call.

### `apigateway.projects.locations.apis.configs.delete`

- Versions: v1, v1beta
- `DELETE https://apigateway.googleapis.com/v1/{+name}`
- Deletes a single ApiConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayOperation`

### `apigateway.projects.locations.apis.configs.get`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}`
- Gets details of a single ApiConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ApigatewayApiConfig` (v1)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig), [`ApigatewayApiConfig` (v1beta)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig-v1beta)

### `apigateway.projects.locations.apis.configs.getIamPolicy`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.apis.configs.list`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+parent}/configs`
- Lists ApiConfigs in the parent `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ApigatewayListApiConfigsResponse`](../../rest-schemas/apigateway/apigateway.md#apigatewaylistapiconfigsresponse) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `apigateway.projects.locations.apis.configs.patch`

- Versions: v1, v1beta
- `PATCH https://apigateway.googleapis.com/v1/{+name}`
- Updates the parameters of a single ApiConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ApigatewayApiConfig` (v1)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig), [`ApigatewayApiConfig` (v1beta)](../../rest-schemas/apigateway/apigateway.md#apigatewayapiconfig-v1beta); Response: `ApigatewayOperation`
- Request body fields that not every version has (Discovery documents): `gatewayConfig` (v1beta only). Send only the fields of the version you call.

### `apigateway.projects.locations.apis.configs.setIamPolicy`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewaySetIamPolicyRequest`; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.apis.configs.testIamPermissions`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayTestIamPermissionsRequest`; Response: `ApigatewayTestIamPermissionsResponse`

### `apigateway.projects.locations.apis.create`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+parent}/apis`
- Creates a new Api in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayApi`; Response: `ApigatewayOperation`

### `apigateway.projects.locations.apis.delete`

- Versions: v1, v1beta
- `DELETE https://apigateway.googleapis.com/v1/{+name}`
- Deletes a single Api.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayOperation`

### `apigateway.projects.locations.apis.get`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}`
- Gets details of a single Api.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayApi`

### `apigateway.projects.locations.apis.getIamPolicy`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.apis.list`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+parent}/apis`
- Lists Apis in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayListApisResponse`

### `apigateway.projects.locations.apis.patch`

- Versions: v1, v1beta
- `PATCH https://apigateway.googleapis.com/v1/{+name}`
- Updates the parameters of a single Api.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayApi`; Response: `ApigatewayOperation`

### `apigateway.projects.locations.apis.setIamPolicy`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewaySetIamPolicyRequest`; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.apis.testIamPermissions`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayTestIamPermissionsRequest`; Response: `ApigatewayTestIamPermissionsResponse`

### `apigateway.projects.locations.gateways.create`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+parent}/gateways`
- Creates a new Gateway in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayGateway`; Response: `ApigatewayOperation`

### `apigateway.projects.locations.gateways.delete`

- Versions: v1, v1beta
- `DELETE https://apigateway.googleapis.com/v1/{+name}`
- Deletes a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayOperation`

### `apigateway.projects.locations.gateways.get`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}`
- Gets details of a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayGateway`

### `apigateway.projects.locations.gateways.getIamPolicy`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.gateways.list`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+parent}/gateways`
- Lists Gateways in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayListGatewaysResponse`

### `apigateway.projects.locations.gateways.patch`

- Versions: v1, v1beta
- `PATCH https://apigateway.googleapis.com/v1/{+name}`
- Updates the parameters of a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayGateway`; Response: `ApigatewayOperation`

### `apigateway.projects.locations.gateways.setIamPolicy`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewaySetIamPolicyRequest`; Response: `ApigatewayPolicy`

### `apigateway.projects.locations.gateways.testIamPermissions`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayTestIamPermissionsRequest`; Response: `ApigatewayTestIamPermissionsResponse`

### `apigateway.projects.locations.get`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayLocation`

### `apigateway.projects.locations.list`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayListLocationsResponse`

### `apigateway.projects.locations.operations.cancel`

- Versions: v1, v1beta
- `POST https://apigateway.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ApigatewayCancelOperationRequest`; Response: `Empty`

### `apigateway.projects.locations.operations.delete`

- Versions: v1, v1beta
- `DELETE https://apigateway.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `apigateway.projects.locations.operations.get`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayOperation`

### `apigateway.projects.locations.operations.list`

- Versions: v1, v1beta
- `GET https://apigateway.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ApigatewayListOperationsResponse`

### Example request

Generated from the Discovery entry of `apigateway.projects.locations.apis.configs.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/apis/API/configs/CONFIG HTTP/1.1
Host: apigateway.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apigateway.projects.locations.apis.configs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the API Config, of the form: `projects/*/locations/global/apis/*` |
| `apiConfigId` | query | string | yes | Required. Identifier to assign to the API Config. Must be unique within scope of the parent resource. |

### `apigateway.projects.locations.apis.configs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/global/apis/*/configs/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. |

### `apigateway.projects.locations.apis.configs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/global/apis/*/configs/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. |
| `view` | query | string enum | no | Optional. Specifies which fields of the API Config are returned in the response. Defaults to `BASIC` view. Values: `CONFIG_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `apigateway.projects.locations.apis.configs.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigateway.projects.locations.apis.configs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the API Config, of the form: `projects/*/locations/global/apis/*` |
| `filter` | query | string | no | Optional. Filter. |
| `orderBy` | query | string | no | Optional. Order by parameters. |
| `pageSize` | query | integer (int32) | no | Optional. Page size. |
| `pageToken` | query | string | no | Optional. Page token. In the REST JSON response the field is `nextPageToken` (`ApigatewayListApiConfigsResponse`); pass its value as `pageToken`. |

### `apigateway.projects.locations.apis.configs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the API Config./locations/global/apis/{api}/configs/{api_config}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Optional. Field mask is used to specify the fields to be overwritten in the ApiConfig resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The request fails if `update_mask` is missing or empty. |

### `apigateway.projects.locations.apis.configs.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. |

### `apigateway.projects.locations.apis.configs.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}/configs/{configsId}`. |

### `apigateway.projects.locations.apis.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the API, of the form: `projects/*/locations/global` |
| `apiId` | query | string | yes | Required. Identifier to assign to the API. Must be unique within scope of the parent resource. |

### `apigateway.projects.locations.apis.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/global/apis/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |

### `apigateway.projects.locations.apis.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/global/apis/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |

### `apigateway.projects.locations.apis.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigateway.projects.locations.apis.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the API, of the form: `projects/*/locations/global` |
| `filter` | query | string | no | Optional. Filter. |
| `orderBy` | query | string | no | Optional. Order by parameters. |
| `pageSize` | query | integer (int32) | no | Optional. Page size. |
| `pageToken` | query | string | no | Optional. Page token. In the REST JSON response the field is `nextPageToken` (`ApigatewayListApisResponse`); pass its value as `pageToken`. |

### `apigateway.projects.locations.apis.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the API./locations/global/apis/{api}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Optional. Field mask is used to specify the fields to be overwritten in the Api resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The request fails if `update_mask` is missing or empty. |

### `apigateway.projects.locations.apis.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |

### `apigateway.projects.locations.apis.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apis/{apisId}`. |

### `apigateway.projects.locations.gateways.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the Gateway, of the form: `projects/*/locations/*` |
| `gatewayId` | query | string | yes | Required. Identifier to assign to the Gateway. Must be unique within scope of the parent resource. |

### `apigateway.projects.locations.gateways.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/*/gateways/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `apigateway.projects.locations.gateways.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the form: `projects/*/locations/*/gateways/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `apigateway.projects.locations.gateways.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigateway.projects.locations.gateways.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the Gateway, of the form: `projects/*/locations/*` |
| `filter` | query | string | no | Optional. Filter. |
| `orderBy` | query | string | no | Optional. Order by parameters. |
| `pageSize` | query | integer (int32) | no | Optional. Page size. |
| `pageToken` | query | string | no | Optional. Page token. In the REST JSON response the field is `nextPageToken` (`ApigatewayListGatewaysResponse`); pass its value as `pageToken`. |

### `apigateway.projects.locations.gateways.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the Gateway. Format: projects/{project}/locations/{location}/gateways/{gateway} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Optional. Field mask is used to specify the fields to be overwritten in the Gateway resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The request fails if `update_mask` is missing or empty. |

### `apigateway.projects.locations.gateways.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `apigateway.projects.locations.gateways.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `apigateway.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `apigateway.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ApigatewayListLocationsResponse`); pass its value as `pageToken`. |

### `apigateway.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apigateway.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apigateway.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `apigateway.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ApigatewayListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `apigateway` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apigateway.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apigateway.v1.json, v1beta (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apigateway.v1beta.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/apigateway/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `apigateway.projects.locations.apis.configs.create` is "Creates a new ApiConfig in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/apis/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `apigateway.projects.locations.apis.configs.list` is "Lists ApiConfigs in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/apis/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source inconsistency: the `updateMask` descriptions of `apigateway.projects.locations.apis.patch`, `apigateway.projects.locations.apis.configs.patch` and `apigateway.projects.locations.gateways.patch` begin with "Optional." and the Discovery document does not mark the parameter as required, but they end with "The request fails if `update_mask` is missing or empty."; the Required column shows yes from that sentence. The proto comments of `UpdateApiRequest.update_mask`, `UpdateApiConfigRequest.update_mask` and `UpdateGatewayRequest.update_mask` in google/cloud/apigateway/v1/apigateway.proto at googleapis commit `97f6460` (https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/apigateway/v1/apigateway.proto, retrieved 2026-11-30) instead say "If the user does not provide a mask then all fields will be overwritten."; a request that names the fields to change in `updateMask` is valid under both texts.
- Source: https://apigateway.googleapis.com/$discovery/rest?version=v1, https://apigateway.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
