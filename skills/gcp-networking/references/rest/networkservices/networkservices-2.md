---
source:
  - https://networkservices.googleapis.com/$discovery/rest?version=v1
  - https://networkservices.googleapis.com/$discovery/rest?version=v1beta1
---

# Network Services API REST API (networkservices) (part 2/2)

## Signature / Usage

Base URL: `https://networkservices.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `networkservices.projects.locations.tcpRoutes.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/tcpRoutes`
- Lists TcpRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTcpRoutesResponse`

### `networkservices.projects.locations.tcpRoutes.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single TcpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TcpRoute`; Response: `Operation`

### `networkservices.projects.locations.telemetryPolicies.create`

- Versions: v1beta1
- `POST https://networkservices.googleapis.com/v1beta1/{+parent}/telemetryPolicies`
- Creates a new TelemetryPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TelemetryPolicy`; Response: `Operation`

### `networkservices.projects.locations.telemetryPolicies.delete`

- Versions: v1beta1
- `DELETE https://networkservices.googleapis.com/v1beta1/{+name}`
- Deletes a single TelemetryPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.telemetryPolicies.get`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+name}`
- Gets details of a single TelemetryPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TelemetryPolicy`

### `networkservices.projects.locations.telemetryPolicies.list`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+parent}/telemetryPolicies`
- Lists TelemetryPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTelemetryPoliciesResponse`

### `networkservices.projects.locations.telemetryPolicies.patch`

- Versions: v1beta1
- `PATCH https://networkservices.googleapis.com/v1beta1/{+name}`
- Updates the parameters of a single TelemetryPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TelemetryPolicy`; Response: `Operation`

### `networkservices.projects.locations.tlsRoutes.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/tlsRoutes`
- Creates a new TlsRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TlsRoute`; Response: `Operation`

### `networkservices.projects.locations.tlsRoutes.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single TlsRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.tlsRoutes.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single TlsRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TlsRoute`

### `networkservices.projects.locations.tlsRoutes.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/tlsRoutes`
- Lists TlsRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTlsRoutesResponse`

### `networkservices.projects.locations.tlsRoutes.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single TlsRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TlsRoute`; Response: `Operation`

### `networkservices.projects.locations.wasmPlugins.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/wasmPlugins`
- Creates a new `WasmPlugin` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`WasmPlugin` (v1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin), [`WasmPlugin` (v1beta1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `kmsKeyName`, `kmsKeyVersion` (v1beta1 only). Send only the fields of the version you call.

### `networkservices.projects.locations.wasmPlugins.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `WasmPlugin` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.wasmPlugins.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `WasmPlugin` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`WasmPlugin` (v1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin), [`WasmPlugin` (v1beta1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin-v1beta1)

### `networkservices.projects.locations.wasmPlugins.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/wasmPlugins`
- Lists `WasmPlugin` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListWasmPluginsResponse`](../../rest-schemas/networkservices/networkservices-1.md#listwasmpluginsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.wasmPlugins.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `WasmPlugin` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`WasmPlugin` (v1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin), [`WasmPlugin` (v1beta1)](../../rest-schemas/networkservices/networkservices-2.md#wasmplugin-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `kmsKeyName`, `kmsKeyVersion` (v1beta1 only). Send only the fields of the version you call.

### `networkservices.projects.locations.wasmPlugins.versions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/versions`
- Creates a new `WasmPluginVersion` resource in the parent `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `WasmPluginVersion`; Response: `Operation`

### `networkservices.projects.locations.wasmPlugins.versions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `WasmPluginVersion` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.wasmPlugins.versions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `WasmPluginVersion` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `WasmPluginVersion`

### `networkservices.projects.locations.wasmPlugins.versions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/versions`
- Lists `WasmPluginVersion` resources in the parent `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListWasmPluginVersionsResponse`

### Example request

Generated from the Discovery entry of `networkservices.projects.locations.tcpRoutes.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/tcpRoutes HTTP/1.1
Host: networkservices.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `networkservices.projects.locations.tcpRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the TcpRoutes should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of TcpRoutes to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListTcpRoutesResponse` Indicates that this is a continuation of a prior `ListTcpRoutes` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListTcpRoutesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.tcpRoutes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the TcpRoute resource. It matches pattern `projects/*/locations/*/tcpRoutes/tcp_route_name>`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tcpRoutes/{tcpRoutesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the TcpRoute resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.telemetryPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this policy will be created. Must be in the format `projects/{project}/locations/{location}`. |
| `telemetryPolicyId` | query | string | yes | Required. The ID to use for the telemetry policy, which will become the final component of the telemetry policy's resource name. This value must be 4-63 characters long, and match the regular expression `[a-z]([-a-z0-9]{2,61}[a-z0-9])`. |

### `networkservices.projects.locations.telemetryPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TelemetryPolicy to delete. Must be in the format `projects/{project}/locations/{location}/telemetryPolicies/{telemetry_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/telemetryPolicies/{telemetryPoliciesId}`. |
| `etag` | query | string | no | Optional. The etag of the TelemetryPolicy. If this is provided, it must match the server's etag. |

### `networkservices.projects.locations.telemetryPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TelemetryPolicy to get. Must be in the format `projects/{project}/locations/{location}/telemetryPolicies/{telemetry_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/telemetryPolicies/{telemetryPoliciesId}`. |

### `networkservices.projects.locations.telemetryPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the TelemetryPolicies should be listed, specified in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of policies to return. The service may return fewer than this value. If unspecified, at most 50 policies will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListTelemetryPolicies` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListTelemetryPoliciesResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.telemetryPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name of the policy. Format: `projects/{project}/locations/{location}/telemetryPolicies/{telemetry_policy}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/telemetryPolicies/{telemetryPoliciesId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the telemetry policy is not found, a new telemetry policy will be created. In this situation, `update_mask` is ignored. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the TelemetryPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the `update_mask` is not provided, the service will treat it as an implied field mask equivalent to all fields provided in the request message. This means that only the fields populated in the `telemetry_policy` field will be updated. The special value `*` can be used to indicate full replacement. In the REST URL, send each path in lowerCamelCase: `telemetryPolicy` (see Notes). |

### `networkservices.projects.locations.tlsRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the TlsRoute. Must be in the format `projects/*/locations/*`. |
| `tlsRouteId` | query | string | yes | Required. Short name of the TlsRoute resource to be created. |

### `networkservices.projects.locations.tlsRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TlsRoute to delete. Must be in the format `projects/*/locations/*/tlsRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsRoutes/{tlsRoutesId}`. |

### `networkservices.projects.locations.tlsRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TlsRoute to get. Must be in the format `projects/*/locations/*/tlsRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsRoutes/{tlsRoutesId}`. |

### `networkservices.projects.locations.tlsRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the TlsRoutes should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of TlsRoutes to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListTlsRoutesResponse` Indicates that this is a continuation of a prior `ListTlsRoutes` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListTlsRoutesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.tlsRoutes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the TlsRoute resource. It matches pattern `projects/*/locations/*/tlsRoutes/tls_route_name>`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tlsRoutes/{tlsRoutesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the TlsRoute resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.wasmPlugins.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `WasmPlugin` resource. Must be in the format `projects/{project}/locations/global`. |
| `wasmPluginId` | query | string | yes | Required. User-provided ID of the `WasmPlugin` resource to be created. |

### `networkservices.projects.locations.wasmPlugins.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `WasmPlugin` resource to delete. Must be in the format `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}`. |

### `networkservices.projects.locations.wasmPlugins.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `WasmPlugin` resource to get. Must be in the format `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}`. |
| `view` | query | string enum | no | Determines how much data must be returned in the response. See AIP-157 (https://google.aip.dev/157). Values: `WASM_PLUGIN_VIEW_UNSPECIFIED`, `WASM_PLUGIN_VIEW_BASIC`, `WASM_PLUGIN_VIEW_FULL`. |

### `networkservices.projects.locations.wasmPlugins.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `WasmPlugin` resources are listed, specified in the following format: `projects/{project}/locations/global`. |
| `pageSize` | query | integer (int32) | no | Maximum number of `WasmPlugin` resources to return per call. If not specified, at most 50 `WasmPlugin` resources are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | The value returned by the last `ListWasmPluginsResponse` call. Indicates that this is a continuation of a prior `ListWasmPlugins` call, and that the next page of data is to be returned. In the REST JSON response the field is `nextPageToken` (`ListWasmPluginsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.wasmPlugins.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the `WasmPlugin` resource in the following format: `projects/{project}/locations/{location}/wasmPlugins/{wasm_plugin}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `WasmPlugin` resource by the update. The fields specified in the `update_mask` field are relative to the resource, not the full request. An omitted `update_mask` field is treated as an implied `update_mask` field equivalent to all fields that are populated (that have a non-empty value). The `update_mask` field supports a special value `*`, which means that each field in the given `WasmPlugin` resource (including the empty ones) replaces the current value. |

### `networkservices.projects.locations.wasmPlugins.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `WasmPluginVersion` resource. Must be in the format `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}`. |
| `wasmPluginVersionId` | query | string | yes | Required. User-provided ID of the `WasmPluginVersion` resource to be created. |

### `networkservices.projects.locations.wasmPlugins.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `WasmPluginVersion` resource to delete. Must be in the format `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}/versions/{wasm_plugin_version}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}/versions/{versionsId}`. |

### `networkservices.projects.locations.wasmPlugins.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `WasmPluginVersion` resource to get. Must be in the format `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}/versions/{wasm_plugin_version}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/wasmPlugins/{wasmPluginsId}/versions/{versionsId}`. |

### `networkservices.projects.locations.wasmPlugins.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The `WasmPlugin` resource whose `WasmPluginVersion`s are listed, specified in the following format: `projects/{project}/locations/global/wasmPlugins/{wasm_plugin}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of `WasmPluginVersion` resources to return per call. If not specified, at most 50 `WasmPluginVersion` resources are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | The value returned by the last `ListWasmPluginVersionsResponse` call. Indicates that this is a continuation of a prior `ListWasmPluginVersions` call, and that the next page of data is to be returned. In the REST JSON response the field is `nextPageToken` (`ListWasmPluginVersionsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `networkservices` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/networkservices.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261027) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networkservices.v1.json, v1beta1 (revision 20261101) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/networkservices.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/networkservices/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `networkservices.projects.locations.wasmPlugins.versions.create` is "Creates a new `WasmPluginVersion` resource in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/wasmPlugins/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `networkservices.projects.locations.wasmPlugins.versions.list` is "Lists `WasmPluginVersion` resources in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/wasmPlugins/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery documents (`networkservices` v1 revision 20261027, v1beta1 revision 20261101) each list 12 endpoints of the form `https://networkservices.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://networkservices.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://networkservices.us-central1.rep.googleapis.com/`) and keep the path.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://networkservices.googleapis.com/$discovery/rest?version=v1, https://networkservices.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
