---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json
---

# AWS Cloud Map data types (servicediscovery)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `servicediscovery`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json#L5200-L5210 (shape `ServiceTypeOption`, lines 5200-5210 of the model file, verbatim):

```json
    "com.amazonaws.servicediscovery#ServiceTypeOption": {
      "type": "enum",
      "members": {
        "HTTP": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "HTTP"
          }
        }
      }
    },
```

## Options / Props

### CustomHealthNotFound

- Kind: structure (error, client, HTTP 404)
- The health check for the instance that's specified by `ServiceId` and `InstanceId` isn't a custom health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CustomHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |

### DnsConfig

- Kind: structure
- A complex type that contains information about the Amazon Route 53 DNS records that you want Cloud Map to create when you register an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NamespaceId` | string | no | length 0..64; deprecated: Top level attribute in request should be used to reference namespace-id | Use NamespaceId in [Service](https://docs.aws.amazon.com/cloud-map/latest/api/API_Service.html) instead.<br>The ID of the namespace to use for DNS configuration. |
| `RoutingPolicy` | [RoutingPolicy](shapes-1.md#routingpolicy) | no |  | The routing policy that you want to apply to all Route 53 DNS records that Cloud Map creates when you register an instance and specify this service.<br>Note:<br>If you want to use this service to register instances that create alias records, specify `WEIGHTED` for the routing policy.<br>You can specify the following values:<br>MULTIVALUE<br>If you define a health check for the service and the health check is healthy, Route 53 returns the applicable value for up to eight instances.<br>For example, suppose that the service includes configurations for one `A` record and a health check. You use the service to register 10 instances. Route 53 responds to DNS queries with IP addresses for up to eight healthy instances. If fewer than eight instances are healthy, Route 53 responds to every DNS query with the IP addresses for all of the healthy instances.<br>If you don't define a health check for the service, Route 53 assumes that all instances are healthy and returns the values for up to eight instances.<br>For more information about the multivalue routing policy, see [Multivalue Answer Routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html#routing-policy-multivalue) in the Route 53 Developer Guide.<br>WEIGHTED<br>Route 53 returns the applicable value from one randomly selected instance from among the instances that you registered using the same service. Currently, all records have the same weight, so you can't route more or less traffic to any instances.<br>For example, suppose that the service includes configurations for one `A` record and a health check. You use the service to register 10 instances. Route 53 responds to DNS queries with the IP address for one randomly selected instance from among the healthy instances. If no instances are healthy, Route 53 responds to DNS queries as if all of the instances were healthy.<br>If you don't define a health check for the service, Route 53 assumes that all instances are healthy and returns the applicable value for one randomly selected instance.<br>For more information about the weighted routing policy, see [Weighted Routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html#routing-policy-weighted) in the Route 53 Developer Guide. |
| `DnsRecords` | list<[DnsRecord](shapes-1.md#dnsrecord)> | yes |  | An array that contains one `DnsRecord` object for each Route 53 DNS record that you want Cloud Map to create when you register an instance.<br>Important:<br>The record type of a service specified in a `DnsRecord` object can't be updated. To change a record type, you need to delete the service and recreate it with a new `DnsConfig`. |

### DnsConfigChange

- Kind: structure
- A complex type that contains information about changes to the Route 53 DNS records that Cloud Map creates when you register an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsRecords` | list<[DnsRecord](shapes-1.md#dnsrecord)> | yes |  | An array that contains one `DnsRecord` object for each Route 53 record that you want Cloud Map to create when you register an instance. |

### DnsProperties

- Kind: structure
- A complex type that contains the ID for the Route 53 hosted zone that Cloud Map creates when you create a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneId` | string | no | length 0..64 | The ID for the Route 53 hosted zone that Cloud Map creates when you create a namespace. |
| `SOA` | [SOA](shapes-1.md#soa) | no |  | Start of Authority (SOA) record for the hosted zone. |

### DnsRecord

- Kind: structure
- A complex type that contains information about the Route 53 DNS records that you want Cloud Map to create when you register an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RecordType](shapes-1.md#recordtype) | yes |  | The type of the resource, which indicates the type of value that Route 53 returns in response to DNS queries. You can specify values for `Type` in the following combinations:<br>- `A`<br>- `AAAA`<br>- `A` and `AAAA`<br>- `SRV`<br>- `CNAME`<br>If you want Cloud Map to create a Route 53 alias record when you register an instance, specify `A` or `AAAA` for `Type`.<br>You specify other settings, such as the IP address for `A` and `AAAA` records, when you register an instance. For more information, see [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html).<br>The following values are supported:<br>A<br>Route 53 returns the IP address of the resource in IPv4 format, such as 192.0.2.44.<br>AAAA<br>Route 53 returns the IP address of the resource in IPv6 format, such as 2001:0db8:85a3:0000:0000:abcd:0001:2345.<br>CNAME<br>Route 53 returns the domain name of the resource, such as www.example.com. Note the following:<br>- You specify the domain name that you want to route traffic to when you register an instance. For more information, see [Attributes](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html#cloudmap-RegisterInstance-request-Attributes) in the topic [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html).<br>- You must specify `WEIGHTED` for the value of `RoutingPolicy`.<br>- You can't specify both `CNAME` for `Type` and settings for `HealthCheckConfig`. If you do, the request will fail with an `InvalidInput` error.<br>SRV<br>Route 53 returns the value for an `SRV` record. The value for an `SRV` record uses the following values:<br>`priority weight port service-hostname`<br>Note the following about the values:<br>- The values of `priority` and `weight` are both set to `1` and can't be changed.<br>- The value of `port` comes from the value that you specify for the `AWS_INSTANCE_PORT` attribute when you submit a [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html) request.<br>- The value of `service-hostname` is a concatenation of the following values:<br>- The value that you specify for `InstanceId` when you register an instance.<br>- The name of the service.<br>- The name of the namespace.<br>For example, if the value of `InstanceId` is `test`, the name of the service is `backend`, and the name of the namespace is `example.com`, the value of `service-hostname` is the following:<br>`test.backend.example.com`<br>If you specify settings for an `SRV` record, note the following:<br>- If you specify values for `AWS_INSTANCE_IPV4`, `AWS_INSTANCE_IPV6`, or both in the `RegisterInstance` request, Cloud Map automatically creates `A` and/or `AAAA` records that have the same name as the value of `service-hostname` in the `SRV` record. You can ignore these records.<br>- If you're using a system that requires a specific `SRV` format, such as HAProxy, see the [Name](https://docs.aws.amazon.com/cloud-map/latest/api/API_CreateService.html#cloudmap-CreateService-request-Name) element in the documentation about `CreateService` for information about how to specify the correct name format. |
| `TTL` | long | yes | range 0..2147483647 | The amount of time, in seconds, that you want DNS resolvers to cache the settings for this record.<br>Note:<br>Alias records don't include a TTL because Route 53 uses the TTL for the Amazon Web Services resource that an alias record routes traffic to. If you include the `AWS_ALIAS_DNS_NAME` attribute when you submit a [RegisterInstance](https://docs.aws.amazon.com/cloud-map/latest/api/API_RegisterInstance.html) request, the `TTL` value is ignored. Always specify a TTL for the service; you can use a service to register instances that create either alias or non-alias records. |

### DuplicateRequest

- Kind: structure (error, client, HTTP 409)
- The operation is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `DuplicateOperationId` | string | no | length 0..255 | The ID of the operation that's already in progress. |

### FilterCondition

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `IN` |  |
| `BETWEEN` |  |
| `BEGINS_WITH` |  |

### HealthCheckConfig

- Kind: structure
- Public DNS and HTTP namespaces only. A complex type that contains settings for an optional health check. If you specify settings for a health check, Cloud Map associates the health check with the records that you specify in `DnsConfig`.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both.<br>Health checks are basic Route 53 health checks that monitor an Amazon Web Services endpoint. For information about pricing for health checks, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/).<br>Note the following about configuring health checks.<br>A and AAAA records<br>If `DnsConfig` includes configurations for both `A` and `AAAA` records, Cloud Map creates a health check that uses the IPv4 address to check the health of the resource. If the endpoint tthat's specified by the IPv4 address is unhealthy, Route 53 considers both the `A` and `AAAA` records to be unhealthy.<br>CNAME records<br>You can't specify settings for `HealthCheckConfig` when the `DNSConfig` includes `CNAME` for the value of `Type`. If you do, the `CreateService` request will fail with an `InvalidInput` error.<br>Request interval<br>A Route 53 health checker in each health-checking Amazon Web Services Region sends a health check request to an endpoint every 30 seconds. On average, your endpoint receives a health check request about every two seconds. However, health checkers don't coordinate with one another. Therefore, you might sometimes see several requests in one second that's followed by a few seconds with no health checks at all.<br>Health checking regions<br>Health checkers perform checks from all Route 53 health-checking Regions. For a list of the current Regions, see [Regions](https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-Regions).<br>Alias records<br>When you register an instance, if you include the `AWS_ALIAS_DNS_NAME` attribute, Cloud Map creates a Route 53 alias record. Note the following:<br>- Route 53 automatically sets `EvaluateTargetHealth` to true for alias records. When `EvaluateTargetHealth` is true, the alias record inherits the health of the referenced Amazon Web Services resource. such as an ELB load balancer. For more information, see [EvaluateTargetHealth](https://docs.aws.amazon.com/Route53/latest/APIReference/API_AliasTarget.html#Route53-Type-AliasTarget-EvaluateTargetHealth).<br>- If you include `HealthCheckConfig` and then use the service to register an instance that creates an alias record, Route 53 doesn't create the health check.<br>Charges for health checks<br>Health checks are basic Route 53 health checks that monitor an Amazon Web Services endpoint. For information about pricing for health checks, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [HealthCheckType](shapes-1.md#healthchecktype) | yes |  | The type of health check that you want to create, which indicates how Route 53 determines whether an endpoint is healthy.<br>Important:<br>You can't change the value of `Type` after you create a health check.<br>You can create the following types of health checks:<br>- HTTP: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an HTTP request and waits for an HTTP status code of 200 or greater and less than 400.<br>- HTTPS: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an HTTPS request and waits for an HTTP status code of 200 or greater and less than 400.<br>Important:<br>If you specify HTTPS for the value of `Type`, the endpoint must support TLS v1.0 or later.<br>- TCP: Route 53 tries to establish a TCP connection.<br>If you specify `TCP` for `Type`, don't specify a value for `ResourcePath`.<br>For more information, see [How Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html) in the Route 53 Developer Guide. |
| `ResourcePath` | string | no | length 0..255 | The path that you want Route 53 to request when performing health checks. The path can be any value that your endpoint returns an HTTP status code of a 2xx or 3xx format for when the endpoint is healthy. An example file is `/docs/route53-health-check.html`. Route 53 automatically adds the DNS name for the service. If you don't specify a value for `ResourcePath`, the default value is `/`.<br>If you specify `TCP` for `Type`, you must not specify a value for `ResourcePath`. |
| `FailureThreshold` | integer | no | range 1..10 | The number of consecutive health checks that an endpoint must pass or fail for Route 53 to change the current status of the endpoint from unhealthy to healthy or the other way around. For more information, see [How Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html) in the Route 53 Developer Guide. |

### HealthCheckCustomConfig

- Kind: structure
- A complex type that contains information about an optional custom health check. A custom health check, which requires that you use a third-party health checker to evaluate the health of your resources, is useful in the following circumstances:<br>- You can't use a health check that's defined by `HealthCheckConfig` because the resource isn't available over the internet. For example, you can use a custom health check when the instance is in an Amazon VPC. (To check the health of resources in a VPC, the health checker must also be in the VPC.)<br>- You want to use a third-party health checker regardless of where your resources are located.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both.<br>To change the status of a custom health check, submit an `UpdateInstanceCustomHealthStatus` request. Cloud Map doesn't monitor the status of the resource, it just keeps a record of the status specified in the most recent `UpdateInstanceCustomHealthStatus` request.<br>Here's how custom health checks work:<br>- You create a service.<br>- You register an instance.<br>- You configure a third-party health checker to monitor the resource that's associated with the new instance.<br>Note:<br>Cloud Map doesn't check the health of the resource directly.<br>- The third-party health-checker determines that the resource is unhealthy and notifies your application.<br>- Your application submits an `UpdateInstanceCustomHealthStatus` request.<br>- Cloud Map waits for 30 seconds.<br>- If another `UpdateInstanceCustomHealthStatus` request doesn't arrive during that time to change the status back to healthy, Cloud Map stops routing traffic to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureThreshold` | integer | no | range 1..10; deprecated: Configurable FailureThreshold of HealthCheckCustomConfig is deprecated.  It will always have value 1. | Important:<br>This parameter is no longer supported and is always set to 1. Cloud Map waits for approximately 30 seconds after receiving an `UpdateInstanceCustomHealthStatus` request before changing the status of the service instance.<br>The number of 30-second intervals that you want Cloud Map to wait after receiving an `UpdateInstanceCustomHealthStatus` request before it changes the health status of a service instance.<br>Sending a second or subsequent `UpdateInstanceCustomHealthStatus` request with the same value before 30 seconds has passed doesn't accelerate the change. Cloud Map still waits `30` seconds after the first request to make the change. |

### HealthCheckType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |
| `TCP` |  |

### HealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |
| `UNKNOWN` |  |

### HealthStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |
| `ALL` |  |
| `HEALTHY_OR_ELSE_ALL` |  |

### HttpInstanceSummary

- Kind: structure
- In a response to a [DiscoverInstances](https://docs.aws.amazon.com/cloud-map/latest/api/API_DiscoverInstances.html) request, `HttpInstanceSummary` contains information about one instance that matches the values that you specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | length 0..64 | The ID of an instance that matches the values that you specified in the request. |
| `NamespaceName` | string | no | length 0..1024; pattern `^(?!arn:)[!-~]{1,1024}$` | The `HttpName` name of the namespace. It's found in the `HttpProperties` member of the `Properties` member of the namespace. |
| `ServiceName` | string | no | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name of the service that you specified when you registered the instance. |
| `HealthStatus` | [HealthStatus](shapes-1.md#healthstatus) | no |  | If you configured health checking in the service, the current health status of the service instance. |
| `Attributes` | map<string, string> | no |  | If you included any attributes when you registered the instance, the values of those attributes. |

### HttpNamespaceChange

- Kind: structure
- Updated properties for the HTTP namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes | length 0..1024 | An updated description for the HTTP namespace. |

### HttpProperties

- Kind: structure
- A complex type that contains the name of an HTTP namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpName` | string | no | length 0..1024; pattern `^[!-~]{1,1024}$` | The name of an HTTP namespace. |

### Instance

- Kind: structure
- A complex type that contains information about an instance that Cloud Map creates when you submit a `RegisterInstance` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..64 | An identifier that you want to associate with the instance. Note the following:<br>- If the service that's specified by `ServiceId` includes settings for an `SRV` record, the value of `InstanceId` is automatically included as part of the value for the `SRV` record. For more information, see [DnsRecord > Type](https://docs.aws.amazon.com/cloud-map/latest/api/API_DnsRecord.html#cloudmap-Type-DnsRecord-Type).<br>- You can use this value to update an existing instance.<br>- To register a new instance, you must specify a value that's unique among instances that you register by using the same service.<br>- If you specify an existing `InstanceId` and `ServiceId`, Cloud Map updates the existing DNS records. If there's also an existing health check, Cloud Map deletes the old health check and creates a new one.<br>Note:<br>The health check isn't deleted immediately, so it will still appear for a while if you submit a `ListHealthChecks` request, for example. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed `RegisterInstance` requests to be retried without the risk of executing the operation twice. You must use a unique `CreatorRequestId` string every time you submit a `RegisterInstance` request if you're registering additional instances for the same namespace and service. `CreatorRequestId` can be any unique string (for example, a date/time stamp). |
| `Attributes` | map<string, string> | no |  | A string map that contains the following information for the service that you specify in `ServiceId`:<br>- The attributes that apply to the records that are defined in the service.<br>- For each attribute, the applicable value.<br>Note:<br>Do not include sensitive information in the attributes if the namespace is discoverable by public DNS queries.<br>Supported attribute keys include the following:<br>AWS_ALIAS_DNS_NAME<br>If you want Cloud Map to create a Route 53 alias record that routes traffic to an Elastic Load Balancing load balancer, specify the DNS name that's associated with the load balancer. For information about how to get the DNS name, see [AliasTarget->DNSName](https://docs.aws.amazon.com/Route53/latest/APIReference/API_AliasTarget.html#Route53-Type-AliasTarget-DNSName) in the Route 53 API Reference.<br>Note the following:<br>- The configuration for the service that's specified by `ServiceId` must include settings for an `A` record, an `AAAA` record, or both.<br>- In the service that's specified by `ServiceId`, the value of `RoutingPolicy` must be `WEIGHTED`.<br>- If the service that's specified by `ServiceId` includes `HealthCheckConfig` settings, Cloud Map creates the health check, but it won't associate the health check with the alias record.<br>- Auto naming currently doesn't support creating alias records that route traffic to Amazon Web Services resources other than ELB load balancers.<br>- If you specify a value for `AWS_ALIAS_DNS_NAME`, don't specify values for any of the `AWS_INSTANCE` attributes.<br>AWS_EC2_INSTANCE_ID<br>HTTP namespaces only. The Amazon EC2 instance ID for the instance. The `AWS_INSTANCE_IPV4` attribute contains the primary private IPv4 address.<br>AWS_INIT_HEALTH_STATUS<br>If the service configuration includes `HealthCheckCustomConfig`, you can optionally use `AWS_INIT_HEALTH_STATUS` to specify the initial status of the custom health check, `HEALTHY` or `UNHEALTHY`. If you don't specify a value for `AWS_INIT_HEALTH_STATUS`, the initial status is `HEALTHY`.<br>AWS_INSTANCE_CNAME<br>If the service configuration includes a `CNAME` record, the domain name that you want Route 53 to return in response to DNS queries (for example, `example.com`).<br>This value is required if the service specified by `ServiceId` includes settings for an `CNAME` record.<br>AWS_INSTANCE_IPV4<br>If the service configuration includes an `A` record, the IPv4 address that you want Route 53 to return in response to DNS queries (for example, `192.0.2.44`).<br>This value is required if the service specified by `ServiceId` includes settings for an `A` record. If the service includes settings for an `SRV` record, you must specify a value for `AWS_INSTANCE_IPV4`, `AWS_INSTANCE_IPV6`, or both.<br>AWS_INSTANCE_IPV6<br>If the service configuration includes an `AAAA` record, the IPv6 address that you want Route 53 to return in response to DNS queries (for example, `2001:0db8:85a3:0000:0000:abcd:0001:2345`).<br>This value is required if the service specified by `ServiceId` includes settings for an `AAAA` record. If the service includes settings for an `SRV` record, you must specify a value for `AWS_INSTANCE_IPV4`, `AWS_INSTANCE_IPV6`, or both.<br>AWS_INSTANCE_PORT<br>If the service includes an `SRV` record, the value that you want Route 53 to return for the port.<br>If the service includes `HealthCheckConfig`, the port on the endpoint that you want Route 53 to send requests to.<br>This value is required if you specified settings for an `SRV` record or a Route 53 health check when you created the service. |
| `CreatedByAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that registered the instance. If this isn't your account ID, it's the ID of the account that shared the namespace with your account or the ID of another account with which the namespace has been shared. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

### InstanceNotFound

- Kind: structure (error, client, HTTP 404)
- No instance exists with the specified ID, or the instance was recently registered, and information about the instance hasn't propagated yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InstanceSummary

- Kind: structure
- A complex type that contains information about the instances that you registered by using a specified service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..64 | The ID for an instance that you created by using a specified service. |
| `Attributes` | map<string, string> | no |  | A string map that contains the following information:<br>- The attributes that are associated with the instance.<br>- For each attribute, the applicable value.<br>Supported attribute keys include the following:<br>AWS_ALIAS_DNS_NAME<br>For an alias record that routes traffic to an Elastic Load Balancing load balancer, the DNS name that's associated with the load balancer.<br>AWS_EC2_INSTANCE_ID (HTTP namespaces only)<br>The Amazon EC2 instance ID for the instance. When the `AWS_EC2_INSTANCE_ID` attribute is specified, then the `AWS_INSTANCE_IPV4` attribute contains the primary private IPv4 address.<br>AWS_INIT_HEALTH_STATUS<br>If the service configuration includes `HealthCheckCustomConfig`, you can optionally use `AWS_INIT_HEALTH_STATUS` to specify the initial status of the custom health check, `HEALTHY` or `UNHEALTHY`. If you don't specify a value for `AWS_INIT_HEALTH_STATUS`, the initial status is `HEALTHY`.<br>AWS_INSTANCE_CNAME<br>For a `CNAME` record, the domain name that Route 53 returns in response to DNS queries (for example, `example.com`).<br>AWS_INSTANCE_IPV4<br>For an `A` record, the IPv4 address that Route 53 returns in response to DNS queries (for example, `192.0.2.44`).<br>AWS_INSTANCE_IPV6<br>For an `AAAA` record, the IPv6 address that Route 53 returns in response to DNS queries (for example, `2001:0db8:85a3:0000:0000:abcd:0001:2345`).<br>AWS_INSTANCE_PORT<br>For an `SRV` record, the value that Route 53 returns for the port. In addition, if the service includes `HealthCheckConfig`, the port on the endpoint that Route 53 sends requests to. |
| `CreatedByAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that registered the instance. If this isn't your account ID, it's the ID of the account that shared the namespace with your account or the ID of another account with which the namespace has been shared. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

### InvalidInput

- Kind: structure (error, client, HTTP 400)
- One or more specified values aren't valid. For example, a required value might be missing, a numeric value might be outside the allowed range, or a string value might exceed length constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Namespace

- Kind: structure
- A complex type that contains information about a specified namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..64 | The ID of a namespace. |
| `Arn` | string | no | length 0..255 | The Amazon Resource Name (ARN) that Cloud Map assigns to the namespace when you create it. |
| `ResourceOwner` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the namespace. If this isn't your account ID, it's the ID of the account that shared the namespace with your account. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Name` | string | no | length 0..1024; pattern `^[!-~]{1,1024}$` | The name of the namespace, such as `example.com`. |
| `Type` | [NamespaceType](shapes-1.md#namespacetype) | no |  | The type of the namespace. The methods for discovering instances depends on the value that you specify:<br>HTTP<br>Instances can be discovered only programmatically, using the Cloud Map `DiscoverInstances` API.<br>DNS_PUBLIC<br>Instances can be discovered using public DNS queries and using the `DiscoverInstances` API.<br>DNS_PRIVATE<br>Instances can be discovered using DNS queries in VPCs and using the `DiscoverInstances` API. |
| `Description` | string | no | length 0..1024 | The description that you specify for the namespace when you create it. |
| `ServiceCount` | integer | no |  | The number of services that are associated with the namespace. |
| `Properties` | [NamespaceProperties](shapes-1.md#namespaceproperties) | no |  | A complex type that contains information that's specific to the type of the namespace. |
| `CreateDate` | timestamp | no |  | The date that the namespace was created, in Unix date/time format and Coordinated Universal Time (UTC). The value of `CreateDate` is accurate to milliseconds. For example, the value `1516925490.087` represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running an operation twice. |

### NamespaceAlreadyExists

- Kind: structure (error, client, HTTP 400)
- The namespace that you're trying to create already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `CreatorRequestId` | string | no | length 0..64 | The `CreatorRequestId` that was used to create the namespace. |
| `NamespaceId` | string | no | length 0..64 | The ID of the existing namespace. |

### NamespaceFilter

- Kind: structure
- A complex type that identifies the namespaces that you want to list. You can choose to list public or private namespaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [NamespaceFilterName](shapes-1.md#namespacefiltername) | yes |  | Specify the namespaces that you want to get using one of the following.<br>- `TYPE`: Gets the namespaces of the specified type.<br>- `NAME`: Gets the namespaces with the specified name.<br>- `HTTP_NAME`: Gets the namespaces with the specified HTTP name.<br>- `RESOURCE_OWNER`: Gets the namespaces created by your Amazon Web Services account or by other accounts. This can be used to filter for shared namespaces. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Values` | list<string> | yes |  | Specify the values that are applicable to the value that you specify for `Name`.<br>- `TYPE`: Specify `HTTP`, `DNS_PUBLIC`, or `DNS_PRIVATE`.<br>- `NAME`: Specify the name of the namespace, which is found in `Namespace.Name`.<br>- `HTTP_NAME`: Specify the HTTP name of the namespace, which is found in `Namespace.Properties.HttpProperties.HttpName`.<br>- `RESOURCE_OWNER`: Specify one of `SELF` or `OTHER_ACCOUNTS`. `SELF` can be used to filter namespaces created by you and `OTHER_ACCOUNTS` can be used to filter namespaces shared with you that were created by other accounts. |
| `Condition` | [FilterCondition](shapes-1.md#filtercondition) | no |  | Specify the operator that you want to use to determine whether a namespace matches the specified value. Valid values for `Condition` are one of the following.<br>- `EQ`: When you specify `EQ` for `Condition`, you can specify only one value. `EQ` is supported for `TYPE`, `NAME`, `RESOURCE_OWNER` and `HTTP_NAME`. `EQ` is the default condition and can be omitted.<br>- `BEGINS_WITH`: When you specify `BEGINS_WITH` for `Condition`, you can specify only one value. `BEGINS_WITH` is supported for `TYPE`, `NAME`, and `HTTP_NAME`. |

### NamespaceFilterName

- Kind: enum

| Value | Description |
|---|---|
| `TYPE` |  |
| `NAME` |  |
| `HTTP_NAME` |  |
| `RESOURCE_OWNER` |  |

### NamespaceNotFound

- Kind: structure (error, client, HTTP 404)
- No namespace exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NamespaceProperties

- Kind: structure
- A complex type that contains information that's specific to the namespace type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsProperties` | [DnsProperties](shapes-1.md#dnsproperties) | no |  | A complex type that contains the ID for the Route 53 hosted zone that Cloud Map creates when you create a namespace. |
| `HttpProperties` | [HttpProperties](shapes-1.md#httpproperties) | no |  | A complex type that contains the name of an HTTP namespace. |

### NamespaceSummary

- Kind: structure
- A complex type that contains information about a namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..64 | The ID of the namespace. |
| `Arn` | string | no | length 0..255 | The Amazon Resource Name (ARN) that Cloud Map assigns to the namespace when you create it. |
| `ResourceOwner` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the namespace. If this isn't your account ID, it's the ID of the account that shared the namespace with your account. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Name` | string | no | length 0..1024; pattern `^[!-~]{1,1024}$` | The name of the namespace. When you create a namespace, Cloud Map automatically creates a Route 53 hosted zone that has the same name as the namespace. |
| `Type` | [NamespaceType](shapes-1.md#namespacetype) | no |  | The type of the namespace, either public or private. |
| `Description` | string | no | length 0..1024 | A description for the namespace. |
| `ServiceCount` | integer | no |  | The number of services that were created using the namespace. |
| `Properties` | [NamespaceProperties](shapes-1.md#namespaceproperties) | no |  | The properties of the namespace. |
| `CreateDate` | timestamp | no |  | The date and time that the namespace was created. |

### NamespaceType

- Kind: enum

| Value | Description |
|---|---|
| `DNS_PUBLIC` |  |
| `DNS_PRIVATE` |  |
| `HTTP` |  |

### Operation

- Kind: structure
- A complex type that contains information about a specified operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..255 | The ID of the operation that you want to get information about. |
| `OwnerAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that owns the namespace associated with the operation. |
| `Type` | [OperationType](shapes-1.md#operationtype) | no |  | The name of the operation that's associated with the specified ID. |
| `Status` | [OperationStatus](shapes-1.md#operationstatus) | no |  | The status of the operation. Values include the following:<br>SUBMITTED<br>This is the initial state that occurs immediately after you submit a request.<br>PENDING<br>Cloud Map is performing the operation.<br>SUCCESS<br>The operation succeeded.<br>FAIL<br>The operation failed. For the failure reason, see `ErrorMessage`. |
| `ErrorMessage` | string | no |  | If the value of `Status` is `FAIL`, the reason that the operation failed. |
| `ErrorCode` | string | no |  | The code associated with `ErrorMessage`. Values for `ErrorCode` include the following:<br>- `ACCESS_DENIED`<br>- `CANNOT_CREATE_HOSTED_ZONE`<br>- `EXPIRED_TOKEN`<br>- `HOSTED_ZONE_NOT_FOUND`<br>- `INTERNAL_FAILURE`<br>- `INVALID_CHANGE_BATCH`<br>- `THROTTLED_REQUEST` |
| `CreateDate` | timestamp | no |  | The date and time that the request was submitted, in Unix date/time format and Coordinated Universal Time (UTC). The value of `CreateDate` is accurate to milliseconds. For example, the value `1516925490.087` represents Friday, January 26, 2018 12:11:30.087 AM. |
| `UpdateDate` | timestamp | no |  | The date and time that the value of `Status` changed to the current value, in Unix date/time format and Coordinated Universal Time (UTC). The value of `UpdateDate` is accurate to milliseconds. For example, the value `1516925490.087` represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Targets` | map<[OperationTargetType](shapes-1.md#operationtargettype), string> | no |  | The name of the target entity that's associated with the operation:<br>NAMESPACE<br>The namespace ID is returned in the `ResourceId` property.<br>SERVICE<br>The service ID is returned in the `ResourceId` property.<br>INSTANCE<br>The instance ID is returned in the `ResourceId` property. |

### OperationFilter

- Kind: structure
- A complex type that lets you select the operations that you want to list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OperationFilterName](shapes-1.md#operationfiltername) | yes |  | Specify the operations that you want to get:<br>- NAMESPACE_ID: Gets operations related to specified namespaces.<br>- SERVICE_ID: Gets operations related to specified services.<br>- STATUS: Gets operations based on the status of the operations: `SUBMITTED`, `PENDING`, `SUCCEED`, or `FAIL`.<br>- TYPE: Gets specified types of operation.<br>- UPDATE_DATE: Gets operations that changed status during a specified date/time range. |
| `Values` | list<string> | yes |  | Specify values that are applicable to the value that you specify for `Name`:<br>- NAMESPACE_ID: Specify one namespace ID.<br>- SERVICE_ID: Specify one service ID.<br>- STATUS: Specify one or more statuses: `SUBMITTED`, `PENDING`, `SUCCEED`, or `FAIL`.<br>- TYPE: Specify one or more of the following types: `CREATE_NAMESPACE`, `DELETE_NAMESPACE`, `UPDATE_SERVICE`, `REGISTER_INSTANCE`, or `DEREGISTER_INSTANCE`.<br>- UPDATE_DATE: Specify a start date and an end date in Unix date/time format and Coordinated Universal Time (UTC). The start date must be the first value. |
| `Condition` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The operator that you want to use to determine whether an operation matches the specified value. Valid values for condition include:<br>- `EQ`: When you specify `EQ` for the condition, you can specify only one value. `EQ` is supported for `NAMESPACE_ID`, `SERVICE_ID`, `STATUS`, and `TYPE`. `EQ` is the default condition and can be omitted.<br>- `IN`: When you specify `IN` for the condition, you can specify a list of one or more values. `IN` is supported for `STATUS` and `TYPE`. An operation must match one of the specified values to be returned in the response.<br>- `BETWEEN`: Specify a start date and an end date in Unix date/time format and Coordinated Universal Time (UTC). The start date must be the first value. `BETWEEN` is supported for `UPDATE_DATE`. |

### OperationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `NAMESPACE_ID` |  |
| `SERVICE_ID` |  |
| `STATUS` |  |
| `TYPE` |  |
| `UPDATE_DATE` |  |

### OperationNotFound

- Kind: structure (error, client, HTTP 404)
- No operation exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `PENDING` |  |
| `SUCCESS` |  |
| `FAIL` |  |

### OperationSummary

- Kind: structure
- A complex type that contains information about an operation that matches the criteria that you specified in a [ListOperations](https://docs.aws.amazon.com/cloud-map/latest/api/API_ListOperations.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..255 | The ID for an operation. |
| `Status` | [OperationStatus](shapes-1.md#operationstatus) | no |  | The status of the operation. Values include the following:<br>- SUBMITTED: This is the initial state immediately after you submit a request.<br>- PENDING: Cloud Map is performing the operation.<br>- SUCCESS: The operation succeeded.<br>- FAIL: The operation failed. For the failure reason, see `ErrorMessage`. |

### OperationTargetType

- Kind: enum

| Value | Description |
|---|---|
| `NAMESPACE` |  |
| `SERVICE` |  |
| `INSTANCE` |  |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_NAMESPACE` |  |
| `DELETE_NAMESPACE` |  |
| `UPDATE_NAMESPACE` |  |
| `UPDATE_SERVICE` |  |
| `REGISTER_INSTANCE` |  |
| `DEREGISTER_INSTANCE` |  |

### PrivateDnsNamespaceChange

- Kind: structure
- Updated properties for the private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | An updated description for the private DNS namespace. |
| `Properties` | [PrivateDnsNamespacePropertiesChange](shapes-1.md#privatednsnamespacepropertieschange) | no |  | Properties to be updated in the private DNS namespace. |

### PrivateDnsNamespaceProperties

- Kind: structure
- DNS properties for the private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsProperties` | [PrivateDnsPropertiesMutable](shapes-1.md#privatednspropertiesmutable) | yes |  | DNS properties for the private DNS namespace. |

### PrivateDnsNamespacePropertiesChange

- Kind: structure
- Updated properties for the private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsProperties` | [PrivateDnsPropertiesMutableChange](shapes-1.md#privatednspropertiesmutablechange) | yes |  | Updated DNS properties for the private DNS namespace. |

### PrivateDnsPropertiesMutable

- Kind: structure
- DNS properties for the private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SOA` | [SOA](shapes-1.md#soa) | yes |  | Fields for the Start of Authority (SOA) record for the hosted zone for the private DNS namespace. |

### PrivateDnsPropertiesMutableChange

- Kind: structure
- Updated DNS properties for the private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SOA` | [SOAChange](shapes-1.md#soachange) | yes |  | Updated fields for the Start of Authority (SOA) record for the hosted zone for the private DNS namespace. |

### PublicDnsNamespaceChange

- Kind: structure
- Updated properties for the public DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | An updated description for the public DNS namespace. |
| `Properties` | [PublicDnsNamespacePropertiesChange](shapes-1.md#publicdnsnamespacepropertieschange) | no |  | Properties to be updated in the public DNS namespace. |

### PublicDnsNamespaceProperties

- Kind: structure
- DNS properties for the public DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsProperties` | [PublicDnsPropertiesMutable](shapes-1.md#publicdnspropertiesmutable) | yes |  | DNS properties for the public DNS namespace. |

### PublicDnsNamespacePropertiesChange

- Kind: structure
- Updated properties for the public DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsProperties` | [PublicDnsPropertiesMutableChange](shapes-1.md#publicdnspropertiesmutablechange) | yes |  | Updated DNS properties for the hosted zone for the public DNS namespace. |

### PublicDnsPropertiesMutable

- Kind: structure
- DNS properties for the public DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SOA` | [SOA](shapes-1.md#soa) | yes |  | Start of Authority (SOA) record for the hosted zone for the public DNS namespace. |

### PublicDnsPropertiesMutableChange

- Kind: structure
- Updated DNS properties for the public DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SOA` | [SOAChange](shapes-1.md#soachange) | yes |  | Updated fields for the Start of Authority (SOA) record for the hosted zone for the public DNS namespace. |

### RecordType

- Kind: enum

| Value | Description |
|---|---|
| `SRV` |  |
| `A` |  |
| `AAAA` |  |
| `CNAME` |  |

### RequestLimitExceeded

- Kind: structure (error, client, HTTP 429)
- The operation can't be completed because you've reached the quota for the number of requests. For more information, see [Cloud Map API request throttling quota](https://docs.aws.amazon.com/cloud-map/latest/dg/throttling.html) in the Cloud Map Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceInUse

- Kind: structure (error, client, HTTP 409)
- The specified resource can't be deleted because it contains other resources. For example, you can't delete a service that contains any instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceLimitExceeded

- Kind: structure (error, client, HTTP 400)
- The resource can't be created because you've reached the quota on the number of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation can't be completed because the resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RoutingPolicy

- Kind: enum

| Value | Description |
|---|---|
| `MULTIVALUE` |  |
| `WEIGHTED` |  |

### SOA

- Kind: structure
- Start of Authority (SOA) properties for a public or private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TTL` | long | yes | range 0..2147483647 | The time to live (TTL) for purposes of negative caching. |

### SOAChange

- Kind: structure
- Updated Start of Authority (SOA) properties for a public or private DNS namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TTL` | long | yes | range 0..2147483647 | The updated time to live (TTL) for purposes of negative caching. |

### Service

- Kind: structure
- A complex type that contains information about the specified service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..64 | The ID that Cloud Map assigned to the service when you created it. |
| `Arn` | string | no | length 0..255 | The Amazon Resource Name (ARN) that Cloud Map assigns to the service when you create it. |
| `ResourceOwner` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the namespace with which the service is associated. If this isn't your account ID, it is the ID of the account that shared the namespace with your account. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Name` | string | no | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name of the service. |
| `NamespaceId` | string | no | length 0..64 | The ID of the namespace that was used to create the service. |
| `Description` | string | no | length 0..1024 | The description of the service. |
| `InstanceCount` | integer | no |  | The number of instances that are currently associated with the service. Instances that were previously associated with the service but that are deleted aren't included in the count. The count might not reflect pending registrations and deregistrations. |
| `DnsConfig` | [DnsConfig](shapes-1.md#dnsconfig) | no |  | A complex type that contains information about the Route 53 DNS records that you want Cloud Map to create when you register an instance.<br>Important:<br>The record types of a service can only be changed by deleting the service and recreating it with a new `Dnsconfig`. |
| `Type` | [ServiceType](shapes-1.md#servicetype) | no |  | Describes the systems that can be used to discover the service instances.<br>DNS_HTTP<br>The service instances can be discovered using either DNS queries or the `DiscoverInstances` API operation.<br>HTTP<br>The service instances can only be discovered using the `DiscoverInstances` API operation.<br>DNS<br>Reserved. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | no |  | Public DNS and HTTP namespaces only. A complex type that contains settings for an optional health check. If you specify settings for a health check, Cloud Map associates the health check with the records that you specify in `DnsConfig`.<br>For information about the charges for health checks, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/). |
| `HealthCheckCustomConfig` | [HealthCheckCustomConfig](shapes-1.md#healthcheckcustomconfig) | no |  | A complex type that contains information about an optional custom health check.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both. |
| `CreateDate` | timestamp | no |  | The date and time that the service was created, in Unix format and Coordinated Universal Time (UTC). The value of `CreateDate` is accurate to milliseconds. For example, the value `1516925490.087` represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatorRequestId` | string | no | length 0..64 | A unique string that identifies the request and that allows failed requests to be retried without the risk of running the operation twice. `CreatorRequestId` can be any unique string (for example, a date/timestamp). |
| `CreatedByAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the service. If this isn't your account ID, it is the ID of account of the namespace owner or of another account with which the namespace has been shared. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

### ServiceAlreadyExists

- Kind: structure (error, client, HTTP 400)
- The service can't be created because a service with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `CreatorRequestId` | string | no | length 0..64 | The `CreatorRequestId` that was used to create the service. |
| `ServiceId` | string | no | length 0..64 | The ID of the existing service. |
| `ServiceArn` | string | no | length 0..255 | The ARN of the existing service. |

### ServiceAttributes

- Kind: structure
- A complex type that contains information about attributes associated with a specific service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | no | length 0..255 | The ARN of the service that the attributes are associated with. |
| `ResourceOwner` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the namespace with which the service is associated. If this isn't your account ID, it is the ID of the account that shared the namespace with your account. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Attributes` | map<string, string> | no | length 1..30 | A string map that contains the following information for the service that you specify in `ServiceArn`:<br>- The attributes that apply to the service.<br>- For each attribute, the applicable value.<br>You can specify a total of 30 attributes. |

### ServiceAttributesLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The attribute can't be added to the service because you've exceeded the quota for the number of attributes you can add to a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceChange

- Kind: structure
- A complex type that contains changes to an existing service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description for the service. |
| `DnsConfig` | [DnsConfigChange](shapes-1.md#dnsconfigchange) | no |  | Information about the Route 53 DNS records that you want Cloud Map to create when you register an instance. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | no |  | Public DNS and HTTP namespaces only. Settings for an optional health check. If you specify settings for a health check, Cloud Map associates the health check with the records that you specify in `DnsConfig`. |

### ServiceFilter

- Kind: structure
- A complex type that lets you specify the namespaces that you want to list services for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ServiceFilterName](shapes-1.md#servicefiltername) | yes |  | Specify the services that you want to get using one of the following.<br>- `NAMESPACE_ID`: Gets the services associated with the specified namespace.<br>- `RESOURCE_OWNER`: Gets the services associated with the namespaces created by your Amazon Web Services account or by other accounts. This can be used to filter for services created in a shared namespace. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Values` | list<string> | yes |  | The values that are applicable to the value that you specify for `Condition` to filter the list of services.<br>- NAMESPACE_ID: Specify one namespace ID or ARN. Specify the namespace ARN for namespaces that are shared with your Amazon Web Services account.<br>- RESOURCE_OWNER: Specify one of `SELF` or `OTHER_ACCOUNTS`. `SELF` can be used to filter services associated with namespaces created by you and `OTHER_ACCOUNTS` can be used to filter services associated with namespaces that were shared with you. |
| `Condition` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The operator that you want to use to determine whether a service is returned by `ListServices`. Valid values for `Condition` include the following:<br>- `EQ`: When you specify `EQ`, specify one value. `EQ` is the default condition and can be omitted. |

### ServiceFilterName

- Kind: enum

| Value | Description |
|---|---|
| `NAMESPACE_ID` |  |
| `RESOURCE_OWNER` |  |

### ServiceNotFound

- Kind: structure (error, client, HTTP 404)
- No service exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceSummary

- Kind: structure
- A complex type that contains information about a specified service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..64 | The ID that Cloud Map assigned to the service when you created it. |
| `Arn` | string | no | length 0..255 | The Amazon Resource Name (ARN) that Cloud Map assigns to the service when you create it. |
| `ResourceOwner` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the namespace with which the service is associated. If this isn't your account ID, it is the ID of the account that shared the namespace with your account. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |
| `Name` | string | no | pattern `^((?=^.{1,127}$)^([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9])(\.([a-zA-Z0-9_][a-zA-Z0-9-_]{0,61}[a-zA-Z0-9_]\|[a-zA-Z0-9]))*$)\|(^\.$)$` | The name of the service. |
| `Type` | [ServiceType](shapes-1.md#servicetype) | no |  | Describes the systems that can be used to discover the service instances.<br>DNS_HTTP<br>The service instances can be discovered using either DNS queries or the `DiscoverInstances` API operation.<br>HTTP<br>The service instances can only be discovered using the `DiscoverInstances` API operation.<br>DNS<br>Reserved. |
| `Description` | string | no | length 0..1024 | The description that you specify when you create the service. |
| `InstanceCount` | integer | no |  | The number of instances that are currently associated with the service. Instances that were previously associated with the service but that are deleted aren't included in the count. The count might not reflect pending registrations and deregistrations. |
| `DnsConfig` | [DnsConfig](shapes-1.md#dnsconfig) | no |  | Information about the Route 53 DNS records that you want Cloud Map to create when you register an instance. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | no |  | Public DNS and HTTP namespaces only. Settings for an optional health check. If you specify settings for a health check, Cloud Map associates the health check with the records that you specify in `DnsConfig`. |
| `HealthCheckCustomConfig` | [HealthCheckCustomConfig](shapes-1.md#healthcheckcustomconfig) | no |  | Information about an optional custom health check. A custom health check, which requires that you use a third-party health checker to evaluate the health of your resources, is useful in the following circumstances:<br>- You can't use a health check that's defined by `HealthCheckConfig` because the resource isn't available over the internet. For example, you can use a custom health check when the instance is in an Amazon VPC. (To check the health of resources in a VPC, the health checker must also be in the VPC.)<br>- You want to use a third-party health checker regardless of where your resources are located.<br>Important:<br>If you specify a health check configuration, you can specify either `HealthCheckCustomConfig` or `HealthCheckConfig` but not both. |
| `CreateDate` | timestamp | no |  | The date and time that the service was created. |
| `CreatedByAccount` | string | no | length 12..12 | The ID of the Amazon Web Services account that created the service. If this isn't your account ID, it is the account ID of the namespace owner or of another account with which the namespace has been shared. For more information about shared namespaces, see [Cross-account Cloud Map namespace sharing](https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html) in the Cloud Map Developer Guide. |

### ServiceType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `DNS_HTTP` |  |
| `DNS` |  |

### ServiceTypeOption

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |

### Tag

- Kind: structure
- A custom key-value pair that's associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key identifier, or name, of the tag. |
| `Value` | string | yes | length 0..256 | The string value that's associated with the key of the tag. You can set the value of a tag to an empty string, but you can't set the value of a tag to null. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The list of tags on the resource is over the quota. The maximum number of tags that can be applied to a resource is 50.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011 | The name of the resource. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `DnsConfig`: `NamespaceId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Top level attribute in request should be used to reference namespace-id").
- Deprecated: members of the data type `HealthCheckCustomConfig`: `FailureThreshold` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Configurable FailureThreshold of HealthCheckCustomConfig is deprecated.  It will always have value 1.").

## Related

- [README](README.md)
