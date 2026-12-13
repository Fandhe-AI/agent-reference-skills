---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json
---

# AWS App Mesh operations (app-mesh)

## Signature / Usage

Operations of `app-mesh` (sdkId `App Mesh`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateGatewayRoute`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes HTTP/1.1
```

## Options / Props

### `CreateGatewayRoute`

- Creates a gateway route.<br>A gateway route is attached to a virtual gateway and routes traffic to an existing virtual service. If a route matches a request, it can distribute traffic to a target virtual service.<br>For more information about gateway routes, see [Gateway routes](https://docs.aws.amazon.com/app-mesh/latest/userguide/gateway-routes.html).
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes`
- CLI: `aws appmesh create-gateway-route`
- boto3: `create_gateway_route` (client `appmesh`)
- IAM actions: `appmesh:CreateGatewayRoute`, `appmesh:TagResource`, `appmesh-preview:CreateGatewayRoute`
- Idempotent

Request (`CreateGatewayRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayRouteName` | string | body | yes | length 1..255 | The name to use for the gateway route. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the gateway route in. |
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to associate the gateway route with. If the virtual gateway is in a shared mesh, then you must be the owner of the virtual gateway resource. |
| `spec` | [GatewayRouteSpec](shapes-1.md#gatewayroutespec) | body | yes |  | The gateway route specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the gateway route to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateGatewayRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRoute` | [GatewayRouteData](shapes-1.md#gatewayroutedata) | payload |  | The full description of your gateway route following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateMesh`

- Creates a service mesh.<br>A service mesh is a logical boundary for network traffic between services that are represented by resources within the mesh. After you create your service mesh, you can create virtual services, virtual nodes, virtual routers, and routes to distribute traffic between the applications in your mesh.<br>For more information about service meshes, see [Service meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/meshes.html).
- HTTP: `PUT /v20190125/meshes`
- CLI: `aws appmesh create-mesh`
- boto3: `create_mesh` (client `appmesh`)
- IAM actions: `appmesh:CreateMesh`, `appmesh:TagResource`, `appmesh-preview:CreateMesh`
- Idempotent

Request (`CreateMeshInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | body | yes | length 1..255 | The name to use for the service mesh. |
| `spec` | [MeshSpec](shapes-1.md#meshspec) | body | no |  | The service mesh specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the service mesh to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |

Response (`CreateMeshOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mesh` | [MeshData](shapes-1.md#meshdata) | payload |  | The full description of your service mesh following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateRoute`

- Creates a route that is associated with a virtual router.<br>You can route several different protocols and define a retry policy for a route. Traffic can be routed to one or more virtual nodes.<br>For more information about routes, see [Routes](https://docs.aws.amazon.com/app-mesh/latest/userguide/routes.html).
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualRouter/{virtualRouterName}/routes`
- CLI: `aws appmesh create-route`
- boto3: `create_route` (client `appmesh`)
- IAM actions: `appmesh:CreateRoute`, `appmesh:TagResource`, `appmesh-preview:CreateRoute`
- Idempotent

Request (`CreateRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `routeName` | string | body | yes | length 1..255 | The name to use for the route. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the route in. |
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router in which to create the route. If the virtual router is in a shared mesh, then you must be the owner of the virtual router resource. |
| `spec` | [RouteSpec](shapes-2.md#routespec) | body | yes |  | The route specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the route to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `route` | [RouteData](shapes-2.md#routedata) | payload |  | The full description of your mesh following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateVirtualGateway`

- Creates a virtual gateway.<br>A virtual gateway allows resources outside your mesh to communicate to resources that are inside your mesh. The virtual gateway represents an Envoy proxy running in an Amazon ECS task, in a Kubernetes service, or on an Amazon EC2 instance. Unlike a virtual node, which represents an Envoy running with an application, a virtual gateway represents Envoy deployed by itself.<br>For more information about virtual gateways, see [Virtual gateways](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_gateways.html).
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualGateways`
- CLI: `aws appmesh create-virtual-gateway`
- boto3: `create_virtual_gateway` (client `appmesh`)
- IAM actions: `appmesh:CreateVirtualGateway`, `appmesh:TagResource`, `appmesh-preview:CreateVirtualGateway`
- Idempotent

Request (`CreateVirtualGatewayInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualGatewayName` | string | body | yes | length 1..255 | The name to use for the virtual gateway. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the virtual gateway in. |
| `spec` | [VirtualGatewaySpec](shapes-1.md#virtualgatewayspec) | body | yes |  | The virtual gateway specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the virtual gateway to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateVirtualGatewayOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualGateway` | [VirtualGatewayData](shapes-1.md#virtualgatewaydata) | payload |  | The full description of your virtual gateway following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateVirtualNode`

- Creates a virtual node within a service mesh.<br>A virtual node acts as a logical pointer to a particular task group, such as an Amazon ECS service or a Kubernetes deployment. When you create a virtual node, you can specify the service discovery information for your task group, and whether the proxy running in a task group will communicate with other proxies using Transport Layer Security (TLS).<br>You define a `listener` for any inbound traffic that your virtual node expects. Any virtual service that your virtual node expects to communicate to is specified as a `backend`.<br>The response metadata for your new virtual node contains the `arn` that is associated with the virtual node. Set this value to the full ARN; for example, `arn:aws:appmesh:us-west-2:123456789012:myMesh/default/virtualNode/myApp`) as the `APPMESH_RESOURCE_ARN` environment variable for your task group's Envoy proxy container in your task definition or pod spec. This is then mapped to the `node.id` and `node.cluster` Envoy parameters.<br>Note:<br>By default, App Mesh uses the name of the resource you specified in `APPMESH_RESOURCE_ARN` when Envoy is referring to itself in metrics and traces. You can override this behavior by setting the `APPMESH_RESOURCE_CLUSTER` environment variable with your own name.<br>For more information about virtual nodes, see [Virtual nodes](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_nodes.html). You must be using `1.15.0` or later of the Envoy image when setting these variables. For more information aboutApp Mesh Envoy variables, see [Envoy image](https://docs.aws.amazon.com/app-mesh/latest/userguide/envoy.html) in the App Mesh User Guide.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualNodes`
- CLI: `aws appmesh create-virtual-node`
- boto3: `create_virtual_node` (client `appmesh`)
- IAM actions: `appmesh:CreateVirtualNode`, `appmesh:TagResource`, `iam:PassRole`, `appmesh-preview:CreateVirtualNode`
- Idempotent

Request (`CreateVirtualNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualNodeName` | string | body | yes | length 1..255 | The name to use for the virtual node. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the virtual node in. |
| `spec` | [VirtualNodeSpec](shapes-2.md#virtualnodespec) | body | yes |  | The virtual node specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the virtual node to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateVirtualNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | [VirtualNodeData](shapes-2.md#virtualnodedata) | payload |  | The full description of your virtual node following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateVirtualRouter`

- Creates a virtual router within a service mesh.<br>Specify a `listener` for any inbound traffic that your virtual router receives. Create a virtual router for each protocol and port that you need to route. Virtual routers handle traffic for one or more virtual services within your mesh. After you create your virtual router, create and associate routes for your virtual router that direct incoming requests to different virtual nodes.<br>For more information about virtual routers, see [Virtual routers](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_routers.html).
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualRouters`
- CLI: `aws appmesh create-virtual-router`
- boto3: `create_virtual_router` (client `appmesh`)
- IAM actions: `appmesh:CreateVirtualRouter`, `appmesh:TagResource`, `appmesh-preview:CreateVirtualRouter`
- Idempotent

Request (`CreateVirtualRouterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualRouterName` | string | body | yes | length 1..255 | The name to use for the virtual router. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the virtual router in. |
| `spec` | [VirtualRouterSpec](shapes-1.md#virtualrouterspec) | body | yes |  | The virtual router specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the virtual router to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateVirtualRouterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualRouter` | [VirtualRouterData](shapes-1.md#virtualrouterdata) | payload |  | The full description of your virtual router following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateVirtualService`

- Creates a virtual service within a service mesh.<br>A virtual service is an abstraction of a real service that is provided by a virtual node directly or indirectly by means of a virtual router. Dependent services call your virtual service by its `virtualServiceName`, and those requests are routed to the virtual node or virtual router that is specified as the provider for the virtual service.<br>For more information about virtual services, see [Virtual services](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_services.html).
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualServices`
- CLI: `aws appmesh create-virtual-service`
- boto3: `create_virtual_service` (client `appmesh`)
- IAM actions: `appmesh:CreateVirtualService`, `appmesh:TagResource`, `appmesh-preview:CreateVirtualService`
- Idempotent

Request (`CreateVirtualServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualServiceName` | string | body | yes |  | The name to use for the virtual service. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to create the virtual service in. |
| `spec` | [VirtualServiceSpec](shapes-2.md#virtualservicespec) | body | yes |  | The virtual service specification to apply. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | no | length 0..50 | Optional metadata that you can apply to the virtual service to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then the account that you specify must share the mesh with your account before you can create the resource in the service mesh. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`CreateVirtualServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [VirtualServiceData](shapes-2.md#virtualservicedata) | payload |  | The full description of your virtual service following the create call. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteGatewayRoute`

- Deletes an existing gateway route.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes/{gatewayRouteName}`
- CLI: `aws appmesh delete-gateway-route`
- boto3: `delete_gateway_route` (client `appmesh`)
- IAM actions: `appmesh:DeleteGatewayRoute`, `appmesh-preview:DeleteGatewayRoute`
- Idempotent

Request (`DeleteGatewayRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayRouteName` | string | uri | yes | length 1..255 | The name of the gateway route to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the gateway route from. |
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to delete the route from. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteGatewayRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRoute` | [GatewayRouteData](shapes-1.md#gatewayroutedata) | payload |  | The gateway route that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteMesh`

- Deletes an existing service mesh.<br>You must delete all resources (virtual services, routes, virtual routers, and virtual nodes) in the service mesh before you can delete the mesh itself.
- HTTP: `DELETE /v20190125/meshes/{meshName}`
- CLI: `aws appmesh delete-mesh`
- boto3: `delete_mesh` (client `appmesh`)
- IAM actions: `appmesh:DeleteMesh`, `appmesh-preview:DeleteMesh`
- Idempotent

Request (`DeleteMeshInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete. |

Response (`DeleteMeshOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mesh` | [MeshData](shapes-1.md#meshdata) | payload |  | The service mesh that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteRoute`

- Deletes an existing route.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualRouter/{virtualRouterName}/routes/{routeName}`
- CLI: `aws appmesh delete-route`
- boto3: `delete_route` (client `appmesh`)
- IAM actions: `appmesh:DeleteRoute`, `appmesh-preview:DeleteRoute`
- Idempotent

Request (`DeleteRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `routeName` | string | uri | yes | length 1..255 | The name of the route to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the route in. |
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router to delete the route in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `route` | [RouteData](shapes-2.md#routedata) | payload |  | The route that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteVirtualGateway`

- Deletes an existing virtual gateway. You cannot delete a virtual gateway if any gateway routes are associated to it.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualGateways/{virtualGatewayName}`
- CLI: `aws appmesh delete-virtual-gateway`
- boto3: `delete_virtual_gateway` (client `appmesh`)
- IAM actions: `appmesh:DeleteVirtualGateway`, `appmesh-preview:DeleteVirtualGateway`
- Idempotent

Request (`DeleteVirtualGatewayInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the virtual gateway from. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteVirtualGatewayOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualGateway` | [VirtualGatewayData](shapes-1.md#virtualgatewaydata) | payload |  | The virtual gateway that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteVirtualNode`

- Deletes an existing virtual node.<br>You must delete any virtual services that list a virtual node as a service provider before you can delete the virtual node itself.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualNodes/{virtualNodeName}`
- CLI: `aws appmesh delete-virtual-node`
- boto3: `delete_virtual_node` (client `appmesh`)
- IAM actions: `appmesh:DeleteVirtualNode`, `appmesh-preview:DeleteVirtualNode`
- Idempotent

Request (`DeleteVirtualNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualNodeName` | string | uri | yes | length 1..255 | The name of the virtual node to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the virtual node in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteVirtualNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | [VirtualNodeData](shapes-2.md#virtualnodedata) | payload |  | The virtual node that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteVirtualRouter`

- Deletes an existing virtual router.<br>You must delete any routes associated with the virtual router before you can delete the router itself.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualRouters/{virtualRouterName}`
- CLI: `aws appmesh delete-virtual-router`
- boto3: `delete_virtual_router` (client `appmesh`)
- IAM actions: `appmesh:DeleteVirtualRouter`, `appmesh-preview:DeleteVirtualRouter`
- Idempotent

Request (`DeleteVirtualRouterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the virtual router in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteVirtualRouterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualRouter` | [VirtualRouterData](shapes-1.md#virtualrouterdata) | payload |  | The virtual router that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteVirtualService`

- Deletes an existing virtual service.
- HTTP: `DELETE /v20190125/meshes/{meshName}/virtualServices/{virtualServiceName}`
- CLI: `aws appmesh delete-virtual-service`
- boto3: `delete_virtual_service` (client `appmesh`)
- IAM actions: `appmesh:DeleteVirtualService`, `appmesh-preview:DeleteVirtualService`
- Idempotent

Request (`DeleteVirtualServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualServiceName` | string | uri | yes |  | The name of the virtual service to delete. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to delete the virtual service in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DeleteVirtualServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [VirtualServiceData](shapes-2.md#virtualservicedata) | payload |  | The virtual service that was deleted. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeGatewayRoute`

- Describes an existing gateway route.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes/{gatewayRouteName}`
- CLI: `aws appmesh describe-gateway-route`
- boto3: `describe_gateway_route` (client `appmesh`)
- IAM actions: `appmesh:DescribeGatewayRoute`, `appmesh-preview:DescribeGatewayRoute`
- Read-only

Request (`DescribeGatewayRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayRouteName` | string | uri | yes | length 1..255 | The name of the gateway route to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the gateway route resides in. |
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway that the gateway route is associated with. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeGatewayRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRoute` | [GatewayRouteData](shapes-1.md#gatewayroutedata) | payload |  | The full description of your gateway route. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeMesh`

- Describes an existing service mesh.
- HTTP: `GET /v20190125/meshes/{meshName}`
- CLI: `aws appmesh describe-mesh`
- boto3: `describe_mesh` (client `appmesh`)
- IAM actions: `appmesh:DescribeMesh`, `appmesh-preview:DescribeMesh`
- Read-only

Request (`DescribeMeshInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to describe. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeMeshOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mesh` | [MeshData](shapes-1.md#meshdata) | payload |  | The full description of your service mesh. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeRoute`

- Describes an existing route.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualRouter/{virtualRouterName}/routes/{routeName}`
- CLI: `aws appmesh describe-route`
- boto3: `describe_route` (client `appmesh`)
- IAM actions: `appmesh:DescribeRoute`, `appmesh-preview:DescribeRoute`
- Read-only

Request (`DescribeRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `routeName` | string | uri | yes | length 1..255 | The name of the route to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the route resides in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router that the route is associated with. |

Response (`DescribeRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `route` | [RouteData](shapes-2.md#routedata) | payload |  | The full description of your route. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeVirtualGateway`

- Describes an existing virtual gateway.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualGateways/{virtualGatewayName}`
- CLI: `aws appmesh describe-virtual-gateway`
- boto3: `describe_virtual_gateway` (client `appmesh`)
- IAM actions: `appmesh:DescribeVirtualGateway`, `appmesh-preview:DescribeVirtualGateway`
- Read-only

Request (`DescribeVirtualGatewayInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the gateway route resides in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeVirtualGatewayOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualGateway` | [VirtualGatewayData](shapes-1.md#virtualgatewaydata) | payload |  | The full description of your virtual gateway. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeVirtualNode`

- Describes an existing virtual node.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualNodes/{virtualNodeName}`
- CLI: `aws appmesh describe-virtual-node`
- boto3: `describe_virtual_node` (client `appmesh`)
- IAM actions: `appmesh:DescribeVirtualNode`, `appmesh-preview:DescribeVirtualNode`
- Read-only

Request (`DescribeVirtualNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualNodeName` | string | uri | yes | length 1..255 | The name of the virtual node to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual node resides in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeVirtualNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | [VirtualNodeData](shapes-2.md#virtualnodedata) | payload |  | The full description of your virtual node. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeVirtualRouter`

- Describes an existing virtual router.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualRouters/{virtualRouterName}`
- CLI: `aws appmesh describe-virtual-router`
- boto3: `describe_virtual_router` (client `appmesh`)
- IAM actions: `appmesh:DescribeVirtualRouter`, `appmesh-preview:DescribeVirtualRouter`
- Read-only

Request (`DescribeVirtualRouterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual router resides in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeVirtualRouterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualRouter` | [VirtualRouterData](shapes-1.md#virtualrouterdata) | payload |  | The full description of your virtual router. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeVirtualService`

- Describes an existing virtual service.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualServices/{virtualServiceName}`
- CLI: `aws appmesh describe-virtual-service`
- boto3: `describe_virtual_service` (client `appmesh`)
- IAM actions: `appmesh:DescribeVirtualService`, `appmesh-preview:DescribeVirtualService`
- Read-only

Request (`DescribeVirtualServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualServiceName` | string | uri | yes |  | The name of the virtual service to describe. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual service resides in. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`DescribeVirtualServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [VirtualServiceData](shapes-2.md#virtualservicedata) | payload |  | The full description of your virtual service. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListGatewayRoutes`

- Returns a list of existing gateway routes that are associated to a virtual gateway.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes`
- CLI: `aws appmesh list-gateway-routes`
- boto3: `list_gateway_routes` (client `appmesh`)
- IAM actions: `appmesh:ListGatewayRoutes`, `appmesh-preview:ListGatewayRoutes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `gatewayRoutes`
- Read-only

Request (`ListGatewayRoutesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list gateway routes in. |
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to list gateway routes in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListGatewayRoutes` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListGatewayRoutes` in paginated output. When you use this parameter, `ListGatewayRoutes` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListGatewayRoutes` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListGatewayRoutes` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListGatewayRoutesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRoutes` | list<[GatewayRouteRef](shapes-1.md#gatewayrouteref)> | body |  | The list of existing gateway routes for the specified service mesh and virtual gateway. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListGatewayRoutes` request. When the results of a `ListGatewayRoutes` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListMeshes`

- Returns a list of existing service meshes.
- HTTP: `GET /v20190125/meshes`
- CLI: `aws appmesh list-meshes`
- boto3: `list_meshes` (client `appmesh`)
- IAM actions: `appmesh:ListMeshes`, `appmesh-preview:ListMeshes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `meshes`
- Read-only

Request (`ListMeshesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListMeshes` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListMeshes` in paginated output. When you use this parameter, `ListMeshes` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListMeshes` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListMeshes` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListMeshesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `meshes` | list<[MeshRef](shapes-1.md#meshref)> | body |  | The list of existing service meshes. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListMeshes` request. When the results of a `ListMeshes` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListRoutes`

- Returns a list of existing routes in a service mesh.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualRouter/{virtualRouterName}/routes`
- CLI: `aws appmesh list-routes`
- boto3: `list_routes` (client `appmesh`)
- IAM actions: `appmesh:ListRoutes`, `appmesh-preview:ListRoutes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `routes`
- Read-only

Request (`ListRoutesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list routes in. |
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router to list routes in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListRoutes` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListRoutes` in paginated output. When you use this parameter, `ListRoutes` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListRoutes` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListRoutes` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListRoutesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `routes` | list<[RouteRef](shapes-1.md#routeref)> | body |  | The list of existing routes for the specified service mesh and virtual router. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListRoutes` request. When the results of a `ListRoutes` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- List the tags for an App Mesh resource.
- HTTP: `GET /v20190125/tags`
- CLI: `aws appmesh list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `appmesh`)
- IAM actions: `appmesh:ListTagsForResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `tags`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListTagsForResource` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..50 | The maximum number of tag results returned by `ListTagsForResource` in paginated output. When this parameter is used, `ListTagsForResource` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListTagsForResource` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListTagsForResource` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | length 0..50 | The tags for the resource. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListTagsForResource` request. When the results of a `ListTagsForResource` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListVirtualGateways`

- Returns a list of existing virtual gateways in a service mesh.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualGateways`
- CLI: `aws appmesh list-virtual-gateways`
- boto3: `list_virtual_gateways` (client `appmesh`)
- IAM actions: `appmesh:ListVirtualGateways`, `appmesh-preview:ListVirtualGateways`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `virtualGateways`
- Read-only

Request (`ListVirtualGatewaysInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list virtual gateways in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListVirtualGateways` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListVirtualGateways` in paginated output. When you use this parameter, `ListVirtualGateways` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListVirtualGateways` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListVirtualGateways` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListVirtualGatewaysOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualGateways` | list<[VirtualGatewayRef](shapes-1.md#virtualgatewayref)> | body |  | The list of existing virtual gateways for the specified service mesh. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListVirtualGateways` request. When the results of a `ListVirtualGateways` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListVirtualNodes`

- Returns a list of existing virtual nodes.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualNodes`
- CLI: `aws appmesh list-virtual-nodes`
- boto3: `list_virtual_nodes` (client `appmesh`)
- IAM actions: `appmesh:ListVirtualNodes`, `appmesh-preview:ListVirtualNodes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `virtualNodes`
- Read-only

Request (`ListVirtualNodesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list virtual nodes in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListVirtualNodes` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListVirtualNodes` in paginated output. When you use this parameter, `ListVirtualNodes` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListVirtualNodes` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListVirtualNodes` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListVirtualNodesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualNodes` | list<[VirtualNodeRef](shapes-1.md#virtualnoderef)> | body |  | The list of existing virtual nodes for the specified service mesh. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListVirtualNodes` request. When the results of a `ListVirtualNodes` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListVirtualRouters`

- Returns a list of existing virtual routers in a service mesh.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualRouters`
- CLI: `aws appmesh list-virtual-routers`
- boto3: `list_virtual_routers` (client `appmesh`)
- IAM actions: `appmesh:ListVirtualRouters`, `appmesh-preview:ListVirtualRouters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `virtualRouters`
- Read-only

Request (`ListVirtualRoutersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list virtual routers in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListVirtualRouters` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListVirtualRouters` in paginated output. When you use this parameter, `ListVirtualRouters` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListVirtualRouters` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListVirtualRouters` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListVirtualRoutersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualRouters` | list<[VirtualRouterRef](shapes-1.md#virtualrouterref)> | body |  | The list of existing virtual routers for the specified service mesh. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListVirtualRouters` request. When the results of a `ListVirtualRouters` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListVirtualServices`

- Returns a list of existing virtual services in a service mesh.
- HTTP: `GET /v20190125/meshes/{meshName}/virtualServices`
- CLI: `aws appmesh list-virtual-services`
- boto3: `list_virtual_services` (client `appmesh`)
- IAM actions: `appmesh:ListVirtualServices`, `appmesh-preview:ListVirtualServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `limit`, items `virtualServices`
- Read-only

Request (`ListVirtualServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to list virtual services in. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListVirtualServices` request where `limit` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of results returned by `ListVirtualServices` in paginated output. When you use this parameter, `ListVirtualServices` returns only `limit` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListVirtualServices` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListVirtualServices` returns up to 100 results and a `nextToken` value if applicable. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`ListVirtualServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualServices` | list<[VirtualServiceRef](shapes-2.md#virtualserviceref)> | body |  | The list of existing virtual services for the specified service mesh. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListVirtualServices` request. When the results of a `ListVirtualServices` request exceed `limit`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags associated with that resource are also deleted.
- HTTP: `PUT /v20190125/tag`
- CLI: `aws appmesh tag-resource`
- boto3: `tag_resource` (client `appmesh`)
- IAM actions: `appmesh:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the resource to add tags to. |
| `tags` | list<[TagRef](shapes-1.md#tagref)> | body | yes | length 0..50 | The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`TagResourceOutput`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `PUT /v20190125/untag`
- CLI: `aws appmesh untag-resource`
- boto3: `untag_resource` (client `appmesh`)
- IAM actions: `appmesh:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes |  | The Amazon Resource Name (ARN) of the resource to delete tags from. |
| `tagKeys` | list<string> | body | yes | length 0..50 | The keys of the tags to be removed. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateGatewayRoute`

- Updates an existing gateway route that is associated to a specified virtual gateway in a service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualGateway/{virtualGatewayName}/gatewayRoutes/{gatewayRouteName}`
- CLI: `aws appmesh update-gateway-route`
- boto3: `update_gateway_route` (client `appmesh`)
- IAM actions: `appmesh:UpdateGatewayRoute`, `appmesh-preview:UpdateGatewayRoute`
- Idempotent

Request (`UpdateGatewayRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `gatewayRouteName` | string | uri | yes | length 1..255 | The name of the gateway route to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the gateway route resides in. |
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway that the gateway route is associated with. |
| `spec` | [GatewayRouteSpec](shapes-1.md#gatewayroutespec) | body | yes |  | The new gateway route specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateGatewayRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `gatewayRoute` | [GatewayRouteData](shapes-1.md#gatewayroutedata) | payload |  | A full description of the gateway route that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateMesh`

- Updates an existing service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}`
- CLI: `aws appmesh update-mesh`
- boto3: `update_mesh` (client `appmesh`)
- IAM actions: `appmesh:UpdateMesh`, `appmesh-preview:UpdateMesh`
- Idempotent

Request (`UpdateMeshInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh to update. |
| `spec` | [MeshSpec](shapes-1.md#meshspec) | body | no |  | The service mesh specification to apply. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |

Response (`UpdateMeshOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mesh` | [MeshData](shapes-1.md#meshdata) | payload |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateRoute`

- Updates an existing route for a specified service mesh and virtual router.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualRouter/{virtualRouterName}/routes/{routeName}`
- CLI: `aws appmesh update-route`
- boto3: `update_route` (client `appmesh`)
- IAM actions: `appmesh:UpdateRoute`, `appmesh-preview:UpdateRoute`
- Idempotent

Request (`UpdateRouteInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `routeName` | string | uri | yes | length 1..255 | The name of the route to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the route resides in. |
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router that the route is associated with. |
| `spec` | [RouteSpec](shapes-2.md#routespec) | body | yes |  | The new route specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateRouteOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `route` | [RouteData](shapes-2.md#routedata) | payload |  | A full description of the route that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateVirtualGateway`

- Updates an existing virtual gateway in a specified service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualGateways/{virtualGatewayName}`
- CLI: `aws appmesh update-virtual-gateway`
- boto3: `update_virtual_gateway` (client `appmesh`)
- IAM actions: `appmesh:UpdateVirtualGateway`, `appmesh-preview:UpdateVirtualGateway`
- Idempotent

Request (`UpdateVirtualGatewayInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualGatewayName` | string | uri | yes | length 1..255 | The name of the virtual gateway to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual gateway resides in. |
| `spec` | [VirtualGatewaySpec](shapes-1.md#virtualgatewayspec) | body | yes |  | The new virtual gateway specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateVirtualGatewayOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualGateway` | [VirtualGatewayData](shapes-1.md#virtualgatewaydata) | payload |  | A full description of the virtual gateway that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateVirtualNode`

- Updates an existing virtual node in a specified service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualNodes/{virtualNodeName}`
- CLI: `aws appmesh update-virtual-node`
- boto3: `update_virtual_node` (client `appmesh`)
- IAM actions: `appmesh:UpdateVirtualNode`, `appmesh-preview:UpdateVirtualNode`
- Idempotent

Request (`UpdateVirtualNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualNodeName` | string | uri | yes | length 1..255 | The name of the virtual node to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual node resides in. |
| `spec` | [VirtualNodeSpec](shapes-2.md#virtualnodespec) | body | yes |  | The new virtual node specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateVirtualNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | [VirtualNodeData](shapes-2.md#virtualnodedata) | payload |  | A full description of the virtual node that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateVirtualRouter`

- Updates an existing virtual router in a specified service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualRouters/{virtualRouterName}`
- CLI: `aws appmesh update-virtual-router`
- boto3: `update_virtual_router` (client `appmesh`)
- IAM actions: `appmesh:UpdateVirtualRouter`, `appmesh-preview:UpdateVirtualRouter`
- Idempotent

Request (`UpdateVirtualRouterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualRouterName` | string | uri | yes | length 1..255 | The name of the virtual router to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual router resides in. |
| `spec` | [VirtualRouterSpec](shapes-1.md#virtualrouterspec) | body | yes |  | The new virtual router specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateVirtualRouterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualRouter` | [VirtualRouterData](shapes-1.md#virtualrouterdata) | payload |  | A full description of the virtual router that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateVirtualService`

- Updates an existing virtual service in a specified service mesh.
- HTTP: `PUT /v20190125/meshes/{meshName}/virtualServices/{virtualServiceName}`
- CLI: `aws appmesh update-virtual-service`
- boto3: `update_virtual_service` (client `appmesh`)
- IAM actions: `appmesh:UpdateVirtualService`, `appmesh-preview:UpdateVirtualService`
- Idempotent

Request (`UpdateVirtualServiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualServiceName` | string | uri | yes |  | The name of the virtual service to update. |
| `meshName` | string | uri | yes | length 1..255 | The name of the service mesh that the virtual service resides in. |
| `spec` | [VirtualServiceSpec](shapes-2.md#virtualservicespec) | body | yes |  | The new virtual service specification to apply. This overwrites the existing data. |
| `clientToken` | string | body | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Up to 36 letters, numbers, hyphens, and underscores are allowed. |
| `meshOwner` | string | query `meshOwner` | no | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

Response (`UpdateVirtualServiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [VirtualServiceData](shapes-2.md#virtualservicedata) | payload |  | A full description of the virtual service that was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_appmesh-preview.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateGatewayRoute`: `appmesh-preview:CreateGatewayRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateGatewayRoute.html) | `CreateMesh`: `appmesh-preview:CreateMesh` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateMesh.html) | `CreateRoute`: `appmesh-preview:CreateRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateRoute.html) | `CreateVirtualGateway`: `appmesh-preview:CreateVirtualGateway` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateVirtualGateway.html) | `CreateVirtualNode`: `appmesh-preview:CreateVirtualNode` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateVirtualNode.html) | `CreateVirtualRouter`: `appmesh-preview:CreateVirtualRouter` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateVirtualRouter.html) | `CreateVirtualService`: `appmesh-preview:CreateVirtualService` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_CreateVirtualService.html) | `DeleteGatewayRoute`: `appmesh-preview:DeleteGatewayRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteGatewayRoute.html) | `DeleteMesh`: `appmesh-preview:DeleteMesh` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteMesh.html) | `DeleteRoute`: `appmesh-preview:DeleteRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteRoute.html) | `DeleteVirtualGateway`: `appmesh-preview:DeleteVirtualGateway` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteVirtualGateway.html) | `DeleteVirtualNode`: `appmesh-preview:DeleteVirtualNode` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteVirtualNode.html) | `DeleteVirtualRouter`: `appmesh-preview:DeleteVirtualRouter` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteVirtualRouter.html) | `DeleteVirtualService`: `appmesh-preview:DeleteVirtualService` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DeleteVirtualService.html) | `DescribeGatewayRoute`: `appmesh-preview:DescribeGatewayRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeGatewayRoute.html) | `DescribeMesh`: `appmesh-preview:DescribeMesh` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeMesh.html) | `DescribeRoute`: `appmesh-preview:DescribeRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeRoute.html) | `DescribeVirtualGateway`: `appmesh-preview:DescribeVirtualGateway` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeVirtualGateway.html) | `DescribeVirtualNode`: `appmesh-preview:DescribeVirtualNode` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeVirtualNode.html) | `DescribeVirtualRouter`: `appmesh-preview:DescribeVirtualRouter` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeVirtualRouter.html) | `DescribeVirtualService`: `appmesh-preview:DescribeVirtualService` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_DescribeVirtualService.html) | `ListGatewayRoutes`: `appmesh-preview:ListGatewayRoutes` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListGatewayRoutes.html) | `ListMeshes`: `appmesh-preview:ListMeshes` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListMeshes.html) | `ListRoutes`: `appmesh-preview:ListRoutes` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListRoutes.html) | `ListVirtualGateways`: `appmesh-preview:ListVirtualGateways` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListVirtualGateways.html) | `ListVirtualNodes`: `appmesh-preview:ListVirtualNodes` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListVirtualNodes.html) | `ListVirtualRouters`: `appmesh-preview:ListVirtualRouters` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListVirtualRouters.html) | `ListVirtualServices`: `appmesh-preview:ListVirtualServices` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_ListVirtualServices.html) | `UpdateGatewayRoute`: `appmesh-preview:UpdateGatewayRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateGatewayRoute.html) | `UpdateMesh`: `appmesh-preview:UpdateMesh` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateMesh.html) | `UpdateRoute`: `appmesh-preview:UpdateRoute` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateRoute.html) | `UpdateVirtualGateway`: `appmesh-preview:UpdateVirtualGateway` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateVirtualGateway.html) | `UpdateVirtualNode`: `appmesh-preview:UpdateVirtualNode` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateVirtualNode.html) | `UpdateVirtualRouter`: `appmesh-preview:UpdateVirtualRouter` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateVirtualRouter.html) | `UpdateVirtualService`: `appmesh-preview:UpdateVirtualService` (linked to https://docs.aws.amazon.com/app-mesh/latest/APIReference/API_UpdateVirtualService.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appmesh/2019-01-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appmesh/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
