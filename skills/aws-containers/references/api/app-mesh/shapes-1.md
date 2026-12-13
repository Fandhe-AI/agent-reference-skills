---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json
---

# AWS App Mesh data types (app-mesh) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `app-mesh`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json#L1482-L1494 (shape `BadRequestException`, lines 1482-1494 of the model file, verbatim):

```json
    "com.amazonaws.appmesh#BadRequestException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The request syntax was malformed. Check your request syntax and try again.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### AccessLog

- Kind: union
- An object that represents the access logging information for a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [FileAccessLog](shapes-1.md#fileaccesslog) | no |  | The file object to send virtual node access logs to. |

### AwsCloudMapInstanceAttribute

- Kind: structure
- An object that represents the Cloud Map attribute information for your virtual node.<br>Note:<br>Cloud Map is not available in the eu-south-1 Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..255; pattern `^[a-zA-Z0-9!-~]+$` | The name of an Cloud Map service instance attribute key. Any Cloud Map service instance that contains the specified key and value is returned. |
| `value` | string | yes | length 1..1024; pattern `^([a-zA-Z0-9!-~][ \ta-zA-Z0-9!-~]*){0,1}[a-zA-Z0-9!-~]{0,1}$` | The value of an Cloud Map service instance attribute key. Any Cloud Map service instance that contains the specified key and value is returned. |

### AwsCloudMapServiceDiscovery

- Kind: structure
- An object that represents the Cloud Map service discovery information for your virtual node.<br>Note:<br>Cloud Map is not available in the eu-south-1 Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespaceName` | string | yes | length 1..1024 | The name of the Cloud Map namespace to use. |
| `serviceName` | string | yes | length 1..1024 | The name of the Cloud Map service to use. |
| `attributes` | list<[AwsCloudMapInstanceAttribute](shapes-1.md#awscloudmapinstanceattribute)> | no |  | A string map that contains attributes with values that you can use to filter instances by any custom attribute that you specified when you registered the instance. Only instances that match all of the specified key/value pairs will be returned. |
| `ipPreference` | string | no |  | The preferred IP version that this virtual node uses. Setting the IP preference on the virtual node only overrides the IP preference set for the mesh on this specific node. |

### Backend

- Kind: union
- An object that represents the backends that a virtual node is expected to send outbound traffic to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [VirtualServiceBackend](shapes-1.md#virtualservicebackend) | no |  | Specifies a virtual service to use as a backend. |

### BackendDefaults

- Kind: structure
- An object that represents the default properties for a backend.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientPolicy` | [ClientPolicy](shapes-1.md#clientpolicy) | no |  | A reference to an object that represents a client policy. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request syntax was malformed. Check your request syntax and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ClientPolicy

- Kind: structure
- An object that represents a client policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tls` | [ClientPolicyTls](shapes-1.md#clientpolicytls) | no |  | A reference to an object that represents a Transport Layer Security (TLS) client policy. |

### ClientPolicyTls

- Kind: structure
- A reference to an object that represents a Transport Layer Security (TLS) client policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enforce` | boolean | no |  | Whether the policy is enforced. The default is `True`, if a value isn't specified. |
| `ports` | list<integer> | no |  | One or more ports that the policy is enforced for. |
| `certificate` | [ClientTlsCertificate](shapes-1.md#clienttlscertificate) | no |  | A reference to an object that represents a client's TLS certificate. |
| `validation` | [TlsValidationContext](shapes-1.md#tlsvalidationcontext) | yes |  | A reference to an object that represents a TLS validation context. |

### ClientTlsCertificate

- Kind: union
- An object that represents the client's certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [ListenerTlsFileCertificate](shapes-1.md#listenertlsfilecertificate) | no |  | An object that represents a local file certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html). |
| `sds` | [ListenerTlsSdsCertificate](shapes-1.md#listenertlssdscertificate) | no |  | A reference to an object that represents a client's TLS Secret Discovery Service certificate. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request contains a client token that was used for a previous update resource call with different specifications. Try the request again with a new client token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DnsServiceDiscovery

- Kind: structure
- An object that represents the DNS service discovery information for your virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostname` | string | yes |  | Specifies the DNS service discovery hostname for the virtual node. |
| `responseType` | string | no |  | Specifies the DNS response type for the virtual node. |
| `ipPreference` | string | no |  | The preferred IP version that this virtual node uses. Setting the IP preference on the virtual node only overrides the IP preference set for the mesh on this specific node. |

### Duration

- Kind: structure
- An object that represents a duration of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | long | no | range 0.. | A number of time units. |
| `unit` | string | no |  | A unit of time. |

### EgressFilter

- Kind: structure
- An object that represents the egress filter rules for a service mesh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The egress filter type. By default, the type is `DROP_ALL`, which allows egress only from virtual nodes to other defined resources in the service mesh (and any traffic to `*.amazonaws.com` for Amazon Web Services API calls). You can set the egress filter type to `ALLOW_ALL` to allow egress to any endpoint inside or outside of the service mesh. |

### FileAccessLog

- Kind: structure
- An object that represents an access log file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..255 | The file path to write access logs to. You can use `/dev/stdout` to send access logs to standard out and configure your Envoy container to use a log driver, such as `awslogs`, to export the access logs to a log storage service such as Amazon CloudWatch Logs. You can also specify a path in the Envoy container's file system to write the files to disk.<br>Note:<br>The Envoy process must have write permissions to the path that you specify here. Otherwise, Envoy fails to bootstrap properly. |
| `format` | [LoggingFormat](shapes-1.md#loggingformat) | no |  | The specified format for the logs. The format is either `json_format` or `text_format`. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GatewayRouteData

- Kind: structure
- An object that represents a gateway route returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the resource resides in. |
| `gatewayRouteName` | string | yes | length 1..255 | The name of the gateway route. |
| `virtualGatewayName` | string | yes | length 1..255 | The virtual gateway that the gateway route is associated with. |
| `spec` | [GatewayRouteSpec](shapes-1.md#gatewayroutespec) | yes |  | The specifications of the gateway route. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  |  |
| `status` | [GatewayRouteStatus](shapes-1.md#gatewayroutestatus) | yes |  | The status of the gateway route. |

### GatewayRouteHostnameMatch

- Kind: structure
- An object representing the gateway route host name to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..253 | The exact host name to match on. |
| `suffix` | string | no | length 1..253 | The specified ending characters of the host name to match on. |

### GatewayRouteHostnameRewrite

- Kind: structure
- An object representing the gateway route host name to rewrite.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultTargetHostname` | string | no |  | The default target host name to write to. |

### GatewayRouteRef

- Kind: structure
- An object that represents a gateway route returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the resource resides in. |
| `gatewayRouteName` | string | yes | length 1..255 | The name of the gateway route. |
| `virtualGatewayName` | string | yes | length 1..255 | The virtual gateway that the gateway route is associated with. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the gateway route. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### GatewayRouteSpec

- Kind: structure
- An object that represents a gateway route specification. Specify one gateway route type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `priority` | integer | no | range 0..1000 | The ordering of the gateway routes spec. |
| `httpRoute` | [HttpGatewayRoute](shapes-1.md#httpgatewayroute) | no |  | An object that represents the specification of an HTTP gateway route. |
| `http2Route` | [HttpGatewayRoute](shapes-1.md#httpgatewayroute) | no |  | An object that represents the specification of an HTTP/2 gateway route. |
| `grpcRoute` | [GrpcGatewayRoute](shapes-1.md#grpcgatewayroute) | no |  | An object that represents the specification of a gRPC gateway route. |

### GatewayRouteStatus

- Kind: structure
- An object that represents the current status of a gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status for the gateway route. |

### GatewayRouteTarget

- Kind: structure
- An object that represents a gateway route target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualService` | [GatewayRouteVirtualService](shapes-1.md#gatewayroutevirtualservice) | yes |  | An object that represents a virtual service gateway route target. |
| `port` | integer | no | range 1..65535 | The port number of the gateway route target. |

### GatewayRouteVirtualService

- Kind: structure
- An object that represents the virtual service that traffic is routed to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualServiceName` | string | yes | length 1..255 | The name of the virtual service that traffic is routed to. |

### GrpcGatewayRoute

- Kind: structure
- An object that represents a gRPC gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | [GrpcGatewayRouteMatch](shapes-1.md#grpcgatewayroutematch) | yes |  | An object that represents the criteria for determining a request match. |
| `action` | [GrpcGatewayRouteAction](shapes-1.md#grpcgatewayrouteaction) | yes |  | An object that represents the action to take if a match is determined. |

### GrpcGatewayRouteAction

- Kind: structure
- An object that represents the action to take if a match is determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | [GatewayRouteTarget](shapes-1.md#gatewayroutetarget) | yes |  | An object that represents the target that traffic is routed to when a request matches the gateway route. |
| `rewrite` | [GrpcGatewayRouteRewrite](shapes-1.md#grpcgatewayrouterewrite) | no |  | The gateway route action to rewrite. |

### GrpcGatewayRouteMatch

- Kind: structure
- An object that represents the criteria for determining a request match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no |  | The fully qualified domain name for the service to match from the request. |
| `hostname` | [GatewayRouteHostnameMatch](shapes-1.md#gatewayroutehostnamematch) | no |  | The gateway route host name to be matched on. |
| `metadata` | list<[GrpcGatewayRouteMetadata](shapes-1.md#grpcgatewayroutemetadata)> | no | length 1..10 | The gateway route metadata to be matched on. |
| `port` | integer | no | range 1..65535 | The gateway route port to be matched on. |

### GrpcGatewayRouteMetadata

- Kind: structure
- An object representing the metadata of the gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | A name for the gateway route metadata. |
| `invert` | boolean | no |  | Specify `True` to match anything except the match criteria. The default value is `False`. |
| `match` | [GrpcMetadataMatchMethod](shapes-1.md#grpcmetadatamatchmethod) | no |  | The criteria for determining a metadata match. |

### GrpcGatewayRouteRewrite

- Kind: structure
- An object that represents the gateway route to rewrite.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostname` | [GatewayRouteHostnameRewrite](shapes-1.md#gatewayroutehostnamerewrite) | no |  | The host name of the gateway route to rewrite. |

### GrpcMetadataMatchMethod

- Kind: union
- An object representing the method header to be matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..255 | The exact method header to be matched on. |
| `regex` | string | no | length 1..255 | The regex used to match the method header. |
| `range` | [MatchRange](shapes-1.md#matchrange) | no |  |  |
| `prefix` | string | no | length 1..255 | The specified beginning characters of the method header to be matched on. |
| `suffix` | string | no | length 1..255 | The specified ending characters of the method header to match on. |

### GrpcRetryPolicy

- Kind: structure
- An object that represents a retry policy. Specify at least one value for at least one of the types of `RetryEvents`, a value for `maxRetries`, and a value for `perRetryTimeout`. Both `server-error` and `gateway-error` under `httpRetryEvents` include the Envoy `reset` policy. For more information on the `reset` policy, see the [Envoy documentation](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/router_filter#x-envoy-retry-on).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `perRetryTimeout` | [Duration](shapes-1.md#duration) | yes |  | The timeout for each retry attempt. |
| `maxRetries` | long | yes | range 0.. | The maximum number of retry attempts. |
| `httpRetryEvents` | list<string> | no | length 1..25 | Specify at least one of the following values.<br>- server-error – HTTP status codes 500, 501, 502, 503, 504, 505, 506, 507, 508, 510, and 511<br>- gateway-error – HTTP status codes 502, 503, and 504<br>- client-error – HTTP status code 409<br>- stream-error – Retry on refused stream |
| `tcpRetryEvents` | list<string> | no | length 1..1 | Specify a valid value. The event occurs before any processing of a request has started and is encountered when the upstream is temporarily or permanently unavailable. |
| `grpcRetryEvents` | list<string> | no | length 1..5 | Specify at least one of the valid values. |

### GrpcRouteMatch

- Kind: structure
- An object that represents the criteria for determining a request match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no |  | The fully qualified domain name for the service to match from the request. |
| `methodName` | string | no | length 1..50 | The method name to match from the request. If you specify a name, you must also specify a `serviceName`. |
| `metadata` | list<[GrpcRouteMetadata](shapes-1.md#grpcroutemetadata)> | no | length 1..10 | An object that represents the data to match from the request. |
| `port` | integer | no | range 1..65535 | The port number to match on. |

### GrpcRouteMetadata

- Kind: structure
- An object that represents the match metadata for the route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | The name of the route. |
| `invert` | boolean | no |  | Specify `True` to match anything except the match criteria. The default value is `False`. |
| `match` | [GrpcRouteMetadataMatchMethod](shapes-1.md#grpcroutemetadatamatchmethod) | no |  | An object that represents the data to match from the request. |

### GrpcRouteMetadataMatchMethod

- Kind: union
- An object that represents the match method. Specify one of the match values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..255 | The value sent by the client must match the specified value exactly. |
| `regex` | string | no | length 1..255 | The value sent by the client must include the specified characters. |
| `range` | [MatchRange](shapes-1.md#matchrange) | no |  | An object that represents the range of values to match on. |
| `prefix` | string | no | length 1..255 | The value sent by the client must begin with the specified characters. |
| `suffix` | string | no | length 1..255 | The value sent by the client must end with the specified characters. |

### GrpcTimeout

- Kind: structure
- An object that represents types of timeouts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `perRequest` | [Duration](shapes-1.md#duration) | no |  | An object that represents a per request timeout. The default value is 15 seconds. If you set a higher timeout, then make sure that the higher value is set for each App Mesh resource in a conversation. For example, if a virtual node backend uses a virtual router provider to route to another virtual node, then the timeout should be greater than 15 seconds for the source and destination virtual node and the route. |
| `idle` | [Duration](shapes-1.md#duration) | no |  | An object that represents an idle timeout. An idle timeout bounds the amount of time that a connection may be idle. The default value is none. |

### HeaderMatchMethod

- Kind: union
- An object that represents the method and value to match with the header value sent in a request. Specify one match method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..255 | The value sent by the client must match the specified value exactly. |
| `regex` | string | no | length 1..255 | The value sent by the client must include the specified characters. |
| `range` | [MatchRange](shapes-1.md#matchrange) | no |  | An object that represents the range of values to match on. |
| `prefix` | string | no | length 1..255 | The value sent by the client must begin with the specified characters. |
| `suffix` | string | no | length 1..255 | The value sent by the client must end with the specified characters. |

### HealthCheckPolicy

- Kind: structure
- An object that represents the health check policy for a virtual node's listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMillis` | long | yes | range 2000..60000 | The amount of time to wait when receiving a response from the health check, in milliseconds. |
| `intervalMillis` | long | yes | range 5000..300000 | The time period in milliseconds between each health check execution. |
| `protocol` | string | yes |  | The protocol for the health check request. If you specify `grpc`, then your service must conform to the [GRPC Health Checking Protocol](https://github.com/grpc/grpc/blob/master/doc/health-checking.md). |
| `port` | integer | no | range 1..65535 | The destination port for the health check request. This port must match the port defined in the PortMapping for the listener. |
| `path` | string | no |  | The destination path for the health check request. This value is only used if the specified protocol is HTTP or HTTP/2. For any other protocol, this value is ignored. |
| `healthyThreshold` | integer | yes | range 2..10 | The number of consecutive successful health checks that must occur before declaring listener healthy. |
| `unhealthyThreshold` | integer | yes | range 2..10 | The number of consecutive failed health checks that must occur before declaring a virtual node unhealthy. |

### HttpGatewayRoute

- Kind: structure
- An object that represents an HTTP gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | [HttpGatewayRouteMatch](shapes-1.md#httpgatewayroutematch) | yes |  | An object that represents the criteria for determining a request match. |
| `action` | [HttpGatewayRouteAction](shapes-1.md#httpgatewayrouteaction) | yes |  | An object that represents the action to take if a match is determined. |

### HttpGatewayRouteAction

- Kind: structure
- An object that represents the action to take if a match is determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | [GatewayRouteTarget](shapes-1.md#gatewayroutetarget) | yes |  | An object that represents the target that traffic is routed to when a request matches the gateway route. |
| `rewrite` | [HttpGatewayRouteRewrite](shapes-1.md#httpgatewayrouterewrite) | no |  | The gateway route action to rewrite. |

### HttpGatewayRouteHeader

- Kind: structure
- An object that represents the HTTP header in the gateway route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | A name for the HTTP header in the gateway route that will be matched on. |
| `invert` | boolean | no |  | Specify `True` to match anything except the match criteria. The default value is `False`. |
| `match` | [HeaderMatchMethod](shapes-1.md#headermatchmethod) | no |  | An object that represents the method and value to match with the header value sent in a request. Specify one match method. |

### HttpGatewayRouteMatch

- Kind: structure
- An object that represents the criteria for determining a request match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | no |  | Specifies the path to match requests with. This parameter must always start with `/`, which by itself matches all requests to the virtual service name. You can also match for path-based routing of requests. For example, if your virtual service name is `my-service.local` and you want the route to match requests to `my-service.local/metrics`, your prefix should be `/metrics`. |
| `path` | [HttpPathMatch](shapes-1.md#httppathmatch) | no |  | The path to match on. |
| `queryParameters` | list<[HttpQueryParameter](shapes-1.md#httpqueryparameter)> | no | length 1..10 | The query parameter to match on. |
| `method` | string | no |  | The method to match on. |
| `hostname` | [GatewayRouteHostnameMatch](shapes-1.md#gatewayroutehostnamematch) | no |  | The host name to match on. |
| `headers` | list<[HttpGatewayRouteHeader](shapes-1.md#httpgatewayrouteheader)> | no | length 1..10 | The client request headers to match on. |
| `port` | integer | no | range 1..65535 | The port number to match on. |

### HttpGatewayRoutePathRewrite

- Kind: structure
- An object that represents the path to rewrite.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..255 | The exact path to rewrite. |

### HttpGatewayRoutePrefixRewrite

- Kind: structure
- An object representing the beginning characters of the route to rewrite.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultPrefix` | string | no |  | The default prefix used to replace the incoming route prefix when rewritten. |
| `value` | string | no | length 1..255 | The value used to replace the incoming route prefix when rewritten. |

### HttpGatewayRouteRewrite

- Kind: structure
- An object representing the gateway route to rewrite.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | [HttpGatewayRoutePrefixRewrite](shapes-1.md#httpgatewayrouteprefixrewrite) | no |  | The specified beginning characters to rewrite. |
| `path` | [HttpGatewayRoutePathRewrite](shapes-1.md#httpgatewayroutepathrewrite) | no |  | The path to rewrite. |
| `hostname` | [GatewayRouteHostnameRewrite](shapes-1.md#gatewayroutehostnamerewrite) | no |  | The host name to rewrite. |

### HttpPathMatch

- Kind: structure
- An object representing the path to match in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..255 | The exact path to match on. |
| `regex` | string | no | length 1..255 | The regex used to match the path. |

### HttpQueryParameter

- Kind: structure
- An object that represents the query parameter in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | A name for the query parameter that will be matched on. |
| `match` | [QueryParameterMatch](shapes-1.md#queryparametermatch) | no |  | The query parameter to match on. |

### HttpRetryPolicy

- Kind: structure
- An object that represents a retry policy. Specify at least one value for at least one of the types of `RetryEvents`, a value for `maxRetries`, and a value for `perRetryTimeout`. Both `server-error` and `gateway-error` under `httpRetryEvents` include the Envoy `reset` policy. For more information on the `reset` policy, see the [Envoy documentation](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/router_filter#x-envoy-retry-on).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `perRetryTimeout` | [Duration](shapes-1.md#duration) | yes |  | The timeout for each retry attempt. |
| `maxRetries` | long | yes | range 0.. | The maximum number of retry attempts. |
| `httpRetryEvents` | list<string> | no | length 1..25 | Specify at least one of the following values.<br>- server-error – HTTP status codes 500, 501, 502, 503, 504, 505, 506, 507, 508, 510, and 511<br>- gateway-error – HTTP status codes 502, 503, and 504<br>- client-error – HTTP status code 409<br>- stream-error – Retry on refused stream |
| `tcpRetryEvents` | list<string> | no | length 1..1 | Specify a valid value. The event occurs before any processing of a request has started and is encountered when the upstream is temporarily or permanently unavailable. |

### HttpRouteHeader

- Kind: structure
- An object that represents the HTTP header in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | A name for the HTTP header in the client request that will be matched on. |
| `invert` | boolean | no |  | Specify `True` to match anything except the match criteria. The default value is `False`. |
| `match` | [HeaderMatchMethod](shapes-1.md#headermatchmethod) | no |  | The `HeaderMatchMethod` object. |

### HttpRouteMatch

- Kind: structure
- An object that represents the requirements for a route to match HTTP requests for a virtual router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | no |  | Specifies the path to match requests with. This parameter must always start with `/`, which by itself matches all requests to the virtual service name. You can also match for path-based routing of requests. For example, if your virtual service name is `my-service.local` and you want the route to match requests to `my-service.local/metrics`, your prefix should be `/metrics`. |
| `path` | [HttpPathMatch](shapes-1.md#httppathmatch) | no |  | The client request path to match on. |
| `queryParameters` | list<[HttpQueryParameter](shapes-1.md#httpqueryparameter)> | no | length 1..10 | The client request query parameters to match on. |
| `method` | string | no |  | The client request method to match on. Specify only one. |
| `scheme` | string | no |  | The client request scheme to match on. Specify only one. Applicable only for HTTP2 routes. |
| `headers` | list<[HttpRouteHeader](shapes-1.md#httprouteheader)> | no | length 1..10 | The client request headers to match on. |
| `port` | integer | no | range 1..65535 | The port number to match on. |

### HttpTimeout

- Kind: structure
- An object that represents types of timeouts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `perRequest` | [Duration](shapes-1.md#duration) | no |  | An object that represents a per request timeout. The default value is 15 seconds. If you set a higher timeout, then make sure that the higher value is set for each App Mesh resource in a conversation. For example, if a virtual node backend uses a virtual router provider to route to another virtual node, then the timeout should be greater than 15 seconds for the source and destination virtual node and the route. |
| `idle` | [Duration](shapes-1.md#duration) | no |  | An object that represents an idle timeout. An idle timeout bounds the amount of time that a connection may be idle. The default value is none. |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JsonFormatRef

- Kind: structure
- An object that represents the key value pairs for the JSON.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..100 | The specified key for the JSON. |
| `value` | string | yes | length 1..100 | The specified value for the JSON. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- You have exceeded a service limit for your account. For more information, see [Service Limits](https://docs.aws.amazon.com/app-mesh/latest/userguide/service-quotas.html) in the App Mesh User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Listener

- Kind: structure
- An object that represents a listener for a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portMapping` | [PortMapping](shapes-1.md#portmapping) | yes |  | The port mapping information for the listener. |
| `tls` | [ListenerTls](shapes-1.md#listenertls) | no |  | A reference to an object that represents the Transport Layer Security (TLS) properties for a listener. |
| `healthCheck` | [HealthCheckPolicy](shapes-1.md#healthcheckpolicy) | no |  | The health check information for the listener. |
| `timeout` | [ListenerTimeout](shapes-1.md#listenertimeout) | no |  | An object that represents timeouts for different protocols. |
| `outlierDetection` | [OutlierDetection](shapes-1.md#outlierdetection) | no |  | The outlier detection information for the listener. |
| `connectionPool` | [VirtualNodeConnectionPool](shapes-1.md#virtualnodeconnectionpool) | no |  | The connection pool information for the listener. |

### ListenerTimeout

- Kind: union
- An object that represents timeouts for different protocols.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tcp` | [TcpTimeout](shapes-1.md#tcptimeout) | no |  | An object that represents types of timeouts. |
| `http` | [HttpTimeout](shapes-1.md#httptimeout) | no |  | An object that represents types of timeouts. |
| `http2` | [HttpTimeout](shapes-1.md#httptimeout) | no |  | An object that represents types of timeouts. |
| `grpc` | [GrpcTimeout](shapes-1.md#grpctimeout) | no |  | An object that represents types of timeouts. |

### ListenerTls

- Kind: structure
- An object that represents the Transport Layer Security (TLS) properties for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | string | yes |  | Specify one of the following modes.<br>- STRICT – Listener only accepts connections with TLS enabled.<br>- PERMISSIVE – Listener accepts connections with or without TLS enabled.<br>- DISABLED – Listener only accepts connections without TLS. |
| `certificate` | [ListenerTlsCertificate](shapes-1.md#listenertlscertificate) | yes |  | A reference to an object that represents a listener's Transport Layer Security (TLS) certificate. |
| `validation` | [ListenerTlsValidationContext](shapes-1.md#listenertlsvalidationcontext) | no |  | A reference to an object that represents a listener's Transport Layer Security (TLS) validation context. |

### ListenerTlsAcmCertificate

- Kind: structure
- An object that represents an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | yes |  | The Amazon Resource Name (ARN) for the certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html#virtual-node-tls-prerequisites). |

### ListenerTlsCertificate

- Kind: union
- An object that represents a listener's Transport Layer Security (TLS) certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acm` | [ListenerTlsAcmCertificate](shapes-1.md#listenertlsacmcertificate) | no |  | A reference to an object that represents an Certificate Manager certificate. |
| `file` | [ListenerTlsFileCertificate](shapes-1.md#listenertlsfilecertificate) | no |  | A reference to an object that represents a local file certificate. |
| `sds` | [ListenerTlsSdsCertificate](shapes-1.md#listenertlssdscertificate) | no |  | A reference to an object that represents a listener's Secret Discovery Service certificate. |

### ListenerTlsFileCertificate

- Kind: structure
- An object that represents a local file certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html#virtual-node-tls-prerequisites).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateChain` | string | yes | length 1..255 | The certificate chain for the certificate. |
| `privateKey` | string | yes | length 1..255 | The private key for a certificate stored on the file system of the virtual node that the proxy is running on. |

### ListenerTlsSdsCertificate

- Kind: structure
- An object that represents the listener's Secret Discovery Service certificate. The proxy must be configured with a local SDS provider via a Unix Domain Socket. See App Mesh [TLS documentation](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html) for more info.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretName` | string | yes |  | A reference to an object that represents the name of the secret requested from the Secret Discovery Service provider representing Transport Layer Security (TLS) materials like a certificate or certificate chain. |

### ListenerTlsValidationContext

- Kind: structure
- An object that represents a listener's Transport Layer Security (TLS) validation context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trust` | [ListenerTlsValidationContextTrust](shapes-1.md#listenertlsvalidationcontexttrust) | yes |  | A reference to where to retrieve the trust chain when validating a peer’s Transport Layer Security (TLS) certificate. |
| `subjectAlternativeNames` | [SubjectAlternativeNames](shapes-1.md#subjectalternativenames) | no |  | A reference to an object that represents the SANs for a listener's Transport Layer Security (TLS) validation context. |

### ListenerTlsValidationContextTrust

- Kind: union
- An object that represents a listener's Transport Layer Security (TLS) validation context trust.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [TlsValidationContextFileTrust](shapes-1.md#tlsvalidationcontextfiletrust) | no |  | An object that represents a Transport Layer Security (TLS) validation context trust for a local file. |
| `sds` | [TlsValidationContextSdsTrust](shapes-1.md#tlsvalidationcontextsdstrust) | no |  | A reference to an object that represents a listener's Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### Logging

- Kind: structure
- An object that represents the logging information for a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessLog` | [AccessLog](shapes-1.md#accesslog) | no |  | The access log configuration for a virtual node. |

### LoggingFormat

- Kind: union
- An object that represents the format for the logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..1000 |  |
| `json` | list<[JsonFormatRef](shapes-1.md#jsonformatref)> | no |  |  |

### MatchRange

- Kind: structure
- An object that represents the range of values to match on. The first character of the range is included in the range, though the last character is not. For example, if the range specified were 1-100, only values 1-99 would be matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | long | yes |  | The start of the range. |
| `end` | long | yes |  | The end of the range. |

### MeshData

- Kind: structure
- An object that represents a service mesh returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh. |
| `spec` | [MeshSpec](shapes-1.md#meshspec) | yes |  | The associated specification for the service mesh. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  | The associated metadata for the service mesh. |
| `status` | [MeshStatus](shapes-1.md#meshstatus) | yes |  | The status of the service mesh. |

### MeshRef

- Kind: structure
- An object that represents a service mesh returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) of the service mesh. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### MeshServiceDiscovery

- Kind: structure
- An object that represents the service discovery information for a service mesh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipPreference` | string | no |  | The IP version to use to control traffic within the mesh. |

### MeshSpec

- Kind: structure
- An object that represents the specification of a service mesh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `egressFilter` | [EgressFilter](shapes-1.md#egressfilter) | no |  | The egress filter rules for the service mesh. |
| `serviceDiscovery` | [MeshServiceDiscovery](shapes-1.md#meshservicediscovery) | no |  |  |

### MeshStatus

- Kind: structure
- An object that represents the status of a service mesh.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | The current mesh status. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist. Check your request syntax and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OutlierDetection

- Kind: structure
- An object that represents the outlier detection for a virtual node's listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxServerErrors` | long | yes | range 1.. | Number of consecutive `5xx` errors required for ejection. |
| `interval` | [Duration](shapes-1.md#duration) | yes |  | The time interval between ejection sweep analysis. |
| `baseEjectionDuration` | [Duration](shapes-1.md#duration) | yes |  | The base amount of time for which a host is ejected. |
| `maxEjectionPercent` | integer | yes | range 0..100 | Maximum percentage of hosts in load balancing pool for upstream service that can be ejected. Will eject at least one host regardless of the value. |

### PortMapping

- Kind: structure
- An object that represents a port mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | yes | range 1..65535 | The port used for the port mapping. |
| `protocol` | string | yes |  | The protocol used for the port mapping. Specify one protocol. |

### QueryParameterMatch

- Kind: structure
- An object representing the query parameter to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no |  | The exact query parameter to match on. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- You can't delete the specified resource because it's in use or required by another resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceMetadata

- Kind: structure
- An object that represents metadata for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the resource. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `uid` | string | yes |  | The unique identifier for the resource. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |

### RouteRef

- Kind: structure
- An object that represents a route returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the route resides in. |
| `virtualRouterName` | string | yes | length 1..255 | The virtual router that the route is associated with. |
| `routeName` | string | yes | length 1..255 | The name of the route. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the route. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### RouteStatus

- Kind: structure
- An object that represents the current status of a route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status for the route. |

### ServiceDiscovery

- Kind: union
- An object that represents the service discovery information for a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dns` | [DnsServiceDiscovery](shapes-1.md#dnsservicediscovery) | no |  | Specifies the DNS information for the virtual node. |
| `awsCloudMap` | [AwsCloudMapServiceDiscovery](shapes-1.md#awscloudmapservicediscovery) | no |  | Specifies any Cloud Map information for the virtual node. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request has failed due to a temporary failure of the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SubjectAlternativeNameMatchers

- Kind: structure
- An object that represents the methods by which a subject alternative name on a peer Transport Layer Security (TLS) certificate can be matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | list<string> | yes |  | The values sent must match the specified values exactly. |

### SubjectAlternativeNames

- Kind: structure
- An object that represents the subject alternative names secured by the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | [SubjectAlternativeNameMatchers](shapes-1.md#subjectalternativenamematchers) | yes |  | An object that represents the criteria for determining a SANs match. |

### TagRef

- Kind: structure
- Optional metadata that you apply to a resource to assist with categorization and organization. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | One part of a key-value pair that make up a tag. A `key` is a general label that acts like a category for more specific tag values. |
| `value` | string | yes | length 0..256 | The optional part of a key-value pair that make up a tag. A `value` acts as a descriptor within a tag category (key). |

### TcpRouteMatch

- Kind: structure
- An object representing the TCP route to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no | range 1..65535 | The port number to match on. |

### TcpTimeout

- Kind: structure
- An object that represents types of timeouts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idle` | [Duration](shapes-1.md#duration) | no |  | An object that represents an idle timeout. An idle timeout bounds the amount of time that a connection may be idle. The default value is none. |

### TlsValidationContext

- Kind: structure
- An object that represents how the proxy will validate its peer during Transport Layer Security (TLS) negotiation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trust` | [TlsValidationContextTrust](shapes-1.md#tlsvalidationcontexttrust) | yes |  | A reference to where to retrieve the trust chain when validating a peer’s Transport Layer Security (TLS) certificate. |
| `subjectAlternativeNames` | [SubjectAlternativeNames](shapes-1.md#subjectalternativenames) | no |  | A reference to an object that represents the SANs for a Transport Layer Security (TLS) validation context. If you don't specify SANs on the terminating mesh endpoint, the Envoy proxy for that node doesn't verify the SAN on a peer client certificate. If you don't specify SANs on the originating mesh endpoint, the SAN on the certificate provided by the terminating endpoint must match the mesh endpoint service discovery configuration. Since SPIRE vended certificates have a SPIFFE ID as a name, you must set the SAN since the name doesn't match the service discovery name. |

### TlsValidationContextAcmTrust

- Kind: structure
- An object that represents a Transport Layer Security (TLS) validation context trust for an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateAuthorityArns` | list<string> | yes | length 1..3 | One or more ACM Amazon Resource Name (ARN)s. |

### TlsValidationContextFileTrust

- Kind: structure
- An object that represents a Transport Layer Security (TLS) validation context trust for a local file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateChain` | string | yes | length 1..255 | The certificate trust chain for a certificate stored on the file system of the virtual node that the proxy is running on. |

### TlsValidationContextSdsTrust

- Kind: structure
- An object that represents a Transport Layer Security (TLS) Secret Discovery Service validation context trust. The proxy must be configured with a local SDS provider via a Unix Domain Socket. See App Mesh [TLS documentation](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html) for more info.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretName` | string | yes |  | A reference to an object that represents the name of the secret for a Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### TlsValidationContextTrust

- Kind: union
- An object that represents a Transport Layer Security (TLS) validation context trust.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acm` | [TlsValidationContextAcmTrust](shapes-1.md#tlsvalidationcontextacmtrust) | no |  | A reference to an object that represents a Transport Layer Security (TLS) validation context trust for an Certificate Manager certificate. |
| `file` | [TlsValidationContextFileTrust](shapes-1.md#tlsvalidationcontextfiletrust) | no |  | An object that represents a Transport Layer Security (TLS) validation context trust for a local file. |
| `sds` | [TlsValidationContextSdsTrust](shapes-1.md#tlsvalidationcontextsdstrust) | no |  | A reference to an object that represents a Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The maximum request rate permitted by the App Mesh APIs has been exceeded for your account. For best results, use an increasing or variable sleep interval between requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request exceeds the maximum allowed number of tags allowed per resource. The current limit is 50 user tags per resource. You must reduce the number of tags in the request. None of the tags in this request were applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VirtualGatewayAccessLog

- Kind: union
- The access log configuration for a virtual gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [VirtualGatewayFileAccessLog](shapes-1.md#virtualgatewayfileaccesslog) | no |  | The file object to send virtual gateway access logs to. |

### VirtualGatewayBackendDefaults

- Kind: structure
- An object that represents the default properties for a backend.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientPolicy` | [VirtualGatewayClientPolicy](shapes-1.md#virtualgatewayclientpolicy) | no |  | A reference to an object that represents a client policy. |

### VirtualGatewayClientPolicy

- Kind: structure
- An object that represents a client policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tls` | [VirtualGatewayClientPolicyTls](shapes-1.md#virtualgatewayclientpolicytls) | no |  | A reference to an object that represents a Transport Layer Security (TLS) client policy. |

### VirtualGatewayClientPolicyTls

- Kind: structure
- An object that represents a Transport Layer Security (TLS) client policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enforce` | boolean | no |  | Whether the policy is enforced. The default is `True`, if a value isn't specified. |
| `ports` | list<integer> | no |  | One or more ports that the policy is enforced for. |
| `certificate` | [VirtualGatewayClientTlsCertificate](shapes-1.md#virtualgatewayclienttlscertificate) | no |  | A reference to an object that represents a virtual gateway's client's Transport Layer Security (TLS) certificate. |
| `validation` | [VirtualGatewayTlsValidationContext](shapes-1.md#virtualgatewaytlsvalidationcontext) | yes |  | A reference to an object that represents a Transport Layer Security (TLS) validation context. |

### VirtualGatewayClientTlsCertificate

- Kind: union
- An object that represents the virtual gateway's client's Transport Layer Security (TLS) certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [VirtualGatewayListenerTlsFileCertificate](shapes-1.md#virtualgatewaylistenertlsfilecertificate) | no |  | An object that represents a local file certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html). |
| `sds` | [VirtualGatewayListenerTlsSdsCertificate](shapes-1.md#virtualgatewaylistenertlssdscertificate) | no |  | A reference to an object that represents a virtual gateway's client's Secret Discovery Service certificate. |

### VirtualGatewayConnectionPool

- Kind: union
- An object that represents the type of virtual gateway connection pool.<br>Only one protocol is used at a time and should be the same protocol as the one chosen under port mapping.<br>If not present the default value for `maxPendingRequests` is `2147483647`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `http` | [VirtualGatewayHttpConnectionPool](shapes-1.md#virtualgatewayhttpconnectionpool) | no |  | An object that represents a type of connection pool. |
| `http2` | [VirtualGatewayHttp2ConnectionPool](shapes-1.md#virtualgatewayhttp2connectionpool) | no |  | An object that represents a type of connection pool. |
| `grpc` | [VirtualGatewayGrpcConnectionPool](shapes-1.md#virtualgatewaygrpcconnectionpool) | no |  | An object that represents a type of connection pool. |

### VirtualGatewayData

- Kind: structure
- An object that represents a virtual gateway returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual gateway resides in. |
| `virtualGatewayName` | string | yes | length 1..255 | The name of the virtual gateway. |
| `spec` | [VirtualGatewaySpec](shapes-1.md#virtualgatewayspec) | yes |  | The specifications of the virtual gateway. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  |  |
| `status` | [VirtualGatewayStatus](shapes-1.md#virtualgatewaystatus) | yes |  | The current status of the virtual gateway. |

### VirtualGatewayFileAccessLog

- Kind: structure
- An object that represents an access log file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..255 | The file path to write access logs to. You can use `/dev/stdout` to send access logs to standard out and configure your Envoy container to use a log driver, such as `awslogs`, to export the access logs to a log storage service such as Amazon CloudWatch Logs. You can also specify a path in the Envoy container's file system to write the files to disk. |
| `format` | [LoggingFormat](shapes-1.md#loggingformat) | no |  | The specified format for the virtual gateway access logs. It can be either `json_format` or `text_format`. |

### VirtualGatewayGrpcConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRequests` | integer | yes | range 1.. | Maximum number of inflight requests Envoy can concurrently support across hosts in upstream cluster. |

### VirtualGatewayHealthCheckPolicy

- Kind: structure
- An object that represents the health check policy for a virtual gateway's listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMillis` | long | yes | range 2000..60000 | The amount of time to wait when receiving a response from the health check, in milliseconds. |
| `intervalMillis` | long | yes | range 5000..300000 | The time period in milliseconds between each health check execution. |
| `protocol` | string | yes |  | The protocol for the health check request. If you specify `grpc`, then your service must conform to the [GRPC Health Checking Protocol](https://github.com/grpc/grpc/blob/master/doc/health-checking.md). |
| `port` | integer | no | range 1..65535 | The destination port for the health check request. This port must match the port defined in the PortMapping for the listener. |
| `path` | string | no |  | The destination path for the health check request. This value is only used if the specified protocol is HTTP or HTTP/2. For any other protocol, this value is ignored. |
| `healthyThreshold` | integer | yes | range 2..10 | The number of consecutive successful health checks that must occur before declaring the listener healthy. |
| `unhealthyThreshold` | integer | yes | range 2..10 | The number of consecutive failed health checks that must occur before declaring a virtual gateway unhealthy. |

### VirtualGatewayHttp2ConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRequests` | integer | yes | range 1.. | Maximum number of inflight requests Envoy can concurrently support across hosts in upstream cluster. |

### VirtualGatewayHttpConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxConnections` | integer | yes | range 1.. | Maximum number of outbound TCP connections Envoy can establish concurrently with all hosts in upstream cluster. |
| `maxPendingRequests` | integer | no | range 1.. | Number of overflowing requests after `max_connections` Envoy will queue to upstream cluster. |

### VirtualGatewayListener

- Kind: structure
- An object that represents a listener for a virtual gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthCheck` | [VirtualGatewayHealthCheckPolicy](shapes-1.md#virtualgatewayhealthcheckpolicy) | no |  | The health check information for the listener. |
| `portMapping` | [VirtualGatewayPortMapping](shapes-1.md#virtualgatewayportmapping) | yes |  | The port mapping information for the listener. |
| `tls` | [VirtualGatewayListenerTls](shapes-1.md#virtualgatewaylistenertls) | no |  | A reference to an object that represents the Transport Layer Security (TLS) properties for the listener. |
| `connectionPool` | [VirtualGatewayConnectionPool](shapes-1.md#virtualgatewayconnectionpool) | no |  | The connection pool information for the virtual gateway listener. |

### VirtualGatewayListenerTls

- Kind: structure
- An object that represents the Transport Layer Security (TLS) properties for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mode` | string | yes |  | Specify one of the following modes.<br>- STRICT – Listener only accepts connections with TLS enabled.<br>- PERMISSIVE – Listener accepts connections with or without TLS enabled.<br>- DISABLED – Listener only accepts connections without TLS. |
| `validation` | [VirtualGatewayListenerTlsValidationContext](shapes-1.md#virtualgatewaylistenertlsvalidationcontext) | no |  | A reference to an object that represents a virtual gateway's listener's Transport Layer Security (TLS) validation context. |
| `certificate` | [VirtualGatewayListenerTlsCertificate](shapes-1.md#virtualgatewaylistenertlscertificate) | yes |  | An object that represents a Transport Layer Security (TLS) certificate. |

### VirtualGatewayListenerTlsAcmCertificate

- Kind: structure
- An object that represents an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | yes |  | The Amazon Resource Name (ARN) for the certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html#virtual-node-tls-prerequisites). |

### VirtualGatewayListenerTlsCertificate

- Kind: union
- An object that represents a listener's Transport Layer Security (TLS) certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acm` | [VirtualGatewayListenerTlsAcmCertificate](shapes-1.md#virtualgatewaylistenertlsacmcertificate) | no |  | A reference to an object that represents an Certificate Manager certificate. |
| `file` | [VirtualGatewayListenerTlsFileCertificate](shapes-1.md#virtualgatewaylistenertlsfilecertificate) | no |  | A reference to an object that represents a local file certificate. |
| `sds` | [VirtualGatewayListenerTlsSdsCertificate](shapes-1.md#virtualgatewaylistenertlssdscertificate) | no |  | A reference to an object that represents a virtual gateway's listener's Secret Discovery Service certificate. |

### VirtualGatewayListenerTlsFileCertificate

- Kind: structure
- An object that represents a local file certificate. The certificate must meet specific requirements and you must have proxy authorization enabled. For more information, see [Transport Layer Security (TLS)](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html#virtual-node-tls-prerequisites).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateChain` | string | yes | length 1..255 | The certificate chain for the certificate. |
| `privateKey` | string | yes | length 1..255 | The private key for a certificate stored on the file system of the mesh endpoint that the proxy is running on. |

### VirtualGatewayListenerTlsSdsCertificate

- Kind: structure
- An object that represents the virtual gateway's listener's Secret Discovery Service certificate.The proxy must be configured with a local SDS provider via a Unix Domain Socket. See App Mesh[TLS documentation](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html) for more info.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretName` | string | yes |  | A reference to an object that represents the name of the secret secret requested from the Secret Discovery Service provider representing Transport Layer Security (TLS) materials like a certificate or certificate chain. |

### VirtualGatewayListenerTlsValidationContext

- Kind: structure
- An object that represents a virtual gateway's listener's Transport Layer Security (TLS) validation context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trust` | [VirtualGatewayListenerTlsValidationContextTrust](shapes-1.md#virtualgatewaylistenertlsvalidationcontexttrust) | yes |  | A reference to where to retrieve the trust chain when validating a peer’s Transport Layer Security (TLS) certificate. |
| `subjectAlternativeNames` | [SubjectAlternativeNames](shapes-1.md#subjectalternativenames) | no |  | A reference to an object that represents the SANs for a virtual gateway listener's Transport Layer Security (TLS) validation context. |

### VirtualGatewayListenerTlsValidationContextTrust

- Kind: union
- An object that represents a virtual gateway's listener's Transport Layer Security (TLS) validation context trust.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `file` | [VirtualGatewayTlsValidationContextFileTrust](shapes-1.md#virtualgatewaytlsvalidationcontextfiletrust) | no |  | An object that represents a Transport Layer Security (TLS) validation context trust for a local file. |
| `sds` | [VirtualGatewayTlsValidationContextSdsTrust](shapes-1.md#virtualgatewaytlsvalidationcontextsdstrust) | no |  | A reference to an object that represents a virtual gateway's listener's Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### VirtualGatewayLogging

- Kind: structure
- An object that represents logging information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessLog` | [VirtualGatewayAccessLog](shapes-1.md#virtualgatewayaccesslog) | no |  | The access log configuration. |

### VirtualGatewayPortMapping

- Kind: structure
- An object that represents a port mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | yes | range 1..65535 | The port used for the port mapping. Specify one protocol. |
| `protocol` | string | yes |  | The protocol used for the port mapping. |

### VirtualGatewayRef

- Kind: structure
- An object that represents a virtual gateway returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the resource resides in. |
| `virtualGatewayName` | string | yes | length 1..255 | The name of the resource. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the resource. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### VirtualGatewaySpec

- Kind: structure
- An object that represents the specification of a service mesh resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `backendDefaults` | [VirtualGatewayBackendDefaults](shapes-1.md#virtualgatewaybackenddefaults) | no |  | A reference to an object that represents the defaults for backends. |
| `listeners` | list<[VirtualGatewayListener](shapes-1.md#virtualgatewaylistener)> | yes |  | The listeners that the mesh endpoint is expected to receive inbound traffic from. You can specify one listener. |
| `logging` | [VirtualGatewayLogging](shapes-1.md#virtualgatewaylogging) | no |  |  |

### VirtualGatewayStatus

- Kind: structure
- An object that represents the status of the mesh resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status. |

### VirtualGatewayTlsValidationContext

- Kind: structure
- An object that represents a Transport Layer Security (TLS) validation context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trust` | [VirtualGatewayTlsValidationContextTrust](shapes-1.md#virtualgatewaytlsvalidationcontexttrust) | yes |  | A reference to where to retrieve the trust chain when validating a peer’s Transport Layer Security (TLS) certificate. |
| `subjectAlternativeNames` | [SubjectAlternativeNames](shapes-1.md#subjectalternativenames) | no |  | A reference to an object that represents the SANs for a virtual gateway's listener's Transport Layer Security (TLS) validation context. |

### VirtualGatewayTlsValidationContextAcmTrust

- Kind: structure
- An object that represents a Transport Layer Security (TLS) validation context trust for an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateAuthorityArns` | list<string> | yes | length 1..3 | One or more ACM Amazon Resource Name (ARN)s. |

### VirtualGatewayTlsValidationContextFileTrust

- Kind: structure
- An object that represents a Transport Layer Security (TLS) validation context trust for a local file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateChain` | string | yes | length 1..255 | The certificate trust chain for a certificate stored on the file system of the virtual node that the proxy is running on. |

### VirtualGatewayTlsValidationContextSdsTrust

- Kind: structure
- An object that represents a virtual gateway's listener's Transport Layer Security (TLS) Secret Discovery Service validation context trust. The proxy must be configured with a local SDS provider via a Unix Domain Socket. See App Mesh [TLS documentation](https://docs.aws.amazon.com/app-mesh/latest/userguide/tls.html) for more info.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretName` | string | yes |  | A reference to an object that represents the name of the secret for a virtual gateway's Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### VirtualGatewayTlsValidationContextTrust

- Kind: union
- An object that represents a Transport Layer Security (TLS) validation context trust.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acm` | [VirtualGatewayTlsValidationContextAcmTrust](shapes-1.md#virtualgatewaytlsvalidationcontextacmtrust) | no |  | A reference to an object that represents a Transport Layer Security (TLS) validation context trust for an Certificate Manager certificate. |
| `file` | [VirtualGatewayTlsValidationContextFileTrust](shapes-1.md#virtualgatewaytlsvalidationcontextfiletrust) | no |  | An object that represents a Transport Layer Security (TLS) validation context trust for a local file. |
| `sds` | [VirtualGatewayTlsValidationContextSdsTrust](shapes-1.md#virtualgatewaytlsvalidationcontextsdstrust) | no |  | A reference to an object that represents a virtual gateway's Transport Layer Security (TLS) Secret Discovery Service validation context trust. |

### VirtualNodeConnectionPool

- Kind: union
- An object that represents the type of virtual node connection pool.<br>Only one protocol is used at a time and should be the same protocol as the one chosen under port mapping.<br>If not present the default value for `maxPendingRequests` is `2147483647`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tcp` | [VirtualNodeTcpConnectionPool](shapes-1.md#virtualnodetcpconnectionpool) | no |  | An object that represents a type of connection pool. |
| `http` | [VirtualNodeHttpConnectionPool](shapes-1.md#virtualnodehttpconnectionpool) | no |  | An object that represents a type of connection pool. |
| `http2` | [VirtualNodeHttp2ConnectionPool](shapes-1.md#virtualnodehttp2connectionpool) | no |  | An object that represents a type of connection pool. |
| `grpc` | [VirtualNodeGrpcConnectionPool](shapes-1.md#virtualnodegrpcconnectionpool) | no |  | An object that represents a type of connection pool. |

### VirtualNodeGrpcConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRequests` | integer | yes | range 1.. | Maximum number of inflight requests Envoy can concurrently support across hosts in upstream cluster. |

### VirtualNodeHttp2ConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRequests` | integer | yes | range 1.. | Maximum number of inflight requests Envoy can concurrently support across hosts in upstream cluster. |

### VirtualNodeHttpConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxConnections` | integer | yes | range 1.. | Maximum number of outbound TCP connections Envoy can establish concurrently with all hosts in upstream cluster. |
| `maxPendingRequests` | integer | no | range 1.. | Number of overflowing requests after `max_connections` Envoy will queue to upstream cluster. |

### VirtualNodeRef

- Kind: structure
- An object that represents a virtual node returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual node resides in. |
| `virtualNodeName` | string | yes | length 1..255 | The name of the virtual node. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the virtual node. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### VirtualNodeServiceProvider

- Kind: structure
- An object that represents a virtual node service provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualNodeName` | string | yes | length 1..255 | The name of the virtual node that is acting as a service provider. |

### VirtualNodeStatus

- Kind: structure
- An object that represents the current status of the virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status of the virtual node. |

### VirtualNodeTcpConnectionPool

- Kind: structure
- An object that represents a type of connection pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxConnections` | integer | yes | range 1.. | Maximum number of outbound TCP connections Envoy can establish concurrently with all hosts in upstream cluster. |

### VirtualRouterData

- Kind: structure
- An object that represents a virtual router returned by a describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual router resides in. |
| `virtualRouterName` | string | yes | length 1..255 | The name of the virtual router. |
| `spec` | [VirtualRouterSpec](shapes-1.md#virtualrouterspec) | yes |  | The specifications of the virtual router. |
| `metadata` | [ResourceMetadata](shapes-1.md#resourcemetadata) | yes |  | The associated metadata for the virtual router. |
| `status` | [VirtualRouterStatus](shapes-1.md#virtualrouterstatus) | yes |  | The current status of the virtual router. |

### VirtualRouterListener

- Kind: structure
- An object that represents a virtual router listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portMapping` | [PortMapping](shapes-1.md#portmapping) | yes |  |  |

### VirtualRouterRef

- Kind: structure
- An object that represents a virtual router returned by a list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `meshName` | string | yes | length 1..255 | The name of the service mesh that the virtual router resides in. |
| `virtualRouterName` | string | yes | length 1..255 | The name of the virtual router. |
| `meshOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `resourceOwner` | string | yes | length 12..12 | The Amazon Web Services IAM account ID of the resource owner. If the account ID is not your own, then it's the ID of the mesh owner or of another account that the mesh is shared with. For more information about mesh sharing, see [Working with shared meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html). |
| `arn` | string | yes |  | The full Amazon Resource Name (ARN) for the virtual router. |
| `version` | long | yes |  | The version of the resource. Resources are created at version 1, and this version is incremented each time that they're updated. |
| `createdAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was created. |
| `lastUpdatedAt` | timestamp | yes |  | The Unix epoch timestamp in seconds for when the resource was last updated. |

### VirtualRouterServiceProvider

- Kind: structure
- An object that represents a virtual node service provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualRouterName` | string | yes | length 1..255 | The name of the virtual router that is acting as a service provider. |

### VirtualRouterSpec

- Kind: structure
- An object that represents the specification of a virtual router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listeners` | list<[VirtualRouterListener](shapes-1.md#virtualrouterlistener)> | no |  | The listeners that the virtual router is expected to receive inbound traffic from. You can specify one listener. |

### VirtualRouterStatus

- Kind: structure
- An object that represents the status of a virtual router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The current status of the virtual router. |

### VirtualServiceBackend

- Kind: structure
- An object that represents a virtual service backend for a virtual node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `virtualServiceName` | string | yes |  | The name of the virtual service that is acting as a virtual node backend. |
| `clientPolicy` | [ClientPolicy](shapes-1.md#clientpolicy) | no |  | A reference to an object that represents the client policy for a backend. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/app-mesh/service/2019-01-25/app-mesh-2019-01-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
