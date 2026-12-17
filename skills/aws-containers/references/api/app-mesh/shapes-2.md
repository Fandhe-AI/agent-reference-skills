---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json
---

# AWS App Mesh data types (app-mesh) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `app-mesh`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json#L9992-L10005 (shape `VirtualServiceSpec`, lines 9992-10005 of the model file, verbatim):

```json
    "com.amazonaws.appmesh#VirtualServiceSpec": {
      "type": "structure",
      "members": {
        "provider": {
          "target": "com.amazonaws.appmesh#VirtualServiceProvider",
          "traits": {
            "smithy.api#documentation": "<p>The App Mesh object that is acting as the provider for a virtual service. You\n         can specify a single virtual node or virtual router.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An object that represents the specification of a virtual service.</p>"
      }
    },
```

## Options / Props

### GrpcRoute

- Kind: structure
- An object that represents a gRPC route type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [GrpcRouteAction](shapes-2.md#grpcrouteaction) | yes |  | An object that represents the action to take if a match is determined. |
| `match` | [GrpcRouteMatch](shapes-1.md#grpcroutematch) | yes |  | An object that represents the criteria for determining a request match. |
| `retryPolicy` | [GrpcRetryPolicy](shapes-1.md#grpcretrypolicy) | no |  | An object that represents a retry policy. |
| `timeout` | [GrpcTimeout](shapes-1.md#grpctimeout) | no |  | An object that represents types of timeouts. |

### GrpcRouteAction

- Kind: structure
- An object that represents the action to take if a match is determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `weightedTargets` | list<[WeightedTarget](shapes-2.md#weightedtarget)> | yes | length 1..10 | An object that represents the targets that traffic is routed to when a request matches the route. |

### HttpRoute

- Kind: structure
- An object that represents an HTTP or HTTP/2 route type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | [HttpRouteMatch](shapes-1.md#httproutematch) | yes |  | An object that represents the criteria for determining a request match. |
| `action` | [HttpRouteAction](shapes-2.md#httprouteaction) | yes |  | An object that represents the action to take if a match is determined. |
| `retryPolicy` | [HttpRetryPolicy](shapes-1.md#httpretrypolicy) | no |  | An object that represents a retry policy. |
| `timeout` | [HttpTimeout](shapes-1.md#httptimeout) | no |  | An object that represents types of timeouts. |

### HttpRouteAction

- Kind: structure
- An object that represents the action to take if a match is determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `weightedTargets` | list<[WeightedTarget](shapes-2.md#weightedtarget)> | yes | length 1..10 | An object that represents the targets that traffic is routed to when a request matches the route. |

### RouteData

- Kind: structure
- An object that represents a route returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the route resides in. |
| `virtualRouterName` | string | yes | length 1..255 | The virtual router that the route is associated with. |
| `routeName` | string | yes | length 1..255 | The name of the route. |
| `spec` | [RouteSpec](shapes-2.md#routespec) | yes |  | The specifications of the route. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  | The associated metadata for the route. |
| `status` | [RouteStatus](shapes-1.md#routestatus) | yes |  | The status of the route. |

### RouteSpec

- Kind: structure
- An object that represents a route specification. Specify one route type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `priority` | integer | no | range 0..1000 | The priority for the route. Routes are matched based on the specified value, where 0 is the highest priority. |
| `httpRoute` | [HttpRoute](shapes-2.md#httproute) | no |  | An object that represents the specification of an HTTP route. |
| `tcpRoute` | [TcpRoute](shapes-2.md#tcproute) | no |  | An object that represents the specification of a TCP route. |
| `http2Route` | [HttpRoute](shapes-2.md#httproute) | no |  | An object that represents the specification of an HTTP/2 route. |
| `grpcRoute` | [GrpcRoute](shapes-2.md#grpcroute) | no |  | An object that represents the specification of a gRPC route. |

### TcpRoute

- Kind: structure
- An object that represents a TCP route type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [TcpRouteAction](shapes-2.md#tcprouteaction) | yes |  | The action to take if a match is determined. |
| `timeout` | [TcpTimeout](shapes-1.md#tcptimeout) | no |  | An object that represents types of timeouts. |
| `match` | [TcpRouteMatch](shapes-1.md#tcproutematch) | no |  | An object that represents the criteria for determining a request match. |

### TcpRouteAction

- Kind: structure
- An object that represents the action to take if a match is determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `weightedTargets` | list<[WeightedTarget](shapes-2.md#weightedtarget)> | yes | length 1..10 | An object that represents the targets that traffic is routed to when a request matches the route. |

### VirtualNodeData

- Kind: structure
- An object that represents a virtual node returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual node resides in. |
| `virtualNodeName` | string | yes | length 1..255 | The name of the virtual node. |
| `spec` | [VirtualNodeSpec](shapes-2.md#virtualnodespec) | yes |  | The specifications of the virtual node. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  | The associated metadata for the virtual node. |
| `status` | [VirtualNodeStatus](shapes-1.md#virtualnodestatus) | yes |  | The current status for the virtual node. |

### VirtualNodeSpec

- Kind: structure
- An object that represents the specification of a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDiscovery` | [ServiceDiscovery](shapes-1.md#servicediscovery) | no |  | The service discovery information for the virtual node. If your virtual node does not expect ingress traffic, you can omit this parameter. If you specify a `listener`, then you must specify service discovery information. |
| `listeners` | list<[Listener](shapes-1.md#listener)> | no |  | The listener that the virtual node is expected to receive inbound traffic from. You can specify one listener. |
| `backends` | list<[Backend](shapes-1.md#backend)> | no |  | The backends that the virtual node is expected to send outbound traffic to. |
| `backendDefaults` | [BackendDefaults](shapes-1.md#backenddefaults) | no |  | A reference to an object that represents the defaults for backends. |
| `logging` | [Logging](shapes-1.md#logging) | no |  | The inbound and outbound access logging information for the virtual node. |

### VirtualServiceData

- Kind: structure
- An object that represents a virtual service returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual service resides in. |
| `virtualServiceName` | string | yes |  | The name of the virtual service. |
| `spec` | [VirtualServiceSpec](shapes-2.md#virtualservicespec) | yes |  | The specifications of the virtual service. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  |  |
| `status` | [VirtualServiceStatus](shapes-2.md#virtualservicestatus) | yes |  | The current status of the virtual service. |

### VirtualServiceProvider

- Kind: union
- An object that represents the provider for a virtual service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | [VirtualNodeServiceProvider](shapes-1.md#virtualnodeserviceprovider) | no |  | The virtual node associated with a virtual service. |
| `virtualRouter` | [VirtualRouterServiceProvider](shapes-1.md#virtualrouterserviceprovider) | no |  | The virtual router associated with a virtual service. |

### VirtualServiceRef

- Kind: structure
- An object that represents a virtual service returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual service resides in. |
| `virtualServiceName` | string | yes |  | The name of the virtual service. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the virtual service. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### VirtualServiceSpec

- Kind: structure
- An object that represents the specification of a virtual service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | [VirtualServiceProvider](shapes-2.md#virtualserviceprovider) | no |  | The App Mesh object that is acting as the provider for a virtual service. You can specify a single virtual node or virtual router. |

### VirtualServiceStatus

- Kind: structure
- An object that represents the status of a virtual service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status of the virtual service. |

### WeightedTarget

- Kind: structure
- An object that represents a target and its relative weight. Traffic is distributed across targets according to their relative weight. For example, a weighted target with a relative weight of 50 receives five times as much traffic as one with a relative weight of 10. The total weight for all targets combined must be less than or equal to 100.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualNode` | string | yes | length 1..255 | The virtual node to associate with the weighted target. |
| `weight` | integer | yes | range 0..100; model default `0` | The relative weight of the weighted target. |
| `port` | integer | no | range 1..65535 | The targeted port of the weighted object. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
