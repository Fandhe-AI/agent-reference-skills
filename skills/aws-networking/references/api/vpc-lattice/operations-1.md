---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json
---

# Amazon VPC Lattice operations (vpc-lattice) (part 1/2)

## Signature / Usage

Operations of `vpc-lattice` (sdkId `VPC Lattice`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchUpdateRule`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules HTTP/1.1
```

## Options / Props

### `BatchUpdateRule`

- Updates the listener rules in a batch. You can use this operation to change the priority of listener rules. This can be useful when bulk updating or swapping rule priority.<br>Required permissions: `vpc-lattice:UpdateRule`<br>For more information, see [How Amazon VPC Lattice works with IAM](https://docs.aws.amazon.com/vpc-lattice/latest/ug/security_iam_service-with-iam.html) in the Amazon VPC Lattice User Guide.
- HTTP: `PATCH /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules` (success 200)
- CLI: `aws vpc-lattice batch-update-rule`
- boto3: `batch_update_rule` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:UpdateRule`
- Idempotent

Request (`BatchUpdateRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `rules` | list<[RuleUpdate](shapes-1.md#ruleupdate)> | body | yes | length 1..10 | The rules for the specified listener. |

Response (`BatchUpdateRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<[RuleUpdateSuccess](shapes-1.md#ruleupdatesuccess)> | body |  | The rules that were successfully updated. |
| `unsuccessful` | list<[RuleUpdateFailure](shapes-1.md#ruleupdatefailure)> | body |  | The rules that the operation couldn't update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccessLogSubscription`

- Enables access logs to be sent to Amazon CloudWatch, Amazon S3, and Amazon Kinesis Data Firehose. The service network owner can use the access logs to audit the services in the network. The service network owner can only see access logs from clients and services that are associated with their service network. Access log entries represent traffic originated from VPCs associated with that network. For more information, see [Access logs](https://docs.aws.amazon.com/vpc-lattice/latest/ug/monitoring-access-logs.html) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /accesslogsubscriptions` (success 201)
- CLI: `aws vpc-lattice create-access-log-subscription`
- boto3: `create_access_log_subscription` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateAccessLogSubscription`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateAccessLogSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `resourceIdentifier` | string | body | yes | length 17..200; pattern `^((((sn)\|(svc)\|(rcfg))-[0-9a-z]{17})\|(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(resourceconfiguration/rcfg)\|(service/svc))-[0-9a-z]{17}))$` | The ID or ARN of the service network or service. |
| `destinationArn` | string | body | yes | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the destination. The supported destination types are CloudWatch Log groups, Kinesis Data Firehose delivery streams, and Amazon S3 buckets. |
| `serviceNetworkLogType` | string | body | no |  | The type of log that monitors your Amazon VPC Lattice service networks. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the access log subscription. |

Response (`CreateAccessLogSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^als-[0-9a-z]{17}$` | The ID of the access log subscription. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the access log subscription. |
| `resourceId` | string | body | length 20..50; pattern `^((sn)\|(svc))-[0-9a-z]{17}$` | The ID of the service network or service. |
| `resourceArn` | string | body | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network or service. |
| `serviceNetworkLogType` | string | body |  | The type of log that monitors your Amazon VPC Lattice service networks. |
| `destinationArn` | string | body | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the log destination. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateListener`

- Creates a listener for a service. Before you start using your Amazon VPC Lattice service, you must add one or more listeners. A listener is a process that checks for connection requests to your services. For more information, see [Listeners](https://docs.aws.amazon.com/vpc-lattice/latest/ug/listeners.html) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /services/{serviceIdentifier}/listeners` (success 201)
- CLI: `aws vpc-lattice create-listener`
- boto3: `create_listener` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateListener`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateListenerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `name` | string | body | yes | length 3..63; pattern `^(?!listener-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. A listener name must be unique within a service. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `protocol` | string | body | yes |  | The listener protocol. |
| `port` | integer | body | no | range 1..65535 | The listener port. You can specify a value from 1 to 65535. For HTTP, the default is 80. For HTTPS, the default is 443. |
| `defaultAction` | [RuleAction](shapes-1.md#ruleaction) | body | yes |  | The action for the default rule. Each listener has a default rule. The default rule is used if no other rules match. |
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the listener. |

Response (`CreateListenerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | body | length 26..26; pattern `^listener-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | body | length 3..63; pattern `^(?!listener-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `protocol` | string | body |  | The protocol of the listener. |
| `port` | integer | body | range 1..65535 | The port number of the listener. |
| `serviceArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `serviceId` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `defaultAction` | [RuleAction](shapes-1.md#ruleaction) | body |  | The action for the default rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResourceConfiguration`

- Creates a resource configuration. A resource configuration defines a specific resource. You can associate a resource configuration with a service network or a VPC endpoint.
- HTTP: `POST /resourceconfigurations` (success 201)
- CLI: `aws vpc-lattice create-resource-configuration`
- boto3: `create_resource_configuration` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateResourceConfiguration`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateResourceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. The name must be unique within the account. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `type` | [ResourceConfigurationType](shapes-1.md#resourceconfigurationtype) | body | yes |  | The type of resource configuration. A resource configuration can be one of the following types:<br>- SINGLE - A single resource.<br>- GROUP - A group of resources. You must create a group resource configuration before you create a child resource configuration.<br>- CHILD - A single resource that is part of a group resource configuration.<br>- ARN - An Amazon Web Services resource.<br>- CIDR - A network segment, expressed as a range of IP addresses (a CIDR block). Use this type to share a portion of your network rather than an individual resource. A consumer accesses the resources within the CIDR range through a `Tunnel` VPC endpoint. You can't add a CIDR resource configuration to a service network. A CIDR resource configuration must be associated with a resource gateway whose DNS resolution is set to `IN_VPC`. |
| `portRanges` | list<string> | body | no |  | (SINGLE, GROUP, CHILD, CIDR) The port ranges that a consumer can use to access a resource configuration (for example: 1-65535). You can separate port ranges using commas (for example: 1,2,22-30). To resolve DNS through a CIDR resource configuration, include port 53 in the port ranges. |
| `protocol` | [ProtocolType](shapes-1.md#protocoltype) | body | no |  | (SINGLE, GROUP, CIDR) The protocol accepted by the resource configuration. The default is `TCP`. `TCP_UDP` is supported only for CIDR resource configurations; specify it for a CIDR resource configuration to allow DNS resolution, which uses UDP. |
| `resourceGatewayIdentifier` | string | body | no | length 17..2048; pattern `^((rgw-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}))$` | (SINGLE, GROUP, ARN, CIDR) The ID or ARN of the resource gateway used to connect to the resource configuration. For a child resource configuration, this value is inherited from the parent resource configuration. For a CIDR resource configuration, the associated resource gateway must have its DNS resolution set to `IN_VPC` so that DNS queries resolve in the context of your VPC. |
| `resourceConfigurationGroupIdentifier` | string | body | no | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | (CHILD) The ID or ARN of the parent resource configuration of type `GROUP`. This is used to associate a child resource configuration with a group resource configuration. |
| `resourceConfigurationDefinition` | [ResourceConfigurationDefinition](shapes-1.md#resourceconfigurationdefinition) | body | no |  | Identifies the resource configuration in one of the following ways:<br>- Amazon Resource Name (ARN) - Supported resource-types that are provisioned by Amazon Web Services services, such as RDS databases, can be identified by their ARN.<br>- Domain name - Any domain name that is publicly resolvable.<br>- IP address - For IPv4 and IPv6, only IP addresses in the VPC are supported.<br>- CIDR range - For a resource configuration of type CIDR, specify a `cidrResource` with one or more `cidrRanges` (for example, `10.0.0.0/16`) that cover the IP addresses of the resources you want to make accessible. You can specify up to 10 ranges, using IPv4, IPv6, or both, and each range must include a prefix length. To represent your entire network, specify `0.0.0.0/0` (IPv4) or `::/0` (IPv6) as the only range. You can't use reserved ranges such as `169.254.0.0/16`, `100.64.0.0/10`, `224.0.0.0/4`, `fe80::/10`, or `ff00::/8`. |
| `allowAssociationToShareableServiceNetwork` | boolean | body | no |  | (SINGLE, GROUP, ARN) Specifies whether the resource configuration can be associated with a sharable service network. The default is false. |
| `customDomainName` | string | body | no | length 3..255 | A custom domain name for your resource configuration. Additionally, provide a DomainVerificationID to prove your ownership of a domain. |
| `groupDomain` | string | body | no | length 3..255 | (GROUP) The group domain for a group resource configuration. Any domains that you create for the child resource are subdomains of the group domain. Child resources inherit the verification status of the domain. |
| `domainVerificationIdentifier` | string | body | no | length 20..2048; pattern `^((dv-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}))$` | The domain verification ID of your verified custom domain name. If you don't provide an ID, you must configure the DNS settings yourself. |
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the resource configuration. |

Response (`CreateResourceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `name` | string | body | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration. |
| `resourceGatewayId` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway associated with the resource configuration. |
| `resourceConfigurationGroupId` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the parent resource configuration of type `GROUP`. |
| `type` | [ResourceConfigurationType](shapes-1.md#resourceconfigurationtype) | body |  | The type of resource configuration. A resource configuration can be one of the following types:<br>- SINGLE - A single resource.<br>- GROUP - A group of resources. You must create a group resource configuration before you create a child resource configuration.<br>- CHILD - A single resource that is part of a group resource configuration.<br>- ARN - An Amazon Web Services resource.<br>- CIDR - A network segment, expressed as a range of IP addresses (a CIDR block). A consumer accesses the resources within the CIDR range through a `Tunnel` VPC endpoint. A CIDR resource configuration must be associated with a resource gateway whose DNS resolution is set to `IN_VPC`. |
| `portRanges` | list<string> | body |  | The port range. |
| `protocol` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The protocol. |
| `status` | string | body |  | The current status of the resource configuration. |
| `resourceConfigurationDefinition` | [ResourceConfigurationDefinition](shapes-1.md#resourceconfigurationdefinition) | body |  | Identifies the resource configuration in one of the following ways:<br>- Amazon Resource Name (ARN) - Supported resource-types that are provisioned by Amazon Web Services services, such as RDS databases, can be identified by their ARN.<br>- Domain name - Any domain name that is publicly resolvable.<br>- IP address - For IPv4 and IPv6, only IP addresses in the VPC are supported. |
| `allowAssociationToShareableServiceNetwork` | boolean | body |  | Specifies whether the resource configuration can be associated with a sharable service network. |
| `createdAt` | timestamp | body |  | The date and time that the resource configuration was created, in ISO-8601 format. |
| `failureReason` | string | body |  | The reason that the request failed. |
| `customDomainName` | string | body | length 3..255 | The custom domain name for your resource configuration. |
| `domainVerificationId` | string | body | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The domain name verification ID. |
| `groupDomain` | string | body | length 3..255 | (GROUP) The group domain for a group resource configuration. Any domains that you create for the child resource are subdomains of the group domain. Child resources inherit the verification status of the domain. |
| `domainVerificationArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}$` | The verification ID ARN |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResourceGateway`

- A resource gateway is a point of ingress into the VPC where a resource resides. It spans multiple Availability Zones. For your resource to be accessible from all Availability Zones, you should create your resource gateways to span as many Availability Zones as possible. A VPC can have multiple resource gateways.
- HTTP: `POST /resourcegateways` (success 201)
- CLI: `aws vpc-lattice create-resource-gateway`
- boto3: `create_resource_gateway` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateResourceGateway`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateResourceGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `name` | string | body | yes | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `vpcIdentifier` | string | body | no | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC for the resource gateway. |
| `subnetIds` | list<string> | body | no |  | The IDs of the VPC subnets in which to create the resource gateway. |
| `securityGroupIds` | list<string> | body | no | length 0..5 | The IDs of the security groups to apply to the resource gateway. The security groups must be in the same VPC. |
| `ipAddressType` | string | body | no |  | A resource gateway can have IPv4, IPv6 or dualstack addresses. The IP address type of a resource gateway must be compatible with the subnets of the resource gateway and the IP address type of the resource, as described here:<br>- IPv4Assign IPv4 addresses to your resource gateway network interfaces. This option is supported only if all selected subnets have IPv4 address ranges, and the resource also has an IPv4 address.<br>- IPv6Assign IPv6 addresses to your resource gateway network interfaces. This option is supported only if all selected subnets are IPv6 only subnets, and the resource also has an IPv6 address.<br>- DualstackAssign both IPv4 and IPv6 addresses to your resource gateway network interfaces. This option is supported only if all selected subnets have both IPv4 and IPv6 address ranges, and the resource either has an IPv4 or IPv6 address.<br>The IP address type of the resource gateway is independent of the IP address type of the client or the VPC endpoint through which the resource is accessed. |
| `ipv4AddressesPerEni` | integer | body | no | range 1..62 | The number of IPv4 addresses in each ENI for the resource gateway. |
| `resourceConfigDnsResolution` | string | body | no |  | Indicates how DNS is resolved for resource configurations associated with this resource gateway. The default is `PUBLIC`. To change the value after you create the resource gateway, use `UpdateResourceGateway`.<br>- `IN_VPC` - DNS resolution occurs privately within the resource gateway's VPC. DNS queries for resources behind this resource gateway resolve using the DNS resolvers defined in the VPC's DHCP option sets. Use this when your resource domain names are hosted in private Route 53 hosted zones or on-premises DNS servers reachable from the VPC. A CIDR resource configuration requires a resource gateway that uses `IN_VPC`, and an `IN_VPC` resource gateway can't be used for ARN resource configurations, so a single resource gateway can't serve both ARN and CIDR resource configurations.<br>DNS queries for an `IN_VPC` resource gateway use UDP only, with no TCP fallback. If responses exceed 8.4 KB, DNS resolution fails. The DNS resolver must be recursive. For more information, see [Resource Config DNS Resolution](https://docs.aws.amazon.com/vpc-lattice/latest/ug/resource-gateway.html#resource-config-dns-resolution) in the Amazon VPC Lattice User Guide.<br>- `PUBLIC` - DNS resolution occurs against public DNS resolvers. DNS queries for resources behind this resource gateway resolve using standard public DNS. Use this when your resource domain names are publicly resolvable. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the resource gateway. |

Response (`CreateResourceGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `id` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `status` | string | body |  | The status of the resource gateway. |
| `vpcIdentifier` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC. |
| `subnetIds` | list<string> | body |  | The IDs of the resource gateway subnets. |
| `securityGroupIds` | list<string> | body |  | The IDs of the security groups for the resource gateway. |
| `ipAddressType` | string | body |  | The type of IP address for the resource gateway. |
| `ipv4AddressesPerEni` | integer | body | range 1..62 | The number of IPv4 addresses in each ENI for the resource gateway. |
| `resourceConfigDnsResolution` | string | body |  | The DNS resolution type for resource configurations that are associated with this resource gateway. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRule`

- Creates a listener rule. Each listener has a default rule for checking connection requests, but you can define additional rules. Each rule consists of a priority, one or more actions, and one or more conditions. For more information, see [Listener rules](https://docs.aws.amazon.com/vpc-lattice/latest/ug/listeners.html#listener-rules) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules` (success 201)
- CLI: `aws vpc-lattice create-rule`
- boto3: `create_rule` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateRule`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `name` | string | body | yes | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the rule. The name must be unique within the listener. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | body | yes |  | The rule match. |
| `priority` | integer | body | yes | range 1..2000 | The priority assigned to the rule. Each rule for a specific listener must have a unique priority. The lower the priority number the higher the priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | body | yes |  | The action for the default rule. |
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the rule. |

Response (`CreateRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the rule. |
| `id` | string | body | length 5..22; pattern `^rule-[0-9a-z]{17}$` | The ID of the rule. |
| `name` | string | body | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | body |  | The rule match. The `RuleMatch` must be an `HttpMatch`. This means that the rule should be an exact match on HTTP constraints which are made up of the HTTP method, path, and header. |
| `priority` | integer | body | range 1..2000 | The priority assigned to the rule. The lower the priority number the higher the priority. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | body |  | The rule action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateService`

- Creates a service. A service is any software application that can run on instances containers, or serverless functions within an account or virtual private cloud (VPC).<br>For more information, see [Services](https://docs.aws.amazon.com/vpc-lattice/latest/ug/services.html) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /services` (success 201)
- CLI: `aws vpc-lattice create-service`
- boto3: `create_service` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateService`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `name` | string | body | yes | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. The name must be unique within the account. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the service. |
| `customDomainName` | string | body | no | length 3..255 | The custom domain name of the service. |
| `certificateArn` | string | body | no | length ..2048; pattern `^(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:certificate/[0-9a-z-]+)?$` | The Amazon Resource Name (ARN) of the certificate. |
| `authType` | string | body | no |  | The type of IAM policy.<br>- `NONE`: The resource does not use an IAM policy. This is the default.<br>- `AWS_IAM`: The resource uses an IAM policy. When this type is used, auth is enabled and an auth policy is required. |
| `idleTimeoutSeconds` | integer | body | no | range 60..600 | The amount of time, in seconds, that a connection can remain idle (no data sent) before VPC Lattice closes it. The valid range is 60 to 600 seconds. If you don't specify a value, the default is 60 seconds. This setting does not change the maximum connection duration of 10 minutes; connections are still closed when they reach that limit. |
| `maxRequestDurationSeconds` | integer | body | no | range 60..1800 | The maximum amount of time, in seconds, that a request to the service can take, including a streamed response, before VPC Lattice ends it. The valid range is 60 to 1800 seconds (1 to 30 minutes). If you don't specify a value, the default is 900 seconds (15 minutes). This setting applies to HTTP and HTTPS listeners and has no effect on TLS passthrough listeners. |

Response (`CreateServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `name` | string | body | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the service. |
| `certificateArn` | string | body | length ..2048; pattern `^(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:certificate/[0-9a-z-]+)?$` | The Amazon Resource Name (ARN) of the certificate. |
| `status` | string | body |  | The status. If the status is `CREATE_FAILED`, you must delete and recreate the service. |
| `authType` | string | body |  | The type of IAM policy. |
| `idleTimeoutSeconds` | integer | body | range 60..600 | The amount of time, in seconds, that a connection can remain idle before VPC Lattice closes it. |
| `maxRequestDurationSeconds` | integer | body | range 60..1800 | The maximum amount of time, in seconds, that a request to the service can take before VPC Lattice ends it. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The public DNS name of the service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceNetwork`

- Creates a service network. A service network is a logical boundary for a collection of services. You can associate services and VPCs with a service network.<br>For more information, see [Service networks](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /servicenetworks` (success 201)
- CLI: `aws vpc-lattice create-service-network`
- boto3: `create_service_network` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateServiceNetwork`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateServiceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `name` | string | body | yes | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. The name must be unique to the account. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `authType` | string | body | no |  | The type of IAM policy.<br>- `NONE`: The resource does not use an IAM policy. This is the default.<br>- `AWS_IAM`: The resource uses an IAM policy. When this type is used, auth is enabled and an auth policy is required. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the service network. |
| `sharingConfig` | [SharingConfig](shapes-1.md#sharingconfig) | body | no |  | Specify if the service network should be enabled for sharing. |

Response (`CreateServiceNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `name` | string | body | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `arn` | string | body | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `sharingConfig` | [SharingConfig](shapes-1.md#sharingconfig) | body |  | Specifies if the service network is enabled for sharing. |
| `authType` | string | body |  | The type of IAM policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceNetworkResourceAssociation`

- Associates the specified service network with the specified resource configuration. This allows the resource configuration to receive connections through the service network, including through a service network VPC endpoint.
- HTTP: `POST /servicenetworkresourceassociations` (success 201)
- CLI: `aws vpc-lattice create-service-network-resource-association`
- boto3: `create_service_network_resource_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:AssociateViaAWSService`, `vpc-lattice:AssociateViaAWSService-EventsAndStates`, `vpc-lattice:CreateServiceNetworkResourceAssociation`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateServiceNetworkResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `resourceConfigurationIdentifier` | string | body | yes | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID of the resource configuration to associate with the service network. |
| `serviceNetworkIdentifier` | string | body | yes | length 3..2048 | The ID of the service network to associate with the resource configuration. |
| `privateDnsEnabled` | boolean | body | no |  | Indicates if private DNS is enabled for the service network resource association. |
| `tags` | map<string, string> | body | no | length ..200 | A key-value pair to associate with a resource. |

Response (`CreateServiceNetworkResourceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snra-[0-9a-f]{17}$` | The ID of the association. |
| `arn` | string | body | length 22..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | body |  | The status of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The ID of the account that created the association. |
| `privateDnsEnabled` | boolean | body |  | Indicates if private DNS is is enabled for the service network resource association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceNetworkServiceAssociation`

- Associates the specified service with the specified service network. For more information, see [Manage service associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-service-associations) in the Amazon VPC Lattice User Guide.<br>You can't use this operation if the service and service network are already associated or if there is a disassociation or deletion in progress. If the association fails, you can retry the operation by deleting the association and recreating it.<br>You cannot associate a service and service network that are shared with a caller. The caller must own either the service or the service network.<br>As a result of this operation, the association is created in the service network account and the association owner account.
- HTTP: `POST /servicenetworkserviceassociations` (success 200)
- CLI: `aws vpc-lattice create-service-network-service-association`
- boto3: `create_service_network_service_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateServiceNetworkServiceAssociation`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateServiceNetworkServiceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `serviceIdentifier` | string | body | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `serviceNetworkIdentifier` | string | body | yes | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. You must use an ARN if the resources are in different accounts. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the association. |

Response (`CreateServiceNetworkServiceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID of the association. |
| `status` | string | body |  | The association status. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the service. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The DNS name of the service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceNetworkVpcAssociation`

- Associates a VPC with a service network. When you associate a VPC with the service network, it enables all the resources within that VPC to be clients and communicate with other services in the service network. For more information, see [Manage VPC associations](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-network-associations.html#service-network-vpc-associations) in the Amazon VPC Lattice User Guide.<br>You can't use this operation if there is a disassociation in progress. If the association fails, retry by deleting the association and recreating it.<br>As a result of this operation, the association gets created in the service network account and the VPC owner account.<br>If you add a security group to the service network and VPC association, the association must continue to always have at least one security group. You can add or edit security groups at any time. However, to remove all security groups, you must first delete the association and recreate it without security groups.
- HTTP: `POST /servicenetworkvpcassociations` (success 200)
- CLI: `aws vpc-lattice create-service-network-vpc-association`
- boto3: `create_service_network_vpc_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:AssociateViaAWSService`, `vpc-lattice:CreateServiceNetworkVpcAssociation`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateServiceNetworkVpcAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `serviceNetworkIdentifier` | string | body | yes | length 3..2048 | The ID or ARN of the service network. You must use an ARN if the resources are in different accounts. |
| `vpcIdentifier` | string | body | yes | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC. |
| `privateDnsEnabled` | boolean | body | no |  | Indicates if private DNS is enabled for the VPC association. |
| `securityGroupIds` | list<string> | body | no | length 0..5 | The IDs of the security groups. Security groups aren't added by default. You can add a security group to apply network level controls to control which resources in a VPC are allowed to access the service network and its services. For more information, see [Control traffic to resources using security groups](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html) in the Amazon VPC User Guide. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the association. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | body | no |  | DNS options for the service network VPC association. |

Response (`CreateServiceNetworkVpcAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snva-[0-9a-z]{17}$` | The ID of the association. |
| `status` | string | body |  | The association status. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `securityGroupIds` | list<string> | body |  | The IDs of the security groups. |
| `privateDnsEnabled` | boolean | body |  | Indicates if private DNS is enabled for the VPC association. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTargetGroup`

- Creates a target group. A target group is a collection of targets, or compute resources, that run your application or service. A target group can only be used by a single service.<br>For more information, see [Target groups](https://docs.aws.amazon.com/vpc-lattice/latest/ug/target-groups.html) in the Amazon VPC Lattice User Guide.
- HTTP: `POST /targetgroups` (success 201)
- CLI: `aws vpc-lattice create-target-group`
- boto3: `create_target_group` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:CreateTargetGroup`, `vpc-lattice:TagResource`
- Idempotent

Request (`CreateTargetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 3..128; pattern `^(?!tg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the target group. The name must be unique within the account. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character, or immediately after another hyphen. |
| `type` | string | body | yes |  | The type of target group. |
| `config` | [TargetGroupConfig](shapes-1.md#targetgroupconfig) | body | no |  | The target group configuration. |
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry succeeds without performing any actions. If the parameters aren't identical, the retry fails. |
| `tags` | map<string, string> | body | no | length ..200 | The tags for the target group. |

Response (`CreateTargetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^tg-[0-9a-z]{17}$` | The ID of the target group. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the target group. |
| `name` | string | body | length 3..128; pattern `^(?!tg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the target group. |
| `type` | string | body |  | The type of target group. |
| `config` | [TargetGroupConfig](shapes-1.md#targetgroupconfig) | body |  | The target group configuration. |
| `status` | string | body |  | The status. You can retry the operation if the status is `CREATE_FAILED`. However, if you retry it while the status is `CREATE_IN_PROGRESS`, there is no change in the status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessLogSubscription`

- Deletes the specified access log subscription.
- HTTP: `DELETE /accesslogsubscriptions/{accessLogSubscriptionIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-access-log-subscription`
- boto3: `delete_access_log_subscription` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteAccessLogSubscription`
- Idempotent

Request (`DeleteAccessLogSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessLogSubscriptionIdentifier` | string | uri | yes | length 17..2048; pattern `^((als-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}))$` | The ID or ARN of the access log subscription. |

Response (`DeleteAccessLogSubscriptionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAuthPolicy`

- Deletes the specified auth policy. If an auth is set to `AWS_IAM` and the auth policy is deleted, all requests are denied. If you are trying to remove the auth policy completely, you must set the auth type to `NONE`. If auth is enabled on the resource, but no auth policy is set, all requests are denied.
- HTTP: `DELETE /authpolicy/{resourceIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-auth-policy`
- boto3: `delete_auth_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteAuthPolicy`
- Idempotent

Request (`DeleteAuthPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 17..200; pattern `^((((sn)\|(svc)\|(rcfg))-[0-9a-z]{17})\|(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(resourceconfiguration/rcfg)\|(service/svc))-[0-9a-z]{17}))$` | The ID or ARN of the resource. |

Response (`DeleteAuthPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDomainVerification`

- Deletes the specified domain verification.
- HTTP: `DELETE /domainverifications/{domainVerificationIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-domain-verification`
- boto3: `delete_domain_verification` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteDomainVerification`
- Idempotent

Request (`DeleteDomainVerificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainVerificationIdentifier` | string | uri | yes | length 20..2048; pattern `^((dv-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}))$` | The ID of the domain verification to delete. |

Response (`DeleteDomainVerificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteListener`

- Deletes the specified listener.
- HTTP: `DELETE /services/{serviceIdentifier}/listeners/{listenerIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-listener`
- boto3: `delete_listener` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteListener`
- Idempotent

Request (`DeleteListenerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |

Response (`DeleteListenerResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourceConfiguration`

- Deletes the specified resource configuration.
- HTTP: `DELETE /resourceconfigurations/{resourceConfigurationIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-resource-configuration`
- boto3: `delete_resource_configuration` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteResourceConfiguration`
- Idempotent

Request (`DeleteResourceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | uri | yes | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID or ARN of the resource configuration. |

Response (`DeleteResourceConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourceEndpointAssociation`

- Disassociates the resource configuration from the resource VPC endpoint.
- HTTP: `DELETE /resourceendpointassociations/{resourceEndpointAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-resource-endpoint-association`
- boto3: `delete_resource_endpoint_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteResourceEndpointAssociation`
- Idempotent

Request (`DeleteResourceEndpointAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceEndpointAssociationIdentifier` | string | uri | yes | length 21..2048; pattern `^((rea-[0-9a-f]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceendpointassociation/rea-[0-9a-f]{17}))$` | The ID or ARN of the association. |

Response (`DeleteResourceEndpointAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^rea-[0-9a-f]{17}$` | The ID of the association. |
| `arn` | string | body | length 21..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceendpointassociation/rea-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `resourceConfigurationId` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `resourceConfigurationArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration associated with the VPC endpoint of type resource. |
| `vpcEndpointId` | string | body | length 22..22; pattern `^vpce-[0-9a-f]{17}$` | The ID of the resource VPC endpoint that is associated with the resource configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourceGateway`

- Deletes the specified resource gateway.
- HTTP: `DELETE /resourcegateways/{resourceGatewayIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-resource-gateway`
- boto3: `delete_resource_gateway` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteResourceGateway`
- Idempotent

Request (`DeleteResourceGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceGatewayIdentifier` | string | uri | yes | length 17..2048; pattern `^((rgw-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}))$` | The ID or ARN of the resource gateway. |

Response (`DeleteResourceGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `name` | string | body | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `status` | string | body |  | The status of the resource gateway. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deletes the specified resource policy.
- HTTP: `DELETE /resourcepolicy/{resourceArn}` (success 204)
- CLI: `aws vpc-lattice delete-resource-policy`
- boto3: `delete_resource_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRule`

- Deletes a listener rule. Each listener has a default rule for checking connection requests, but you can define additional rules. Each rule consists of a priority, one or more actions, and one or more conditions. You can delete additional listener rules, but you cannot delete the default rule.<br>For more information, see [Listener rules](https://docs.aws.amazon.com/vpc-lattice/latest/ug/listeners.html#listener-rules) in the Amazon VPC Lattice User Guide.
- HTTP: `DELETE /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules/{ruleIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-rule`
- boto3: `delete_rule` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteRule`
- Idempotent

Request (`DeleteRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `ruleIdentifier` | string | uri | yes | length 20..2048; pattern `^((rule-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$))$` | The ID or ARN of the rule. |

Response (`DeleteRuleResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteService`

- Deletes a service. A service can't be deleted if it's associated with a service network. If you delete a service, all resources related to the service, such as the resource policy, auth policy, listeners, listener rules, and access log subscriptions, are also deleted. For more information, see [Delete a service](https://docs.aws.amazon.com/vpc-lattice/latest/ug/services.html#delete-service) in the Amazon VPC Lattice User Guide.
- HTTP: `DELETE /services/{serviceIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-service`
- boto3: `delete_service` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteService`
- Idempotent

Request (`DeleteServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |

Response (`DeleteServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `name` | string | body | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `status` | string | body |  | The status. You can retry the operation if the status is `DELETE_FAILED`. However, if you retry it while the status is `DELETE_IN_PROGRESS`, the status doesn't change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceNetwork`

- Deletes a service network. You can only delete the service network if there are no services, VPCs, resource configurations, or service network endpoints associated with it. Only the owner of a service network endpoint can remove it from the service network, by deleting the endpoint. If you delete a service network, all resources related to the service network, such as the resource policy, auth policy, and access log subscriptions, are also deleted. For more information, see [Delete a service network](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html#delete-service-network) in the Amazon VPC Lattice User Guide.
- HTTP: `DELETE /servicenetworks/{serviceNetworkIdentifier}` (success 204)
- CLI: `aws vpc-lattice delete-service-network`
- boto3: `delete_service_network` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteServiceNetwork`
- Idempotent

Request (`DeleteServiceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | uri | yes | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. |

Response (`DeleteServiceNetworkResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceNetworkResourceAssociation`

- Deletes the association between a service network and a resource configuration.
- HTTP: `DELETE /servicenetworkresourceassociations/{serviceNetworkResourceAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-service-network-resource-association`
- boto3: `delete_service_network_resource_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteServiceNetworkResourceAssociation`
- Idempotent

Request (`DeleteServiceNetworkResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkResourceAssociationIdentifier` | string | uri | yes | length 22..2048; pattern `^((snra-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}))$` | The ID of the association. |

Response (`DeleteServiceNetworkResourceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snra-[0-9a-f]{17}$` | The ID of the association. |
| `arn` | string | body | length 22..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | body |  | The status of the association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceNetworkServiceAssociation`

- Deletes the association between a service and a service network. This operation fails if an association is still in progress.
- HTTP: `DELETE /servicenetworkserviceassociations/{serviceNetworkServiceAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-service-network-service-association`
- boto3: `delete_service_network_service_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteServiceNetworkServiceAssociation`
- Idempotent

Request (`DeleteServiceNetworkServiceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkServiceAssociationIdentifier` | string | uri | yes | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID or ARN of the association. |

Response (`DeleteServiceNetworkServiceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID of the association. |
| `status` | string | body |  | The status. You can retry the operation if the status is `DELETE_FAILED`. However, if you retry it when the status is `DELETE_IN_PROGRESS`, there is no change in the status. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceNetworkVpcAssociation`

- Disassociates the VPC from the service network. You can't disassociate the VPC if there is a create or update association in progress.
- HTTP: `DELETE /servicenetworkvpcassociations/{serviceNetworkVpcAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-service-network-vpc-association`
- boto3: `delete_service_network_vpc_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteServiceNetworkVpcAssociation`
- Idempotent

Request (`DeleteServiceNetworkVpcAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkVpcAssociationIdentifier` | string | uri | yes | length 17..2048; pattern `^((snva-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}))$` | The ID or ARN of the association. |

Response (`DeleteServiceNetworkVpcAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snva-[0-9a-z]{17}$` | The ID of the association. |
| `status` | string | body |  | The status. You can retry the operation if the status is `DELETE_FAILED`. However, if you retry it while the status is `DELETE_IN_PROGRESS`, there is no change in the status. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTargetGroup`

- Deletes a target group. You can't delete a target group if it is used in a listener rule or if the target group creation is in progress.
- HTTP: `DELETE /targetgroups/{targetGroupIdentifier}` (success 200)
- CLI: `aws vpc-lattice delete-target-group`
- boto3: `delete_target_group` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeleteTargetGroup`
- Idempotent

Request (`DeleteTargetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |

Response (`DeleteTargetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^tg-[0-9a-z]{17}$` | The ID of the target group. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the target group. |
| `status` | string | body |  | The status. You can retry the operation if the status is `DELETE_FAILED`. However, if you retry it while the status is `DELETE_IN_PROGRESS`, the status doesn't change. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterTargets`

- Deregisters the specified targets from the specified target group.
- HTTP: `POST /targetgroups/{targetGroupIdentifier}/deregistertargets` (success 200)
- CLI: `aws vpc-lattice deregister-targets`
- boto3: `deregister_targets` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:DeregisterTargets`
- Idempotent

Request (`DeregisterTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |
| `targets` | list<[Target](shapes-1.md#target)> | body | yes | length 1..100 | The targets to deregister. |

Response (`DeregisterTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `successful` | list<[Target](shapes-1.md#target)> | body |  | The targets that were successfully deregistered. |
| `unsuccessful` | list<[TargetFailure](shapes-1.md#targetfailure)> | body |  | The targets that the operation couldn't deregister. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessLogSubscription`

- Retrieves information about the specified access log subscription.
- HTTP: `GET /accesslogsubscriptions/{accessLogSubscriptionIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-access-log-subscription`
- boto3: `get_access_log_subscription` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetAccessLogSubscription`
- Read-only

Request (`GetAccessLogSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessLogSubscriptionIdentifier` | string | uri | yes | length 17..2048; pattern `^((als-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}))$` | The ID or ARN of the access log subscription. |

Response (`GetAccessLogSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^als-[0-9a-z]{17}$` | The ID of the access log subscription. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:accesslogsubscription/als-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the access log subscription. |
| `resourceId` | string | body | length 20..50; pattern `^((sn)\|(svc))-[0-9a-z]{17}$` | The ID of the service network or service. |
| `resourceArn` | string | body | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network or service. |
| `destinationArn` | string | body | length 20..2048; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:([^/].*)?$` | The Amazon Resource Name (ARN) of the access log destination. |
| `serviceNetworkLogType` | string | body |  | The log type for the service network. |
| `createdAt` | timestamp | body |  | The date and time that the access log subscription was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the access log subscription was last updated, in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAuthPolicy`

- Retrieves information about the auth policy for the specified service or service network.
- HTTP: `GET /authpolicy/{resourceIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-auth-policy`
- boto3: `get_auth_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetAuthPolicy`
- Read-only

Request (`GetAuthPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 17..200; pattern `^((((sn)\|(svc)\|(rcfg))-[0-9a-z]{17})\|(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(resourceconfiguration/rcfg)\|(service/svc))-[0-9a-z]{17}))$` | The ID or ARN of the service network or service. |

Response (`GetAuthPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length ..102400 | The auth policy. |
| `state` | string | body |  | The state of the auth policy. The auth policy is only active when the auth type is set to `AWS_IAM`. If you provide a policy, then authentication and authorization decisions are made based on this policy and the client's IAM policy. If the auth type is `NONE`, then any auth policy that you provide remains inactive. For more information, see [Create a service network](https://docs.aws.amazon.com/vpc-lattice/latest/ug/service-networks.html#create-service-network) in the Amazon VPC Lattice User Guide. |
| `createdAt` | timestamp | body |  | The date and time that the auth policy was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the auth policy was last updated, in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDomainVerification`

- Retrieves information about a domain verification.ß
- HTTP: `GET /domainverifications/{domainVerificationIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-domain-verification`
- boto3: `get_domain_verification` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetDomainVerification`
- Read-only

Request (`GetDomainVerificationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `domainVerificationIdentifier` | string | uri | yes | length 20..2048; pattern `^((dv-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}))$` | The ID or ARN of the domain verification to retrieve. |

Response (`GetDomainVerificationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The ID of the domain verification. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}$` | The Amazon Resource Name (ARN) of the domain verification. |
| `domainName` | string | body | length 3..255 | The domain name being verified. |
| `status` | string | body |  | The current status of the domain verification process. |
| `txtMethodConfig` | [TxtMethodConfig](shapes-1.md#txtmethodconfig) | body |  | The TXT record configuration used for domain verification. |
| `createdAt` | timestamp | body |  | The date and time that the domain verification was created, in ISO-8601 format. |
| `lastVerifiedTime` | timestamp | body |  | The date and time that the domain was last successfully verified, in ISO-8601 format. |
| `tags` | map<string, string> | body | length ..200 | The tags associated with the domain verification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetListener`

- Retrieves information about the specified listener for the specified service.
- HTTP: `GET /services/{serviceIdentifier}/listeners/{listenerIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-listener`
- boto3: `get_listener` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetListener`
- Read-only

Request (`GetListenerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |

Response (`GetListenerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | body | length 26..26; pattern `^listener-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | body | length 3..63; pattern `^(?!listener-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `protocol` | string | body |  | The listener protocol. |
| `port` | integer | body | range 1..65535 | The listener port. |
| `serviceArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `serviceId` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `defaultAction` | [RuleAction](shapes-1.md#ruleaction) | body |  | The actions for the default listener rule. |
| `createdAt` | timestamp | body |  | The date and time that the listener was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the listener was last updated, in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourceConfiguration`

- Retrieves information about the specified resource configuration.
- HTTP: `GET /resourceconfigurations/{resourceConfigurationIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-resource-configuration`
- boto3: `get_resource_configuration` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetResourceConfiguration`
- Read-only

Request (`GetResourceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | uri | yes | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID of the resource configuration. |

Response (`GetResourceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration. |
| `name` | string | body | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource configuration. |
| `resourceGatewayId` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway used to connect to the resource configuration in a given VPC. You can specify the resource gateway identifier only for resource configurations with type SINGLE, GROUP, ARN, or CIDR. |
| `resourceConfigurationGroupId` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the group resource configuration. |
| `type` | [ResourceConfigurationType](shapes-1.md#resourceconfigurationtype) | body |  | The type of resource configuration.<br>- `SINGLE` - A single resource.<br>- `GROUP` - A group of resources.<br>- `CHILD` - A single resource that is part of a group resource configuration.<br>- `ARN` - An Amazon Web Services resource.<br>- `CIDR` - A network segment (a range of IP addresses) accessed through a `Tunnel` VPC endpoint. |
| `allowAssociationToShareableServiceNetwork` | boolean | body |  | Specifies whether the resource configuration is associated with a sharable service network. |
| `portRanges` | list<string> | body |  | The TCP port ranges that a consumer can use to access a resource configuration. You can separate port ranges with a comma. Example: 1-65535 or 1,2,22-30 |
| `protocol` | [ProtocolType](shapes-1.md#protocoltype) | body |  | The TCP protocol accepted by the specified resource configuration. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the resource configuration. |
| `status` | string | body |  | The status of the resource configuration. |
| `resourceConfigurationDefinition` | [ResourceConfigurationDefinition](shapes-1.md#resourceconfigurationdefinition) | body |  | The resource configuration. |
| `createdAt` | timestamp | body |  | The date and time that the resource configuration was created, in ISO-8601 format. |
| `amazonManaged` | boolean | body |  | Indicates whether the resource configuration was created and is managed by Amazon. |
| `failureReason` | string | body |  | The reason the create-resource-configuration request failed. |
| `lastUpdatedAt` | timestamp | body |  | The most recent date and time that the resource configuration was updated, in ISO-8601 format. |
| `domainVerificationId` | string | body | length 20..20; pattern `^dv-[a-fA-F0-9]{17}$` | The domain verification ID. |
| `domainVerificationArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}$` | The ARN of the domain verification. |
| `domainVerificationStatus` | string | body |  | The domain verification status. |
| `groupDomain` | string | body | length 3..255 | (GROUP) The group domain for a group resource configuration. Any domains that you create for the child resource are subdomains of the group domain. Child resources inherit the verification status of the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourceGateway`

- Retrieves information about the specified resource gateway.
- HTTP: `GET /resourcegateways/{resourceGatewayIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-resource-gateway`
- boto3: `get_resource_gateway` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetResourceGateway`
- Read-only

Request (`GetResourceGatewayRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceGatewayIdentifier` | string | uri | yes | length 17..2048; pattern `^((rgw-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}))$` | The ID of the resource gateway. |

Response (`GetResourceGatewayResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..40; pattern `^(?!rgw-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource gateway. |
| `id` | string | body | length 21..21; pattern `^rgw-[0-9a-z]{17}$` | The ID of the resource gateway. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the resource gateway. |
| `status` | string | body |  | The status for the resource gateway. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC for the resource gateway. |
| `subnetIds` | list<string> | body |  | The IDs of the VPC subnets for resource gateway. |
| `serviceManaged` | boolean | body |  | Indicates whether the resource gateway is managed by an Amazon Web Services service. |
| `managedBy` | string | body |  | The Amazon Web Services service that manages the resource gateway. |
| `securityGroupIds` | list<string> | body |  | The security group IDs associated with the resource gateway. |
| `ipAddressType` | string | body |  | The type of IP address for the resource gateway. |
| `ipv4AddressesPerEni` | integer | body | range 1..62 | The number of IPv4 addresses in each ENI for the resource gateway. |
| `resourceConfigDnsResolution` | string | body |  | The DNS resolution type for resource configurations that are associated with this resource gateway. |
| `createdAt` | timestamp | body |  | The date and time that the resource gateway was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the resource gateway was last updated, in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Retrieves information about the specified resource policy. The resource policy is an IAM policy created on behalf of the resource owner when they share a resource.
- HTTP: `GET /resourcepolicy/{resourceArn}` (success 200)
- CLI: `aws vpc-lattice get-resource-policy`
- boto3: `get_resource_policy` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..200; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(service/svc)\|(resourceconfiguration/rcfg))-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network or service. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..10000; pattern `^.*\S.*$` | An IAM policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRule`

- Retrieves information about the specified listener rules. You can also retrieve information about the default listener rule. For more information, see [Listener rules](https://docs.aws.amazon.com/vpc-lattice/latest/ug/listeners.html#listener-rules) in the Amazon VPC Lattice User Guide.
- HTTP: `GET /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules/{ruleIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-rule`
- boto3: `get_rule` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetRule`
- Read-only

Request (`GetRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `ruleIdentifier` | string | uri | yes | length 20..2048; pattern `^((rule-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$))$` | The ID or ARN of the listener rule. |

Response (`GetRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}/rule/rule-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the listener. |
| `id` | string | body | length 5..22; pattern `^rule-[0-9a-z]{17}$` | The ID of the listener. |
| `name` | string | body | length 3..63; pattern `^(?!rule-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the listener. |
| `isDefault` | boolean | body |  | Indicates whether this is the default rule. |
| `match` | [RuleMatch](shapes-1.md#rulematch) | body |  | The rule match. |
| `priority` | integer | body | range 1..2000 | The priority level for the specified rule. |
| `action` | [RuleAction](shapes-1.md#ruleaction) | body |  | The action for the default rule. |
| `createdAt` | timestamp | body |  | The date and time that the listener rule was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the listener rule was last updated, in ISO-8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetService`

- Retrieves information about the specified service.
- HTTP: `GET /services/{serviceIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-service`
- boto3: `get_service` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetService`
- Read-only

Request (`GetServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |

Response (`GetServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `name` | string | body | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `createdAt` | timestamp | body |  | The date and time that the service was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the service was last updated, in ISO-8601 format. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The DNS name of the service. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the service. |
| `certificateArn` | string | body | length ..2048; pattern `^(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:certificate/[0-9a-z-]+)?$` | The Amazon Resource Name (ARN) of the certificate. |
| `status` | string | body |  | The status of the service. |
| `authType` | string | body |  | The type of IAM policy. |
| `idleTimeoutSeconds` | integer | body | range 60..600 | The amount of time, in seconds, that a connection can remain idle before VPC Lattice closes it. |
| `maxRequestDurationSeconds` | integer | body | range 60..1800 | The maximum amount of time, in seconds, that a request to the service can take before VPC Lattice ends it. |
| `failureCode` | string | body |  | The failure code. |
| `failureMessage` | string | body |  | The failure message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceNetwork`

- Retrieves information about the specified service network.
- HTTP: `GET /servicenetworks/{serviceNetworkIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-service-network`
- boto3: `get_service_network` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetServiceNetwork`
- Read-only

Request (`GetServiceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkIdentifier` | string | uri | yes | length 3..2048; pattern `^((sn-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}))$` | The ID or ARN of the service network. |

Response (`GetServiceNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `name` | string | body | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `createdAt` | timestamp | body |  | The date and time that the service network was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time of the last update, in ISO-8601 format. |
| `arn` | string | body | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `authType` | string | body |  | The type of IAM policy. |
| `sharingConfig` | [SharingConfig](shapes-1.md#sharingconfig) | body |  | Specifies if the service network is enabled for sharing. |
| `numberOfAssociatedVPCs` | long | body |  | The number of VPCs associated with the service network. |
| `numberOfAssociatedServices` | long | body |  | The number of services associated with the service network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceNetworkResourceAssociation`

- Retrieves information about the specified association between a service network and a resource configuration.
- HTTP: `GET /servicenetworkresourceassociations/{serviceNetworkResourceAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-service-network-resource-association`
- boto3: `get_service_network_resource_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetServiceNetworkResourceAssociation`
- Read-only

Request (`GetServiceNetworkResourceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkResourceAssociationIdentifier` | string | uri | yes | length 22..2048; pattern `^((snra-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}))$` | The ID of the association. |

Response (`GetServiceNetworkResourceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snra-[0-9a-f]{17}$` | The ID of the association. |
| `arn` | string | body | length 22..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkresourceassociation/snra-[0-9a-f]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `status` | string | body |  | The status of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | body |  | The date and time that the association was created, in ISO-8601 format. |
| `resourceConfigurationId` | string | body | length 22..22; pattern `^rcfg-[0-9a-z]{17}$` | The ID of the resource configuration that is associated with the service network. |
| `resourceConfigurationArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9f\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `resourceConfigurationName` | string | body | length 3..40; pattern `^(?!rcfg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the resource configuration that is associated with the service network. |
| `serviceNetworkId` | string | body | length 3..2048 | The ID of the service network that is associated with the resource configuration. |
| `serviceNetworkArn` | string | body | length 3..2048 | The Amazon Resource Name (ARN) of the service network that is associated with the resource configuration. |
| `serviceNetworkName` | string | body | length 3..100 | The name of the service network that is associated with the resource configuration. |
| `failureReason` | string | body |  | The reason the association request failed. |
| `failureCode` | string | body |  | The failure code. |
| `lastUpdatedAt` | timestamp | body |  | The most recent date and time that the association was updated, in ISO-8601 format. |
| `privateDnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The private DNS entry for the service. This entry includes only the domain name. |
| `privateDnsEnabled` | boolean | body |  | Indicates if private DNS is enabled in the service network resource association. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The DNS entry for the service. |
| `isManagedAssociation` | boolean | body |  | Indicates whether the association is managed by Amazon. |
| `domainVerificationStatus` | string | body |  | The domain verification status in the service network resource association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceNetworkServiceAssociation`

- Retrieves information about the specified association between a service network and a service.
- HTTP: `GET /servicenetworkserviceassociations/{serviceNetworkServiceAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-service-network-service-association`
- boto3: `get_service_network_service_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetServiceNetworkServiceAssociation`
- Read-only

Request (`GetServiceNetworkServiceAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkServiceAssociationIdentifier` | string | uri | yes | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID or ARN of the association. |

Response (`GetServiceNetworkServiceAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 17..2048; pattern `^((snsa-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}))$` | The ID of the service network and service association. |
| `status` | string | body |  | The status of the association. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkserviceassociation/snsa-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | body |  | The date and time that the association was created, in ISO-8601 format. |
| `serviceId` | string | body | length 21..21; pattern `^svc-[0-9a-z]{17}$` | The ID of the service. |
| `serviceName` | string | body | length 3..40; pattern `^(?!svc-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service. |
| `serviceArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service. |
| `serviceNetworkId` | string | body | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `serviceNetworkName` | string | body | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `serviceNetworkArn` | string | body | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `dnsEntry` | [DnsEntry](shapes-1.md#dnsentry) | body |  | The DNS name of the service. |
| `customDomainName` | string | body | length 3..255 | The custom domain name of the service. |
| `failureMessage` | string | body |  | The failure message. |
| `failureCode` | string | body |  | The failure code. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceNetworkVpcAssociation`

- Retrieves information about the specified association between a service network and a VPC.
- HTTP: `GET /servicenetworkvpcassociations/{serviceNetworkVpcAssociationIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-service-network-vpc-association`
- boto3: `get_service_network_vpc_association` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetServiceNetworkVpcAssociation`
- Read-only

Request (`GetServiceNetworkVpcAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceNetworkVpcAssociationIdentifier` | string | uri | yes | length 17..2048; pattern `^((snva-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}))$` | The ID or ARN of the association. |

Response (`GetServiceNetworkVpcAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 22..22; pattern `^snva-[0-9a-z]{17}$` | The ID of the association. |
| `status` | string | body |  | The status of the association. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetworkvpcassociation/snva-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the association. |
| `createdBy` | string | body | length 1..12; pattern `^[0-9]{12}$` | The account that created the association. |
| `createdAt` | timestamp | body |  | The date and time that the association was created, in ISO-8601 format. |
| `serviceNetworkId` | string | body | length 20..20; pattern `^sn-[0-9a-z]{17}$` | The ID of the service network. |
| `serviceNetworkName` | string | body | length 3..63; pattern `^(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the service network. |
| `serviceNetworkArn` | string | body | length 32..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:servicenetwork/sn-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the service network. |
| `vpcId` | string | body | length 5..50; pattern `^vpc-(([0-9a-z]{8})\|([0-9a-z]{17}))$` | The ID of the VPC. |
| `securityGroupIds` | list<string> | body |  | The IDs of the security groups. |
| `privateDnsEnabled` | boolean | body |  | Indicates if private DNS is enabled in the VPC association. |
| `failureMessage` | string | body |  | The failure message. |
| `failureCode` | string | body |  | The failure code. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the association was last updated, in ISO-8601 format. |
| `dnsOptions` | [DnsOptions](shapes-1.md#dnsoptions) | body |  | DNS options for the service network VPC association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTargetGroup`

- Retrieves information about the specified target group.
- HTTP: `GET /targetgroups/{targetGroupIdentifier}` (success 200)
- CLI: `aws vpc-lattice get-target-group`
- boto3: `get_target_group` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:GetTargetGroup`
- Read-only

Request (`GetTargetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetGroupIdentifier` | string | uri | yes | length 17..2048; pattern `^((tg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}))$` | The ID or ARN of the target group. |

Response (`GetTargetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 20..20; pattern `^tg-[0-9a-z]{17}$` | The ID of the target group. |
| `arn` | string | body | length 20..2048; pattern `^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:targetgroup/tg-[0-9a-z]{17}$` | The Amazon Resource Name (ARN) of the target group. |
| `name` | string | body | length 3..128; pattern `^(?!tg-)(?![-])(?!.*[-]$)(?!.*[-]{2})[a-z0-9-]+$` | The name of the target group. |
| `type` | string | body |  | The target group type. |
| `config` | [TargetGroupConfig](shapes-1.md#targetgroupconfig) | body |  | The target group configuration. |
| `createdAt` | timestamp | body |  | The date and time that the target group was created, in ISO-8601 format. |
| `lastUpdatedAt` | timestamp | body |  | The date and time that the target group was last updated, in ISO-8601 format. |
| `status` | string | body |  | The status. |
| `serviceArns` | list<string> | body |  | The Amazon Resource Names (ARNs) of the service. |
| `failureMessage` | string | body |  | The failure message. |
| `failureCode` | string | body |  | The failure code. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessLogSubscriptions`

- Lists the access log subscriptions for the specified service network or service.
- HTTP: `GET /accesslogsubscriptions` (success 200)
- CLI: `aws vpc-lattice list-access-log-subscriptions`
- boto3: `list_access_log_subscriptions` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListAccessLogSubscriptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccessLogSubscriptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | query `resourceIdentifier` | yes | length 17..200; pattern `^((((sn)\|(svc)\|(rcfg))-[0-9a-z]{17})\|(arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:((servicenetwork/sn)\|(resourceconfiguration/rcfg)\|(service/svc))-[0-9a-z]{17}))$` | The ID or ARN of the service network or service. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListAccessLogSubscriptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AccessLogSubscriptionSummary](shapes-1.md#accesslogsubscriptionsummary)> | body |  | Information about the access log subscriptions. |
| `nextToken` | string | body | length 1..2048 | A pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDomainVerifications`

- Lists the domain verifications.
- HTTP: `GET /domainverifications` (success 200)
- CLI: `aws vpc-lattice list-domain-verifications`
- boto3: `list_domain_verifications` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListDomainVerifications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDomainVerificationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListDomainVerificationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DomainVerificationSummary](shapes-1.md#domainverificationsummary)> | body |  | Information about the domain verifications. |
| `nextToken` | string | body | length 1..2048 | A pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListListeners`

- Lists the listeners for the specified service.
- HTTP: `GET /services/{serviceIdentifier}/listeners` (success 200)
- CLI: `aws vpc-lattice list-listeners`
- boto3: `list_listeners` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListListeners`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListListenersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListListenersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ListenerSummary](shapes-1.md#listenersummary)> | body |  | Information about the listeners. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceConfigurations`

- Lists the resource configurations owned by or shared with this account.
- HTTP: `GET /resourceconfigurations` (success 200)
- CLI: `aws vpc-lattice list-resource-configurations`
- boto3: `list_resource_configurations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListResourceConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListResourceConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceGatewayIdentifier` | string | query `resourceGatewayIdentifier` | no | length 17..2048; pattern `^((rgw-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourcegateway/rgw-[0-9a-z]{17}))$` | The ID of the resource gateway for the resource configuration. |
| `resourceConfigurationGroupIdentifier` | string | query `resourceConfigurationGroupIdentifier` | no | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID of the resource configuration of type `Group`. |
| `domainVerificationIdentifier` | string | query `domainVerificationIdentifier` | no | length 20..2048; pattern `^((dv-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:domainverification/dv-[a-fA-F0-9]{17}))$` | The domain verification ID. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum page size. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListResourceConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ResourceConfigurationSummary](shapes-1.md#resourceconfigurationsummary)> | body |  | Information about the resource configurations. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceEndpointAssociations`

- Lists the associations for the specified VPC endpoint.
- HTTP: `GET /resourceendpointassociations` (success 200)
- CLI: `aws vpc-lattice list-resource-endpoint-associations`
- boto3: `list_resource_endpoint_associations` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListResourceEndpointAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListResourceEndpointAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceConfigurationIdentifier` | string | query `resourceConfigurationIdentifier` | yes | length 20..2048; pattern `^((rcfg-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceconfiguration/rcfg-[0-9a-z]{17}))$` | The ID for the resource configuration associated with the VPC endpoint. |
| `resourceEndpointAssociationIdentifier` | string | query `resourceEndpointAssociationIdentifier` | no | length 21..2048; pattern `^((rea-[0-9a-f]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:resourceendpointassociation/rea-[0-9a-f]{17}))$` | The ID of the association. |
| `vpcEndpointId` | string | query `vpcEndpointId` | no | length 22..22; pattern `^vpce-[0-9a-f]{17}$` | The ID of the VPC endpoint in the association. |
| `vpcEndpointOwner` | string | query `vpcEndpointOwner` | no | length 12..12; pattern `^\d{12}$` | The owner of the VPC endpoint in the association. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum page size. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListResourceEndpointAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ResourceEndpointAssociationSummary](shapes-1.md#resourceendpointassociationsummary)> | body |  | Information about the VPC endpoint associations. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceGateways`

- Lists the resource gateways that you own or that were shared with you.
- HTTP: `GET /resourcegateways` (success 200)
- CLI: `aws vpc-lattice list-resource-gateways`
- boto3: `list_resource_gateways` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListResourceGateways`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListResourceGatewaysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum page size. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Response (`ListResourceGatewaysResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ResourceGatewaySummary](shapes-1.md#resourcegatewaysummary)> | body |  | Information about the resource gateways. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRules`

- Lists the rules for the specified listener.
- HTTP: `GET /services/{serviceIdentifier}/listeners/{listenerIdentifier}/rules` (success 200)
- CLI: `aws vpc-lattice list-rules`
- boto3: `list_rules` (client `vpc-lattice`)
- IAM actions: `vpc-lattice:ListRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceIdentifier` | string | uri | yes | length 17..2048; pattern `^((svc-[0-9a-z]{17})\|(arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}))$` | The ID or ARN of the service. |
| `listenerIdentifier` | string | uri | yes | length 20..2048; pattern `^((listener-[0-9a-z]{17})\|(^arn:[a-z0-9\-]+:vpc-lattice:[a-zA-Z0-9\-]+:\d{12}:service/svc-[0-9a-z]{17}/listener/listener-[0-9a-z]{17}$))$` | The ID or ARN of the listener. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A pagination token for the next page of results. |

Response (`ListRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[RuleSummary](shapes-1.md#rulesummary)> | body |  | Information about the rules. |
| `nextToken` | string | body | length 1..2048 | If there are additional results, a pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/vpc-lattice/service/2022-11-30/vpc-lattice-2022-11-30.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/vpc-lattice/2022-11-30/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/vpc-lattice/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
