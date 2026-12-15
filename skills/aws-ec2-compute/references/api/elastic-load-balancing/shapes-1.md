---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json
---

# Elastic Load Balancing data types (elastic-load-balancing)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json#L3865-L3878 (shape `Instance`, lines 3865-3878 of the model file, verbatim):

```json
    "com.amazonaws.elasticloadbalancing#Instance": {
      "type": "structure",
      "members": {
        "InstanceId": {
          "target": "com.amazonaws.elasticloadbalancing#InstanceId",
          "traits": {
            "smithy.api#documentation": "<p>The instance ID.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The ID of an EC2 instance.</p>"
      }
    },
```

## Options / Props

### AccessLog

- Kind: structure
- Information about the `AccessLog` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | Specifies whether access logs are enabled for the load balancer. |
| `S3BucketName` | string | no |  | The name of the Amazon S3 bucket where the access logs are stored. |
| `EmitInterval` | integer | no |  | The interval for publishing the access logs. You can specify an interval of either 5 minutes or 60 minutes.<br>Default: 60 minutes |
| `S3BucketPrefix` | string | no |  | The logical hierarchy you created for your Amazon S3 bucket, for example `my-bucket-prefix/prod`. If the prefix is not provided, the log is placed at the root level of the bucket. |

### AccessPointNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified load balancer does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AdditionalAttribute

- Kind: structure
- Information about additional load balancer attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..256; pattern `^[a-zA-Z0-9.]+$` | The name of the attribute.<br>The following attribute is supported.<br>- `elb.http.desyncmitigationmode` - Determines how the load balancer handles requests that might pose a security risk to your application. The possible values are `monitor`, `defensive`, and `strictest`. The default is `defensive`. |
| `Value` | string | no | length 0..256; pattern `^[a-zA-Z0-9.]+$` | This value of the attribute. |

### AppCookieStickinessPolicy

- Kind: structure
- Information about a policy for application-controlled session stickiness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no |  | The mnemonic name for the policy being created. The name must be unique within a set of policies for this load balancer. |
| `CookieName` | string | no |  | The name of the application cookie used for stickiness. |

### BackendServerDescription

- Kind: structure
- Information about the configuration of an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancePort` | integer | no | range 1..65535 | The port on which the EC2 instance is listening. |
| `PolicyNames` | list<string> | no |  | The names of the policies enabled for the EC2 instance. |

### CertificateNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified ARN does not refer to a valid SSL certificate in AWS Identity and Access Management (IAM) or AWS Certificate Manager (ACM). Note that if you recently uploaded the certificate to IAM, this error might indicate that the certificate is not fully available yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConnectionDraining

- Kind: structure
- Information about the `ConnectionDraining` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | Specifies whether connection draining is enabled for the load balancer. |
| `Timeout` | integer | no |  | The maximum time, in seconds, to keep the existing connections open before deregistering the instances. |

### ConnectionSettings

- Kind: structure
- Information about the `ConnectionSettings` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleTimeout` | integer | yes | range 1..3600 | The time, in seconds, that the connection is allowed to be idle (no data has been sent over the connection) before it is closed by the load balancer. |

### CrossZoneLoadBalancing

- Kind: structure
- Information about the `CrossZoneLoadBalancing` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes | model default `false` | Specifies whether cross-zone load balancing is enabled for the load balancer. |

### DependencyThrottleException

- Kind: structure (error, client, HTTP 400)
- A request made by Elastic Load Balancing to another service exceeds the maximum request rate permitted for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateAccessPointNameException

- Kind: structure (error, client, HTTP 400)
- The specified load balancer name already exists for this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateListenerException

- Kind: structure (error, client, HTTP 400)
- A listener already exists for the specified load balancer name and port, but with a different instance port, protocol, or SSL certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicatePolicyNameException

- Kind: structure (error, client, HTTP 400)
- A policy with the specified name already exists for this load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateTagKeysException

- Kind: structure (error, client, HTTP 400)
- A tag key was specified more than once.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### HealthCheck

- Kind: structure
- Information about a health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | string | yes |  | The instance being checked. The protocol is either TCP, HTTP, HTTPS, or SSL. The range of valid ports is one (1) through 65535.<br>TCP is the default, specified as a TCP: port pair, for example "TCP:5000". In this case, a health check simply attempts to open a TCP connection to the instance on the specified port. Failure to connect within the configured timeout is considered unhealthy.<br>SSL is also specified as SSL: port pair, for example, SSL:5000.<br>For HTTP/HTTPS, you must include a ping path in the string. HTTP is specified as a HTTP:port;/;PathToPing; grouping, for example "HTTP:80/weather/us/wa/seattle". In this case, a HTTP GET request is issued to the instance on the given port and path. Any answer other than "200 OK" within the timeout period is considered unhealthy.<br>The total length of the HTTP ping target must be 1024 16-bit Unicode characters or less. |
| `Interval` | integer | yes | range 5..300 | The approximate interval, in seconds, between health checks of an individual instance. |
| `Timeout` | integer | yes | range 2..60 | The amount of time, in seconds, during which no response means a failed health check.<br>This value must be less than the `Interval` value. |
| `UnhealthyThreshold` | integer | yes | range 2..10 | The number of consecutive health check failures required before moving the instance to the `Unhealthy` state. |
| `HealthyThreshold` | integer | yes | range 2..10 | The number of consecutive health checks successes required before moving the instance to the `Healthy` state. |

### Instance

- Kind: structure
- The ID of an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The instance ID. |

### InstanceState

- Kind: structure
- Information about the state of an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `State` | string | no |  | The current state of the instance.<br>Valid values: `InService` \| `OutOfService` \| `Unknown` |
| `ReasonCode` | string | no |  | Information about the cause of `OutOfService` instances. Specifically, whether the cause is Elastic Load Balancing or the instance.<br>Valid values: `ELB` \| `Instance` \| `N/A` |
| `Description` | string | no |  | A description of the instance state. This string can contain one or more of the following messages.<br>- `N/A`<br>- `A transient error occurred. Please try again later.`<br>- `Instance has failed at least the UnhealthyThreshold number of health checks consecutively.`<br>- `Instance has not passed the configured HealthyThreshold number of health checks consecutively.`<br>- `Instance registration is still in progress.`<br>- `Instance is in the EC2 Availability Zone for which LoadBalancer is not configured to route traffic to.`<br>- `Instance is not currently registered with the LoadBalancer.`<br>- `Instance deregistration currently in progress.`<br>- `Disable Availability Zone is currently in progress.`<br>- `Instance is in pending state.`<br>- `Instance is in stopped state.`<br>- `Instance is in terminated state.` |

### InvalidConfigurationRequestException

- Kind: structure (error, client, HTTP 409)
- The requested configuration change is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidEndPointException

- Kind: structure (error, client, HTTP 400)
- The specified endpoint is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSchemeException

- Kind: structure (error, client, HTTP 400)
- The specified value for the schema is not valid. You can only specify a scheme for load balancers in a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSecurityGroupException

- Kind: structure (error, client, HTTP 400)
- One or more of the specified security groups do not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSubnetException

- Kind: structure (error, client, HTTP 400)
- The specified VPC has no associated Internet gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LBCookieStickinessPolicy

- Kind: structure
- Information about a policy for duration-based session stickiness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no |  | The name of the policy. This name must be unique within the set of policies for this load balancer. |
| `CookieExpirationPeriod` | long | no |  | The time period, in seconds, after which the cookie should be considered stale. If this parameter is not specified, the stickiness session lasts for the duration of the browser session. |

### Limit

- Kind: structure
- Information about an Elastic Load Balancing resource limit for your AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the limit. The possible values are:<br>- classic-listeners<br>- classic-load-balancers<br>- classic-registered-instances |
| `Max` | string | no |  | The maximum value of the limit. |

### Listener

- Kind: structure
- Information about a listener.<br>For information about the protocols and the ports supported by Elastic Load Balancing, see [Listeners for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html) in the Classic Load Balancers Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | yes |  | The load balancer transport protocol to use for routing: HTTP, HTTPS, TCP, or SSL. |
| `LoadBalancerPort` | integer | yes | model default `0` | The port on which the load balancer is listening. On EC2-VPC, you can specify any port from the range 1-65535. On EC2-Classic, you can specify any port from the following list: 25, 80, 443, 465, 587, 1024-65535. |
| `InstanceProtocol` | string | no |  | The protocol to use for routing traffic to instances: HTTP, HTTPS, TCP, or SSL.<br>If the front-end protocol is TCP or SSL, the back-end protocol must be TCP or SSL. If the front-end protocol is HTTP or HTTPS, the back-end protocol must be HTTP or HTTPS.<br>If there is another listener with the same `InstancePort` whose `InstanceProtocol` is secure, (HTTPS or SSL), the listener's `InstanceProtocol` must also be secure.<br>If there is another listener with the same `InstancePort` whose `InstanceProtocol` is HTTP or TCP, the listener's `InstanceProtocol` must be HTTP or TCP. |
| `InstancePort` | integer | yes | range 1..65535 | The port on which the instance is listening. |
| `SSLCertificateId` | string | no |  | The Amazon Resource Name (ARN) of the server certificate. |

### ListenerDescription

- Kind: structure
- The policies enabled for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Listener` | [Listener](shapes-1.md#listener) | no |  | The listener. |
| `PolicyNames` | list<string> | no |  | The policies. If there are no policies enabled, the list is empty. |

### ListenerNotFoundException

- Kind: structure (error, client, HTTP 400)
- The load balancer does not have a listener configured at the specified port.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadBalancerAttributeNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified load balancer attribute does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadBalancerAttributes

- Kind: structure
- The attributes for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrossZoneLoadBalancing` | [CrossZoneLoadBalancing](shapes-1.md#crosszoneloadbalancing) | no |  | If enabled, the load balancer routes the request traffic evenly across all instances regardless of the Availability Zones.<br>For more information, see [Configure Cross-Zone Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-disable-crosszone-lb.html) in the Classic Load Balancers Guide. |
| `AccessLog` | [AccessLog](shapes-1.md#accesslog) | no |  | If enabled, the load balancer captures detailed information of all requests and delivers the information to the Amazon S3 bucket that you specify.<br>For more information, see [Enable Access Logs](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-access-logs.html) in the Classic Load Balancers Guide. |
| `ConnectionDraining` | [ConnectionDraining](shapes-1.md#connectiondraining) | no |  | If enabled, the load balancer allows existing requests to complete before the load balancer shifts traffic away from a deregistered or unhealthy instance.<br>For more information, see [Configure Connection Draining](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/config-conn-drain.html) in the Classic Load Balancers Guide. |
| `ConnectionSettings` | [ConnectionSettings](shapes-1.md#connectionsettings) | no |  | If enabled, the load balancer allows the connections to remain idle (no data is sent over the connection) for the specified duration.<br>By default, Elastic Load Balancing maintains a 60-second idle connection timeout for both front-end and back-end connections of your load balancer. For more information, see [Configure Idle Connection Timeout](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/config-idle-timeout.html) in the Classic Load Balancers Guide. |
| `AdditionalAttributes` | list<[AdditionalAttribute](shapes-1.md#additionalattribute)> | no | length 0..10 | Any additional attributes. |

### LoadBalancerDescription

- Kind: structure
- Information about a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | no |  | The name of the load balancer. |
| `DNSName` | string | no |  | The DNS name of the load balancer. |
| `CanonicalHostedZoneName` | string | no |  | The DNS name of the load balancer.<br>For more information, see [Configure a Custom Domain Name](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/using-domain-names-with-elb.html) in the Classic Load Balancers Guide. |
| `CanonicalHostedZoneNameID` | string | no |  | The ID of the Amazon Route 53 hosted zone for the load balancer. |
| `ListenerDescriptions` | list<[ListenerDescription](shapes-1.md#listenerdescription)> | no |  | The listeners for the load balancer. |
| `Policies` | [Policies](shapes-1.md#policies) | no |  | The policies defined for the load balancer. |
| `BackendServerDescriptions` | list<[BackendServerDescription](shapes-1.md#backendserverdescription)> | no |  | Information about your EC2 instances. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones for the load balancer. |
| `Subnets` | list<string> | no |  | The IDs of the subnets for the load balancer. |
| `VPCId` | string | no |  | The ID of the VPC for the load balancer. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | no |  | The IDs of the instances for the load balancer. |
| `HealthCheck` | [HealthCheck](shapes-1.md#healthcheck) | no |  | Information about the health checks conducted on the load balancer. |
| `SourceSecurityGroup` | [SourceSecurityGroup](shapes-1.md#sourcesecuritygroup) | no |  | The security group for the load balancer, which you can use as part of your inbound rules for your registered instances. To only allow traffic from load balancers, add a security group rule that specifies this source security group as the inbound source. |
| `SecurityGroups` | list<string> | no |  | The security groups for the load balancer. Valid only for load balancers in a VPC. |
| `CreatedTime` | timestamp | no |  | The date and time the load balancer was created. |
| `Scheme` | string | no |  | The type of load balancer. Valid only for load balancers in a VPC.<br>If `Scheme` is `internet-facing`, the load balancer has a public DNS name that resolves to a public IP address.<br>If `Scheme` is `internal`, the load balancer has a public DNS name that resolves to a private IP address. |

### OperationNotPermittedException

- Kind: structure (error, client, HTTP 400)
- This operation is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Policies

- Kind: structure
- The policies for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppCookieStickinessPolicies` | list<[AppCookieStickinessPolicy](shapes-1.md#appcookiestickinesspolicy)> | no |  | The stickiness policies created using CreateAppCookieStickinessPolicy. |
| `LBCookieStickinessPolicies` | list<[LBCookieStickinessPolicy](shapes-1.md#lbcookiestickinesspolicy)> | no |  | The stickiness policies created using CreateLBCookieStickinessPolicy. |
| `OtherPolicies` | list<string> | no |  | The policies other than the stickiness policies. |

### PolicyAttribute

- Kind: structure
- Information about a policy attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the attribute. |
| `AttributeValue` | string | no |  | The value of the attribute. |

### PolicyAttributeDescription

- Kind: structure
- Information about a policy attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the attribute. |
| `AttributeValue` | string | no |  | The value of the attribute. |

### PolicyAttributeTypeDescription

- Kind: structure
- Information about a policy attribute type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the attribute. |
| `AttributeType` | string | no |  | The type of the attribute. For example, `Boolean` or `Integer`. |
| `Description` | string | no |  | A description of the attribute. |
| `DefaultValue` | string | no |  | The default value of the attribute, if applicable. |
| `Cardinality` | string | no |  | The cardinality of the attribute.<br>Valid values:<br>- ONE(1) : Single value required<br>- ZERO_OR_ONE(0..1) : Up to one value is allowed<br>- ZERO_OR_MORE(0..\*) : Optional. Multiple values are allowed<br>- ONE_OR_MORE(1..\*0) : Required. Multiple values are allowed |

### PolicyDescription

- Kind: structure
- Information about a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no |  | The name of the policy. |
| `PolicyTypeName` | string | no |  | The name of the policy type. |
| `PolicyAttributeDescriptions` | list<[PolicyAttributeDescription](shapes-1.md#policyattributedescription)> | no |  | The policy attributes. |

### PolicyNotFoundException

- Kind: structure (error, client, HTTP 400)
- One or more of the specified policies do not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyTypeDescription

- Kind: structure
- Information about a policy type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyTypeName` | string | no |  | The name of the policy type. |
| `Description` | string | no |  | A description of the policy type. |
| `PolicyAttributeTypeDescriptions` | list<[PolicyAttributeTypeDescription](shapes-1.md#policyattributetypedescription)> | no |  | The description of the policy attributes associated with the policies defined by Elastic Load Balancing. |

### PolicyTypeNotFoundException

- Kind: structure (error, client, HTTP 400)
- One or more of the specified policy types do not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SourceSecurityGroup

- Kind: structure
- Information about a source security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerAlias` | string | no |  | The owner of the security group. |
| `GroupName` | string | no |  | The name of the security group. |

### SubnetNotFoundException

- Kind: structure (error, client, HTTP 400)
- One or more of the specified subnets do not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- Information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key of the tag. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

### TagDescription

- Kind: structure
- The tags associated with a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | no |  | The name of the load balancer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | The tags. |

### TagKeyOnly

- Kind: structure
- The key of a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the key. |

### TooManyAccessPointsException

- Kind: structure (error, client, HTTP 400)
- The quota for the number of load balancers has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyPoliciesException

- Kind: structure (error, client, HTTP 400)
- The quota for the number of policies for this load balancer has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The quota for the number of tags that can be assigned to a load balancer has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnsupportedProtocolException

- Kind: structure (error, client, HTTP 400)
- The specified protocol or signature version is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
