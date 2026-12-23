---
source:
  - https://networkservices.googleapis.com/$discovery/rest?version=v1
  - https://networkservices.googleapis.com/$discovery/rest?version=v1beta1
---

# Network Services API REST API (networkservices) (part 1/2)

## Signature / Usage

Base URL: `https://networkservices.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `networkservices.projects.locations.agentConnectivityTemplates.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/agentConnectivityTemplates`
- Creates a new AgentConnectivityTemplate in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentConnectivityTemplate`; Response: `Operation`

### `networkservices.projects.locations.agentConnectivityTemplates.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single AgentConnectivityTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.agentConnectivityTemplates.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single AgentConnectivityTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AgentConnectivityTemplate`

### `networkservices.projects.locations.agentConnectivityTemplates.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/agentConnectivityTemplates`
- Lists AgentConnectivityTemplates in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAgentConnectivityTemplatesResponse`

### `networkservices.projects.locations.agentConnectivityTemplates.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single AgentConnectivityTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentConnectivityTemplate`; Response: `Operation`

### `networkservices.projects.locations.agentGateways.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/agentGateways`
- Creates a new AgentGateway in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentGateway`; Response: `Operation`

### `networkservices.projects.locations.agentGateways.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single AgentGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.agentGateways.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single AgentGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AgentGateway`

### `networkservices.projects.locations.agentGateways.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/agentGateways`
- Lists AgentGateways in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAgentGatewaysResponse`

### `networkservices.projects.locations.agentGateways.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single AgentGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AgentGateway`; Response: `Operation`

### `networkservices.projects.locations.authzExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/authzExtensions`
- Creates a new `AuthzExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthzExtension`; Response: `Operation`

### `networkservices.projects.locations.authzExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `AuthzExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.authzExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `AuthzExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AuthzExtension`

### `networkservices.projects.locations.authzExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/authzExtensions`
- Lists `AuthzExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAuthzExtensionsResponse`

### `networkservices.projects.locations.authzExtensions.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `AuthzExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AuthzExtension`; Response: `Operation`

### `networkservices.projects.locations.cdnEdgeExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/cdnEdgeExtensions`
- Creates a new `CdnEdgeExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`CdnEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#cdnedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.cdnEdgeExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `CdnEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.cdnEdgeExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `CdnEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`CdnEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#cdnedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.cdnEdgeExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/cdnEdgeExtensions`
- Lists `CdnEdgeExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListCdnEdgeExtensionsResponse`](../../rest-schemas/networkservices/networkservices-1.md#listcdnedgeextensionsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.cdnEdgeExtensions.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `CdnEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`CdnEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#cdnedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.edgeCacheKeysets.getIamPolicy`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkservices.projects.locations.edgeCacheKeysets.setIamPolicy`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkservices.projects.locations.edgeCacheKeysets.testIamPermissions`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkservices.projects.locations.edgeCacheOrigins.getIamPolicy`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkservices.projects.locations.edgeCacheOrigins.setIamPolicy`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkservices.projects.locations.edgeCacheOrigins.testIamPermissions`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkservices.projects.locations.edgeCacheServices.getIamPolicy`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `networkservices.projects.locations.edgeCacheServices.setIamPolicy`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `networkservices.projects.locations.edgeCacheServices.testIamPermissions`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `networkservices.projects.locations.endpointPolicies.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/endpointPolicies`
- Creates a new EndpointPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`EndpointPolicy` (v1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy), [`EndpointPolicy` (v1beta1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `securityPolicy` (v1beta1 only). Send only the fields of the version you call.

### `networkservices.projects.locations.endpointPolicies.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single EndpointPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.endpointPolicies.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single EndpointPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`EndpointPolicy` (v1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy), [`EndpointPolicy` (v1beta1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy-v1beta1)

### `networkservices.projects.locations.endpointPolicies.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/endpointPolicies`
- Lists EndpointPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListEndpointPoliciesResponse`](../../rest-schemas/networkservices/networkservices-1.md#listendpointpoliciesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.endpointPolicies.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single EndpointPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`EndpointPolicy` (v1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy), [`EndpointPolicy` (v1beta1)](../../rest-schemas/networkservices/networkservices-1.md#endpointpolicy-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `securityPolicy` (v1beta1 only). Send only the fields of the version you call.

### `networkservices.projects.locations.expressLinks.create`

- Versions: v1beta1
- `POST https://networkservices.googleapis.com/v1beta1/{+parent}/expressLinks`
- Creates a new ExpressLink in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExpressLink`; Response: `Operation`

### `networkservices.projects.locations.expressLinks.delete`

- Versions: v1beta1
- `DELETE https://networkservices.googleapis.com/v1beta1/{+name}`
- Deletes a single ExpressLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.expressLinks.get`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+name}`
- Gets details of a single ExpressLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ExpressLink`

### `networkservices.projects.locations.expressLinks.list`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+parent}/expressLinks`
- Lists ExpressLinks in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExpressLinksResponse`

### `networkservices.projects.locations.expressLinks.patch`

- Versions: v1beta1
- `PATCH https://networkservices.googleapis.com/v1beta1/{+name}`
- Updates the parameters of a single ExpressLink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExpressLink`; Response: `Operation`

### `networkservices.projects.locations.extensionBindings.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/extensionBindings`
- Creates a new `ExtensionBinding` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExtensionBinding`; Response: `Operation`

### `networkservices.projects.locations.extensionBindings.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `ExtensionBinding` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.extensionBindings.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `ExtensionBinding` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ExtensionBinding`

### `networkservices.projects.locations.extensionBindings.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/extensionBindings`
- Lists `ExtensionBinding` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExtensionBindingsResponse`

### `networkservices.projects.locations.extensionBindings.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `ExtensionBinding` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExtensionBinding`; Response: `Operation`

### `networkservices.projects.locations.gateways.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/gateways`
- Creates a new Gateway in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Gateway`; Response: `Operation`

### `networkservices.projects.locations.gateways.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.gateways.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Gateway`

### `networkservices.projects.locations.gateways.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/gateways`
- Lists Gateways in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGatewaysResponse`

### `networkservices.projects.locations.gateways.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Gateway`; Response: `Operation`

### `networkservices.projects.locations.gateways.routeViews.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Get a single RouteView of a Gateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GatewayRouteView`

### `networkservices.projects.locations.gateways.routeViews.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/routeViews`
- Lists RouteViews
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGatewayRouteViewsResponse`

### `networkservices.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `networkservices.projects.locations.grpcRoutes.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/grpcRoutes`
- Creates a new GrpcRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GrpcRoute`; Response: `Operation`

### `networkservices.projects.locations.grpcRoutes.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single GrpcRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.grpcRoutes.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single GrpcRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GrpcRoute`

### `networkservices.projects.locations.grpcRoutes.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/grpcRoutes`
- Lists GrpcRoutes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGrpcRoutesResponse`

### `networkservices.projects.locations.grpcRoutes.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single GrpcRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GrpcRoute`; Response: `Operation`

### `networkservices.projects.locations.httpRoutes.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/httpRoutes`
- Creates a new HttpRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `HttpRoute`; Response: `Operation`

### `networkservices.projects.locations.httpRoutes.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single HttpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.httpRoutes.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single HttpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpRoute`

### `networkservices.projects.locations.httpRoutes.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/httpRoutes`
- Lists HttpRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListHttpRoutesResponse`

### `networkservices.projects.locations.httpRoutes.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single HttpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `HttpRoute`; Response: `Operation`

### `networkservices.projects.locations.lbEdgeExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/lbEdgeExtensions`
- Creates a new `LbEdgeExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.lbEdgeExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `LbEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.lbEdgeExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `LbEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`LbEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbEdgeExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/lbEdgeExtensions`
- Lists `LbEdgeExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListLbEdgeExtensionsResponse`](../../rest-schemas/networkservices/networkservices-1.md#listlbedgeextensionsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbEdgeExtensions.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `LbEdgeExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbEdgeExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbedgeextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.lbRouteExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/lbRouteExtensions`
- Creates a new `LbRouteExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbRouteExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbrouteextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.lbRouteExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `LbRouteExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.lbRouteExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `LbRouteExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`LbRouteExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbrouteextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbRouteExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/lbRouteExtensions`
- Lists `LbRouteExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListLbRouteExtensionsResponse`](../../rest-schemas/networkservices/networkservices-1.md#listlbrouteextensionsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbRouteExtensions.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `LbRouteExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbRouteExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbrouteextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.lbTcpExtensions.create`

- Versions: v1beta1
- `POST https://networkservices.googleapis.com/v1beta1/{+parent}/lbTcpExtensions`
- Creates a new `LbTcpExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LbTcpExtension`; Response: `Operation`

### `networkservices.projects.locations.lbTcpExtensions.delete`

- Versions: v1beta1
- `DELETE https://networkservices.googleapis.com/v1beta1/{+name}`
- Deletes the specified `LbTcpExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.lbTcpExtensions.get`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+name}`
- Gets details of the specified `LbTcpExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LbTcpExtension`

### `networkservices.projects.locations.lbTcpExtensions.list`

- Versions: v1beta1
- `GET https://networkservices.googleapis.com/v1beta1/{+parent}/lbTcpExtensions`
- Lists `LbTcpExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLbTcpExtensionsResponse`

### `networkservices.projects.locations.lbTcpExtensions.patch`

- Versions: v1beta1
- `PATCH https://networkservices.googleapis.com/v1beta1/{+name}`
- Updates the parameters of the specified `LbTcpExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LbTcpExtension`; Response: `Operation`

### `networkservices.projects.locations.lbTrafficExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/lbTrafficExtensions`
- Creates a new `LbTrafficExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbTrafficExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbtrafficextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.lbTrafficExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `LbTrafficExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.lbTrafficExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `LbTrafficExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`LbTrafficExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbtrafficextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbTrafficExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/lbTrafficExtensions`
- Lists `LbTrafficExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListLbTrafficExtensionsResponse`](../../rest-schemas/networkservices/networkservices-1.md#listlbtrafficextensionsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `networkservices.projects.locations.lbTrafficExtensions.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of the specified `LbTrafficExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`LbTrafficExtension`](../../rest-schemas/networkservices/networkservices-1.md#lbtrafficextension) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `networkservices.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `networkservices.projects.locations.meshes.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/meshes`
- Creates a new Mesh in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Mesh`; Response: `Operation`

### `networkservices.projects.locations.meshes.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single Mesh.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.meshes.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single Mesh.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Mesh`

### `networkservices.projects.locations.meshes.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/meshes`
- Lists Meshes in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMeshesResponse`

### `networkservices.projects.locations.meshes.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single Mesh.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Mesh`; Response: `Operation`

### `networkservices.projects.locations.meshes.routeViews.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Get a single RouteView of a Mesh.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MeshRouteView`

### `networkservices.projects.locations.meshes.routeViews.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/routeViews`
- Lists RouteViews
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMeshRouteViewsResponse`

### `networkservices.projects.locations.multicastConsumerAssociations.create`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+parent}/multicastConsumerAssociations`
- Creates a new multicast consumer association in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticastConsumerAssociation`; Response: `Operation`

### `networkservices.projects.locations.multicastConsumerAssociations.delete`

- Versions: v1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single multicast consumer association.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.multicastConsumerAssociations.get`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single multicast consumer association.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MulticastConsumerAssociation`

### `networkservices.projects.locations.multicastConsumerAssociations.list`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+parent}/multicastConsumerAssociations`
- Lists multicast consumer associations in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMulticastConsumerAssociationsResponse`

### `networkservices.projects.locations.multicastConsumerAssociations.patch`

- Versions: v1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single multicast consumer association.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticastConsumerAssociation`; Response: `Operation`

### `networkservices.projects.locations.multicastGroupConsumerActivations.create`

- Versions: v1
- `POST https://networkservices.googleapis.com/v1/{+parent}/multicastGroupConsumerActivations`
- Creates a new multicast group consumer activation in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticastGroupConsumerActivation`; Response: `Operation`

### `networkservices.projects.locations.multicastGroupConsumerActivations.delete`

- Versions: v1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single multicast group consumer activation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.multicastGroupConsumerActivations.get`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single multicast group consumer activation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MulticastGroupConsumerActivation`

### `networkservices.projects.locations.multicastGroupConsumerActivations.list`

- Versions: v1
- `GET https://networkservices.googleapis.com/v1/{+parent}/multicastGroupConsumerActivations`
- Lists multicast group consumer activations in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMulticastGroupConsumerActivationsResponse`

### `networkservices.projects.locations.multicastGroupConsumerActivations.patch`

- Versions: v1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single multicast group consumer activation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MulticastGroupConsumerActivation`; Response: `Operation`

### `networkservices.projects.locations.operations.cancel`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `networkservices.projects.locations.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `networkservices.projects.locations.operations.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.operations.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `networkservices.projects.locations.producerExtensions.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/producerExtensions`
- Creates a new `ProducerExtension` resource in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ProducerExtension`; Response: `Operation`

### `networkservices.projects.locations.producerExtensions.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes the specified `ProducerExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.producerExtensions.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of the specified `ProducerExtension` resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ProducerExtension`

### `networkservices.projects.locations.producerExtensions.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/producerExtensions`
- Lists `ProducerExtension` resources in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListProducerExtensionsResponse`

### `networkservices.projects.locations.serviceBindings.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/serviceBindings`
- Creates a new ServiceBinding in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceBinding`; Response: `Operation`

### `networkservices.projects.locations.serviceBindings.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single ServiceBinding.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.serviceBindings.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single ServiceBinding.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceBinding`

### `networkservices.projects.locations.serviceBindings.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/serviceBindings`
- Lists ServiceBinding in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceBindingsResponse`

### `networkservices.projects.locations.serviceBindings.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServiceBinding.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceBinding`; Response: `Operation`

### `networkservices.projects.locations.serviceLbPolicies.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/serviceLbPolicies`
- Creates a new ServiceLbPolicy in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceLbPolicy`; Response: `Operation`

### `networkservices.projects.locations.serviceLbPolicies.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single ServiceLbPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.serviceLbPolicies.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single ServiceLbPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ServiceLbPolicy`

### `networkservices.projects.locations.serviceLbPolicies.list`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+parent}/serviceLbPolicies`
- Lists ServiceLbPolicies in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListServiceLbPoliciesResponse`

### `networkservices.projects.locations.serviceLbPolicies.patch`

- Versions: v1, v1beta1
- `PATCH https://networkservices.googleapis.com/v1/{+name}`
- Updates the parameters of a single ServiceLbPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ServiceLbPolicy`; Response: `Operation`

### `networkservices.projects.locations.tcpRoutes.create`

- Versions: v1, v1beta1
- `POST https://networkservices.googleapis.com/v1/{+parent}/tcpRoutes`
- Creates a new TcpRoute in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TcpRoute`; Response: `Operation`

### `networkservices.projects.locations.tcpRoutes.delete`

- Versions: v1, v1beta1
- `DELETE https://networkservices.googleapis.com/v1/{+name}`
- Deletes a single TcpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `networkservices.projects.locations.tcpRoutes.get`

- Versions: v1, v1beta1
- `GET https://networkservices.googleapis.com/v1/{+name}`
- Gets details of a single TcpRoute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TcpRoute`

### Example request

Generated from the Discovery entry of `networkservices.projects.locations.agentConnectivityTemplates.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/agentConnectivityTemplates/AGENT_CONNECTIVITY_TEMPLATE HTTP/1.1
Host: networkservices.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `networkservices.projects.locations.agentConnectivityTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AgentConnectivityTemplate. Must be in the format `projects/*/locations/*`. |
| `agentConnectivityTemplateId` | query | string | yes | Required. Short name of the AgentConnectivityTemplate resource to be created. |

### `networkservices.projects.locations.agentConnectivityTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the AgentConnectivityTemplate to delete. Must be in the format `projects/*/locations/*/agentConnectivityTemplates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentConnectivityTemplates/{agentConnectivityTemplatesId}`. |
| `etag` | query | string | no | Optional. The etag of the AgentConnectivityTemplate to delete. |

### `networkservices.projects.locations.agentConnectivityTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the AgentConnectivityTemplate to get. Must be in the format `projects/*/locations/*/agentConnectivityTemplates/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentConnectivityTemplates/{agentConnectivityTemplatesId}`. |

### `networkservices.projects.locations.agentConnectivityTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the AgentConnectivityTemplates should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of AgentConnectivityTemplates to return per call. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAgentConnectivityTemplatesResponse` Indicates that this is a continuation of a prior `ListAgentConnectivityTemplates` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListAgentConnectivityTemplatesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.agentConnectivityTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the AgentConnectivityTemplate resource. It matches pattern `projects/*/locations/*/agentConnectivityTemplates/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentConnectivityTemplates/{agentConnectivityTemplatesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the AgentConnectivityTemplate resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.agentGateways.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AgentGateway. Must be in the format `projects/*/locations/*`. |
| `agentGatewayId` | query | string | yes | Required. Short name of the AgentGateway resource to be created. |

### `networkservices.projects.locations.agentGateways.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the AgentGateway to delete. Must be in the format `projects/*/locations/*/agentGateways/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentGateways/{agentGatewaysId}`. |
| `etag` | query | string | no | Optional. The etag of the AgentGateway to delete. |

### `networkservices.projects.locations.agentGateways.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the AgentGateway to get. Must be in the format `projects/*/locations/*/agentGateways/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentGateways/{agentGatewaysId}`. |

### `networkservices.projects.locations.agentGateways.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the AgentGateways should be listed, specified in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. A filter expression to filter the results listed in the response. The expression must follow the syntax described in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of AgentGateways to return per call. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAgentGatewaysResponse` Indicates that this is a continuation of a prior `ListAgentGateways` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListAgentGatewaysResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.agentGateways.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the AgentGateway resource. It matches pattern `projects/*/locations/*/agentGateways/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentGateways/{agentGatewaysId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the AgentGateway resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.authzExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `AuthzExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `authzExtensionId` | query | string | yes | Required. User-provided ID of the `AuthzExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.authzExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `AuthzExtension` resource to delete. Must be in the format `projects/{project}/locations/{location}/authzExtensions/{authz_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authzExtensions/{authzExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.authzExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `AuthzExtension` resource to get. Must be in the format `projects/{project}/locations/{location}/authzExtensions/{authz_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authzExtensions/{authzExtensionsId}`. |

### `networkservices.projects.locations.authzExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `AuthzExtension` resources are listed. These values are specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint about how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListAuthzExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.authzExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `AuthzExtension` resource in the following format: `projects/{project}/locations/{location}/authzExtensions/{authz_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authzExtensions/{authzExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `AuthzExtension` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.cdnEdgeExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `CdnEdgeExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `cdnEdgeExtensionId` | query | string | yes | Required. User-provided ID of the `CdnEdgeExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this behavior for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that the zero UUID isn't supported (`00000000-0000-0000-0000-000000000000`). |

### `networkservices.projects.locations.cdnEdgeExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `CdnEdgeExtension` resource to delete. Must be in the format `projects/{project}/locations/{location}/cdnEdgeExtensions/{cdn_edge_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cdnEdgeExtensions/{cdnEdgeExtensionsId}`. |
| `requestId` | query | string | no | Optional. An ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this behavior for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that the zero UUID isn't supported (`00000000-0000-0000-0000-000000000000`). |

### `networkservices.projects.locations.cdnEdgeExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `CdnEdgeExtension` resource to get. It must be in the `projects/{project}/locations/{location}/cdnEdgeExtensions/{cdn_edge_extension}` format. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cdnEdgeExtensions/{cdnEdgeExtensionsId}`. |

### `networkservices.projects.locations.cdnEdgeExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `CdnEdgeExtension` resources are listed. These values are specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Specifies a filter expression that restricts the resources listed in the response. The expression must be of the form ` `, where \`\` is a field name (in `snake_case` or `camelCase`) and \`\` is one of `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:` (the `HAS` operator). Multiple expressions can be combined using `AND`, `OR`, and `NOT`. For example, `extension_chains.name = "my-chain"` or `labels.env = "prod"`. |
| `orderBy` | query | string | no | Optional. Comma-separated list of fields by which you can sort the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListCdnEdgeExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.cdnEdgeExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `CdnEdgeExtension` resource in the following format: `projects/{project}/locations/{location}/cdnEdgeExtensions/{cdn_edge_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cdnEdgeExtensions/{cdnEdgeExtensionsId}`. |
| `requestId` | query | string | no | Optional. An ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this behavior for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that the zero UUID isn't supported (`00000000-0000-0000-0000-000000000000`). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `CdnEdgeExtension` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.edgeCacheKeysets.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheKeysets/{edgeCacheKeysetsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkservices.projects.locations.edgeCacheKeysets.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheKeysets/{edgeCacheKeysetsId}`. |

### `networkservices.projects.locations.edgeCacheKeysets.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheKeysets/{edgeCacheKeysetsId}`. |

### `networkservices.projects.locations.edgeCacheOrigins.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheOrigins/{edgeCacheOriginsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkservices.projects.locations.edgeCacheOrigins.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheOrigins/{edgeCacheOriginsId}`. |

### `networkservices.projects.locations.edgeCacheOrigins.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheOrigins/{edgeCacheOriginsId}`. |

### `networkservices.projects.locations.edgeCacheServices.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheServices/{edgeCacheServicesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `networkservices.projects.locations.edgeCacheServices.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheServices/{edgeCacheServicesId}`. |

### `networkservices.projects.locations.edgeCacheServices.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/edgeCacheServices/{edgeCacheServicesId}`. |

### `networkservices.projects.locations.endpointPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the EndpointPolicy. Must be in the format `projects/*/locations/*`. |
| `endpointPolicyId` | query | string | yes | Required. Short name of the EndpointPolicy resource to be created. E.g. "CustomECS". |

### `networkservices.projects.locations.endpointPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the EndpointPolicy to delete. Must be in the format `projects/*/locations/*/endpointPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/endpointPolicies/{endpointPoliciesId}`. |

### `networkservices.projects.locations.endpointPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the EndpointPolicy to get. Must be in the format `projects/*/locations/*/endpointPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/endpointPolicies/{endpointPoliciesId}`. |

### `networkservices.projects.locations.endpointPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the EndpointPolicies should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of EndpointPolicies to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListEndpointPoliciesResponse` Indicates that this is a continuation of a prior `ListEndpointPolicies` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListEndpointPoliciesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.endpointPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the EndpointPolicy resource. It matches pattern `projects/{project}/locations/*/endpointPolicies/{endpoint_policy}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/endpointPolicies/{endpointPoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the EndpointPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.expressLinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the ExpressLink. Must be in the format `projects/*/locations/*`. |
| `expressLinkId` | query | string | yes | Required. Short name of the ExpressLink resource to be created. |

### `networkservices.projects.locations.expressLinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ExpressLink to delete. Must be in the format `projects/*/locations/*/expressLinks/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/expressLinks/{expressLinksId}`. |
| `etag` | query | string | no | Optional. The etag of the ExpressLink to delete. |

### `networkservices.projects.locations.expressLinks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ExpressLink to get. Must be in the format `projects/*/locations/*/expressLinks/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/expressLinks/{expressLinksId}`. |
| `view` | query | string enum | no | Optional. Determines the information level of the ExpressLink resource returned in the API response. Values: `EXPRESS_LINK_VIEW_UNSPECIFIED`, `EXPRESS_LINK_VIEW_BASIC`, `EXPRESS_LINK_VIEW_FULL`. `EXPRESS_LINK_VIEW_UNSPECIFIED` defaults to `EXPRESS_LINK_VIEW_BASIC`. |

### `networkservices.projects.locations.expressLinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the ExpressLinks should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of ExpressLinks to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListExpressLinksResponse` Indicates that this is a continuation of a prior `ListExpressLinks` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListExpressLinksResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. Determines the information level of the ExpressLink resources returned in the API response. Values: `EXPRESS_LINK_VIEW_UNSPECIFIED`, `EXPRESS_LINK_VIEW_BASIC`, `EXPRESS_LINK_VIEW_FULL`. `EXPRESS_LINK_VIEW_UNSPECIFIED` defaults to `EXPRESS_LINK_VIEW_BASIC`. |

### `networkservices.projects.locations.expressLinks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the ExpressLink resource. It matches pattern `projects/*/locations/*/expressLinks/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/expressLinks/{expressLinksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ExpressLink resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.extensionBindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `ExtensionBinding` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `extensionBindingId` | query | string | yes | Required. Short name of the `ExtensionBinding` resource to be created. |

### `networkservices.projects.locations.extensionBindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `ExtensionBinding` resource to delete. Must be in the format `projects/{project}/locations/{location}/extensionBindings/{extension_binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/extensionBindings/{extensionBindingsId}`. |
| `etag` | query | string | no | Optional. The ETag of the `ExtensionBinding` to delete. |

### `networkservices.projects.locations.extensionBindings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `ExtensionBinding` resource to get. Must be in the format `projects/{project}/locations/{location}/extensionBindings/{extension_binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/extensionBindings/{extensionBindingsId}`. |

### `networkservices.projects.locations.extensionBindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `ExtensionBinding` resources should be listed, specified in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of `ExtensionBinding` resources to return per call. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListExtensionBindingsResponse`. Indicates that this is a continuation of a prior `ListExtensionBindings` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListExtensionBindingsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.extensionBindings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the `ExtensionBinding` resource in the following format: `projects/{project}/locations/{location}/extensionBindings/{extension_binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/extensionBindings/{extensionBindingsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the `ExtensionBinding` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not provide a mask then all fields are overwritten. |

### `networkservices.projects.locations.gateways.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the Gateway. Must be in the format `projects/*/locations/*`. |
| `gatewayId` | query | string | yes | Required. Short name of the Gateway resource to be created. |

### `networkservices.projects.locations.gateways.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the Gateway to delete. Must be in the format `projects/*/locations/*/gateways/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `networkservices.projects.locations.gateways.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the Gateway to get. Must be in the format `projects/*/locations/*/gateways/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |

### `networkservices.projects.locations.gateways.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the Gateways should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of Gateways to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListGatewaysResponse` Indicates that this is a continuation of a prior `ListGateways` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListGatewaysResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.gateways.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the Gateway resource. It matches pattern `projects/*/locations/*/gateways/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Gateway resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.gateways.routeViews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the GatewayRouteView resource. Formats: projects/{project_number}/locations/{location}/gateways/{gateway}/routeViews/{route_view}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}/routeViews/{routeViewsId}`. |

### `networkservices.projects.locations.gateways.routeViews.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Gateway to which a Route is associated. Formats: projects/{project_number}/locations/{location}/gateways/{gateway}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/gateways/{gatewaysId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of GatewayRouteViews to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListGatewayRouteViewsResponse` Indicates that this is a continuation of a prior `ListGatewayRouteViews` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListGatewayRouteViewsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `networkservices.projects.locations.grpcRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the GrpcRoute. Must be in the format `projects/*/locations/*`. |
| `grpcRouteId` | query | string | yes | Required. Short name of the GrpcRoute resource to be created. |

### `networkservices.projects.locations.grpcRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the GrpcRoute to delete. Must be in the format `projects/*/locations/*/grpcRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/grpcRoutes/{grpcRoutesId}`. |

### `networkservices.projects.locations.grpcRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the GrpcRoute to get. Must be in the format `projects/*/locations/*/grpcRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/grpcRoutes/{grpcRoutesId}`. |

### `networkservices.projects.locations.grpcRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the GrpcRoutes should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of GrpcRoutes to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListGrpcRoutesResponse` Indicates that this is a continuation of a prior `ListGrpcRoutes` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListGrpcRoutesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.grpcRoutes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the GrpcRoute resource. It matches pattern `projects/*/locations/*/grpcRoutes/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/grpcRoutes/{grpcRoutesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the GrpcRoute resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.httpRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the HttpRoute. Must be in the format `projects/*/locations/*`. |
| `httpRouteId` | query | string | yes | Required. Short name of the HttpRoute resource to be created. |
| `requestId` | query | string | no | Optional. Idempotent request UUID. |

### `networkservices.projects.locations.httpRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the HttpRoute to delete. Must be in the format `projects/*/locations/*/httpRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/httpRoutes/{httpRoutesId}`. |

### `networkservices.projects.locations.httpRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the HttpRoute to get. Must be in the format `projects/*/locations/*/httpRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/httpRoutes/{httpRoutesId}`. |

### `networkservices.projects.locations.httpRoutes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the HttpRoutes should be listed, specified in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Filter expression to restrict the list. |
| `pageSize` | query | integer (int32) | no | Maximum number of HttpRoutes to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListHttpRoutesResponse` Indicates that this is a continuation of a prior `ListHttpRoutes` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListHttpRoutesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.httpRoutes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the HttpRoute resource. It matches pattern `projects/*/locations/*/httpRoutes/http_route_name>`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/httpRoutes/{httpRoutesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the HttpRoute resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.lbEdgeExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `LbEdgeExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `lbEdgeExtensionId` | query | string | yes | Required. User-provided ID of the `LbEdgeExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbEdgeExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `LbEdgeExtension` resource to delete. Must be in the format `projects/{project}/locations/{location}/lbEdgeExtensions/{lb_edge_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbEdgeExtensions/{lbEdgeExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbEdgeExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `LbEdgeExtension` resource to get. Must be in the format `projects/{project}/locations/{location}/lbEdgeExtensions/{lb_edge_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbEdgeExtensions/{lbEdgeExtensionsId}`. |

### `networkservices.projects.locations.lbEdgeExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `LbEdgeExtension` resources are listed. These values are specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint about how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListLbEdgeExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.lbEdgeExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `LbEdgeExtension` resource in the following format: `projects/{project}/locations/{location}/lbEdgeExtensions/{lb_edge_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbEdgeExtensions/{lbEdgeExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `LbEdgeExtension` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.lbRouteExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `LbRouteExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `lbRouteExtensionId` | query | string | yes | Required. User-provided ID of the `LbRouteExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbRouteExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `LbRouteExtension` resource to delete. Must be in the format `projects/{project}/locations/{location}/lbRouteExtensions/{lb_route_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbRouteExtensions/{lbRouteExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbRouteExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `LbRouteExtension` resource to get. Must be in the format `projects/{project}/locations/{location}/lbRouteExtensions/{lb_route_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbRouteExtensions/{lbRouteExtensionsId}`. |

### `networkservices.projects.locations.lbRouteExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `LbRouteExtension` resources are listed. These values are specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint about how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListLbRouteExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.lbRouteExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `LbRouteExtension` resource in the following format: `projects/{project}/locations/{location}/lbRouteExtensions/{lb_route_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbRouteExtensions/{lbRouteExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `LbRouteExtension` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.lbTcpExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `LbTcpExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `lbTcpExtensionId` | query | string | yes | Required. User-provided ID of the `LbTcpExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbTcpExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `LbTcpExtension` resource to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTcpExtensions/{lbTcpExtensionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbTcpExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `LbTcpExtension` resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTcpExtensions/{lbTcpExtensionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `networkservices.projects.locations.lbTcpExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `LbTcpExtension` resources are listed, specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListLbTcpExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.lbTcpExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `LbTcpExtension` resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTcpExtensions/{lbTcpExtensionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `LbTcpExtension` resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.lbTrafficExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `LbTrafficExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `lbTrafficExtensionId` | query | string | yes | Required. User-provided ID of the `LbTrafficExtension` resource to be created. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbTrafficExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `LbTrafficExtension` resource to delete. Must be in the format `projects/{project}/locations/{location}/lbTrafficExtensions/{lb_traffic_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTrafficExtensions/{lbTrafficExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.lbTrafficExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the `LbTrafficExtension` resource to get. Must be in the format `projects/{project}/locations/{location}/lbTrafficExtensions/{lb_traffic_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTrafficExtensions/{lbTrafficExtensionsId}`. |

### `networkservices.projects.locations.lbTrafficExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `LbTrafficExtension` resources are listed. These values are specified in the following format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint about how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server might return fewer items than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results that the server returns. In the REST JSON response the field is `nextPageToken` (`ListLbTrafficExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.lbTrafficExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. Name of the `LbTrafficExtension` resource in the following format: `projects/{project}/locations/{location}/lbTrafficExtensions/{lb_traffic_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/lbTrafficExtensions/{lbTrafficExtensionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees that for 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Used to specify the fields to be overwritten in the `LbTrafficExtension` resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field is overwritten if it is in the mask. If the user does not specify a mask, then all fields are overwritten. |

### `networkservices.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.meshes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the Mesh. Must be in the format `projects/*/locations/*`. |
| `meshId` | query | string | yes | Required. Short name of the Mesh resource to be created. |

### `networkservices.projects.locations.meshes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the Mesh to delete. Must be in the format `projects/*/locations/*/meshes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/meshes/{meshesId}`. |

### `networkservices.projects.locations.meshes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the Mesh to get. Must be in the format `projects/*/locations/*/meshes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/meshes/{meshesId}`. |

### `networkservices.projects.locations.meshes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the Meshes should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of Meshes to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListMeshesResponse` Indicates that this is a continuation of a prior `ListMeshes` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListMeshesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | Optional. If true, allow partial responses for multi-regional Aggregated List requests. Otherwise if one of the locations is down or unreachable, the Aggregated List request will fail. |

### `networkservices.projects.locations.meshes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the Mesh resource. It matches pattern `projects/*/locations/*/meshes/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/meshes/{meshesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Mesh resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.meshes.routeViews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the MeshRouteView resource. Format: projects/{project_number}/locations/{location}/meshes/{mesh}/routeViews/{route_view}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/meshes/{meshesId}/routeViews/{routeViewsId}`. |

### `networkservices.projects.locations.meshes.routeViews.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Mesh to which a Route is associated. Format: projects/{project_number}/locations/{location}/meshes/{mesh}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/meshes/{meshesId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of MeshRouteViews to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListMeshRouteViewsResponse` Indicates that this is a continuation of a prior `ListMeshRouteViews` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListMeshRouteViewsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.multicastConsumerAssociations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the multicast consumer association. Use the following format: `projects/*/locations/*`. |
| `multicastConsumerAssociationId` | query | string | yes | Required. A unique name for the multicast consumer association. The name is restricted to lower-case letters, numbers, and hyphen, with the first character a lower-case letter, and the last a letter or a number. The name must not exceed 48 characters. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.multicastConsumerAssociations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the multicast consumer association to delete. Use the following format: `projects/*/locations/*/multicastConsumerAssociations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastConsumerAssociations/{multicastConsumerAssociationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.multicastConsumerAssociations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the multicast consumer association to get. Use the following format: `projects/*/locations/*/multicastConsumerAssociations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastConsumerAssociations/{multicastConsumerAssociationsId}`. |

### `networkservices.projects.locations.multicastConsumerAssociations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for which to list multicast consumer associations. Use the following format: `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. A filter expression that filters the resources listed in the response. The expression must be of the form ` ` where operators: `<`, `>`, `<=`, `>=`, `!=`, `=`, `:` are supported (colon `:` represents a HAS operator which is roughly synonymous with equality). can refer to a proto or JSON field, or a synthetic field. Field names can be camelCase or snake_case. Examples: \* Filter by name: name = "RESOURCE_NAME" \* Filter by labels: \* Resources that have a key named `foo` labels.foo:\* \* Resources that have a key named `foo` whose value is `bar` labels.foo = bar |
| `orderBy` | query | string | no | Optional. A field used to sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of multicast consumer associations to return per call. |
| `pageToken` | query | string | no | Optional. A page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ListMulticastConsumerAssociationsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.multicastConsumerAssociations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the multicast consumer association. Use the following format: `projects/*/locations/*/multicastConsumerAssociations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastConsumerAssociations/{multicastConsumerAssociationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the MulticastConsumerAssociation resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `networkservices.projects.locations.multicastGroupConsumerActivations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the multicast group consumer activation. Use the following format: `projects/*/locations/*`. |
| `multicastGroupConsumerActivationId` | query | string | yes | Required. A unique name for the multicast group consumer activation. The name is restricted to lower-case letters, numbers, and hyphen, with the first character a lower-case letter, and the last a letter or a number. The name must not exceed 48 characters. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.multicastGroupConsumerActivations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the multicast group consumer activation to delete. Use the following format: `projects/*/locations/*/multicastGroupConsumerActivations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastGroupConsumerActivations/{multicastGroupConsumerActivationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.multicastGroupConsumerActivations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the multicast group consumer activation to get. Use the following format: `projects/*/locations/*/multicastGroupConsumerActivations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastGroupConsumerActivations/{multicastGroupConsumerActivationsId}`. |

### `networkservices.projects.locations.multicastGroupConsumerActivations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for which to list multicast group consumer activations. Use the following format: `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. A filter expression that filters the resources listed in the response. The expression must be of the form ` ` where operators: `<`, `>`, `<=`, `>=`, `!=`, `=`, `:` are supported (colon `:` represents a HAS operator which is roughly synonymous with equality). can refer to a proto or JSON field, or a synthetic field. Field names can be camelCase or snake_case. Examples: \* Filter by name: name = "RESOURCE_NAME" \* Filter by labels: \* Resources that have a key named `foo` labels.foo:\* \* Resources that have a key named `foo` whose value is `bar` labels.foo = bar |
| `orderBy` | query | string | no | Optional. A field used to sort the results by a certain order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of multicast group consumer activations to return per call. |
| `pageToken` | query | string | no | Optional. A page token from an earlier query, as returned in `next_page_token`. In the REST JSON response the field is `nextPageToken` (`ListMulticastGroupConsumerActivationsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.multicastGroupConsumerActivations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the multicast group consumer activation. Use the following format: `projects/*/locations/*/multicastGroupConsumerActivations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/multicastGroupConsumerActivations/{multicastGroupConsumerActivationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the MulticastGroupConsumerActivation resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all mutable fields present in the request will be overwritten. |

### `networkservices.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkservices.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkservices.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `networkservices.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `networkservices.projects.locations.producerExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the `ProducerExtension` resource. Must be in the format `projects/{project}/locations/{location}`. |
| `producerExtensionId` | query | string | yes | Required. The short name of the `ProducerExtension` resource to be created. |

### `networkservices.projects.locations.producerExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `ProducerExtension` resource to delete. It must be in this format: `projects/{project}/locations/{location}/producerExtensions/{producer_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/producerExtensions/{producerExtensionsId}`. |
| `etag` | query | string | no | Optional. The ETag of the `ProducerExtension` to delete. |

### `networkservices.projects.locations.producerExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the `ProducerExtension` resource to get. It must be in this format: `projects/{project}/locations/{location}/producerExtensions/{producer_extension}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/producerExtensions/{producerExtensionsId}`. |

### `networkservices.projects.locations.producerExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the `ProducerExtension` resources should be listed, specified in this format: `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of `ProducerExtension` resources to return per call. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListProducerExtensionsResponse`. It indicates that this is a continuation of a prior `ListProducerExtensions` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListProducerExtensionsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.serviceBindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the ServiceBinding. Must be in the format `projects/*/locations/*`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID version 4 with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceBindingId` | query | string | yes | Required. Short name of the ServiceBinding resource to be created. |

### `networkservices.projects.locations.serviceBindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServiceBinding to delete. Must be in the format `projects/*/locations/*/serviceBindings/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceBindings/{serviceBindingsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID version 4 with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `networkservices.projects.locations.serviceBindings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServiceBinding to get. Must be in the format `projects/*/locations/*/serviceBindings/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceBindings/{serviceBindingsId}`. |

### `networkservices.projects.locations.serviceBindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the ServiceBindings should be listed, specified in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Maximum number of ServiceBindings to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListServiceBindingsResponse` Indicates that this is a continuation of a prior `ListRouters` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListServiceBindingsResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.serviceBindings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the ServiceBinding resource. It matches pattern `projects/*/locations/*/serviceBindings/`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceBindings/{serviceBindingsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server can ignore the request if it has already been completed. The server guarantees this for 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server ignores the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID version 4 with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServiceBinding resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.serviceLbPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the ServiceLbPolicy. Must be in the format `projects/{project}/locations/{location}`. |
| `serviceLbPolicyId` | query | string | yes | Required. Short name of the ServiceLbPolicy resource to be created. E.g. for resource name `projects/{project}/locations/{location}/serviceLbPolicies/{service_lb_policy_name}`. the id is value of {service_lb_policy_name} |

### `networkservices.projects.locations.serviceLbPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServiceLbPolicy to delete. Must be in the format `projects/{project}/locations/{location}/serviceLbPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceLbPolicies/{serviceLbPoliciesId}`. |

### `networkservices.projects.locations.serviceLbPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the ServiceLbPolicy to get. Must be in the format `projects/{project}/locations/{location}/serviceLbPolicies/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceLbPolicies/{serviceLbPoliciesId}`. |

### `networkservices.projects.locations.serviceLbPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location from which the ServiceLbPolicies should be listed, specified in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of ServiceLbPolicies to return per call. |
| `pageToken` | query | string | no | The value returned by the last `ListServiceLbPoliciesResponse` Indicates that this is a continuation of a prior `ListRouters` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`ListServiceLbPoliciesResponse`); pass its value as `pageToken`. |

### `networkservices.projects.locations.serviceLbPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the ServiceLbPolicy resource. It matches pattern `projects/{project}/locations/{location}/serviceLbPolicies/{service_lb_policy_name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/serviceLbPolicies/{serviceLbPoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the ServiceLbPolicy resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields will be overwritten. |

### `networkservices.projects.locations.tcpRoutes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the TcpRoute. Must be in the format `projects/*/locations/*`. |
| `tcpRouteId` | query | string | yes | Required. Short name of the TcpRoute resource to be created. |

### `networkservices.projects.locations.tcpRoutes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TcpRoute to delete. Must be in the format `projects/*/locations/*/tcpRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tcpRoutes/{tcpRoutesId}`. |

### `networkservices.projects.locations.tcpRoutes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the TcpRoute to get. Must be in the format `projects/*/locations/*/tcpRoutes/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tcpRoutes/{tcpRoutesId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `networkservices` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/networkservices.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/networkservices.v1.json, v1beta1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/networkservices.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/networkservices/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `name` in `networkservices.projects.locations.lbTcpExtensions.delete` gives the resource name format `projects/{project}/locations/{location}/LbTcpExtensions/{lb_tcp_extension}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/lbTcpExtensions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `networkservices.projects.locations.lbTcpExtensions.get` gives the resource name format `projects/{project}/locations/{location}/LbTcpExtensions/{lb_tcp_extension}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/lbTcpExtensions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `networkservices.projects.locations.lbTcpExtensions.patch` gives the resource name format `projects/{project}/locations/{location}/LbTcpExtension/{lb_tcp_extension}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/lbTcpExtensions/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`networkservices` v1 revision 20261130, v1beta1 revision 20261130) each list 12 endpoints of the form `https://networkservices.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://networkservices.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://networkservices.us-central1.rep.googleapis.com/`) and keep the path.
- Corrected from the official docs (the Discovery text above is verbatim): `name` descriptions that read "It matches pattern `projects/*/locations/*/<collection>/`" (for `gateways`, `meshes`, `grpcRoutes`, `serviceBindings`, `agentGateways`, `agentConnectivityTemplates` and `expressLinks`) lack the resource ID; the Discovery path patterns of the corresponding `patch` methods end with `/<collection>/[^/]+` (for example `projects/[^/]+/locations/[^/]+/gateways/[^/]+`), so the name is `projects/{project}/locations/{location}/<collection>/{id}`.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `networkservices.projects.locations.agentConnectivityTemplates.patch.name`, `networkservices.projects.locations.agentGateways.patch.name`, `networkservices.projects.locations.cdnEdgeExtensions.list.filter`, `networkservices.projects.locations.expressLinks.patch.name`, `networkservices.projects.locations.gateways.patch.name`, `networkservices.projects.locations.grpcRoutes.patch.name`, `networkservices.projects.locations.meshes.patch.name`, `networkservices.projects.locations.serviceBindings.patch.name`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://networkservices.googleapis.com/$discovery/rest?version=v1, https://networkservices.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
