---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json
---

# Amazon VPC Lattice data types (vpc-lattice)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `vpc-lattice`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json#L8050-L8061 (shape `PayerResponsibilityScope`, lines 8050-8061 of the model file, verbatim):

```json
    "com.amazonaws.vpclattice#PayerResponsibilityScope": {
      "type": "enum",
      "members": {
        "ResourceGatewayCharges": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#documentation": "Charges for the resource gateway",
            "smithy.api#enumValue": "ResourceGatewayCharges"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The user does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccessLogSubscriptionSummary

- Kind: structure
- Summary information about an access log subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 21..21; pattern `^als-[0-9a-z]{17}$` | The ID of the access log subscription. |
| `arn` | string | yes | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the access log subscription |
| `resourceId` | string | yes | length 20..50; pattern `^((sn)\|(svc))-[0-9a-z]{17}$` | The ID of the service or service network. |
| `resourceArn` | string | yes | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service or service network. |
| `destinationArn` | string | yes | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the destination. |
| `serviceNetworkLogType` | string | no |  | Log type of the service network. |
| `createdAt` | timestamp | yes |  | The date and time that the access log subscription was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | yes |  | The date and time that the access log subscription was last updated, in ISO-8601 format. |

### ArnResource

- Kind: structure
- The Amazon Resource Name (ARN) of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9][-.a-z0-9]{0,62}:[a-z0-9][-.a-z0-9]{0,62}:([a-z0-9][-.a-z0-9]{0,62})?:\d{12}?:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the resource. |

### CidrResource

- Kind: structure
- Describes a CIDR resource, which represents a network segment as one or more CIDR ranges.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidrRanges` | list<string> | no | length 1..10 | The CIDR ranges of the network segment, for example, `10.0.0.0/16`. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The resource ID. |
| `resourceType` | string | yes |  | The resource type. |

### DnsEntry

- Kind: structure
- Describes the DNS information of a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no |  | The domain name of the service. |
| `hostedZoneId` | string | no |  | The ID of the hosted zone. |

### DnsOptions

- Kind: structure
- The DNS configuration options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateDnsPreference` | string | no |  | The preference for which private domains have a private hosted zone created for and associated with the specified VPC. Only supported when private DNS is enabled and when the VPC endpoint type is ServiceNetwork or Resource.<br>- `ALL_DOMAINS` - VPC Lattice provisions private hosted zones for all custom domain names.<br>- `VERIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone only if custom domain name has been verified by the provider.<br>- `VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS` - VPC Lattice provisions private hosted zones for all verified custom domain names and other domain names that the resource consumer specifies. The resource consumer specifies the domain names in the privateDnsSpecifiedDomains parameter.<br>- `SPECIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone for domain names specified by the resource consumer. The resource consumer specifies the domain names in the privateDnsSpecifiedDomains parameter. |
| `privateDnsSpecifiedDomains` | list<string> | no | length 1..10 | Indicates which of the private domains to create private hosted zones for and associate with the specified VPC. Only supported when private DNS is enabled and the private DNS preference is `VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS` or `SPECIFIED_DOMAINS_ONLY`. |

### DnsResource

- Kind: structure
- The DNS name of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 3..255 | The domain name of the resource. |
| `ipAddressType` | string | no |  | The type of IP address. Dualstack is currently not supported. |

### DomainVerificationSummary

- Kind: structure
- Summary information about a domain verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The ID of the domain verification. |
| `arn` | string | yes | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}$` | The Amazon Resource Name (ARN) of the domain verification. |
| `domainName` | string | yes | length 3..255 | The domain name being verified. |
| `status` | string | yes |  | The current status of the domain verification process. |
| `txtMethodConfig` | [TxtMethodConfig](shapes-1.md#txtmethodconfig) | no |  | The TXT record configuration used for domain verification. |
| `createdAt` | timestamp | yes |  | The date and time that the domain verification was created, in ISO-8601 format. |
| `lastVerifiedTime` | timestamp | no |  | The date and time that the domain was last successfully verified, in ISO-8601 format. |
| `tags` | map<string, string> | no | length ..200 | The tags associated with the domain verification. |

### FixedResponseAction

- Kind: structure
- Describes an action that returns a custom HTTP response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | integer | yes | range 100..599 | The HTTP response code. Only `404` and `500` status codes are supported. |

### ForwardAction

- Kind: structure
- Describes a forward action. You can use forward actions to route requests to one or more target groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroups` | list<[WeightedTargetGroup](shapes-1.md#weightedtargetgroup)> | yes | length 1..10 | The target groups. Traffic matching the rule is forwarded to the specified target groups. With forward actions, you can assign a weight that controls the prioritization and selection of each target group. This means that requests are distributed to individual target groups based on their weights. For example, if two target groups have the same weight, each target group receives half of the traffic.<br>The default value is 1. This means that if only one target group is provided, there is no need to set the weight; 100% of the traffic goes to that target group. |

### HeaderMatch

- Kind: structure
- Describes the constraints for a header match. Matches incoming requests with rule based on request header value before applying rule action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100 | The name of the header. |
| `match` | [HeaderMatchType](shapes-1.md#headermatchtype) | yes |  | The header match type. |
| `caseSensitive` | boolean | no |  | Indicates whether the match is case sensitive. |

### HeaderMatchType

- Kind: union
- Describes a header match type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..200 | An exact type match. |
| `prefix` | string | no | length 1..200 | A prefix type match. Matches the value with the prefix. |
| `contains` | string | no | length 1..200 | A contains type match. |

### HealthCheckConfig

- Kind: structure
- Describes the health check configuration of a target group. Health check configurations aren't used for target groups of type `LAMBDA` or `ALB`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Indicates whether health checking is enabled. |
| `protocol` | string | no |  | The protocol used when performing health checks on targets. The possible protocols are `HTTP` and `HTTPS`. The default is `HTTP`. |
| `protocolVersion` | string | no |  | The protocol version used when performing health checks on targets. The possible protocol versions are `HTTP1` and `HTTP2`. |
| `port` | integer | no | range 0..65535 | The port used when performing health checks on targets. The default setting is the port that a target receives traffic on. |
| `path` | string | no | length 0..2048; pattern `(^/[a-zA-Z0-9@:%_+.~#?&/=-]*$\|(^$))` | The destination for health checks on the targets. If the protocol version is `HTTP/1.1` or `HTTP/2`, specify a valid URI (for example, `/path?query`). The default path is `/`. Health checks are not supported if the protocol version is `gRPC`, however, you can choose `HTTP/1.1` or `HTTP/2` and specify a valid URI. |
| `healthCheckIntervalSeconds` | integer | no | range 0..300 | The approximate amount of time, in seconds, between health checks of an individual target. The range is 5–300 seconds. The default is 30 seconds. |
| `healthCheckTimeoutSeconds` | integer | no | range 0..120 | The amount of time, in seconds, to wait before reporting a target as unhealthy. The range is 1–120 seconds. The default is 5 seconds. |
| `healthyThresholdCount` | integer | no | range 0..10 | The number of consecutive successful health checks required before considering an unhealthy target healthy. The range is 2–10. The default is 5. |
| `unhealthyThresholdCount` | integer | no | range 0..10 | The number of consecutive failed health checks required before considering a target unhealthy. The range is 2–10. The default is 2. |
| `matcher` | [Matcher](shapes-1.md#matcher) | no |  | The codes to use when checking for a successful response from a target. |

### HttpMatch

- Kind: structure
- Describes criteria that can be applied to incoming requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | string | no | length ..16 | The HTTP method type. |
| `pathMatch` | [PathMatch](shapes-1.md#pathmatch) | no |  | The path match. |
| `headerMatches` | list<[HeaderMatch](shapes-1.md#headermatch)> | no | length 1..5 | The header matches. Matches incoming requests with rule based on request header value before applying rule action. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. |

### IpResource

- Kind: structure
- Describes an IP resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipAddress` | string | no | length 4..39 | The IP address of the IP resource. |

### ListenerSummary

- Kind: structure
- Summary information about a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | no | length 26..26; pattern `^listener-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | no | length 3..63; pattern `^(?!listener-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `protocol` | string | no |  | The listener protocol. |
| `port` | integer | no | range 1..65535 | The listener port. |
| `createdAt` | timestamp | no |  | The date and time that the listener was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the listener was last updated, in ISO-8601 format. |

### Matcher

- Kind: union
- Describes the codes to use when checking for a successful response from a target for health checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpCode` | string | no | length 0..2000; pattern `(^[0-9-,]+$\|(^$))` | The HTTP code to use when checking for a successful response from a target. |

### PathMatch

- Kind: structure
- Describes the conditions that can be applied when matching a path for incoming requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | [PathMatchType](shapes-1.md#pathmatchtype) | yes |  | The type of path match. |
| `caseSensitive` | boolean | no |  | Specifies whether the match is case sensitive. Defaults to `true` (case-sensitive matching). Set to `false` to match the path case-insensitively. |

### PathMatchType

- Kind: union
- Describes a path match type. Each rule can include only one of the following types of paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | no | length 1..200; pattern `^/[a-zA-Z0-9@:%_+.~#?&/=-]*$` | An exact match of the path. |
| `prefix` | string | no | length 1..200; pattern `^/[a-zA-Z0-9@:%_+.~#?&/=-]*$` | A prefix match of the path. |

### PayerResponsibilityEntry

- Kind: structure
- Specifies which account pays for a category of charges on a VPC endpoint association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scope` | [PayerResponsibilityScope](shapes-1.md#payerresponsibilityscope) | no |  | The category of charges that this entry applies to. `ResourceGatewayCharges` covers the resource gateway's data processing charge. |
| `payerResponsibilityType` | [PayerResponsibilityPayer](shapes-1.md#payerresponsibilitypayer) | no |  | The account that pays this category of charges. `VpcEndpointAccount` owns the VPC endpoint. `ResourceGatewayAccount` owns the resource gateway. |

### PayerResponsibilityPayer

- Kind: enum

| Value | Description |
|---|---|
| `VpcEndpointAccount` | The VPC endpoint account pays |
| `ResourceGatewayAccount` | The resource gateway account pays |

### PayerResponsibilityScope

- Kind: enum

| Value | Description |
|---|---|
| `ResourceGatewayCharges` | Charges for the resource gateway |

### ProtocolType

- Kind: enum

| Value | Description |
|---|---|
| `TCP` | Resource Configuration protocol type TCP |
| `TCP_UDP` | Resource Configuration protocol type TCP_UDP |

### ResourceConfigurationDefinition

- Kind: union
- Describes a resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dnsResource` | [DnsResource](shapes-1.md#dnsresource) | no |  | The DNS name of the resource. |
| `ipResource` | [IpResource](shapes-1.md#ipresource) | no |  | The IP resource. |
| `arnResource` | [ArnResource](shapes-1.md#arnresource) | no |  | The Amazon Resource Name (ARN) of the resource. |
| `cidrResource` | [CidrResource](shapes-1.md#cidrresource) | no |  | The network segment for a resource configuration of type CIDR, specified as one or more CIDR ranges (`cidrRanges`). Resources whose IP addresses fall within these ranges are reachable through a `Tunnel` VPC endpoint. |

### ResourceConfigurationSummary

- Kind: structure
- Summary information about a resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `name` | string | no | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration. |
| `resourceGatewayId` | string | no | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `resourceConfigurationGroupId` | string | no | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the group resource configuration. |
| `type` | [ResourceConfigurationType](shapes-1.md#resourceconfigurationtype) | no |  | The type of resource configuration.<br>- `SINGLE` - A single resource.<br>- `GROUP` - A group of resources. You must create a group resource configuration before you create a child resource configuration.<br>- `CHILD` - A single resource that is part of a group resource configuration.<br>- `ARN` - An Amazon Web Services resource.<br>- `CIDR` - A network segment (a range of IP addresses) accessed through a `Tunnel` VPC endpoint. |
| `status` | string | no |  | The status of the resource configuration. |
| `amazonManaged` | boolean | no |  | Indicates whether the resource configuration was created and is managed by Amazon. |
| `createdAt` | timestamp | no |  | The date and time that the resource configuration was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The most recent date and time that the resource configuration was updated, in ISO-8601 format. |
| `customDomainName` | string | no | length 3..255 | The custom domain name. |
| `domainVerificationId` | string | no | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The domain verification ID. |
| `groupDomain` | string | no | length 3..255 | (GROUP) The group domain for a group resource configuration. Any domains that you create for the child resource are subdomains of the group domain. Child resources inherit the verification status of the domain. |

### ResourceConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `GROUP` | Resource Configuration of type GROUP |
| `CHILD` | Resource Configuration of type CHILD |
| `SINGLE` | Resource Configuration of type SINGLE |
| `ARN` | Resource Configuration of type ARN |
| `CIDR` | Resource Configuration of type CIDR |

### ResourceEndpointAssociationSummary

- Kind: structure
- Summary information about a VPC endpoint association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 21..21; pattern `^rea-[0-9a-f]{17}$` | The ID of the VPC endpoint association. |
| `arn` | string | no | length 21..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceendpointassociation/rea-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the VPC endpoint association. |
| `resourceConfigurationId` | string | no | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `resourceConfigurationArn` | string | no | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration. |
| `resourceConfigurationName` | string | no | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. |
| `vpcEndpointId` | string | no | length 22..22; pattern `^vpce-[0-9a-f]{17}$` | The ID of the VPC endpoint. |
| `vpcEndpointOwner` | string | no | length 12..12; pattern `^\d{12}$` | The owner of the VPC endpoint. |
| `createdBy` | string | no | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | no |  | The date and time that the VPC endpoint association was created, in ISO-8601 format. |
| `payerResponsibility` | list<[PayerResponsibilityEntry](shapes-1.md#payerresponsibilityentry)> | no | length 1..10 | Who pays for each category of charges on the VPC endpoint association. |

### ResourceGatewaySummary

- Kind: structure
- Summary information about a resource gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `id` | string | no | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `status` | string | no |  | The name of the resource gateway. |
| `vpcIdentifier` | string | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC for the resource gateway. |
| `subnetIds` | list<string> | no |  | The IDs of the VPC subnets for the resource gateway. |
| `securityGroupIds` | list<string> | no |  | The IDs of the security groups applied to the resource gateway. |
| `ipAddressType` | string | no |  | The type of IP address used by the resource gateway. |
| `ipv4AddressesPerEni` | integer | no | range 1..62 | The number of IPv4 addresses in each ENI for the resource gateway. |
| `resourceConfigDnsResolution` | string | no |  | The DNS resolution type for resource configurations that are associated with this resource gateway. |
| `createdAt` | timestamp | no |  | The date and time that the VPC endpoint association was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The most recent date and time that the resource gateway was updated, in ISO-8601 format. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The resource ID. |
| `resourceType` | string | yes |  | The resource type. |

### RuleAction

- Kind: union
- Describes the action for a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `forward` | [ForwardAction](shapes-1.md#forwardaction) | no |  | The forward action. Traffic that matches the rule is forwarded to the specified target groups. |
| `fixedResponse` | [FixedResponseAction](shapes-1.md#fixedresponseaction) | no |  | The fixed response action. The rule returns a custom HTTP response. |

### RuleMatch

- Kind: union
- Describes a rule match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpMatch` | [HttpMatch](shapes-1.md#httpmatch) | no |  | The HTTP criteria that a rule must match. |

### RuleSummary

- Kind: structure
- Summary information about a listener rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the rule. |
| `id` | string | no | length 5..22; pattern `^rule-[0-9a-z]{17}$` | The ID of the rule. |
| `name` | string | no | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the rule. |
| `isDefault` | boolean | no |  | Indicates whether this is the default listener rule. |
| `priority` | integer | no | range 1..2000 | The priority of the rule. |
| `createdAt` | timestamp | no |  | The date and time that the listener rule was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the listener rule was last updated, in ISO-8601 format. |

### RuleUpdate

- Kind: structure
- Describes a rule update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleIdentifier` | string | yes | length 20..2048; pattern `^((rule-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$))$` | The ID or ARN of the rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | no |  | The rule match. |
| `priority` | integer | no | range 1..2000 | The rule priority. A listener can't have multiple rules with the same priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | no |  | The rule action. |

### RuleUpdateFailure

- Kind: structure
- Describes a rule update that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleIdentifier` | string | no | length 20..2048; pattern `^((rule-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$))$` | The ID or ARN of the rule. |
| `failureCode` | string | no |  | The failure code. |
| `failureMessage` | string | no |  | The failure message. |

### RuleUpdateSuccess

- Kind: structure
- Describes a successful rule update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | no | length 5..22; pattern `^rule-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | no | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `isDefault` | boolean | no |  | Indicates whether this is the default rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | no |  | The rule match. |
| `priority` | integer | no | range 1..2000 | The rule priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | no |  | The action for the rule. |

### ServiceNetworkEndpointAssociation

- Kind: structure
- Describes the association between a service network and a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcEndpointId` | string | no |  | The ID of the VPC endpoint associated with the service network. |
| `vpcId` | string | no |  | The ID of the VPC for the association. |
| `vpcEndpointOwnerId` | string | no |  | The owner of the VPC endpoint associated with the service network. |
| `id` | string | no |  | The ID of the association. |
| `state` | string | no |  | The state of the association. |
| `serviceNetworkArn` | string | no | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `createdAt` | timestamp | no |  | The date and time that the association was created, in ISO-8601 format. |

### ServiceNetworkResourceAssociationSummary

- Kind: structure
- Summary information about an association between a service network and a resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 22..22; pattern `^snra-[0-9a-f]{17}$` | The ID of the association between the service network and resource configuration. |
| `arn` | string | no | length 22..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | no |  | The status of the service network’s association with the resource configuration. If the deletion fails, try to delete again. |
| `createdBy` | string | no | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | no |  | The date and time that the association was created, in ISO-8601 format. |
| `resourceConfigurationId` | string | no | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration associated with the service network. |
| `resourceConfigurationArn` | string | no | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `resourceConfigurationName` | string | no | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration associated with the service network. |
| `serviceNetworkId` | string | no | length 3..2048 | The ID of the service network associated with the resource configuration. |
| `serviceNetworkArn` | string | no | length 10..2048 | The Amazon Resource Name (ARN) of the service network associated with the resource configuration. |
| `serviceNetworkName` | string | no | length 3..100 | The name of the service network associated with the resource configuration. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | no |  | The DNS entry for the service. |
| `privateDnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | no |  | The private DNS entry for the service. This entry includes only the domain name. |
| `isManagedAssociation` | boolean | no |  | Specifies whether the association is managed by Amazon. |
| `failureCode` | string | no |  | The failure code. |
| `privateDnsEnabled` | boolean | no |  | Indicates if private DNS is enabled for the service network resource association. |

### ServiceNetworkServiceAssociationSummary

- Kind: structure
- Summary information about an association between a service network and a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID of the association. |
| `status` | string | no |  | The status of the service network’s association with the service. If the deletion fails, try to delete again. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `createdBy` | string | no | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | no |  | The date and time that the association was created, in ISO-8601 format. |
| `serviceId` | string | no | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `serviceName` | string | no | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `serviceArn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `serviceNetworkId` | string | no | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `serviceNetworkName` | string | no | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `serviceNetworkArn` | string | no | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | no |  | The DNS information. |
| `customDomainName` | string | no | length 3..255 | The custom domain name of the service. |

### ServiceNetworkSummary

- Kind: structure
- Summary information about a service network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `name` | string | no | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `arn` | string | no | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `createdAt` | timestamp | no |  | The date and time that the service network was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the service network was last updated, in ISO-8601 format. |
| `numberOfAssociatedVPCs` | long | no |  | The number of VPCs associated with the service network. |
| `numberOfAssociatedServices` | long | no |  | The number of services associated with the service network. |
| `numberOfAssociatedResourceConfigurations` | long | no |  | The number of resource configurations associated with a service network. |

### ServiceNetworkVpcAssociationSummary

- Kind: structure
- Summary information about an association between a service network and a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 22..22; pattern `^snva-[0-9a-z]{17}$` | The ID of the association. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | no |  | The status. |
| `createdBy` | string | no | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | no |  | The date and time that the association was created, in ISO-8601 format. |
| `serviceNetworkId` | string | no | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `serviceNetworkName` | string | no | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `serviceNetworkArn` | string | no | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `privateDnsEnabled` | boolean | no |  | Indicates if private DNS is enabled for the service network VPC association. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | no |  | The DNS options for the service network VPC association. |
| `vpcId` | string | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the association was last updated, in ISO-8601 format. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The resource ID. |
| `resourceType` | string | yes |  | The resource type. |
| `serviceCode` | string | yes |  | The service code. |
| `quotaCode` | string | yes |  | The ID of the service quota that was exceeded. |

### ServiceSummary

- Kind: structure
- Summary information about a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `name` | string | no | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `createdAt` | timestamp | no |  | The date and time that the service was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the service was last updated, in ISO-8601 format. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | no |  | The DNS information. |
| `customDomainName` | string | no | length 3..255 | The custom domain name of the service. |
| `status` | string | no |  | The status. |

### SharingConfig

- Kind: structure
- Specifies if the service network should be enabled for sharing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies if the service network is enabled for sharing. |

### Target

- Kind: structure
- Describes a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..200 | The ID of the target. If the target group type is `INSTANCE`, this is an instance ID. If the target group type is `IP`, this is an IP address. If the target group type is `LAMBDA`, this is the ARN of a Lambda function. If the target group type is `ALB`, this is the ARN of an Application Load Balancer. |
| `port` | integer | no | range 1..65535 | The port on which the target is listening. For HTTP, the default is 80. For HTTPS, the default is 443. |

### TargetFailure

- Kind: structure
- Describes a target failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the target. If the target group type is `INSTANCE`, this is an instance ID. If the target group type is `IP`, this is an IP address. If the target group type is `LAMBDA`, this is the ARN of a Lambda function. If the target group type is `ALB`, this is the ARN of an Application Load Balancer. |
| `port` | integer | no | range 1..65535 | The port on which the target is listening. This parameter doesn't apply if the target is a Lambda function. |
| `failureCode` | string | no |  | The failure code. |
| `failureMessage` | string | no |  | The failure message. |

### TargetGroupConfig

- Kind: structure
- Describes the configuration of a target group.<br>For more information, see [Target groups](https://docs.aws.amazon.com/vpc-lattice/latest/ug/target-groups.html) in the Amazon VPC Lattice User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no | range 1..65535 | The port on which the targets are listening. For HTTP, the default is 80. For HTTPS, the default is 443. Not supported if the target group type is `LAMBDA`. |
| `protocol` | string | no |  | The protocol to use for routing traffic to the targets. The default is the protocol of the target group. Not supported if the target group type is `LAMBDA`. |
| `protocolVersion` | string | no |  | The protocol version. The default is `HTTP1`. Not supported if the target group type is `LAMBDA`. |
| `ipAddressType` | string | no |  | The type of IP address used for the target group. Supported only if the target group type is `IP`. The default is `IPV4`. |
| `vpcIdentifier` | string | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC. Not supported if the target group type is `LAMBDA`. |
| `healthCheck` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | no |  | The health check configuration. Not supported if the target group type is `LAMBDA` or `ALB`. |
| `lambdaEventStructureVersion` | string | no |  | The version of the event structure that your Lambda function receives. Supported only if the target group type is `LAMBDA`. The default is `V1`. |

### TargetGroupSummary

- Kind: structure
- Summary information about a target group.<br>For more information, see [Target groups](https://docs.aws.amazon.com/vpc-lattice/latest/ug/target-groups.html) in the Amazon VPC Lattice User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 20..20; pattern `^tg-[0-9a-z]{17}$` | The ID of the target group. |
| `arn` | string | no | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}$` | The ARN (Amazon Resource Name) of the target group. |
| `name` | string | no | length 3..128; pattern `^(?!tg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the target group. |
| `type` | string | no |  | The target group type. |
| `createdAt` | timestamp | no |  | The date and time that the target group was created, in ISO-8601 format. |
| `port` | integer | no | range 1..65535 | The port of the target group. |
| `protocol` | string | no |  | The protocol of the target group. |
| `ipAddressType` | string | no |  | The type of IP address used for the target group. The possible values are `IPV4` and `IPV6`. This is an optional parameter. If not specified, the default is `IPV4`. |
| `vpcIdentifier` | string | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC of the target group. |
| `lastUpdatedAt` | timestamp | no |  | The date and time that the target group was last updated, in ISO-8601 format. |
| `status` | string | no |  | The status. |
| `serviceArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the service. |
| `lambdaEventStructureVersion` | string | no |  | The version of the event structure that your Lambda function receives. Supported only if the target group type is `LAMBDA`. |

### TargetSummary

- Kind: structure
- Summary information about a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the target. If the target group type is `INSTANCE`, this is an instance ID. If the target group type is `IP`, this is an IP address. If the target group type is `LAMBDA`, this is the ARN of a Lambda function. If the target type is `ALB`, this is the ARN of an Application Load Balancer. |
| `port` | integer | no | range 1..65535 | The port on which the target is listening. |
| `status` | string | no |  | The status of the target.<br>- `DRAINING`: The target is being deregistered. No new connections are sent to this target while current connections are being drained. The default draining time is 1 minute.<br>- `UNAVAILABLE`: Health checks are unavailable for the target group.<br>- `HEALTHY`: The target is healthy.<br>- `UNHEALTHY`: The target is unhealthy.<br>- `INITIAL`: Initial health checks on the target are being performed.<br>- `UNUSED`: Target group is not used in a service. |
| `reasonCode` | string | no |  | The code for why the target status is what it is. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The service code. |
| `quotaCode` | string | no |  | The ID of the service quota that was exceeded. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying. |

### TxtMethodConfig

- Kind: structure
- Configuration for TXT record-based domain verification method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes |  | The value that must be added to the TXT record for domain verification. |
| `name` | string | yes |  | The name of the TXT record that must be created for domain verification. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | string | yes |  | The reason. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Describes a validation failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the validation exception. |
| `message` | string | yes |  | Additional information about why the validation failed. |

### WeightedTargetGroup

- Kind: structure
- Describes the weight of a target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroupIdentifier` | string | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |
| `weight` | integer | no | range 0..999 | Only required if you specify multiple target groups for a forward action. The weight determines how requests are distributed to the target group. For example, if you specify two target groups, each with a weight of 10, each target group receives half the requests. If you specify two target groups, one with a weight of 10 and the other with a weight of 20, the target group with a weight of 20 receives twice as many requests as the other target group. If there's only one target group specified, then the default value is 100. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
