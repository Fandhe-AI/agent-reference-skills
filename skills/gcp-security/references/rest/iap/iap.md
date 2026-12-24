---
source:
  - https://iap.googleapis.com/$discovery/rest?version=v1
  - https://iap.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Identity-Aware Proxy API REST API (iap)

## Signature / Usage

Base URL: `https://iap.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `iap.projects.brands.create`

- Versions: v1
- `POST https://iap.googleapis.com/v1/{+parent}/brands`
- Constructs a new OAuth brand for the project if one does not exist. The created brand is "internal only", meaning that OAuth clients created under it only accept requests from users who belong to the same Google Workspace organization as the project. The brand is created in an un-reviewed status. NOTE: The "internal only" status can be manually changed in the Google Cloud Console. Requires that a brand does not already exist for the project, and that the specified support email is owned by the caller.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Brand`; Response: `Brand`

### `iap.projects.brands.get`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+name}`
- Retrieves the OAuth brand of the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Brand`

### `iap.projects.brands.identityAwareProxyClients.create`

- Versions: v1
- `POST https://iap.googleapis.com/v1/{+parent}/identityAwareProxyClients`
- Creates an Identity Aware Proxy (IAP) OAuth client. The client is owned by IAP. Requires that the brand for the project exists and that it is set for internal-only use.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IdentityAwareProxyClient`; Response: `IdentityAwareProxyClient`

### `iap.projects.brands.identityAwareProxyClients.delete`

- Versions: v1
- `DELETE https://iap.googleapis.com/v1/{+name}`
- Deletes an Identity Aware Proxy (IAP) OAuth client. Useful for removing obsolete clients, managing the number of clients in a given project, and cleaning up after tests. Requires that the client is owned by IAP.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `iap.projects.brands.identityAwareProxyClients.get`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+name}`
- Retrieves an Identity Aware Proxy (IAP) OAuth client. Requires that the client is owned by IAP.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IdentityAwareProxyClient`

### `iap.projects.brands.identityAwareProxyClients.list`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+parent}/identityAwareProxyClients`
- Lists the existing clients for the brand.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListIdentityAwareProxyClientsResponse`

### `iap.projects.brands.identityAwareProxyClients.resetSecret`

- Versions: v1
- `POST https://iap.googleapis.com/v1/{+name}:resetSecret`
- Resets an Identity Aware Proxy (IAP) OAuth client secret. Useful if the secret was compromised. Requires that the client is owned by IAP.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetIdentityAwareProxyClientSecretRequest`; Response: `IdentityAwareProxyClient`

### `iap.projects.brands.list`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+parent}/brands`
- Lists the existing brands for the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBrandsResponse`

### `iap.projects.iap_tunnel.locations.destGroups.create`

- Versions: v1
- `POST https://iap.googleapis.com/v1/{+parent}/destGroups`
- Creates a new TunnelDestGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TunnelDestGroup`; Response: `TunnelDestGroup`

### `iap.projects.iap_tunnel.locations.destGroups.delete`

- Versions: v1
- `DELETE https://iap.googleapis.com/v1/{+name}`
- Deletes a TunnelDestGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `iap.projects.iap_tunnel.locations.destGroups.get`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+name}`
- Retrieves an existing TunnelDestGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TunnelDestGroup`

### `iap.projects.iap_tunnel.locations.destGroups.list`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+parent}/destGroups`
- Lists the existing TunnelDestGroups. To group across all locations, use a `-` as the location ID. For example: `/v1/projects/123/iap_tunnel/locations/-/destGroups`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTunnelDestGroupsResponse`

### `iap.projects.iap_tunnel.locations.destGroups.patch`

- Versions: v1
- `PATCH https://iap.googleapis.com/v1/{+name}`
- Updates a TunnelDestGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TunnelDestGroup`; Response: `TunnelDestGroup`

### `iap.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://iap.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for an Identity-Aware Proxy protected resource. More information about managing access via IAP can be found at: https://cloud.google.com/iap/docs/managing-access#managing_access_via_the_api
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `iap.getIapSettings`

- Versions: v1
- `GET https://iap.googleapis.com/v1/{+name}:iapSettings`
- Gets the IAP settings on a particular IAP protected resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IapSettings`

### `iap.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://iap.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy for an Identity-Aware Proxy protected resource. Replaces any existing policy. More information about managing access via IAP can be found at: https://cloud.google.com/iap/docs/managing-access#managing_access_via_the_api
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `iap.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://iap.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the Identity-Aware Proxy protected resource. More information about managing access via IAP can be found at: https://cloud.google.com/iap/docs/managing-access#managing_access_via_the_api
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `iap.updateIapSettings`

- Versions: v1
- `PATCH https://iap.googleapis.com/v1/{+name}:iapSettings`
- Updates the IAP settings on a particular IAP protected resource. It replaces all fields unless the `update_mask` is set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `IapSettings`; Response: `IapSettings`

### `iap.validateAttributeExpression`

- Versions: v1
- `POST https://iap.googleapis.com/v1/{+name}:validateAttributeExpression`
- Validates that a given CEL expression conforms to IAP restrictions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ValidateIapAttributeExpressionResponse`

### Example request

Generated from the Discovery entry of `iap.projects.brands.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/brands/BRAND HTTP/1.1
Host: iap.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `iap.projects.brands.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. GCP Project number/id under which the brand is to be created. In the following format: projects/{project_number/id}. |

### `iap.projects.brands.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the brand to be fetched. In the following format: projects/{project_number/id}/brands/{brand}. |

### `iap.projects.brands.identityAwareProxyClients.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Path to create the client in. In the following format: projects/{project_number/id}/brands/{brand}. The project must belong to a G Suite account. |

### `iap.projects.brands.identityAwareProxyClients.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Identity Aware Proxy client to be deleted. In the following format: projects/{project_number/id}/brands/{brand}/identityAwareProxyClients/{client_id}. |

### `iap.projects.brands.identityAwareProxyClients.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Identity Aware Proxy client to be fetched. In the following format: projects/{project_number/id}/brands/{brand}/identityAwareProxyClients/{client_id}. |

### `iap.projects.brands.identityAwareProxyClients.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full brand path. In the following format: projects/{project_number/id}/brands/{brand}. |
| `pageSize` | query | integer (int32) | no | The maximum number of clients to return. The service may return fewer than this value. If unspecified, at most 100 clients will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListIdentityAwareProxyClients` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListIdentityAwareProxyClients` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListIdentityAwareProxyClientsResponse`); pass its value as `pageToken`. |

### `iap.projects.brands.identityAwareProxyClients.resetSecret` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Identity Aware Proxy client to that will have its secret reset. In the following format: projects/{project_number/id}/brands/{brand}/identityAwareProxyClients/{client_id}. |

### `iap.projects.brands.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. GCP Project number/id. In the following format: projects/{project_number/id}. |

### `iap.projects.iap_tunnel.locations.destGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Google Cloud Project ID and location. In the following format: `projects/{project_number/id}/iap_tunnel/locations/{location}`. |
| `tunnelDestGroupId` | query | string | yes | Required. The ID to use for the TunnelDestGroup, which becomes the final component of the resource name. This value must be 4-63 characters, and valid characters are `[a-z]-`. |

### `iap.projects.iap_tunnel.locations.destGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the TunnelDestGroup to delete. In the following format: `projects/{project_number/id}/iap_tunnel/locations/{location}/destGroups/{dest_group}`. |

### `iap.projects.iap_tunnel.locations.destGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the TunnelDestGroup to be fetched. In the following format: `projects/{project_number/id}/iap_tunnel/locations/{location}/destGroups/{dest_group}`. |

### `iap.projects.iap_tunnel.locations.destGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Google Cloud Project ID and location. In the following format: `projects/{project_number/id}/iap_tunnel/locations/{location}`. A `-` can be used for the location to group across all locations. |
| `pageSize` | query | integer (int32) | no | The maximum number of groups to return. The service might return fewer than this value. If unspecified, at most 100 groups are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListTunnelDestGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTunnelDestGroups` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListTunnelDestGroupsResponse`); pass its value as `pageToken`. |

### `iap.projects.iap_tunnel.locations.destGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Identifier for the TunnelDestGroup. Must be unique within the project and contain only lower case letters (a-z) and dashes (-). Format for this method (from its `flatPath`): `projects/{projectsId}/iap_tunnel/locations/{locationsId}/destGroups/{destGroupsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | A field mask that specifies which IAP settings to update. If omitted, then all of the settings are updated. See https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `iap.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. |

### `iap.getIapSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for which to retrieve the settings. Authorization: Requires the `getSettings` permission for the associated resource. |

### `iap.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. |

### `iap.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. |

### `iap.updateIapSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IAP protected resource. |
| `updateMask` | query | string (google-fieldmask) | no | The field mask specifying which IAP settings should be updated. If omitted, then all of the settings are updated. See https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask. Note: All IAP reauth settings must always be set together, using the field mask: `iapSettings.accessSettings.reauthSettings`. |

### `iap.validateAttributeExpression` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the IAP protected resource. |
| `expression` | query | string | yes | Required. User input string expression. Should be of the form `attributes.saml_attributes.filter(attribute, attribute.name in ['{attribute_name}', '{attribute_name}'])` |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `iap` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/iap.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/iap.v1.json, v1beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/iap.v1beta1.json). Resources on this page: projects, v1.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/iap/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`iap` v1 revision 20261106, v1beta1 revision 20261106) each list 45 endpoints of the form `https://iap.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://iap.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://iap.africa-south1.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of `iap.projects.brands.identityAwareProxyClients.list` and `iap.projects.iap_tunnel.locations.destGroups.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://iap.googleapis.com/$discovery/rest?version=v1, https://iap.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
