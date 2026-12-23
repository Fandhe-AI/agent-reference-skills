---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json
---

# AWS Network Firewall data types (network-firewall) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `network-firewall`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json#L42-L52 (shape `AZSyncState`, lines 42-52 of the model file, verbatim):

```json
    "com.amazonaws.networkfirewall#AZSyncState": {
      "type": "structure",
      "members": {
        "Attachment": {
          "target": "com.amazonaws.networkfirewall#Attachment"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The status of the firewall endpoint defined by a <code>VpcEndpointAssociation</code>. </p>"
      }
    },
```

## Options / Props

### AZSyncState

- Kind: structure
- The status of the firewall endpoint defined by a `VpcEndpointAssociation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-1.md#attachment) | no |  |  |

### ActionDefinition

- Kind: structure
- A custom action to use in stateless rule actions settings. This is used in CustomAction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublishMetricAction` | [PublishMetricAction](shapes-1.md#publishmetricaction) | no |  | Stateless inspection criteria that publishes the specified metrics to Amazon CloudWatch for the matching packet. This setting defines a CloudWatch dimension value to be published.<br>You can pair this custom action with any of the standard stateless rule actions. For example, you could pair this in a rule action with the standard action that forwards the packet for stateful inspection. Then, when a packet matches the rule, Network Firewall publishes metrics for the packet and forwards it. |

### ActionScope

- Kind: enum

| Value | Description |
|---|---|
| `FLOW` |  |
| `TX` |  |
| `HOOK` |  |
| `PACKET` |  |

### Address

- Kind: structure
- A single IP address specification. This is used in the MatchAttributes source and destination specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressDefinition` | string | yes | length 1..255; pattern `^([a-fA-F\d:\.]+($\|/\d{1,3}))$` | Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network Firewall supports all address ranges for IPv4 and IPv6.<br>Examples:<br>- To configure Network Firewall to inspect for the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- To configure Network Firewall to inspect for IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- To configure Network Firewall to inspect for the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- To configure Network Firewall to inspect for IP addresses from 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing). |

### AddressTranslations

- Kind: structure
- The public IP addresses that an internet gateway firewall uses for network address translation in one Availability Zone. Resources that don't have a public IP address reach the internet through these addresses. Network Firewall manages the addresses for you: it allocates them in your account and adds or removes addresses automatically based on traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicIPv6Addresses` | list<string> | no |  | The public IPv6 addresses that the internet gateway firewall uses for network address translation in this Availability Zone. |
| `PublicIPv4Addresses` | list<string> | no |  | The public IPv4 addresses that the internet gateway firewall uses for network address translation in this Availability Zone. |

### AnalysisReport

- Kind: structure
- A report that captures key activity from the last 30 days of network traffic monitored by your firewall.<br>You can generate up to one report per traffic type, per 30 day period. For example, when you successfully create an HTTP traffic report, you cannot create another HTTP traffic report until 30 days pass. Alternatively, if you generate a report that combines metrics on both HTTP and HTTPS traffic, you cannot create another report for either traffic type until 30 days pass.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisReportId` | string | no | length 1..128; pattern `^\S+$` | The unique ID of the query that ran when you requested an analysis report. |
| `AnalysisType` | [EnabledAnalysisType](shapes-1.md#enabledanalysistype) | no |  | The type of traffic that will be used to generate a report. |
| `ReportTime` | timestamp | no |  | The date and time the analysis report was ran. |
| `Status` | string | no |  | The status of the analysis report you specify. Statuses include `RUNNING`, `COMPLETED`, or `FAILED`. |

### AnalysisResult

- Kind: structure
- The analysis result for Network Firewall's stateless rule group analyzer. Every time you call CreateRuleGroup, UpdateRuleGroup, or DescribeRuleGroup on a stateless rule group, Network Firewall analyzes the stateless rule groups in your account and identifies the rules that might adversely effect your firewall's functionality. For example, if Network Firewall detects a rule that's routing traffic asymmetrically, which impacts the service's ability to properly process traffic, the service includes the rule in a list of analysis results.<br>The `AnalysisResult` data type is not related to traffic analysis reports you generate using StartAnalysisReport. For information on traffic analysis report results, see AnalysisTypeReportResult.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentifiedRuleIds` | list<string> | no |  | The priority number of the stateless rules identified in the analysis. |
| `IdentifiedType` | [IdentifiedType](shapes-1.md#identifiedtype) | no |  | The types of rule configurations that Network Firewall analyzes your rule groups for. Network Firewall analyzes stateless rule groups for the following types of rule configurations:<br>- `STATELESS_RULE_FORWARDING_ASYMMETRICALLY`<br>Cause: One or more stateless rules with the action `pass` or `forward` are forwarding traffic asymmetrically. Specifically, the rule's set of source IP addresses or their associated port numbers, don't match the set of destination IP addresses or their associated port numbers.<br>To mitigate: Make sure that there's an existing return path. For example, if the rule allows traffic from source 10.1.0.0/24 to destination 20.1.0.0/24, you should allow return traffic from source 20.1.0.0/24 to destination 10.1.0.0/24.<br>- `STATELESS_RULE_CONTAINS_TCP_FLAGS`<br>Cause: At least one stateless rule with the action `pass` or`forward` contains TCP flags that are inconsistent in the forward and return directions.<br>To mitigate: Prevent asymmetric routing issues caused by TCP flags by following these actions:<br>- Remove unnecessary TCP flag inspections from the rules.<br>- If you need to inspect TCP flags, check that the rules correctly account for changes in TCP flags throughout the TCP connection cycle, for example `SYN` and `ACK` flags used in a 3-way TCP handshake. |
| `AnalysisDetail` | string | no |  | Provides analysis details for the identified rule. |

### Attachment

- Kind: structure
- The definition and status of the firewall endpoint for a single subnet. In each configured subnet, Network Firewall instantiates a firewall endpoint to handle network traffic.<br>This data type is used for any firewall endpoint type:<br>- For `Firewall.SubnetMappings`, this `Attachment` is part of the `FirewallStatus` sync states information. You define firewall subnets using `CreateFirewall` and `AssociateSubnets`.<br>- For `VpcEndpointAssociation`, this `Attachment` is part of the `VpcEndpointAssociationStatus` sync states information. You define these subnets using `CreateVpcEndpointAssociation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | length 1..128; pattern `^subnet-[0-9a-f]+$` | The unique identifier of the subnet that you've specified to be used for a firewall endpoint. |
| `EndpointId` | string | no |  | The identifier of the firewall endpoint that Network Firewall has instantiated in the subnet. You use this to identify the firewall endpoint in the VPC route tables, when you redirect the VPC traffic through the endpoint. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The current status of the firewall endpoint instantiation in the subnet.<br>When this value is `READY`, the endpoint is available to handle network traffic. Otherwise, this value reflects its state, for example `CREATING` or `DELETING`.<br>For an internet gateway firewall, `STANDBY` indicates an Availability Zone that has no resources yet. Network Firewall provisions the endpoint there when the first resource is launched in that Availability Zone. |
| `StatusMessage` | string | no |  | If Network Firewall fails to create or delete the firewall endpoint in the subnet, it populates this with the reason for the error or failure and how to resolve it. A `FAILED` status indicates a non-recoverable state, and a `ERROR` status indicates an issue that you can fix. Depending on the error, it can take as many as 15 minutes to populate this field. For more information about the causes for failiure or errors and solutions available for this field, see [Troubleshooting firewall endpoint failures](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-troubleshooting-endpoint-failures.html) in the Network Firewall Developer Guide. |
| `DnsName` | string | no |  | The proxy DNS name of a proxy mode firewall. Your clients send proxy requests to the firewall at this name. It's your `ProxySettings` `DomainName` if you specified one, or a name that Network Firewall generates in the format `proxy-id.nfw.region.amazonaws.com`.<br>The firewall has one proxy DNS name for every Availability Zone and VPC that it serves. In each Availability Zone, the name resolves to the firewall endpoint in that Availability Zone, so traffic stays in your client's Availability Zone. Your clients must use the VPC's Route 53 Resolver. |

### AttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `ERROR` |  |
| `SCALING` |  |
| `READY` |  |
| `STANDBY` |  |

### AvailabilityZoneMapping

- Kind: structure
- Defines the mapping between an Availability Zone and a firewall endpoint for a transit gateway-attached firewall. Each mapping represents where the firewall can process traffic. You use these mappings when calling `CreateFirewall`, `AssociateAvailabilityZones`, and `DisassociateAvailabilityZones`.<br>To retrieve the current Availability Zone mappings for a firewall, use `DescribeFirewall`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | yes | length 1..128; pattern `^\S+$` | The ID of the Availability Zone where the firewall endpoint is located. For example, `us-east-2a`. The Availability Zone must be in the same Region as the transit gateway. |

### AvailabilityZoneMetadata

- Kind: structure
- High-level information about an Availability Zone where the firewall has an endpoint defined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPAddressType` | [IPAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the Firewall subnet in the Availability Zone. You can't change the IP address type after you create the subnet. |

### CIDRSummary

- Kind: structure
- Summarizes the CIDR blocks used by the IP set references in a firewall. Network Firewall calculates the number of CIDRs by taking an aggregated count of all CIDRs used by the IP sets you are referencing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailableCIDRCount` | integer | no | range 0..1000000 | The number of CIDR blocks available for use by the IP set references in a firewall. |
| `UtilizedCIDRCount` | integer | no | range 0..1000000 | The number of CIDR blocks used by the IP set references in a firewall. |
| `IPSetReferences` | map<string, [IPSetMetadata](shapes-1.md#ipsetmetadata)> | no |  | The list of the IP set references used by a firewall. |

### CapacityUsageSummary

- Kind: structure
- The capacity usage summary of the resources used by the ReferenceSets in a firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CIDRs` | [CIDRSummary](shapes-1.md#cidrsummary) | no |  | Describes the capacity usage of the CIDR blocks used by the IP set references in a firewall. |

### CheckCertificateRevocationStatusActions

- Kind: structure
- Defines the actions to take on the SSL/TLS connection if the certificate presented by the server in the connection has a revoked or unknown status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RevokedStatusAction` | [RevocationCheckAction](shapes-1.md#revocationcheckaction) | no |  | Configures how Network Firewall processes traffic when it determines that the certificate presented by the server in the SSL/TLS connection has a revoked status.<br>- PASS - Allow the connection to continue, and pass subsequent packets to the stateful engine for inspection.<br>- DROP - Network Firewall closes the connection and drops subsequent packets for that connection.<br>- REJECT - Network Firewall sends a TCP reject packet back to your client. The service closes the connection and drops subsequent packets for that connection. `REJECT` is available only for TCP traffic. |
| `UnknownStatusAction` | [RevocationCheckAction](shapes-1.md#revocationcheckaction) | no |  | Configures how Network Firewall processes traffic when it determines that the certificate presented by the server in the SSL/TLS connection has an unknown status, or a status that cannot be determined for any other reason, including when the service is unable to connect to the OCSP and CRL endpoints for the certificate.<br>- PASS - Allow the connection to continue, and pass subsequent packets to the stateful engine for inspection.<br>- DROP - Network Firewall closes the connection and drops subsequent packets for that connection.<br>- REJECT - Network Firewall sends a TCP reject packet back to your client. The service closes the connection and drops subsequent packets for that connection. `REJECT` is available only for TCP traffic. |

### ConfigurationSyncState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_SYNC` |  |
| `CAPACITY_CONSTRAINED` |  |

### ContainerAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `UPDATING` |  |

### ContainerAssociationSummary

- Kind: structure
- The metadata for a container association returned by `ListContainerAssociations`. Contains the ARN and name that you use to identify the container association in other operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the container association. |
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the container association. |

### ContainerAttribute

- Kind: structure
- A key-value filter pair used in container association monitoring configurations to narrow which containers are tracked. The key must match exactly. The value can be an exact value or a wildcard pattern.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..256; pattern `^\S+$` | The attribute key to filter on. For Amazon EKS, specify `namespace` to filter by namespace, or specify a Kubernetes label key. For Amazon ECS, specify a container instance attribute name. Keys don't support wildcards.<br>Valid characters are letters, numbers, spaces, hyphens (`-`), underscores (`_`), periods (`.`), forward slashes (`/`), and colons (`:`). |
| `Value` | string | yes | length 1..256; pattern `^\S+$` | The attribute value to match. You can specify an exact value, such as `payments-api`, or a wildcard pattern, such as `payments-*`.<br>Valid characters are letters, numbers, spaces, hyphens (`-`), underscores (`_`), periods (`.`), forward slashes (`/`), colons (`:`), asterisks (`*`), and backslashes (`\`).<br>Network Firewall evaluates the value using the following rules:<br>- An asterisk (`*`) matches zero or more characters. For example, `payments-*` matches `payments-`, `payments-api`, and `payments-api-v2`, and `*-prod` matches `web-prod`.<br>- The pattern must match the entire value. For example, `payments-*` doesn't match `my-payments-api`. To match a value that contains `payments` anywhere, use `*payments*`.<br>- Matching is case sensitive. For example, `Payments-*` doesn't match `payments-api`.<br>- To match a literal asterisk, escape it with a backslash (`\*`). To match a literal backslash, use `\\`. A backslash followed by any other character matches a literal backslash followed by that character.<br>- A wildcard pattern matches only containers that have the attribute. For example, a filter with key `app` and value `*` matches every container that has an `app` label, but doesn't match a container without an `app` label.<br>- A value that doesn't contain `*` or `\` matches only that exact value.<br>A value can contain at most 10 unescaped asterisks. Escaped asterisks (`\*`) don't count toward this limit. A value can't end with a single unescaped backslash. |

### ContainerMonitoringConfiguration

- Kind: structure
- Contains the monitoring configuration for a single cluster in a container association. Specifies the cluster ARN and either optional attribute filters or optional attribute filter groups to narrow which containers are tracked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 1..256; pattern `^arn:aws` | The ARN of the Amazon ECS or Amazon EKS cluster to monitor. The cluster must be in the same Region and account as the container association. |
| `AttributeFilters` | list<[ContainerAttribute](shapes-1.md#containerattribute)> | no |  | Specifies key-value pairs that filter which containers Network Firewall tracks. Network Firewall tracks a container only if it matches every filter in the list. You can specify either `AttributeFilters` or `AttributeFilterGroups`, but not both. For Amazon EKS, you can filter by namespace and Kubernetes labels. For Amazon ECS, you can filter by container instance attributes (EC2 launch type only).<br>Attribute values can contain wildcard patterns, for example `payments-*`. Attribute keys must match exactly. |
| `AttributeFilterGroups` | list<[ContainerAttributeFilterGroup](shapes-2.md#containerattributefiltergroup)> | no | length 0..10 | Specifies groups of key-value filters that select which containers Network Firewall tracks. Network Firewall tracks a container if it matches every filter in at least one group. You can specify up to 10 groups. You can specify either `AttributeFilters` or `AttributeFilterGroups`, but not both. For Amazon EKS, you can filter by namespace and Kubernetes labels. For Amazon ECS, you can filter by container instance attributes (EC2 launch type only).<br>Attribute values can contain wildcard patterns, for example `payments-*`. Attribute keys must match exactly. |

### ContainerMonitoringType

- Kind: enum

| Value | Description |
|---|---|
| `ECS` |  |
| `EKS` |  |

### ContextFilters

- Kind: structure
- Filters for `ListResourcesInContextStore`. Both filters are optional. If you specify both, Network Firewall returns only the resources that match both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | pattern `^[a-z]{2}(-[a-z]+)+-\d+$` | The Amazon Web Services Region of the resources to return, for example `us-east-1`. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource to return. Each resource type corresponds to the `ContextType` that Network Firewall reports for the resource:<br>- `SecurityGroup` - Security groups. Reported with the `SegmentId` context type.<br>- `VPC` - VPCs. Reported with the `ResourceId` context type.<br>- `Subnet` - Subnets. Reported with the `Subnet` context type.<br>- `TGWAttachment` - Transit gateway attachments. Reported with the `Attachment` context type. |

### ContextSet

- Kind: structure
- A list of resource identifiers from the context store that is associated with the firewall. Use a context set to write stateful rules against Amazon Web Services resources instead of IP addresses. This is part of a RuleVariables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | list<string> | yes | length 1..1000 | The list of resource identifiers. Each entry is the ID of a resource that the context store records, for example `vpc-1234567890abcdef0`, `subnet-1234567890abcdef0`, `sg-1234567890abcdef0`, or `tgw-attach-1234567890abcdef0`. You can specify 1-1,000 entries. |

### ContextStore

- Kind: structure
- Contains details about a context store, including its unique identifier and the account that owns it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextStoreId` | string | yes |  | The unique identifier of the context store. Use this value in `ListResourcesInContextStore` to list the resources that the context store records. |
| `ContextStoreOwnerAccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account that owns the context store. |

### ContextStoreSyncState

- Kind: structure
- The synchronization state of a firewall's context sets with its context store. This indicates whether the resource identifiers in the firewall's context sets resolve to resources that the context store records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncStatus` | [ContextStoreSyncStatus](shapes-1.md#contextstoresyncstatus) | no |  | The synchronization status of the firewall's context sets. Valid values:<br>- `SYNCING` - The firewall is applying the latest context store data.<br>- `FULLY_RESOLVED` - All resource identifiers in the firewall's context sets resolve to resources in the context store.<br>- `PARTIALLY_RESOLVED` - Some resource identifiers in the firewall's context sets don't resolve to resources in the context store.<br>- `SYNC_FAILED` - The firewall couldn't sync with the context store. For details, see `StatusMessage`. |
| `StatusMessage` | string | no |  | A message that provides additional information about the synchronization status, particularly when the status is not `FULLY_RESOLVED`. |

### ContextStoreSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `SYNCING` |  |
| `PARTIALLY_RESOLVED` |  |
| `FULLY_RESOLVED` |  |
| `SYNC_FAILED` |  |
| `UNRESOLVED` |  |

### ContextType

- Kind: enum

| Value | Description |
|---|---|
| `ResourceId` |  |
| `SegmentId` |  |
| `Subnet` |  |
| `Attachment` |  |

### CustomAction

- Kind: structure
- An optional, non-standard action to use for stateless packet handling. You can define this in addition to the standard action that you must specify.<br>You define and name the custom actions that you want to be able to use, and then you reference them by name in your actions settings.<br>You can use custom actions in the following places:<br>- In a rule group's StatelessRulesAndCustomActions specification. The custom actions are available for use by name inside the `StatelessRulesAndCustomActions` where you define them. You can use them for your stateless rule actions to specify what to do with a packet that matches the rule's match attributes.<br>- In a FirewallPolicy specification, in `StatelessCustomActions`. The custom actions are available for use inside the policy where you define them. You can use them for the policy's default stateless actions settings to specify what to do with packets that don't match any of the policy's stateless rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9]+$` | The descriptive name of the custom action. You can't change the name of a custom action after you create it. |
| `ActionDefinition` | [ActionDefinition](shapes-1.md#actiondefinition) | yes |  | The custom action associated with the action name. |

### DNSExpiryExceptionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `REJECT` |  |
| `DROP` |  |
| `CONTINUE` |  |

### DecryptionAction

- Kind: enum

| Value | Description |
|---|---|
| `DECRYPT` |  |
| `BYPASS` |  |

### Dimension

- Kind: structure
- The value to use in an Amazon CloudWatch custom metric dimension. This is used in the `PublishMetrics` CustomAction. A CloudWatch custom metric dimension is a name/value pair that's part of the identity of a metric.<br>Network Firewall sets the dimension name to `CustomAction` and you provide the dimension value.<br>For more information about CloudWatch custom metric dimensions, see [Publishing Custom Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html#usingDimensions) in the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_ ]+$` | The value to use in the custom metric dimension. |

### DomainMatch

- Kind: structure
- The domains that a ServerCertificateScope matches for SSL/TLS inspection on a proxy mode firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domains` | list<string> | yes | length 1..50 | The domains to match. You can specify an exact domain, such as `example.com`, or a domain with a single leading wildcard label, such as `*.example.com`. You can specify from 1 to 50 domains, and each domain can be up to 255 characters long. |

### EnabledAnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `TLS_SNI` |  |
| `HTTP_HOST` |  |

### EncryptionConfiguration

- Kind: structure
- A complex type that contains optional Amazon Web Services Key Management Service (KMS) encryption settings for your Network Firewall resources. Your data is encrypted by default with an Amazon Web Services owned key that Amazon Web Services owns and manages for you. You can use either the Amazon Web Services owned key, or provide your own customer managed key. To learn more about KMS encryption of your Network Firewall resources, see [Encryption at rest with Amazon Web Services Key Managment Service](https://docs.aws.amazon.com/kms/latest/developerguide/kms-encryption-at-rest.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048; pattern `\S` | The ID of the Amazon Web Services Key Management Service (KMS) customer managed key. You can use any of the key identifiers that KMS supports, unless you're using a key that's managed by another account. If you're using a key managed by another account, then specify the key ARN. For more information, see [Key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id) in the Amazon Web Services KMS Developer Guide. |
| `Type` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | The type of Amazon Web Services KMS key to use for encryption of your Network Firewall resources. |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_KMS` |  |
| `AWS_OWNED_KMS_KEY` |  |

### EnforcementMode

- Kind: enum

| Value | Description |
|---|---|
| `POLICY_CONTROLLED` |  |

### FirewallMetadata

- Kind: structure
- High-level information about a firewall, returned by operations like create and describe. You can use the information provided in the metadata to retrieve and manage a firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `TransitGatewayAttachmentId` | string | no | length 1..128; pattern `^tgw-attach-[0-9a-z]+$` | The unique identifier of the transit gateway attachment associated with this firewall. This field is only present for transit gateway-attached firewalls. |

### FirewallPolicyError

- Kind: structure
- A configuration error that Network Firewall detected for a firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [FirewallPolicyErrorCode](shapes-1.md#firewallpolicyerrorcode) | yes |  | The error code identifies the type of error. Valid values are the following:<br>- `DNS_FIREWALL_RULE_GROUP_UNAVAILABLE` – The Amazon Route 53 Resolver DNS Firewall rule group that resolved IP validation references is unavailable, for example, because it was deleted or is no longer accessible from your account. Update the rule group ID or remove the resolved IP validation configuration.<br>- `ROUTE53_RESOLVED_IP_VALIDATION_MISSING` – An associated stateful rule group uses the `aws_route_53_resolved_domain` keyword, but the policy doesn't have resolved IP validation configured. The affected rules are inactive until you add resolved IP validation to the policy or remove the keyword rules. |
| `Message` | string | yes | length 1..256; pattern `^[a-zA-Z0-9- ]+$` | A description of the error and how to resolve it. |
| `ResourceId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_.-]+$` | The ID of the resource that the error relates to, when applicable. For example, for `DNS_FIREWALL_RULE_GROUP_UNAVAILABLE` this is the Amazon Route 53 Resolver DNS Firewall rule group ID. |

### FirewallPolicyErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `DNS_FIREWALL_RULE_GROUP_UNAVAILABLE` |  |
| `ROUTE53_RESOLVED_IP_VALIDATION_MISSING` |  |

### FirewallPolicyMetadata

- Kind: structure
- High-level information about a firewall policy, returned by operations like create and describe. You can use the information provided in the metadata to retrieve and manage a firewall policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it. |
| `Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy. |

### FirewallPolicyV2Metadata

- Kind: structure
- High-level information about a Next Generation policy, returned in a list of policies. To retrieve the policy's full properties, rule groups, and settings, use the Next Generation policy describe operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it. |
| `Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Next Generation policy. |

### FirewallRule

- Kind: structure
- A single structured firewall engine rule, for use in a firewall engine rule group or as an embedded rule in a Next Generation policy. A firewall rule accepts, drops, or rejects traffic at a connection-state hook. For more information about authoring firewall engine rules, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [FirewallRuleAction](shapes-1.md#firewallruleaction) | yes |  | The action that the firewall engine takes on traffic that matches the rule. The firewall engine supports the following actions:<br>- `ACCEPT` - Allow the traffic.<br>- `DROP` - Block the traffic and discontinue inspection.<br>- `REJECT` - Block the traffic and send a TCP reset packet back to the client.<br>- `REJECT_DST` - Block the traffic and send a TCP reset packet to the destination.<br>- `REJECT_BOTH` - Block the traffic and send a TCP reset packet to both the client and the destination.<br>You combine the action with an action scope, for example `accept:flow`. To send accepted traffic straight to its destination and skip the IPS engine, pair an accept action with the `BypassIPSEnabled` setting. For more information, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide. |
| `ActionScope` | [ActionScope](shapes-1.md#actionscope) | yes |  | The scope that controls how much of the matched traffic the action applies to. The valid scopes depend on the action: `ACCEPT` supports all four scopes, and `DROP`, `REJECT`, `REJECT_DST`, and `REJECT_BOTH` support only `PACKET` and `FLOW`.<br>- `PACKET` - The current packet only.<br>- `HOOK` - The current hook only. The firewall engine evaluates the connection again at the next hook.<br>- `TX` - The current transaction. The firewall engine continues to evaluate later transactions on the connection.<br>- `FLOW` - The entire connection. For an accept action, the connection skips the firewall engine's remaining hooks and advances to the IPS engine.<br>In a Suricata-compatible rule string, you write the scope in lowercase, for example `accept:flow`. |
| `Hook` | [HookKey](shapes-1.md#hookkey) | yes |  | The connection-state hook at which the firewall engine evaluates the rule. The hook encodes both the protocol and the connection state, for example a TCP hook or a TLS `client_hello` hook. For the hooks that the firewall engine supports and how they map to the connection lifecycle, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide and the [Suricata firewall mode documentation](https://suricata.readthedocs.io/en/suricata-8.0.3/firewall/firewall-design.html). |
| `Protocol` | [FirewallRuleProtocol](shapes-1.md#firewallruleprotocol) | yes |  | The protocol of the rule's hook. The protocol is derived from the hook and must match the hook's protocol prefix. Network Firewall rejects a rule whose protocol doesn't match its hook. |
| `SourceIPs` | string | no | length 1..1024; pattern `^.*$` | The source IP addresses and address ranges to inspect for, in CIDR notation. A firewall rule always compiles to a forward-direction rule, so you express inbound compared to outbound traffic through the source and destination addresses. |
| `DestIPs` | string | no | length 1..1024; pattern `^.*$` | The destination IP addresses and address ranges to inspect for, in CIDR notation. A firewall rule always compiles to a forward-direction rule, so you express inbound compared to outbound traffic through the source and destination addresses. |
| `SourcePorts` | string | no | length 1..1024; pattern `^.*$` | The source ports to inspect for. |
| `DestPorts` | string | no | length 1..1024; pattern `^.*$` | The destination ports to inspect for. |
| `RuleOptions` | list<[RuleOption](shapes-1.md#ruleoption)> | no |  | Additional options for the rule. These are the Suricata `RuleOptions` settings, such as the signature ID (`sid`) and match keywords. |
| `AcceptPriorHooks` | boolean | no |  | Whether Network Firewall automatically accepts the earlier application-layer hooks that a connection must pass to reach this rule's hook. Because the firewall engine is drop by default, accepting prior hooks lets you author a single rule for the hook you care about, instead of also authoring a rule for each earlier hook. This setting accepts the earlier application-layer hooks only; it doesn't accept the TCP layer. For more information, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide. |
| `AlertEnabled` | boolean | no |  | Specifies whether the rule also generates an alert log for the traffic that it matches. Turning on alerting adds a secondary alert action to the rule, so that Network Firewall logs the match in addition to taking the rule's primary action. |
| `BypassIPSEnabled` | boolean | no |  | Specifies whether an accepted connection bypasses the IPS engine. By default, traffic that the firewall engine accepts advances to the IPS engine for threat inspection. When you turn on this setting for an accept rule, the accepted traffic goes straight to its destination without IPS inspection. You can set the bypass only on accept rules, and it uses the same scope as the rule's accept action; only the `flow` and `packet` scopes support a bypass. For more information, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide. |
| `RuleMetadata` | [RuleMetadata](shapes-1.md#rulemetadata) | no |  | Optional metadata for the rule: whether the rule is enabled and a description. Metadata doesn't change how the rule matches or acts on traffic. |

### FirewallRuleAction

- Kind: enum

| Value | Description |
|---|---|
| `ACCEPT` |  |
| `DROP` |  |
| `REJECT` |  |
| `REJECT_DST` |  |
| `REJECT_BOTH` |  |

### FirewallRuleProtocol

- Kind: enum

| Value | Description |
|---|---|
| `IP` |  |
| `TCP` |  |
| `UDP` |  |
| `ICMP` |  |
| `HTTP` |  |
| `FTP` |  |
| `TLS` |  |
| `SMB` |  |
| `DNS` |  |
| `DCERPC` |  |
| `SSH` |  |
| `SMTP` |  |
| `MSN` |  |
| `KRB5` |  |
| `IKEV2` |  |
| `TFTP` |  |
| `NTP` |  |
| `DHCP` |  |
| `HTTP2` |  |
| `QUIC` |  |
| `ICMPV4` |  |
| `ICMPV6` |  |
| `SCTP` |  |
| `IPV4` |  |
| `IPV6` |  |
| `DOH2` |  |
| `FTP_DATA` |  |
| `NFS` |  |
| `RDP` |  |
| `RFB` |  |
| `MQTT` |  |
| `PGSQL` |  |
| `SNMP` |  |
| `TELNET` |  |
| `WEBSOCKET` |  |
| `LDAP` |  |
| `POP3` |  |
| `MDNS` |  |
| `BITTORRENT_DHT` |  |
| `DNP3` |  |

### FirewallStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `DELETING` |  |
| `READY` |  |
| `FAILED` |  |
| `STANDBY` |  |

### FirewallType

- Kind: enum

| Value | Description |
|---|---|
| `FIREWALL` |  |
| `IGW_FIREWALL` |  |

### Flow

- Kind: structure
- Any number of arrays, where each array is a single flow identified in the scope of the operation. If multiple flows were in the scope of the operation, multiple `Flows` arrays are returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddress` | [Address](shapes-1.md#address) | no |  |  |
| `DestinationAddress` | [Address](shapes-1.md#address) | no |  |  |
| `SourcePort` | string | no | length 1..1024; pattern `^.*$` | The source port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |
| `DestinationPort` | string | no | length 1..1024; pattern `^.*$` | The destination port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |
| `Protocol` | string | no | length 1..12; pattern `^.*$` | The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If not specified, this matches with any protocol. |
| `Age` | integer | no |  | Returned as info about age of the flows identified by the flow operation. |
| `PacketCount` | integer | no |  | Returns the total number of data packets received or transmitted in a flow. |
| `ByteCount` | long | no | model default `0` | Returns the number of bytes received or transmitted in a specific flow. |

### FlowFilter

- Kind: structure
- Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceAddress` | [Address](shapes-1.md#address) | no |  |  |
| `DestinationAddress` | [Address](shapes-1.md#address) | no |  |  |
| `SourcePort` | string | no | length 1..1024; pattern `^.*$` | The source port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |
| `DestinationPort` | string | no | length 1..1024; pattern `^.*$` | The destination port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |
| `Protocols` | list<string> | no |  | The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If not specified, this matches with any protocol. |

### FlowOperation

- Kind: structure
- Contains information about a flow operation, such as related statuses, unique identifiers, and all filters defined in the operation.<br>Flow operations let you manage the flows tracked in the flow table, also known as the firewall table.<br>A flow is network traffic that is monitored by a firewall, either by stateful or stateless rules. For traffic to be considered part of a flow, it must share Destination, DestinationPort, Direction, Protocol, Source, and SourcePort.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumFlowAgeInSeconds` | integer | no |  | The reqested `FlowOperation` ignores flows with an age (in seconds) lower than `MinimumFlowAgeInSeconds`. You provide this for start commands. |
| `FlowFilters` | list<[FlowFilter](shapes-1.md#flowfilter)> | no |  | Defines the scope a flow operation. You can use up to 20 filters to configure a single flow operation. |

### FlowOperationMetadata

- Kind: structure
- An array of objects with metadata about the requested `FlowOperation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowOperationId` | string | no | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the flow operation. This ID is returned in the responses to start and list commands. You provide to describe commands. |
| `FlowOperationType` | [FlowOperationType](shapes-1.md#flowoperationtype) | no |  | Defines the type of `FlowOperation`. |
| `FlowRequestTimestamp` | timestamp | no |  | A timestamp indicating when the Suricata engine identified flows impacted by an operation. |
| `FlowOperationStatus` | [FlowOperationStatus](shapes-1.md#flowoperationstatus) | no |  | Returns the status of the flow operation. This string is returned in the responses to start, list, and describe commands.<br>If the status is `COMPLETED_WITH_ERRORS`, results may be returned with any number of `Flows` missing from the response. If the status is `FAILED`, `Flows` returned will be empty. |

### FlowOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED_WITH_ERRORS` |  |

### FlowOperationType

- Kind: enum

| Value | Description |
|---|---|
| `FLOW_FLUSH` |  |
| `FLOW_CAPTURE` |  |

### FlowTimeouts

- Kind: structure
- Describes the amount of time that can pass without any traffic sent through the firewall before the firewall determines that the connection is idle and Network Firewall removes the flow entry from its flow table. When you update this value, existing connections will be treated according to your stream exception policy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TcpIdleTimeoutSeconds` | integer | no |  | The number of seconds that can pass without any TCP traffic sent through the firewall before the firewall determines that the connection is idle. After the idle timeout passes, data packets are dropped, however, the next TCP SYN packet is considered a new flow and is processed by the firewall. Clients or targets can use TCP keepalive packets to reset the idle timeout.<br>You can define the `TcpIdleTimeoutSeconds` value to be between 60 and 6000 seconds. If no value is provided, it defaults to 350 seconds. |

### GeneratedRulesType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOWLIST` |  |
| `DENYLIST` |  |
| `REJECTLIST` |  |
| `ALERTLIST` |  |

### Hits

- Kind: structure
- Attempts made to a access domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | model default `0` | The number of attempts made to access a domain. |

### HookKey

- Kind: enum

| Value | Description |
|---|---|
| `TCP_ALL` |  |
| `TCP_FLOW_START` |  |
| `TCP_PRE_FLOW` |  |
| `TCP_PRE_STREAM` |  |
| `SCTP_ALL` |  |
| `SCTP_FLOW_START` |  |
| `SCTP_PRE_FLOW` |  |
| `SCTP_PRE_STREAM` |  |
| `IPV6_ALL` |  |
| `IPV6_FLOW_START` |  |
| `IPV6_PRE_FLOW` |  |
| `IPV6_PRE_STREAM` |  |
| `ICMPV6_ALL` |  |
| `ICMPV6_FLOW_START` |  |
| `ICMPV6_PRE_FLOW` |  |
| `ICMPV6_PRE_STREAM` |  |
| `UDP_ALL` |  |
| `UDP_FLOW_START` |  |
| `UDP_PRE_FLOW` |  |
| `UDP_PRE_STREAM` |  |
| `ICMP_ALL` |  |
| `ICMP_FLOW_START` |  |
| `ICMP_PRE_FLOW` |  |
| `ICMP_PRE_STREAM` |  |
| `ICMPV4_ALL` |  |
| `ICMPV4_FLOW_START` |  |
| `ICMPV4_PRE_FLOW` |  |
| `ICMPV4_PRE_STREAM` |  |
| `IP_ALL` |  |
| `IP_FLOW_START` |  |
| `IP_PRE_FLOW` |  |
| `IP_PRE_STREAM` |  |
| `IPV4_ALL` |  |
| `IPV4_FLOW_START` |  |
| `IPV4_PRE_FLOW` |  |
| `IPV4_PRE_STREAM` |  |
| `TLS_CLIENT_STARTED` |  |
| `TLS_CLIENT_HELLO` |  |
| `TLS_CLIENT_CERT` |  |
| `TLS_CLIENT_DATA` |  |
| `TLS_CLIENT_FINISHED` |  |
| `TLS_SERVER_STARTED` |  |
| `TLS_SERVER_HELLO` |  |
| `TLS_SERVER_CERT` |  |
| `TLS_SERVER_DATA` |  |
| `TLS_SERVER_FINISHED` |  |
| `HTTP1_REQUEST_STARTED` |  |
| `HTTP1_REQUEST_LINE` |  |
| `HTTP1_REQUEST_HEADERS` |  |
| `HTTP1_REQUEST_BODY` |  |
| `HTTP1_REQUEST_TRAILER` |  |
| `HTTP1_REQUEST_COMPLETE` |  |
| `HTTP1_RESPONSE_STARTED` |  |
| `HTTP1_RESPONSE_LINE` |  |
| `HTTP1_RESPONSE_HEADERS` |  |
| `HTTP1_RESPONSE_BODY` |  |
| `HTTP1_RESPONSE_TRAILER` |  |
| `HTTP1_RESPONSE_COMPLETE` |  |
| `HTTP2_STREAM_REQUEST_STARTED` |  |
| `HTTP2_STREAM_REQUEST_HEADERS` |  |
| `HTTP2_STREAM_REQUEST_DATA` |  |
| `HTTP2_STREAM_REQUEST_CLOSED` |  |
| `HTTP2_STREAM_REQUEST_COMPLETE` |  |
| `HTTP2_STREAM_RESPONSE_STARTED` |  |
| `HTTP2_STREAM_RESPONSE_HEADERS` |  |
| `HTTP2_STREAM_RESPONSE_DATA` |  |
| `HTTP2_STREAM_RESPONSE_CLOSED` |  |
| `HTTP2_STREAM_RESPONSE_COMPLETE` |  |
| `HTTP2_GLOBAL_REQUEST_STARTED` |  |
| `HTTP2_GLOBAL_REQUEST_COMPLETE` |  |
| `HTTP2_GLOBAL_RESPONSE_STARTED` |  |
| `HTTP2_GLOBAL_RESPONSE_COMPLETE` |  |
| `DOH2_STREAM_REQUEST_STARTED` |  |
| `DOH2_STREAM_REQUEST_HEADERS` |  |
| `DOH2_STREAM_REQUEST_DATA` |  |
| `DOH2_STREAM_REQUEST_CLOSED` |  |
| `DOH2_STREAM_REQUEST_COMPLETE` |  |
| `DOH2_STREAM_RESPONSE_STARTED` |  |
| `DOH2_STREAM_RESPONSE_HEADERS` |  |
| `DOH2_STREAM_RESPONSE_DATA` |  |
| `DOH2_STREAM_RESPONSE_CLOSED` |  |
| `DOH2_STREAM_RESPONSE_COMPLETE` |  |
| `DOH2_GLOBAL_REQUEST_STARTED` |  |
| `DOH2_GLOBAL_REQUEST_COMPLETE` |  |
| `DOH2_GLOBAL_RESPONSE_STARTED` |  |
| `DOH2_GLOBAL_RESPONSE_COMPLETE` |  |
| `DNS_REQUEST_STARTED` |  |
| `DNS_REQUEST_COMPLETE` |  |
| `DNS_RESPONSE_STARTED` |  |
| `DNS_RESPONSE_COMPLETE` |  |
| `SMTP_REQUEST_STARTED` |  |
| `SMTP_REQUEST_DATA` |  |
| `SMTP_REQUEST_COMPLETE` |  |
| `SMTP_RESPONSE_STARTED` |  |
| `SMTP_RESPONSE_DATA` |  |
| `SMTP_RESPONSE_COMPLETE` |  |
| `FTP_REQUEST_STARTED` |  |
| `FTP_REQUEST_COMPLETE` |  |
| `FTP_RESPONSE_STARTED` |  |
| `FTP_RESPONSE_COMPLETE` |  |
| `FTP_DATA_REQUEST_STARTED` |  |
| `FTP_DATA_REQUEST_COMPLETE` |  |
| `FTP_DATA_RESPONSE_STARTED` |  |
| `FTP_DATA_RESPONSE_COMPLETE` |  |
| `SMB_REQUEST_STARTED` |  |
| `SMB_REQUEST_COMPLETE` |  |
| `SMB_RESPONSE_STARTED` |  |
| `SMB_RESPONSE_COMPLETE` |  |
| `DCERPC_REQUEST_STARTED` |  |
| `DCERPC_REQUEST_COMPLETE` |  |
| `DCERPC_RESPONSE_STARTED` |  |
| `DCERPC_RESPONSE_COMPLETE` |  |
| `NFS_REQUEST_STARTED` |  |
| `NFS_REQUEST_COMPLETE` |  |
| `NFS_RESPONSE_STARTED` |  |
| `NFS_RESPONSE_COMPLETE` |  |
| `KRB5_REQUEST_STARTED` |  |
| `KRB5_REQUEST_COMPLETE` |  |
| `KRB5_RESPONSE_STARTED` |  |
| `KRB5_RESPONSE_COMPLETE` |  |
| `IKE_REQUEST_STARTED` |  |
| `IKE_REQUEST_COMPLETE` |  |
| `IKE_RESPONSE_STARTED` |  |
| `IKE_RESPONSE_COMPLETE` |  |
| `TFTP_REQUEST_STARTED` |  |
| `TFTP_REQUEST_COMPLETE` |  |
| `TFTP_RESPONSE_STARTED` |  |
| `TFTP_RESPONSE_COMPLETE` |  |
| `DHCP_REQUEST_STARTED` |  |
| `DHCP_REQUEST_COMPLETE` |  |
| `DHCP_RESPONSE_STARTED` |  |
| `DHCP_RESPONSE_COMPLETE` |  |
| `QUIC_REQUEST_STARTED` |  |
| `QUIC_REQUEST_COMPLETE` |  |
| `QUIC_RESPONSE_STARTED` |  |
| `QUIC_RESPONSE_COMPLETE` |  |
| `RDP_REQUEST_STARTED` |  |
| `RDP_REQUEST_COMPLETE` |  |
| `RDP_RESPONSE_STARTED` |  |
| `RDP_RESPONSE_COMPLETE` |  |
| `RFB_REQUEST_STARTED` |  |
| `RFB_REQUEST_COMPLETE` |  |
| `RFB_RESPONSE_STARTED` |  |
| `RFB_RESPONSE_COMPLETE` |  |
| `MQTT_REQUEST_STARTED` |  |
| `MQTT_REQUEST_COMPLETE` |  |
| `MQTT_RESPONSE_STARTED` |  |
| `MQTT_RESPONSE_COMPLETE` |  |
| `PGSQL_REQUEST_STARTED` |  |
| `PGSQL_REQUEST_COMPLETE` |  |
| `PGSQL_RESPONSE_STARTED` |  |
| `PGSQL_RESPONSE_COMPLETE` |  |
| `SNMP_REQUEST_STARTED` |  |
| `SNMP_REQUEST_COMPLETE` |  |
| `SNMP_RESPONSE_STARTED` |  |
| `SNMP_RESPONSE_COMPLETE` |  |
| `NTP_REQUEST_STARTED` |  |
| `NTP_REQUEST_COMPLETE` |  |
| `NTP_RESPONSE_STARTED` |  |
| `NTP_RESPONSE_COMPLETE` |  |
| `TELNET_REQUEST_STARTED` |  |
| `TELNET_REQUEST_COMPLETE` |  |
| `TELNET_RESPONSE_STARTED` |  |
| `TELNET_RESPONSE_COMPLETE` |  |
| `WEBSOCKET_REQUEST_STARTED` |  |
| `WEBSOCKET_REQUEST_COMPLETE` |  |
| `WEBSOCKET_RESPONSE_STARTED` |  |
| `WEBSOCKET_RESPONSE_COMPLETE` |  |
| `LDAP_REQUEST_STARTED` |  |
| `LDAP_REQUEST_COMPLETE` |  |
| `LDAP_RESPONSE_STARTED` |  |
| `LDAP_RESPONSE_COMPLETE` |  |
| `POP3_REQUEST_STARTED` |  |
| `POP3_REQUEST_COMPLETE` |  |
| `POP3_RESPONSE_STARTED` |  |
| `POP3_RESPONSE_COMPLETE` |  |
| `MDNS_REQUEST_STARTED` |  |
| `MDNS_REQUEST_COMPLETE` |  |
| `MDNS_RESPONSE_STARTED` |  |
| `MDNS_RESPONSE_COMPLETE` |  |
| `BITTORRENT_DHT_REQUEST_STARTED` |  |
| `BITTORRENT_DHT_REQUEST_COMPLETE` |  |
| `BITTORRENT_DHT_RESPONSE_STARTED` |  |
| `BITTORRENT_DHT_RESPONSE_COMPLETE` |  |
| `DNP3_REQUEST_STARTED` |  |
| `DNP3_REQUEST_COMPLETE` |  |
| `DNP3_RESPONSE_STARTED` |  |
| `DNP3_RESPONSE_COMPLETE` |  |
| `SSH_REQUEST_IN_PROGRESS` |  |
| `SSH_REQUEST_BANNER_WAIT_EOL` |  |
| `SSH_REQUEST_BANNER_DONE` |  |
| `SSH_REQUEST_FINISHED` |  |
| `SSH_RESPONSE_IN_PROGRESS` |  |
| `SSH_RESPONSE_BANNER_WAIT_EOL` |  |
| `SSH_RESPONSE_BANNER_DONE` |  |
| `SSH_RESPONSE_FINISHED` |  |

### IPAddressType

- Kind: enum

| Value | Description |
|---|---|
| `DUALSTACK` |  |
| `IPV4` |  |
| `IPV6` |  |

### IPSet

- Kind: structure
- A list of IP addresses and address ranges, in CIDR notation. This is part of a RuleVariables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | list<string> | yes |  | The list of IP addresses and address ranges, in CIDR notation. |

### IPSetMetadata

- Kind: structure
- General information about the IP set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResolvedCIDRCount` | integer | no | range 0..1000000 | Describes the total number of CIDR blocks currently in use by the IP set references in a firewall. To determine how many CIDR blocks are available for you to use in a firewall, you can call `AvailableCIDRCount`. |

### IPSetReference

- Kind: structure
- Configures one or more IP set references for a Suricata-compatible rule group. This is used in CreateRuleGroup or UpdateRuleGroup. An IP set reference is a rule variable that references resources that you create and manage in another Amazon Web Services service, such as an Amazon VPC prefix list. Network Firewall IP set references enable you to dynamically update the contents of your rules. When you create, update, or delete the resource you are referencing in your rule, Network Firewall automatically updates the rule's content with the changes. For more information about IP set references in Network Firewall, see [Using IP set references](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-ip-set-references) in the Network Firewall Developer Guide.<br>Network Firewall currently supports [Amazon VPC prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html) and [resource groups](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-ip-set-references.html#rule-groups-referencing-resource-groups) in IP set references.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the resource that you are referencing in your rule group. |

### IdentifiedType

- Kind: enum

| Value | Description |
|---|---|
| `STATELESS_RULE_FORWARDING_ASYMMETRICALLY` |  |
| `STATELESS_RULE_CONTAINS_TCP_FLAGS` |  |

### IgwFirewallConfiguration

- Kind: structure
- Contains the settings that configure an internet gateway firewall. An internet gateway firewall inspects all traffic between your VPC and its internet gateway, without changes to your subnets or route tables. You can describe and list internet gateway firewalls in Network Firewall, but you can't create, modify, or delete them directly, because Amazon Web Services Network Security Manager creates and manages them on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforcementMode` | [EnforcementMode](shapes-1.md#enforcementmode) | yes |  | How the internet gateway firewall enforces its rules. The only supported value is `POLICY_CONTROLLED`, which means that the enforcement mode is set by the firewall policy that Amazon Web Services Network Security Manager associates with the firewall. |

### InsufficientCapacityException

- Kind: structure (error, server)
- Amazon Web Services doesn't currently have enough available capacity to fulfill your request. Try your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServerError

- Kind: structure (error, server)
- Your request is valid, but Network Firewall couldn't perform the operation because of a system problem. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOperationException

- Kind: structure (error, client)
- The operation failed because it's not valid. For example, you might have tried to delete a rule group or firewall policy that's in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- The operation failed because of a problem with your request. Examples include:<br>- You specified an unsupported parameter name or value.<br>- You tried to update a property with a value that isn't among the available types.<br>- Your request references an ARN that is malformed, or corresponds to a resource that isn't valid in the context of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidResourcePolicyException

- Kind: structure (error, client)
- The policy statement failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTokenException

- Kind: structure (error, client)
- The token you provided is stale or isn't valid for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IpsRuleGroup

- Kind: structure
- The object that defines an IPS engine rule group, for use in a Next Generation policy. An IPS engine rule group provides threat-detection rules that the IPS engine evaluates in the context of the traffic flow. You provide the rules as a Suricata-compatible rule string. For more information, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesSource` | [IpsRulesSource](shapes-1.md#ipsrulessource) | yes |  | The stateful inspection criteria for the IPS engine rule group. |
| `RuleVariables` | [RuleVariables](shapes-1.md#rulevariables) | no |  | Settings that are available for use in the rules in the IPS engine rule group. |
| `ReferenceSets` | [ReferenceSets](shapes-1.md#referencesets) | no |  | The list of a rule group's reference sets. |

### IpsRuleGroupEntry

- Kind: structure
- A single entry in the IPS section of a Next Generation policy. An entry either references an existing IPS engine rule group by ARN or embeds a rule group directly in the policy. IPS section entries don't use a priority.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of an existing IPS engine rule group to reference in this entry. Provide either `ResourceArn` to reference an existing rule group or `InlineRuleGroup` to embed a rule group in the policy. |
| `InlineRuleGroup` | [IpsRuleGroup](shapes-1.md#ipsrulegroup) | no |  | An IPS engine rule group defined directly in the policy, instead of referenced by ARN. Provide either `InlineRuleGroup` to embed a rule group or `ResourceArn` to reference an existing rule group. |
| `Override` | [IpsRuleGroupOverride](shapes-1.md#ipsrulegroupoverride) | no |  | The setting that allows the policy owner to change the behavior of the IPS engine rule group within this policy, such as changing a managed rule group's action from `DROP` to `ALERT`. |

### IpsRuleGroupOverride

- Kind: structure
- The setting that allows the policy owner to change the behavior of an IPS engine rule group within a Next Generation policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [OverrideAction](shapes-1.md#overrideaction) | no |  | The action that changes the rule group from `DROP` to `ALERT`. This only applies to managed rule groups. |

### IpsRulesSource

- Kind: structure
- The source of the rules for an IPS engine rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesString` | string | no | length 0..2000000 | IPS engine rules, provided as a single Suricata-compatible rule string. For the rule format, see [Rules Format](https://suricata.readthedocs.io/en/suricata-8.0.3/rules/intro.html) on the Suricata website. |

### LimitExceededException

- Kind: structure (error, client)
- Unable to perform the operation because doing so would violate a limit setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ListenerProperty

- Kind: structure
- Open port for taking HTTP or HTTPS traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | Port for processing traffic. |
| `Type` | [ListenerPropertyType](shapes-1.md#listenerpropertytype) | no |  | Selection of HTTP or HTTPS traffic. |

### ListenerPropertyType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |

### LogDestinationConfig

- Kind: structure
- Defines where Network Firewall sends logs for the firewall for one log type. This is used in LoggingConfiguration. You can send each type of log to an Amazon S3 bucket, a CloudWatch log group, or a Firehose delivery stream.<br>Network Firewall generates logs for stateful rule groups. You can save alert, flow, and TLS log types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogType` | [LogType](shapes-1.md#logtype) | yes |  | The type of log to record. You can record the following types of logs from your Network Firewall stateful engine.<br>- `ALERT` - Logs for traffic that matches your stateful rules and that have an action that sends an alert. A stateful rule sends alerts for the rule actions DROP, ALERT, and REJECT. For more information, see StatefulRule.<br>- `FLOW` - Standard network traffic flow logs. The stateful rules engine records flow logs for all network traffic that it receives. Each flow log record captures the network flow for a specific standard stateless rule group.<br>- `TLS` - Logs for events that are related to TLS inspection. For more information, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection-configurations.html) in the Network Firewall Developer Guide. |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) | yes | length 2..30; pattern `^[0-9A-Za-z]+$` | The type of storage destination to send these logs to. You can send logs to an Amazon S3 bucket, a CloudWatch log group, or a Firehose delivery stream. |
| `LogDestination` | map<string, string> | yes |  | The named location for the logs, provided in a key:value mapping that is specific to the chosen destination type.<br>- For an Amazon S3 bucket, provide the name of the bucket, with key `bucketName`, and optionally provide a prefix, with key `prefix`.<br>The following example specifies an Amazon S3 bucket named `DOC-EXAMPLE-BUCKET` and the prefix `alerts`:<br>`"LogDestination": { "bucketName": "DOC-EXAMPLE-BUCKET", "prefix": "alerts" }`<br>- For a CloudWatch log group, provide the name of the CloudWatch log group, with key `logGroup`. The following example specifies a log group named `alert-log-group`:<br>`"LogDestination": { "logGroup": "alert-log-group" }`<br>- For a Firehose delivery stream, provide the name of the delivery stream, with key `deliveryStream`. The following example specifies a delivery stream named `alert-delivery-stream`:<br>`"LogDestination": { "deliveryStream": "alert-delivery-stream" }` |

### LogDestinationPermissionException

- Kind: structure (error, client)
- Unable to send logs to a configured logging destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LogDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `CloudWatchLogs` |  |
| `KinesisDataFirehose` |  |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `ALERT` |  |
| `FLOW` |  |
| `TLS` |  |

### LoggingConfiguration

- Kind: structure
- Defines how Network Firewall performs logging for a Firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogDestinationConfigs` | list<[LogDestinationConfig](shapes-1.md#logdestinationconfig)> | yes |  | Defines the logging destinations for the logs for a firewall. Network Firewall generates logs for stateful rule groups. |

### NatGatewayAttachment

- Kind: structure
- The NAT gateway that's attached to a proxy mode firewall in an Availability Zone, and the status of the attachment. Traffic that the firewall allows in the Availability Zone leaves through this NAT gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NatGatewayId` | string | yes | length 1.. | The ID of the NAT gateway. |
| `Status` | [NatGatewayAttachmentStatus](shapes-1.md#natgatewayattachmentstatus) | yes |  | The status of the NAT gateway attachment. `READY` means that the NAT gateway is attached and the firewall can send traffic through it. Other values are `CREATING`, `UPDATING`, `DELETING`, and `FAILED`. |
| `StatusMessage` | string | no | length 1..256; pattern `^[a-zA-Z0-9- ]+$` | The reason that Network Firewall couldn't create or attach the NAT gateway, if it couldn't. |
| `DnsName` | string | no |  | The proxy DNS name of the firewall in this Availability Zone. This is the same as the `DnsName` of the firewall's `Attachment`. |

### NatGatewayAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `UPDATING` |  |
| `FAILED` |  |
| `DELETING` |  |

### NatGatewayCreateMapping

- Kind: structure
- A NAT gateway that Network Firewall creates for a proxy mode firewall in one Availability Zone. You use this in `CreateFirewall` and `AssociateSubnets`.<br>To create a public NAT gateway, specify `AllocationIds`, and one `PrivateIps` address for each Elastic IP address. To create a private NAT gateway, specify only `PrivateIps`. You must specify at least one of them. Each Elastic IP address and private IP address can appear only once in a request.<br>The NAT gateway is a resource in your account. To change its IP addresses, use Amazon EC2 NAT gateway actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes |  | The ID of the subnet where Network Firewall creates the NAT gateway. The subnet must be in the firewall's VPC and can't be one of the firewall endpoint subnets. Each mapping must be in a different Availability Zone. |
| `AllocationIds` | list<string> | no | length 1..32 | The allocation IDs of the Elastic IP addresses for a public NAT gateway, from 1 to 8. For each allocation ID, specify one address in `PrivateIps`. If you don't specify this, Network Firewall creates a private NAT gateway. |
| `PrivateIps` | list<string> | no | length 1..32 | The private IPv4 addresses of the NAT gateway. The addresses must be in the subnet that you specify and can't be the subnet's reserved addresses.<br>For a public NAT gateway, you must specify exactly one address for each Elastic IP address in `AllocationIds`, even if you specify only one. For a private NAT gateway, specify from 1 to 8 addresses. The first address is the primary address. |

### OverrideAction

- Kind: enum

| Value | Description |
|---|---|
| `DROP_TO_ALERT` |  |

### PerObjectStatus

- Kind: structure
- Provides configuration status for a single policy or rule group that is used for a firewall endpoint. Network Firewall provides each endpoint with the rules that are configured in the firewall policy. Each time you add a subnet or modify the associated firewall policy, Network Firewall synchronizes the rules in the endpoint, so it can properly filter network traffic. This is part of a SyncState for a firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncStatus` | [PerObjectSyncStatus](shapes-1.md#perobjectsyncstatus) | no |  | Indicates whether this object is in sync with the version indicated in the update token. |
| `UpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The current version of the object that is either in sync or pending synchronization. |

### PerObjectSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_SYNC` |  |
| `CAPACITY_CONSTRAINED` |  |
| `NOT_SUBSCRIBED` |  |
| `DEPRECATED` |  |

### PolicyDefaultAction

- Kind: enum

| Value | Description |
|---|---|
| `DROP` |  |
| `ACCEPT` |  |
| `REJECT` |  |
| `ALERT` |  |

### PolicyMode

- Kind: enum

| Value | Description |
|---|---|
| `ENFORCE` |  |
| `MONITOR` |  |

### PolicyVariables

- Kind: structure
- Contains variables that you can use to override default Suricata settings in your firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleVariables` | map<string, [IPSet](shapes-1.md#ipset)> | no |  | The IPv4 or IPv6 addresses in CIDR notation to use for the Suricata `HOME_NET` variable. If your firewall uses an inspection VPC, you might want to override the `HOME_NET` variable with the CIDRs of your home networks. If you don't override `HOME_NET` with your own CIDRs, Network Firewall by default uses the CIDR of your inspection VPC. |

### PortRange

- Kind: structure
- A single port range specification. This is used for source and destination port ranges in the stateless rule MatchAttributes, `SourcePorts`, and `DestinationPorts` settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | yes | range 0..65535; model default `0` | The lower limit of the port range. This must be less than or equal to the `ToPort` specification. |
| `ToPort` | integer | yes | range 0..65535; model default `0` | The upper limit of the port range. This must be greater than or equal to the `FromPort` specification. |

### PortSet

- Kind: structure
- A set of port ranges for use in the rules in a rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Definition` | list<string> | no |  | The set of port ranges. |

### ProxyModifyState

- Kind: enum

| Value | Description |
|---|---|
| `MODIFYING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### ProxySettings

- Kind: structure
- The proxy settings of a proxy mode firewall: the ports and protocols on which the firewall's proxy listens for traffic, and optionally your own domain name and certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerProperties` | list<[ListenerProperty](shapes-1.md#listenerproperty)> | yes |  | The listeners of the firewall's proxy. Specify at least one listener, and at most one HTTP listener and one HTTPS listener. Each listener needs a port from 1 to 65535, and the two listeners must use different ports.<br>If you don't specify listeners when you create the firewall, the firewall listens for HTTP on port 3128 and HTTPS on port 8443. |
| `CertificateArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the certificate that the firewall's HTTPS proxy listener presents to clients. The certificate must be an Certificate Manager (ACM) certificate in the same account and Region as the firewall. Its subject alternative names must cover `DomainName`, either exactly or with a wildcard that matches exactly one label. For example, `*.example.com` covers `proxy.example.com`. If you don't specify this, Network Firewall uses a certificate that it manages for a domain name that it generates.<br>You manage and renew the certificate in ACM, and Network Firewall uses renewed certificates automatically. While the firewall uses the certificate, you can't delete it from ACM. Your clients must trust the certificate's certificate authority.<br>If you specify `CertificateArn`, you must also specify `DomainName`. You can set them only when you create the firewall. When you call `UpdateProxySettings`, specify the same values. |
| `DomainName` | string | no | length 1..253; pattern `^[A-Za-z0-9][A-Za-z0-9.-]*$` | The domain name that your clients use to reach the firewall's proxy. The name must have at least two labels and at most 253 characters. It can't contain a wildcard or use the `proxy-id.nfw.region.amazonaws.com` format, and the certificate in `CertificateArn` must cover it. If you don't specify this, Network Firewall generates a domain name.<br>Network Firewall creates the Route 53 private hosted zones that resolve this name to the firewall endpoints, so you don't need to configure DNS. A VPC can have only one private hosted zone with a given name. If a VPC that the firewall serves already has one with this name, Network Firewall can't set up the Availability Zones in that VPC.<br>If you specify `DomainName`, you must also specify `CertificateArn`. You can set them only when you create the firewall. When you call `UpdateProxySettings`, specify the same values. |

### ProxyState

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHING` |  |
| `ATTACHED` |  |
| `DETACHING` |  |
| `DETACHED` |  |
| `ATTACH_FAILED` |  |
| `DETACH_FAILED` |  |

### PublishMetricAction

- Kind: structure
- Stateless inspection criteria that publishes the specified metrics to Amazon CloudWatch for the matching packet. This setting defines a CloudWatch dimension value to be published.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | yes | length 1..1 |  |

### ReferenceSets

- Kind: structure
- Contains a set of IP set references.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetReferences` | map<string, [IPSetReference](shapes-1.md#ipsetreference)> | no |  | The list of IP set references. |

### ResourceContext

- Kind: structure
- A resource that a context store records, which `ListResourcesInContextStore` returns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextType` | [ContextType](shapes-1.md#contexttype) | no |  | The kind of context that the context store records for the resource. Valid values:<br>- `ResourceId` - A VPC.<br>- `SegmentId` - A security group.<br>- `Subnet` - A subnet.<br>- `Attachment` - A transit gateway attachment. |
| `Region` | string | no | pattern `^[a-z]{2}(-[a-z]+)+-\d+$` | The Amazon Web Services Region of the resource. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the resource. Present for subnets. |
| `AttachmentType` | string | no |  | The type of the transit gateway attachment. Present for attachments. |
| `PublicId` | string | yes |  | The identifier of the resource, for example `vpc-1234567890abcdef0`, `subnet-1234567890abcdef0`, `sg-1234567890abcdef0`, or `tgw-attach-1234567890abcdef0`. |

### ResourceManagedStatus

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `ACCOUNT` |  |

### ResourceManagedType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED_THREAT_SIGNATURES` |  |
| `AWS_MANAGED_DOMAIN_LISTS` |  |
| `ACTIVE_THREAT_DEFENSE` |  |
| `PARTNER_MANAGED` |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- Unable to locate a resource using the parameters that you provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceOwnerCheckException

- Kind: structure (error, client)
- Unable to change the resource because your account doesn't own it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |
| `ERROR` |  |
| `UPDATING` |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `SecurityGroup` |  |
| `VPC` |  |
| `Subnet` |  |
| `TGWAttachment` |  |

### RevocationCheckAction

- Kind: enum

| Value | Description |
|---|---|
| `PASS` |  |
| `DROP` |  |
| `REJECT` |  |

### Route53ResolvedIPValidation

- Kind: structure
- The policy-level configuration for resolved IP validation. When you set this on a firewall policy, you require that the destination IP address of a connection is one that the Amazon Route 53 Resolver returned in a DNS response for a domain. The Route 53 Resolver must have returned the response in a VPC that's associated with the Route 53 Resolver DNS Firewall rule group identified by `DNSFirewallRuleGroupId`. At the policy level, this verifies that the destination IP address was resolved for some domain. To match specific domains, also configure stateful rule groups that use the `AWS_ROUTE_53_RESOLVED_DOMAIN` target type or the `aws_route_53_resolved_domain` rule keyword.<br>Important:<br>Enabling or disabling resolved IP validation, or changing `DNSFirewallRuleGroupId`, may require a restart of the stateful engine in order to apply the change. When this occurs, existing connections will be treated according to your stream exception policy configuration. Changes to `Action`, `DNSExpiryExceptionPolicy`, `SourceIPRanges`, and `BypassDestinationValidationIPRanges` don't require a restart.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Route53ResolvedIPValidationAction](shapes-1.md#route53resolvedipvalidationaction) | yes |  | The action that Network Firewall takes for a connection whose destination IP address fails resolved IP validation. A destination IP address fails validation when the Route 53 Resolver didn't return it in a DNS response in an associated VPC. Valid values are the following:<br>- `ALERT` – Tags the matching connection in the firewall's flow logs without blocking it, when you enable logging. Use this to observe the effect of resolved IP validation before you enforce it.<br>- `DROP` – Silently blocks the connection without sending any response to the client.<br>- `REJECT` – Blocks the connection and sends a TCP reset (RST) to the client. Because a TCP reset applies only to TCP connections, Network Firewall drops non-TCP traffic instead of resetting it. |
| `DNSFirewallRuleGroupId` | string | yes | length 1..256; pattern `^rslvr-frg-[0-9a-f]+$` | The ID of the Route 53 Resolver DNS Firewall rule group that determines which VPCs' DNS resolutions count for resolved IP validation. A destination IP address counts as resolved for a domain only when the Route 53 Resolver returned it in a DNS response within a VPC that's associated with this rule group. Associate the rule group with the VPCs that send traffic to the firewall. The ID must match the pattern `^rslvr-frg-[0-9a-f]+$`. It must also exist and be accessible from your account. Network Firewall validates this when you create or update the policy.<br>Changing this value swaps the managed rule group association. Network Firewall processes the swap asynchronously. Each policy can have only one managed Route 53 Resolver DNS Firewall association. While a swap is in progress, Network Firewall rejects further changes to this setting. Wait until the swap completes, then retry. The change may also require a restart of the stateful engine. When this occurs, existing connections will be treated according to your stream exception policy configuration. |
| `DNSExpiryExceptionPolicy` | [DNSExpiryExceptionPolicy](shapes-1.md#dnsexpiryexceptionpolicy) | yes |  | The action that Network Firewall takes when the DNS resolution recorded for a destination IP address has expired from the resolved IP cache. This applies when Network Firewall still sees traffic to that IP address after the expiry. Network Firewall keeps a resolution for longer than the DNS record's time to live (TTL). Valid values are the following:<br>- `CONTINUE` – Treats the expired resolution as still valid and doesn't block the connection because of expiry.<br>- `DROP` – Silently blocks traffic to the IP address after its resolution has expired, without sending any response to the client.<br>- `REJECT` – Blocks traffic to the IP address after its resolution has expired and sends a TCP reset (RST) to the client. Network Firewall drops non-TCP traffic instead of resetting it. |
| `BypassDestinationValidationIPRanges` | list<[Address](shapes-1.md#address)> | no | length 0..100 | The destination IP address ranges that are exempt from the policy-level resolved IP check. Network Firewall doesn't apply the `Action` in this configuration to a connection whose destination falls in these ranges, even if the Route 53 Resolver didn't return that IP address in an associated VPC. Specify each entry as an IPv4 or IPv6 address or CIDR range, up to 100 entries.<br>This exemption applies only to the policy-level check. Stateful rules that use the `AWS_ROUTE_53_RESOLVED_DOMAIN` target type or the `aws_route_53_resolved_domain` keyword still evaluate connections to these destinations and match them independently of this list. |
| `SourceIPRanges` | list<[Address](shapes-1.md#address)> | no | length 0..100 | The client source IP address ranges whose connections are subject to resolved IP validation. Specify each entry as an IPv4 or IPv6 address or CIDR range, up to 100 entries. If you omit this field, resolved IP validation applies to the CIDR ranges of the firewall's VPC and of any additional VPCs attached to the firewall. Specifying an empty list is not the same as omitting the field: an empty list means that Network Firewall doesn't validate any source addresses.<br>This scope applies to the policy-level check only. Stateful rules that use the `AWS_ROUTE_53_RESOLVED_DOMAIN` target type or the `aws_route_53_resolved_domain` keyword still evaluate their destinations regardless of `SourceIPRanges`. |

### Route53ResolvedIPValidationAction

- Kind: enum

| Value | Description |
|---|---|
| `REJECT` |  |
| `DROP` |  |
| `ALERT` |  |

### RuleGroupMetadata

- Kind: structure
- High-level information about a rule group, returned by ListRuleGroups. You can use the information provided in the metadata to retrieve and manage a rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it. |
| `Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group. |
| `VendorName` | string | no |  | The name of the Amazon Web Services Marketplace seller that provides this rule group. |

### RuleGroupType

- Kind: enum

| Value | Description |
|---|---|
| `STATELESS` |  |
| `STATEFUL` |  |
| `STATEFUL_DOMAIN` |  |
| `FIREWALL` |  |
| `IPS` |  |

### RuleMetadata

- Kind: structure
- Metadata for a single firewall engine rule. Use it to disable a rule without removing it and to attach a description. When you describe a rule group in `RULES_STRING` format, Network Firewall renders a disabled rule and its description as `#` comment lines above the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleEnabled` | boolean | no |  | Specifies whether the rule is active. The default is `TRUE`. When you set this to `FALSE`, Network Firewall keeps the rule in the rule group but doesn't evaluate it against traffic and doesn't count it toward the rule group's consumed capacity. |
| `RuleDescription` | string | no | length 0..512; pattern `^[\s\S]*$` | A description of the rule, up to 512 characters. The description can span multiple lines. A description line can't itself look like a firewall rule; to disable a rule, set `RuleEnabled` to `FALSE` instead. |

### RuleOption

- Kind: structure
- Additional settings for a stateful rule. This is part of the StatefulRule configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keyword` | string | yes | length 1..128; pattern `.*` | The keyword for the Suricata compatible rule option. You must include a `sid` (signature ID), and can optionally include other keywords. For information about Suricata compatible keywords, see [Rule options](https://suricata.readthedocs.io/en/suricata-8.0.3/rules/intro.html#rule-options) in the Suricata documentation. |
| `Settings` | list<string> | no |  | The settings of the Suricata compatible rule option. Rule options have zero or more setting values, and the number of possible and required settings depends on the `Keyword`. For more information about the settings for specific options, see [Rule options](https://suricata.readthedocs.io/en/suricata-8.0.3/rules/intro.html#rule-options). |

### RuleOrder

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT_ACTION_ORDER` |  |
| `STRICT_ORDER` |  |

### RuleOutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `FIREWALL_RULES` |  |
| `RULES_STRING` |  |

### RuleSummary

- Kind: structure
- A complex type containing details about a Suricata rule. Contains:<br>- `SID`<br>- `Msg`<br>- `Metadata`<br>Summaries are available for rule groups you manage and for active threat defense Amazon Web Services managed rule groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SID` | string | no |  | The unique identifier (Signature ID) of the Suricata rule. |
| `Msg` | string | no |  | The contents taken from the rule's msg field. |
| `Metadata` | string | no |  | The contents of the rule's metadata. |

### RuleVariables

- Kind: structure
- Settings that are available for use in the rules in the RuleGroup where this is defined. See CreateRuleGroup or UpdateRuleGroup for usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSets` | map<string, [IPSet](shapes-1.md#ipset)> | no |  | A list of IP addresses and address ranges, in CIDR notation. |
| `PortSets` | map<string, [PortSet](shapes-1.md#portset)> | no |  | A list of port ranges. |
| `ContextSets` | map<string, [ContextSet](shapes-1.md#contextset)> | no | length 0..100 | A list of context sets. Each context set lists resources from the context store that is associated with the firewall. |

### ServerCertificate

- Kind: structure
- Any Certificate Manager (ACM) Secure Sockets Layer/Transport Layer Security (SSL/TLS) server certificate that's associated with a ServerCertificateConfiguration. Used in a TLSInspectionConfiguration for inspection of inbound traffic to your firewall. You must request or import a SSL/TLS certificate into ACM for each domain Network Firewall needs to decrypt and inspect. Network Firewall uses the SSL/TLS certificates to decrypt specified inbound SSL/TLS traffic going to your firewall. For information about working with certificates in Certificate Manager, see [Request a public certificate](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-public.html) or [Importing certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Certificate Manager SSL/TLS server certificate that's used for inbound SSL/TLS inspection. |

### SourceMetadata

- Kind: structure
- High-level information about the managed rule group that your own rule group is copied from. You can use the the metadata to track version updates made to the originating rule group. You can retrieve all objects for a rule group by calling [DescribeRuleGroup](https://docs.aws.amazon.com/network-firewall/latest/APIReference/API_DescribeRuleGroup.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group that your own rule group is copied from. |
| `SourceUpdateToken` | string | no | length 1..1024; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The update token of the Amazon Web Services managed rule group that your own rule group is copied from. To determine the update token for the managed rule group, call [DescribeRuleGroup](https://docs.aws.amazon.com/network-firewall/latest/APIReference/API_DescribeRuleGroup.html#networkfirewall-DescribeRuleGroup-response-UpdateToken). |

### StatefulAction

- Kind: enum

| Value | Description |
|---|---|
| `PASS` |  |
| `DROP` |  |
| `ALERT` |  |
| `REJECT` |  |

### StatefulRuleDirection

- Kind: enum

| Value | Description |
|---|---|
| `FORWARD` |  |
| `ANY` |  |

### StatefulRuleGroupOverride

- Kind: structure
- The setting that allows the policy owner to change the behavior of the rule group within a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [OverrideAction](shapes-1.md#overrideaction) | no |  | The action that changes the rule group from `DROP` to `ALERT`. This only applies to managed rule groups. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
