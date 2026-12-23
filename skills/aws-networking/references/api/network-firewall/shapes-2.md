---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json
---

# AWS Network Firewall data types (network-firewall) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `network-firewall`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json#L13562-L13573 (shape `ThrottlingException`, lines 13562-13573 of the model file, verbatim):

```json
    "com.amazonaws.networkfirewall#ThrottlingException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.networkfirewall#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Unable to process the request due to throttling limitations.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AnalysisTypeReportResult

- Kind: structure
- The results of a `COMPLETED` analysis report generated with StartAnalysisReport.<br>For an example of traffic analysis report results, see the response syntax of GetAnalysisReportResults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | no |  | The type of traffic captured by the analysis report. |
| `FirstAccessed` | timestamp | no |  | The date and time any domain was first accessed (within the last 30 day period). |
| `LastAccessed` | timestamp | no |  | The date and time any domain was last accessed (within the last 30 day period). |
| `Domain` | string | no |  | The most frequently accessed domains. |
| `Hits` | [Hits](shapes-1.md#hits) | no |  | The number of attempts made to access a observed domain. |
| `UniqueSources` | [UniqueSources](shapes-2.md#uniquesources) | no |  | The number of unique source IP addresses that connected to a domain. |

### ContainerAttributeFilterGroup

- Kind: structure
- A group of key-value filters used in container association monitoring configurations to narrow which containers are tracked. A container matches the group only if it matches every filter in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeFilters` | list<[ContainerAttributePredicate](shapes-2.md#containerattributepredicate)> | no | length 1..10 | The filters in this group. A container matches the group only if it matches every filter in the list. You can specify 1 to 10 filters. |

### ContainerAttributePredicate

- Kind: structure
- A key-value filter pair used in container association filter groups to narrow which containers are tracked. The key must match exactly. The value can be an exact value or a wildcard pattern. To exclude containers that match the value, set `Negated` to `true`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..256; pattern `^\S+$` | The attribute key to filter on. For Amazon EKS, specify `namespace` to filter by namespace, or specify a Kubernetes label key. For Amazon ECS, specify a container instance attribute name. Keys don't support wildcards.<br>Valid characters are letters, numbers, spaces, hyphens (`-`), underscores (`_`), periods (`.`), forward slashes (`/`), and colons (`:`). |
| `Value` | string | yes | length 1..256; pattern `^\S+$` | The attribute value to match. You can specify an exact value, such as `payments-api`, or a wildcard pattern, such as `payments-*`.<br>Valid characters are letters, numbers, spaces, hyphens (`-`), underscores (`_`), periods (`.`), forward slashes (`/`), colons (`:`), asterisks (`*`), and backslashes (`\`).<br>Network Firewall evaluates the value using the following rules:<br>- An asterisk (`*`) matches zero or more characters. For example, `payments-*` matches `payments-`, `payments-api`, and `payments-api-v2`, and `*-prod` matches `web-prod`.<br>- The pattern must match the entire value. For example, `payments-*` doesn't match `my-payments-api`. To match a value that contains `payments` anywhere, use `*payments*`.<br>- Matching is case sensitive. For example, `Payments-*` doesn't match `payments-api`.<br>- To match a literal asterisk, escape it with a backslash (`\*`). To match a literal backslash, use `\\`. A backslash followed by any other character matches a literal backslash followed by that character.<br>- A wildcard pattern matches only containers that have the attribute. For example, a filter with key `app` and value `*` matches every container that has an `app` label, but doesn't match a container without an `app` label.<br>- A value that doesn't contain `*` or `\` matches only that exact value.<br>A value can contain at most 10 unescaped asterisks. Escaped asterisks (`\*`) don't count toward this limit. A value can't end with a single unescaped backslash. |
| `Negated` | boolean | no |  | Specifies whether to exclude containers that match the filter. If `false`, a container matches when it has the attribute key and its value matches `Value`. If `true`, a container matches when it has the attribute key and its value doesn't match `Value`. The default is `false`.<br>A container that doesn't have the attribute key doesn't match the filter, whether or not the filter is negated. For example, a container without an `app` label matches neither `app` equal to `payments` nor `app` not equal to `payments`.<br>You can't use a negated filter to match containers that don't have an attribute. For example, a negated filter with key `app` and value `*` doesn't match any containers. |

### DescribeProxyResource

- Kind: structure
- Proxy attached to a NAT gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProxyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the proxy. You can't change the name of a proxy after you create it. |
| `ProxyArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a proxy. |
| `ProxyConfigurationName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the proxy configuration. You can't change the name of a proxy configuration after you create it. |
| `ProxyConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a proxy configuration. |
| `NatGatewayId` | string | no | length 1.. | The NAT Gateway for the proxy. |
| `ProxyState` | [ProxyState](shapes-1.md#proxystate) | no |  | Current attachment/detachment status of the Proxy. |
| `ProxyModifyState` | [ProxyModifyState](shapes-1.md#proxymodifystate) | no |  | Current modification status of the Proxy. |
| `ListenerProperties` | list<[ListenerProperty](shapes-1.md#listenerproperty)> | no |  | Listener properties for HTTP and HTTPS traffic. |
| `TlsInterceptProperties` | [TlsInterceptProperties](shapes-2.md#tlsinterceptproperties) | no |  | TLS decryption on traffic to filter on attributes in the HTTP header. |
| `VpcEndpointServiceName` | string | no |  | The service endpoint created in the VPC. |
| `PrivateDNSName` | string | no |  | The private DNS name of the Proxy. |
| `CreateTime` | timestamp | no |  | Time the Proxy was created. |
| `DeleteTime` | timestamp | no |  | Time the Proxy was deleted. |
| `UpdateTime` | timestamp | no |  | Time the Proxy was updated. |
| `FailureCode` | string | no |  | Failure code for cases when the Proxy fails to attach or update. |
| `FailureMessage` | string | no |  | Failure message for cases when the Proxy fails to attach or update. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |

### Firewall

- Kind: structure
- A firewall defines the behavior of a firewall, the main VPC where the firewall is used, the Availability Zones where the firewall can be used, and one subnet to use for a firewall endpoint within each of the Availability Zones. The Availability Zones are defined implicitly in the subnet specifications.<br>In addition to the firewall endpoints that you define in this `Firewall` specification, you can create firewall endpoints in `VpcEndpointAssociation` resources for any VPC, in any Availability Zone where the firewall is already in use.<br>The status of the firewall, for example whether it's ready to filter network traffic, is provided in the corresponding FirewallStatus. You can retrieve both the firewall and firewall status by calling DescribeFirewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall. You can't change the name of a firewall after you create it. |
| `FirewallArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallPolicyArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy.<br>The relationship of firewall to firewall policy is many to one. Each firewall requires one firewall policy association, and you can use the same firewall policy for multiple firewalls. |
| `VpcId` | string | yes | length 1..128; pattern `^vpc-[0-9a-f]+$` | The unique identifier of the VPC where the firewall is in use. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> | yes |  | The primary public subnets that Network Firewall is using for the firewall. Network Firewall creates a firewall endpoint in each subnet. Create a subnet mapping for each Availability Zone where you want to use the firewall.<br>These subnets are all defined for a single, primary VPC, and each must belong to a different Availability Zone. Each of these subnets establishes the availability of the firewall in its Availability Zone.<br>In addition to these subnets, you can define other endpoints for the firewall in `VpcEndpointAssociation` resources. You can define these additional endpoints for any VPC, and for any of the Availability Zones where the firewall resource already has a subnet mapping. VPC endpoint associations give you the ability to protect multiple VPCs using a single firewall, and to define multiple firewall endpoints for a VPC in a single Availability Zone. |
| `DeleteProtection` | boolean | no | model default `false` | A flag indicating whether it is possible to delete the firewall. A setting of `TRUE` indicates that the firewall is protected against deletion. Use this setting to protect against accidentally deleting a firewall that is in use. When you create a firewall, the operation initializes this flag to `TRUE`. |
| `SubnetChangeProtection` | boolean | no | model default `false` | A setting indicating whether the firewall is protected against changes to the subnet associations. Use this setting to protect against accidentally modifying the subnet associations for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |
| `FirewallPolicyChangeProtection` | boolean | no | model default `false` | A setting indicating whether the firewall is protected against a change to the firewall policy association. Use this setting to protect against accidentally modifying the firewall policy for a firewall that is in use. When you create a firewall, the operation initializes this setting to `TRUE`. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall. |
| `FirewallId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The unique identifier for the firewall. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 |  |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your firewall. |
| `NumberOfAssociations` | integer | no |  | The number of `VpcEndpointAssociation` resources that use this firewall. |
| `EnabledAnalysisTypes` | list<[EnabledAnalysisType](shapes-1.md#enabledanalysistype)> | no |  | An optional setting indicating the specific traffic analysis types to enable on the firewall. |
| `TransitGatewayId` | string | no | length 1..128; pattern `^tgw-[0-9a-z]+$` | The unique identifier of the transit gateway associated with this firewall. This field is only present for transit gateway-attached firewalls. |
| `TransitGatewayOwnerAccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the transit gateway. This may be different from the firewall owner's account ID when using a shared transit gateway. |
| `AvailabilityZoneMappings` | list<[AvailabilityZoneMapping](shapes-1.md#availabilityzonemapping)> | no |  | The Availability Zones where the firewall endpoints are created for a transit gateway-attached firewall. Each mapping specifies an Availability Zone where the firewall processes traffic. |
| `AvailabilityZoneChangeProtection` | boolean | no | model default `false` | A setting indicating whether the firewall is protected against changes to its Availability Zone configuration. When set to `TRUE`, you must first disable this protection before adding or removing Availability Zones. |
| `IgwFirewallConfiguration` | [IgwFirewallConfiguration](shapes-1.md#igwfirewallconfiguration) | no |  | Contains the settings that configure an internet gateway firewall, which Amazon Web Services Network Security Manager creates and manages for a VPC. Network Firewall returns this setting only for an internet gateway firewall. For a standard firewall, this setting isn't present. |
| `NatGatewayCreateMappings` | list<[NatGatewayCreateMapping](shapes-1.md#natgatewaycreatemapping)> | no | length 1..20 | The NAT gateways that you specified for Network Firewall to create for a proxy mode firewall. To get the IDs and status of the NAT gateways that are attached to the firewall, see `NatGatewayAttachments` in the firewall's `SyncStates`. |
| `ProxySettings` | [ProxySettings](shapes-1.md#proxysettings) | no |  | The proxy settings of a proxy mode firewall: its listeners and, if you specified them, your own `CertificateArn` and `DomainName`. |
| `VpcEndpoint` | [VpcEndpoint](shapes-2.md#vpcendpoint) | no |  | The VPC and subnets for the endpoints of a proxy mode firewall. |
| `ContextStoreId` | string | no |  | The unique identifier of the context store that the firewall uses to resolve context sets in its rule groups. Network Firewall discovers the context store from the transit gateway association in Network Manager. This field is only present for transit gateway-attached firewalls whose transit gateway is associated with a context store. |
| `ContextStoreOwnerAccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the context store. This may be different from the firewall owner's account ID. |
| `TransparentFilteringNatScope` | [TransparentFilteringNatScope](shapes-2.md#transparentfilteringnatscope) | no |  | How a proxy mode firewall handles traffic that isn't sent to its proxy listener. `NAT_ALL` sends this traffic out through the firewall's NAT gateway after inspection. `NAT_NONE` returns it to the firewall endpoint without address translation. |

### FirewallPolicy

- Kind: structure
- The firewall policy defines the behavior of a firewall using a collection of stateless and stateful rule groups and other settings. You can use one firewall policy for multiple firewalls.<br>This, along with FirewallPolicyResponse, define the policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatelessRuleGroupReferences` | list<[StatelessRuleGroupReference](shapes-2.md#statelessrulegroupreference)> | no |  | References to the stateless rule groups that are used in the policy. These define the matching criteria in stateless rules. |
| `StatelessDefaultActions` | list<string> | yes |  | The actions to take on a packet if it doesn't match any of the stateless rules in the policy. If you want non-matching packets to be forwarded for stateful inspection, specify `aws:forward_to_sfe`.<br>You must specify one of the standard actions: `aws:pass`, `aws:drop`, or `aws:forward_to_sfe`. In addition, you can specify custom actions that are compatible with your standard section choice.<br>For example, you could specify `["aws:pass"]` or you could specify `["aws:pass", “customActionName”]`. For information about compatibility, see the custom action descriptions under CustomAction. |
| `StatelessFragmentDefaultActions` | list<string> | yes |  | The actions to take on a fragmented UDP packet if it doesn't match any of the stateless rules in the policy. Network Firewall only manages UDP packet fragments and silently drops packet fragments for other protocols. If you want non-matching fragmented UDP packets to be forwarded for stateful inspection, specify `aws:forward_to_sfe`.<br>You must specify one of the standard actions: `aws:pass`, `aws:drop`, or `aws:forward_to_sfe`. In addition, you can specify custom actions that are compatible with your standard section choice.<br>For example, you could specify `["aws:pass"]` or you could specify `["aws:pass", “customActionName”]`. For information about compatibility, see the custom action descriptions under CustomAction. |
| `StatelessCustomActions` | list<[CustomAction](shapes-1.md#customaction)> | no |  | The custom action definitions that are available for use in the firewall policy's `StatelessDefaultActions` setting. You name each custom action that you define, and then you can use it by name in your default actions specifications. |
| `StatefulRuleGroupReferences` | list<[StatefulRuleGroupReference](shapes-2.md#statefulrulegroupreference)> | no |  | References to the stateful rule groups that are used in the policy. These define the inspection criteria in stateful rules. |
| `StatefulDefaultActions` | list<string> | no |  | The default actions to take on a packet that doesn't match any stateful rules. The stateful default action is optional, and is only valid when using the strict rule order.<br>Valid values of the stateful default action:<br>- aws:drop_strict<br>- aws:drop_established<br>- aws:alert_strict<br>- aws:alert_established<br>- aws:drop_established_app_layer<br>- aws:alert_established_app_layer<br>- aws:drop_established_app_layer_to_server<br>- aws:alert_established_app_layer_to_server<br>For more information, see [Strict evaluation order](https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-rule-evaluation-order.html#suricata-strict-rule-evaluation-order.html) in the Network Firewall Developer Guide. |
| `StatefulEngineOptions` | [StatefulEngineOptions](shapes-2.md#statefulengineoptions) | no |  | Additional options governing how Network Firewall handles stateful rules. The stateful rule groups that you use in your policy must have stateful rule options settings that are compatible with these settings. |
| `TLSInspectionConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration. |
| `PolicyVariables` | [PolicyVariables](shapes-1.md#policyvariables) | no |  | Contains variables that you can use to override default Suricata settings in your firewall policy. |
| `EnableTLSSessionHolding` | boolean | no |  | When true, prevents TCP and TLS packets from reaching destination servers until TLS Inspection has evaluated Server Name Indication (SNI) rules. Requires an associated TLS Inspection configuration. |
| `Route53ResolvedIPValidation` | [Route53ResolvedIPValidation](shapes-1.md#route53resolvedipvalidation) | no |  | The settings that enable resolved IP validation for the policy. Resolved IP validation verifies that a connection's destination IP address is one that the Amazon Route 53 Resolver returned in a DNS response for a domain. A VPC that's associated with the Route 53 Resolver DNS Firewall rule group that you specify must send the response. This checks how the destination IP address was obtained, instead of relying only on the domain that the client asserts in its TLS Server Name Indication (SNI) or HTTP `Host` header. For more information, see Route53ResolvedIPValidation. |

### FirewallPolicyResponse

- Kind: structure
- The high-level properties of a firewall policy. This, along with the FirewallPolicy, define the policy. You can retrieve all objects for a firewall policy by calling DescribeFirewallPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the firewall policy. You can't change the name of a firewall policy after you create it. |
| `FirewallPolicyArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall policy.<br>Note:<br>If this response is for a create request that had `DryRun` set to `TRUE`, then this ARN is a placeholder that isn't attached to a valid resource. |
| `FirewallPolicyId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The unique identifier for the firewall policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the firewall policy. |
| `FirewallPolicyStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the firewall policy. You can retrieve this for a firewall policy by calling DescribeFirewallPolicy and providing the firewall policy's name or ARN. |
| `StatusMessage` | string | no | length 1..8192 | Additional detail about the firewall policy's current status, when applicable. For example, while an Amazon Route 53 Resolver DNS Firewall rule group change is in progress, the status is `UPDATING` and this message is "A DNS Firewall rule group change is in progress." |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `ConsumedStatelessRuleCapacity` | integer | no |  | The number of capacity units currently consumed by the policy's stateless rules. |
| `ConsumedStatefulRuleCapacity` | integer | no |  | The number of capacity units currently consumed by the policy's stateful rules. |
| `ConsumedStatefulDomainCapacity` | integer | no |  | The total number of domain name specifications across all domain list rule groups in the firewall policy that use the `stateful-domain-rulegroup` resource type. |
| `NumberOfAssociations` | integer | no |  | The number of firewalls that are associated with this firewall policy. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your firewall policy. |
| `Errors` | list<[FirewallPolicyError](shapes-1.md#firewallpolicyerror)> | no | length 0..10 | Any configuration errors that apply to the firewall policy. Network Firewall detects these errors asynchronously, after you create or update the policy, so an error can appear after the request that caused it has already succeeded. Each entry describes the problem and how to resolve it, and Network Firewall clears it automatically after you resolve the problem. |
| `LastModifiedTime` | timestamp | no |  | The last time that the firewall policy was changed. |

### FirewallPolicyV2

- Kind: structure
- The object that defines a Next Generation policy. This, along with the FirewallPolicyV2Response, define the policy.<br>A Next Generation policy defines how the firewall engine and IPS engine inspect and control your VPC network traffic. You define the policy as a firewall section and an IPS section, each a collection of rule groups, along with policy-wide settings such as the policy mode and default actions. For more information, see [Next Generation policies](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-policies-v2.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallRuleGroupEntries` | list<[FirewallRuleGroupEntry](shapes-2.md#firewallrulegroupentry)> | no |  | The firewall section of the policy—the rule groups that the firewall engine evaluates. Each entry references an existing firewall engine rule group or embeds a rule group directly in the policy, and each entry has a unique priority that sets its evaluation order within the section. |
| `IpsRuleGroupEntries` | list<[IpsRuleGroupEntry](shapes-1.md#ipsrulegroupentry)> | no |  | The IPS section of the policy—the rule groups that the IPS engine evaluates. Each entry references an existing IPS engine rule group or embeds a rule group directly in the policy. IPS section entries don't use a priority. |
| `PolicyMode` | [PolicyMode](shapes-1.md#policymode) | no |  | Indicates whether the policy's engines enforce their verdicts or only report them. In `ENFORCE` mode, the firewall engine and IPS engine apply their verdicts to traffic. In `MONITOR` mode, the engines evaluate traffic and generate logs and metrics, but don't block traffic, so you can observe how a policy would behave before you enforce it. For more information, see [Next Generation policies](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-policies-v2.html) in the Network Firewall Developer Guide. |
| `FirewallDefaultAction` | [PolicyDefaultAction](shapes-1.md#policydefaultaction) | no |  | The action that the firewall engine takes on traffic that doesn't match any firewall engine rule at a hook. The firewall engine is drop by default. You can set the default action to one of the following:<br>- `DROP` - Block the traffic.<br>- `ACCEPT` - Allow the traffic.<br>- `REJECT` - Block the traffic and send a TCP reset packet back to the client.<br>- `ALERT` - Allow the traffic and generate an alert log for the traffic that reaches the default action at every hook. This is distinct from setting the policy mode to `MONITOR`.<br>For more information, see [Next Generation policies](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-policies-v2.html) in the Network Firewall Developer Guide. |
| `StatefulEngineOptions` | [StatefulEngineOptionsV2](shapes-2.md#statefulengineoptionsv2) | no |  | Additional options governing how the engines handle stateful traffic, such as the stream exception policy and flow timeouts. |
| `TLSInspectionConfigurationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration to use to decrypt traffic for inspection. Next Generation policies support session holding only. For more information, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide. |
| `PolicyVariables` | [PolicyVariables](shapes-1.md#policyvariables) | no |  | Contains variables that you can use to override default Suricata settings in your Next Generation policy. |
| `Route53ResolvedIPValidation` | [Route53ResolvedIPValidation](shapes-1.md#route53resolvedipvalidation) | no |  | The settings that enable resolved IP validation for the Next Generation policy. Resolved IP validation verifies that a connection's destination IP address is one that the Amazon Route 53 Resolver returned in a DNS response for a domain. A VPC that's associated with the Route 53 Resolver DNS Firewall rule group that you specify must send the response. This checks how the destination IP address was obtained, instead of relying only on the domain that the client asserts in its TLS Server Name Indication (SNI) or HTTP `Host` header. For more information, see Route53ResolvedIPValidation. |

### FirewallPolicyV2Response

- Kind: structure
- The high-level properties of a Next Generation policy. This includes the policy's identity, status, consumed capacity, and association count. Network Firewall returns this object in response to the Next Generation policy operations. To retrieve the policy's rule groups and settings, use the `FirewallPolicyV2` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyV2Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it. |
| `FirewallPolicyV2Arn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Next Generation policy. |
| `FirewallPolicyV2Id` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The unique identifier of the Next Generation policy. Network Firewall assigns this identifier when you create the policy. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the Next Generation policy. |
| `FirewallPolicyV2Status` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | The current status of the Next Generation policy. A policy must be in the `ACTIVE` state before you can use it in a firewall. |
| `StatusMessage` | string | no | length 1..8192 | Additional information about the current status of the Next Generation policy. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key-value tag pairs that are associated with the Next Generation policy. |
| `ConsumedFirewallRuleCapacity` | integer | no |  | The number of firewall engine rule capacity units that the policy's firewall section currently consumes. |
| `ConsumedIpsRuleCapacity` | integer | no |  | The number of IPS engine rule capacity units that the policy's IPS section currently consumes. |
| `ConsumedIpsDomainCapacity` | integer | no |  | The number of IPS domain list capacity units that the policy's IPS section currently consumes. |
| `NumberOfAssociations` | integer | no |  | The number of firewalls that are associated with the Next Generation policy. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your Next Generation policy. |
| `Errors` | list<[FirewallPolicyError](shapes-1.md#firewallpolicyerror)> | no | length 0..10 | Any configuration errors that apply to the Next Generation policy. Network Firewall detects these errors asynchronously, after you create or update the policy, so an error can appear after the request that caused it has already succeeded. Each entry describes the problem and how to resolve it, and Network Firewall clears it automatically after you resolve the problem. |
| `LastModifiedTime` | timestamp | no |  | The last time that the Next Generation policy was changed. |

### FirewallRuleGroup

- Kind: structure
- The object that defines a firewall engine rule group, for use in a Next Generation policy. A firewall engine rule group provides access-control rules that the firewall engine evaluates at connection-state hooks. You provide the rules as a Suricata-compatible rule string, as structured firewall rules, or generated from a list of domain names. For more information, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesSource` | [FirewallRulesSource](shapes-2.md#firewallrulessource) | yes |  | The stateful inspection criteria for the firewall engine rule group. |
| `RuleVariables` | [RuleVariables](shapes-1.md#rulevariables) | no |  | Settings that are available for use in the rules in the firewall engine rule group, such as IP set and port variables that the rules reference. |
| `ReferenceSets` | [ReferenceSets](shapes-1.md#referencesets) | no |  | The list of a rule group's reference sets. Firewall engine rule groups don't support IP set references (reference sets); this setting applies to IPS engine rule groups. To use CIDR ranges in firewall engine rules, use rule variables instead. |

### FirewallRuleGroupEntry

- Kind: structure
- A single entry in the firewall section of a Next Generation policy. An entry either references an existing firewall engine rule group by ARN or embeds a rule group directly in the policy, and it carries the priority that sets the rule group's evaluation order within the firewall section.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | no | range 1..65535 | The priority of the rule group entry within the firewall section. Network Firewall evaluates the firewall section's entries in order of increasing priority value. Each entry in the firewall section must have a unique priority. |
| `ResourceArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of an existing firewall engine rule group to reference in this entry. Provide either `ResourceArn` to reference an existing rule group or `InlineRuleGroup` to embed a rule group in the policy. |
| `InlineRuleGroup` | [FirewallRuleGroup](shapes-2.md#firewallrulegroup) | no |  | A firewall engine rule group defined directly in the policy, instead of referenced by ARN. Provide either `InlineRuleGroup` to embed a rule group or `ResourceArn` to reference an existing rule group. An embedded rule group can't use a domain list rules source; to filter on a domain list, reference a standalone rule group by ARN instead. |

### FirewallRulesSource

- Kind: structure
- The source of the rules for a firewall engine rule group. You provide the rules as a single Suricata-compatible rule string, as a list of structured firewall rules, or as a list of domain names to generate rules from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesString` | string | no | length 0..2000000 | Firewall engine rules, provided as a single Suricata-compatible rule string in firewall mode. Use this to provide rules that you've already written in the Suricata firewall-mode format. For the rule format, see [Rule groups for a firewall using a Next Generation policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/rule-groups-v2.html) in the Network Firewall Developer Guide. |
| `FirewallRules` | list<[FirewallRule](shapes-1.md#firewallrule)> | no |  | An array of individual firewall engine rules, provided as structured rules rather than as a rule string. |
| `RulesSourceList` | [RulesSourceList](shapes-2.md#rulessourcelist) | no |  | Stateful inspection criteria for a domain list, specified as the list of domain names that Network Firewall generates firewall engine rules from. |

### FirewallStatus

- Kind: structure
- Detailed information about the current status of a Firewall. You can retrieve this for a firewall by calling DescribeFirewall and providing the firewall name and ARN.<br>The firewall status indicates a combined status. It indicates whether all subnets are up-to-date with the latest firewall configurations, which is based on the sync states config values, and also whether all subnets have their endpoints fully enabled, based on their sync states attachment values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FirewallStatusValue](shapes-1.md#firewallstatusvalue) | yes |  | The readiness of the configured firewall to handle network traffic across all of the Availability Zones where you have it configured. This setting is `READY` only when the `ConfigurationSyncStateSummary` value is `IN_SYNC` and the `Attachment` `Status` values for all of the configured subnets are `READY`.<br>For an internet gateway firewall, this setting is `STANDBY` while no Availability Zone in the VPC has resources that need the firewall. Network Firewall provisions the firewall in an Availability Zone when the first resource is launched there. |
| `ConfigurationSyncStateSummary` | [ConfigurationSyncState](shapes-1.md#configurationsyncstate) | yes |  | The configuration sync state for the firewall. This summarizes the `Config` settings in the `SyncStates` for this firewall status object.<br>When you create a firewall or update its configuration, for example by adding a rule group to its firewall policy, Network Firewall distributes the configuration changes to all Availability Zones that have subnets defined for the firewall. This summary indicates whether the configuration changes have been applied everywhere.<br>This status must be `IN_SYNC` for the firewall to be ready for use, but it doesn't indicate that the firewall is ready. The `Status` setting indicates firewall readiness. It's based on this setting and the readiness of the firewall endpoints to take traffic. |
| `SyncStates` | map<string, [SyncState](shapes-2.md#syncstate)> | no |  | Status for the subnets that you've configured in the firewall. This contains one array element per Availability Zone where you've configured a subnet in the firewall.<br>These objects provide detailed information for the settings `ConfigurationSyncStateSummary` and `Status`. |
| `CapacityUsageSummary` | [CapacityUsageSummary](shapes-1.md#capacityusagesummary) | no |  | Describes the capacity usage of the resources contained in a firewall's reference sets. Network Firewall calculates the capacity usage by taking an aggregated count of all of the resources used by all of the reference sets in a firewall. |
| `TransitGatewayAttachmentSyncState` | [TransitGatewayAttachmentSyncState](shapes-2.md#transitgatewayattachmentsyncstate) | no |  | The synchronization state of the transit gateway attachment. This indicates whether the firewall's transit gateway configuration is properly synchronized and operational. Use this to verify that your transit gateway configuration changes have been applied. |
| `ContextStoreSyncState` | [ContextStoreSyncState](shapes-1.md#contextstoresyncstate) | no |  | The synchronization state of the context sets in the firewall's rule groups with the firewall's context store. This field is only present when the firewall has a context store and its rule groups reference context sets. |

### Header

- Kind: structure
- The basic rule criteria for Network Firewall to use to inspect packet headers in stateful traffic flow inspection. Traffic flows that match the criteria are a match for the corresponding StatefulRule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [StatefulRuleProtocol](shapes-2.md#statefulruleprotocol) | yes |  | The protocol to inspect for. To specify all, you can use `IP`, because all traffic on Amazon Web Services and on the internet is IP. |
| `Source` | string | yes | length 1..1024; pattern `^.*$` | The source IP address or address range to inspect for, in CIDR notation. To match with any address, specify `ANY`.<br>Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network Firewall supports all address ranges for IPv4 and IPv6.<br>Examples:<br>- To configure Network Firewall to inspect for the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- To configure Network Firewall to inspect for IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- To configure Network Firewall to inspect for the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- To configure Network Firewall to inspect for IP addresses from 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing). |
| `SourcePort` | string | yes | length 1..1024; pattern `^.*$` | The source port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |
| `Direction` | [StatefulRuleDirection](shapes-1.md#statefulruledirection) | yes |  | The direction of traffic flow to inspect. If set to `ANY`, the inspection matches bidirectional traffic, both from the source to the destination and from the destination to the source. If set to `FORWARD`, the inspection only matches traffic going from the source to the destination. |
| `Destination` | string | yes | length 1..1024; pattern `^.*$` | The destination IP address or address range to inspect for, in CIDR notation. To match with any address, specify `ANY`.<br>Specify an IP address or a block of IP addresses in Classless Inter-Domain Routing (CIDR) notation. Network Firewall supports all address ranges for IPv4 and IPv6.<br>Examples:<br>- To configure Network Firewall to inspect for the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- To configure Network Firewall to inspect for IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- To configure Network Firewall to inspect for the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- To configure Network Firewall to inspect for IP addresses from 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing). |
| `DestinationPort` | string | yes | length 1..1024; pattern `^.*$` | The destination port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`. |

### MatchAttributes

- Kind: structure
- Criteria for Network Firewall to use to inspect an individual packet in stateless rule inspection. Each match attributes set can include one or more items such as IP address, CIDR range, port number, protocol, and TCP flags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sources` | list<[Address](shapes-1.md#address)> | no |  | The source IP addresses and address ranges to inspect for, in CIDR notation. If not specified, this matches with any source address. |
| `Destinations` | list<[Address](shapes-1.md#address)> | no |  | The destination IP addresses and address ranges to inspect for, in CIDR notation. If not specified, this matches with any destination address. |
| `SourcePorts` | list<[PortRange](shapes-1.md#portrange)> | no |  | The source port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`.<br>If not specified, this matches with any source port.<br>This setting is only used for protocols 6 (TCP) and 17 (UDP). |
| `DestinationPorts` | list<[PortRange](shapes-1.md#portrange)> | no |  | The destination port to inspect for. You can specify an individual port, for example `1994` and you can specify a port range, for example `1990:1994`. To match with any port, specify `ANY`.<br>This setting is only used for protocols 6 (TCP) and 17 (UDP). |
| `Protocols` | list<integer> | no |  | The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If not specified, this matches with any protocol. |
| `TCPFlags` | list<[TCPFlagField](shapes-2.md#tcpflagfield)> | no |  | The TCP flags and masks to inspect for. If not specified, this matches with any settings. This setting is only used for protocol 6 (TCP). |

### RuleDefinition

- Kind: structure
- The inspection criteria and action for a single stateless rule. Network Firewall inspects each packet for the specified matching criteria. When a packet matches the criteria, Network Firewall performs the rule's actions on the packet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchAttributes` | [MatchAttributes](shapes-2.md#matchattributes) | yes |  | Criteria for Network Firewall to use to inspect an individual packet in stateless rule inspection. Each match attributes set can include one or more items such as IP address, CIDR range, port number, protocol, and TCP flags. |
| `Actions` | list<string> | yes |  | The actions to take on a packet that matches one of the stateless rule definition's match attributes. You must specify a standard action and you can add custom actions.<br>Note:<br>Network Firewall only forwards a packet for stateful rule inspection if you specify `aws:forward_to_sfe` for a rule that the packet matches, or if the packet doesn't match any stateless rule and you specify `aws:forward_to_sfe` for the `StatelessDefaultActions` setting for the FirewallPolicy.<br>For every rule, you must specify exactly one of the following standard actions.<br>- aws:pass - Discontinues all inspection of the packet and permits it to go to its intended destination.<br>- aws:drop - Discontinues all inspection of the packet and blocks it from going to its intended destination.<br>- aws:forward_to_sfe - Discontinues stateless inspection of the packet and forwards it to the stateful rule engine for inspection.<br>Additionally, you can specify a custom action. To do this, you define a custom action by name and type, then provide the name you've assigned to the action in this `Actions` setting. For information about the options, see CustomAction.<br>To provide more than one action in this setting, separate the settings with a comma. For example, if you have a custom `PublishMetrics` action that you've named `MyMetricsAction`, then you could specify the standard action `aws:pass` and the custom action with `[“aws:pass”, “MyMetricsAction”]`. |

### RuleGroup

- Kind: structure
- The object that defines the rules in a rule group. This, along with RuleGroupResponse, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup.<br>Network Firewall uses a rule group to inspect and control network traffic. You define stateless rule groups to inspect individual packets and you define stateful rule groups to inspect packets in the context of their traffic flow.<br>To use a rule group, you include it by reference in an Network Firewall firewall policy, then you use the policy in a firewall. You can reference a rule group from more than one firewall policy, and you can use a firewall policy in more than one firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleVariables` | [RuleVariables](shapes-1.md#rulevariables) | no |  | Settings that are available for use in the rules in the rule group. You can only use these for stateful rule groups. |
| `ReferenceSets` | [ReferenceSets](shapes-1.md#referencesets) | no |  | The list of a rule group's reference sets. |
| `RulesSource` | [RulesSource](shapes-2.md#rulessource) | yes |  | The stateful rules or stateless rules for the rule group. |
| `StatefulRuleOptions` | [StatefulRuleOptions](shapes-2.md#statefulruleoptions) | no |  | Additional options governing how Network Firewall handles stateful rules. The policies where you use your stateful rule group must have stateful rule options settings that are compatible with these settings. Some limitations apply; for more information, see [Strict evaluation order](https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-limitations-caveats.html) in the Network Firewall Developer Guide. |

### RuleGroupResponse

- Kind: structure
- The high-level properties of a rule group. This, along with the RuleGroup, define the rule group. You can retrieve all objects for a rule group by calling DescribeRuleGroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the rule group.<br>Note:<br>If this response is for a create request that had `DryRun` set to `TRUE`, then this ARN is a placeholder that isn't attached to a valid resource. |
| `RuleGroupName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the rule group. You can't change the name of a rule group after you create it. |
| `RuleGroupId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The unique identifier for the rule group. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the rule group. |
| `Type` | [RuleGroupType](shapes-1.md#rulegrouptype) | no |  | Indicates the type of the rule group. Valid values are:<br>- `STATELESS` - Stateless rules, for use in a Classic Network Firewall policy.<br>- `STATEFUL` - Stateful rules, for use in a Classic Network Firewall policy.<br>- `FIREWALL` - Firewall engine rules, for use in a Next Generation policy.<br>- `IPS` - IPS engine rules, for use in a Next Generation policy. |
| `Capacity` | integer | no |  | The maximum operating resources that this rule group can use. Rule group capacity is fixed at creation. When you update a rule group, you are limited to this capacity. When you reference a rule group from a firewall policy, Network Firewall reserves this capacity for the rule group.<br>You can retrieve the capacity that would be required for a rule group before you create the rule group by calling CreateRuleGroup with `DryRun` set to `TRUE`. |
| `RuleGroupStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | Detailed information about the current status of a rule group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `ConsumedCapacity` | integer | no |  | The number of capacity units currently consumed by the rule group rules. |
| `NumberOfAssociations` | integer | no |  | The number of firewall policies that use this rule group. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your rule group. |
| `SourceMetadata` | [SourceMetadata](shapes-1.md#sourcemetadata) | no |  | A complex type that contains metadata about the rule group that your own rule group is copied from. You can use the metadata to track the version updates made to the originating rule group. |
| `SnsTopic` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the Amazon Simple Notification Service SNS topic that's used to record changes to the managed rule group. You can subscribe to the SNS topic to receive notifications when the managed rule group is modified, such as for new versions and for version expiration. For more information, see the [Amazon Simple Notification Service Developer Guide.](https://docs.aws.amazon.com/sns/latest/dg/welcome.html). |
| `LastModifiedTime` | timestamp | no |  | The last time that the rule group was changed. |
| `AnalysisResults` | list<[AnalysisResult](shapes-1.md#analysisresult)> | no |  | The list of analysis results for `AnalyzeRuleGroup`. If you set `AnalyzeRuleGroup` to `TRUE` in CreateRuleGroup, UpdateRuleGroup, or DescribeRuleGroup, Network Firewall analyzes the rule group and identifies the rules that might adversely effect your firewall's functionality. For example, if Network Firewall detects a rule that's routing traffic asymmetrically, which impacts the service's ability to properly process traffic, the service includes the rule in the list of analysis results. |
| `SummaryConfiguration` | [SummaryConfiguration](shapes-2.md#summaryconfiguration) | no |  | A complex type containing the currently selected rule option fields that will be displayed for rule summarization returned by DescribeRuleGroupSummary.<br>- The `RuleOptions` specified in SummaryConfiguration<br>- Rule metadata organization preferences |

### RulesSource

- Kind: structure
- The stateless or stateful rules definitions for use in a single rule group. Each rule group requires a single `RulesSource`. You can use an instance of this for either stateless rules or stateful rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesString` | string | no | length 0..2000000 | Stateful inspection criteria, provided in Suricata compatible rules. Suricata is an open-source threat detection framework that includes a standard rule-based language for network traffic inspection.<br>These rules contain the inspection criteria and the action to take for traffic that matches the criteria, so this type of rule group doesn't have a separate action setting.<br>Note:<br>You can't use the `priority` keyword if the `RuleOrder` option in StatefulRuleOptions is set to `STRICT_ORDER`. |
| `RulesSourceList` | [RulesSourceList](shapes-2.md#rulessourcelist) | no |  | Stateful inspection criteria for a domain list rule group. |
| `StatefulRules` | list<[StatefulRule](shapes-2.md#statefulrule)> | no |  | An array of individual stateful rules inspection criteria to be used together in a stateful rule group. Use this option to specify simple Suricata rules with protocol, source and destination, ports, direction, and rule options. For information about the Suricata `Rules` format, see [Rules Format](https://suricata.readthedocs.io/en/suricata-8.0.3/rules/intro.html) on the Suricata website. |
| `StatelessRulesAndCustomActions` | [StatelessRulesAndCustomActions](shapes-2.md#statelessrulesandcustomactions) | no |  | Stateless inspection criteria to be used in a stateless rule group. |

### RulesSourceList

- Kind: structure
- Stateful inspection criteria for a domain list rule group.<br>For HTTPS traffic, domain filtering is SNI-based. It uses the server name indicator extension of the TLS handshake.<br>By default, Network Firewall domain list inspection only includes traffic coming from the VPC where you deploy the firewall. To inspect traffic from IP addresses outside of the deployment VPC, you set the `HOME_NET` rule variable to include the CIDR range of the deployment VPC plus the other CIDR ranges. For more information, see RuleVariables in this guide and [Stateful domain list rule groups in Network Firewall](https://docs.aws.amazon.com/network-firewall/latest/developerguide/stateful-rule-groups-domain-names.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Targets` | list<string> | yes |  | The domains that you want to inspect for in your traffic flows. Valid domain specifications are the following:<br>- Explicit names. For example, `abc.example.com` matches only the domain `abc.example.com`.<br>- Names that use a domain wildcard, which you indicate with an initial '`.`'. For example,`.example.com` matches `example.com` and matches all subdomains of `example.com`, such as `abc.example.com` and `www.example.com`. |
| `TargetTypes` | list<[TargetType](shapes-2.md#targettype)> | yes |  | The types of matching to perform against the domains in `Targets`. You can specify any combination of the following:<br>- `AWS_ROUTE_53_RESOLVED_DOMAIN` – Match the domain against the domain that the Amazon Route 53 Resolver resolved the connection's destination IP address for.<br>- `HTTP_HOST` – Match the domain against the `Host` header of HTTP traffic.<br>- `TLS_SNI` – Match the domain against the Server Name Indication (SNI) of HTTPS traffic.<br>`AWS_ROUTE_53_RESOLVED_DOMAIN` matches on how the destination IP address was resolved, rather than on the domain that the client asserts in its TLS SNI or HTTP `Host` header. This target type takes effect when you configure resolved IP validation on the firewall policy. For more information, see the `Route53ResolvedIPValidation` firewall policy setting.<br>Whether you include `AWS_ROUTE_53_RESOLVED_DOMAIN` changes what the generated rules match, together with `GeneratedRulesType`:<br>- In an `ALLOWLIST`, combining `AWS_ROUTE_53_RESOLVED_DOMAIN` with `TLS_SNI` or `HTTP_HOST` requires both conditions to match: the SNI or `Host` header matches the domain, and the Route 53 Resolver resolved the destination IP address for that domain. Network Firewall allows the traffic only when both conditions match, so it blocks traffic that matches just one—for example, a spoofed `Host` header sent to an unresolved IP address.<br>- In a `DENYLIST`, or when `AWS_ROUTE_53_RESOLVED_DOMAIN` is the only target type, Network Firewall evaluates each condition independently: a match on either the domain (SNI or `Host`) or the resolved destination IP address triggers the rule.<br>- When you don't include `AWS_ROUTE_53_RESOLVED_DOMAIN`, the generated rules match only on the SNI or `Host` header, without checking how the destination IP address was resolved.<br>An `ALLOWLIST` whose only target type is `AWS_ROUTE_53_RESOLVED_DOMAIN` is additive: it allows matching traffic but doesn't generate a default rule that drops non-matching traffic. Only the `TLS_SNI` and `HTTP_HOST` target types generate that default drop. To allow only the resolved domains and drop all other traffic, include a protocol target type as well. |
| `GeneratedRulesType` | [GeneratedRulesType](shapes-1.md#generatedrulestype) | yes |  | Whether you want to apply allow, reject, alert, or drop behavior to the domains in your target list.<br>Note:<br>When logging is enabled and you choose Alert, traffic that matches the domain specifications generates an alert in the firewall's logs. Then, traffic either passes, is rejected, or drops based on other rules in the firewall policy. |

### ServerCertificateConfiguration

- Kind: structure
- Configures the Certificate Manager certificates and scope that Network Firewall uses to decrypt and re-encrypt traffic using a TLSInspectionConfiguration. You can configure `ServerCertificates` for inbound SSL/TLS inspection, a `CertificateAuthorityArn` for outbound SSL/TLS inspection, or both. For information about working with certificates for TLS inspection, see [Using SSL/TLS server certficiates with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection-certificate-requirements.html) in the Network Firewall Developer Guide.<br>Note:<br>If a server certificate that's associated with your TLSInspectionConfiguration is revoked, deleted, or expired it can result in client-side TLS errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificates` | list<[ServerCertificate](shapes-1.md#servercertificate)> | no |  | The list of server certificates to use for inbound SSL/TLS inspection. |
| `Scopes` | list<[ServerCertificateScope](shapes-2.md#servercertificatescope)> | no |  | A list of scopes. |
| `CertificateAuthorityArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the imported certificate authority (CA) certificate within Certificate Manager (ACM) to use for outbound SSL/TLS inspection.<br>The following limitations apply:<br>- You can use CA certificates that you imported into ACM, but you can't generate CA certificates with ACM.<br>- You can't use certificates issued by Private Certificate Authority.<br>For more information about configuring certificates for outbound inspection, see [Using SSL/TLS certificates with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection-certificate-requirements.html) in the Network Firewall Developer Guide.<br>For information about working with certificates in ACM, see [Importing certificates](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the Certificate Manager User Guide. |
| `CheckCertificateRevocationStatus` | [CheckCertificateRevocationStatusActions](shapes-1.md#checkcertificaterevocationstatusactions) | no |  | When enabled, Network Firewall checks if the server certificate presented by the server in the SSL/TLS connection has a revoked or unkown status. If the certificate has an unknown or revoked status, you must specify the actions that Network Firewall takes on outbound traffic. To check the certificate revocation status, you must also specify a `CertificateAuthorityArn` in ServerCertificateConfiguration. |
| `DefaultDecryptionBehavior` | [DecryptionAction](shapes-1.md#decryptionaction) | no |  | What the firewall does with SSL/TLS traffic that doesn't match any scope in this server certificate configuration. This setting applies only to proxy mode firewalls. If you don't specify a value, the firewall uses `BYPASS`. You can choose from the following values:<br>- `BYPASS` - The firewall doesn't decrypt the traffic.<br>- `DECRYPT` - The firewall decrypts the traffic for inspection. You can use `DECRYPT` only if every scope in the configuration sets `DeploymentMode` to `EXPLICIT_PROXY_ONLY`. |

### ServerCertificateScope

- Kind: structure
- Settings that define the Secure Sockets Layer/Transport Layer Security (SSL/TLS) traffic that Network Firewall should decrypt for inspection by the stateful rule engine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sources` | list<[Address](shapes-1.md#address)> | no |  | The source IP addresses and address ranges to decrypt for inspection, in CIDR notation. If not specified, this matches with any source address. |
| `Destinations` | list<[Address](shapes-1.md#address)> | no |  | The destination IP addresses and address ranges to decrypt for inspection, in CIDR notation. If not specified, this matches with any destination address. |
| `SourcePorts` | list<[PortRange](shapes-1.md#portrange)> | no |  | The source ports to decrypt for inspection, in Transmission Control Protocol (TCP) format. If not specified, this matches with any source port.<br>You can specify individual ports, for example `1994`, and you can specify port ranges, such as `1990:1994`. |
| `DestinationPorts` | list<[PortRange](shapes-1.md#portrange)> | no |  | The destination ports to decrypt for inspection, in Transmission Control Protocol (TCP) format. If not specified, this matches with any destination port.<br>You can specify individual ports, for example `1994`, and you can specify port ranges, such as `1990:1994`. |
| `Protocols` | list<integer> | no |  | The protocols to inspect for, specified using the assigned internet protocol number (IANA) for each protocol. If not specified, this matches with any protocol.<br>Network Firewall currently supports only TCP. |
| `DomainMatch` | [DomainMatch](shapes-1.md#domainmatch) | no |  | The domains that this scope matches, based on the host name in the client's HTTP CONNECT request. Domain matching applies only to proxy mode firewalls. If you specify `DomainMatch`, you must set `DeploymentMode` to `EXPLICIT_PROXY_ONLY`. If you don't specify `DomainMatch`, the scope matches traffic by its source, destination, ports, and protocols only. |
| `DecryptionAction` | [DecryptionAction](shapes-1.md#decryptionaction) | no |  | Whether the firewall decrypts traffic that matches this scope. You can choose from the following values:<br>- `DECRYPT` - The firewall decrypts the traffic for inspection.<br>- `BYPASS` - The firewall doesn't decrypt the traffic. |
| `DeploymentMode` | [TLSInspectionScopeDeploymentMode](shapes-2.md#tlsinspectionscopedeploymentmode) | no |  | The type of firewall that this scope applies to. If you don't specify a value, the scope applies to both types, the same as `ALL`. You can choose from the following values:<br>- `ALL` - The scope applies to both transparent firewalls and proxy mode firewalls.<br>- `TRANSPARENT_FIREWALL_ONLY` - The scope applies only to transparent firewalls.<br>- `EXPLICIT_PROXY_ONLY` - The scope applies only to proxy mode firewalls. A scope that specifies `DomainMatch` must use this value. |

### StatefulEngineOptions

- Kind: structure
- Configuration settings for the handling of the stateful rule groups in a firewall policy.<br>Important:<br>Updating any setting in `StatefulEngineOptions` may require a restart of the stateful engine in order to apply the changes. When this occurs, existing connections will be treated according to your stream exception policy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleOrder` | [RuleOrder](shapes-1.md#ruleorder) | no |  | Indicates how to manage the order of stateful rule evaluation for the policy. `STRICT_ORDER` is the recommended option, but `DEFAULT_ACTION_ORDER` is the default option. With `STRICT_ORDER`, provide your rules in the order that you want them to be evaluated. You can then choose one or more default actions for packets that don't match any rules. Choose `STRICT_ORDER` to have the stateful rules engine determine the evaluation order of your rules. The default action for this rule order is `PASS`, followed by `DROP`, `REJECT`, and `ALERT` actions. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them based on your settings. For more information, see [Evaluation order for stateful rules](https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-rule-evaluation-order.html) in the Network Firewall Developer Guide. |
| `StreamExceptionPolicy` | [StreamExceptionPolicy](shapes-2.md#streamexceptionpolicy) | no |  | Configures how Network Firewall processes traffic when a network connection breaks midstream. Network connections can break due to disruptions in external networks or within the firewall itself.<br>- `DROP` - Network Firewall fails closed and drops all subsequent traffic going to the firewall. This is the default behavior.<br>- `CONTINUE` - Network Firewall continues to apply rules to the subsequent traffic without context from traffic before the break. This impacts the behavior of rules that depend on this context. For example, if you have a stateful rule to `drop http` traffic, Network Firewall won't match the traffic for this rule because the service won't have the context from session initialization defining the application layer protocol as HTTP. However, this behavior is rule dependent—a TCP-layer rule using a `flow:stateless` rule would still match, as would the `aws:drop_strict` default action.<br>- `REJECT` - Network Firewall fails closed and drops all subsequent traffic going to the firewall. Network Firewall also sends a TCP reject packet back to your client so that the client can immediately establish a new session. Network Firewall will have context about the new session and will apply rules to the subsequent traffic. |
| `FlowTimeouts` | [FlowTimeouts](shapes-1.md#flowtimeouts) | no |  | Configures the amount of time that can pass without any traffic sent through the firewall before the firewall determines that the connection is idle. |

### StatefulEngineOptionsV2

- Kind: structure
- Configuration settings for the handling of stateful traffic in a Next Generation policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamExceptionPolicy` | [StreamExceptionPolicyV2](shapes-2.md#streamexceptionpolicyv2) | no |  | How Network Firewall handles traffic on a network connection that breaks midstream. A Next Generation policy supports `DROP` and `REJECT`. For more information, see [Stream exception policy options in your firewall policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/stream-exception-policy.html) in the Network Firewall Developer Guide. |
| `FlowTimeouts` | [FlowTimeouts](shapes-1.md#flowtimeouts) | no |  | The amount of time that can pass without any traffic sent through the firewall before the firewall determines that the connection is idle. |

### StatefulRule

- Kind: structure
- A single Suricata rules specification, for use in a stateful rule group. Use this option to specify a simple Suricata rule with protocol, source and destination, ports, direction, and rule options. For information about the Suricata `Rules` format, see [Rules Format](https://suricata.readthedocs.io/en/suricata-8.0.3/rules/intro.html) on the Suricata website.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [StatefulAction](shapes-1.md#statefulaction) | yes |  | Defines what Network Firewall should do with the packets in a traffic flow when the flow matches the stateful rule criteria. For all actions, Network Firewall performs the specified action and discontinues stateful inspection of the traffic flow.<br>The actions for a stateful rule are defined as follows:<br>- PASS - Permits the packets to go to the intended destination.<br>- DROP - Blocks the packets from going to the intended destination and sends an alert log message, if alert logging is configured in the Firewall LoggingConfiguration.<br>- ALERT - Sends an alert log message, if alert logging is configured in the Firewall LoggingConfiguration.<br>You can use this action to test a rule that you intend to use to drop traffic. You can enable the rule with `ALERT` action, verify in the logs that the rule is filtering as you want, then change the action to `DROP`.<br>- REJECT - Drops traffic that matches the conditions of the stateful rule, and sends a TCP reset packet back to sender of the packet. A TCP reset packet is a packet with no payload and an RST bit contained in the TCP header flags. REJECT is available only for TCP traffic. This option doesn't support FTP or IMAP protocols. |
| `Header` | [Header](shapes-2.md#header) | yes |  | The stateful inspection criteria for this rule, used to inspect traffic flows. |
| `RuleOptions` | list<[RuleOption](shapes-1.md#ruleoption)> | yes |  | Additional options for the rule. These are the Suricata `RuleOptions` settings. |

### StatefulRuleGroupReference

- Kind: structure
- Identifier for a single stateful rule group, used in a firewall policy to refer to a rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the stateful rule group. |
| `Priority` | integer | no | range 1..65535 | An integer setting that indicates the order in which to run the stateful rule groups in a single FirewallPolicy. This setting only applies to firewall policies that specify the `STRICT_ORDER` rule order in the stateful engine options settings.<br>Network Firewall evalutes each stateful rule group against a packet starting with the group that has the lowest priority setting. You must ensure that the priority settings are unique within each policy.<br>You can change the priority settings of your rule groups at any time. To make it easier to insert rule groups later, number them so there's a wide range in between, for example use 100, 200, and so on. |
| `Override` | [StatefulRuleGroupOverride](shapes-1.md#statefulrulegroupoverride) | no |  | The action that allows the policy owner to override the behavior of the rule group within a policy. |
| `DeepThreatInspection` | boolean | no |  | Network Firewall plans to augment the active threat defense managed rule group with an additional deep threat inspection capability. When this capability is released, Amazon Web Services will analyze service logs of network traffic processed by these rule groups to identify threat indicators across customers. Amazon Web Services will use these threat indicators to improve the active threat defense managed rule groups and protect the security of Amazon Web Services customers and services.<br>Note:<br>Customers can opt-out of deep threat inspection at any time through the Network Firewall console or API. When customers opt out, Network Firewall will not use the network traffic processed by those customers' active threat defense rule groups for rule group improvement. |

### StatefulRuleOptions

- Kind: structure
- Additional options governing how Network Firewall handles the rule group. You can only use these for stateful rule groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleOrder` | [RuleOrder](shapes-1.md#ruleorder) | no |  | Indicates how to manage the order of the rule evaluation for the rule group. `DEFAULT_ACTION_ORDER` is the default behavior. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them based on certain settings. For more information, see [Evaluation order for stateful rules](https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-rule-evaluation-order.html) in the Network Firewall Developer Guide. |

### StatefulRuleProtocol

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
| `IMAP` |  |
| `MSN` |  |
| `KRB5` |  |
| `IKEV2` |  |
| `TFTP` |  |
| `NTP` |  |
| `DHCP` |  |
| `HTTP2` |  |
| `QUIC` |  |

### StatelessRule

- Kind: structure
- A single stateless rule. This is used in StatelessRulesAndCustomActions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleDefinition` | [RuleDefinition](shapes-2.md#ruledefinition) | yes |  | Defines the stateless 5-tuple packet inspection criteria and the action to take on a packet that matches the criteria. |
| `Priority` | integer | yes | range 1..65535 | Indicates the order in which to run this rule relative to all of the rules that are defined for a stateless rule group. Network Firewall evaluates the rules in a rule group starting with the lowest priority setting. You must ensure that the priority settings are unique for the rule group.<br>Each stateless rule group uses exactly one `StatelessRulesAndCustomActions` object, and each `StatelessRulesAndCustomActions` contains exactly one `StatelessRules` object. To ensure unique priority settings for your rule groups, set unique priorities for the stateless rules that you define inside any single `StatelessRules` object.<br>You can change the priority settings of your rules at any time. To make it easier to insert rules later, number them so there's a wide range in between, for example use 100, 200, and so on. |

### StatelessRuleGroupReference

- Kind: structure
- Identifier for a single stateless rule group, used in a firewall policy to refer to the rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the stateless rule group. |
| `Priority` | integer | yes | range 1..65535 | An integer setting that indicates the order in which to run the stateless rule groups in a single FirewallPolicy. Network Firewall applies each stateless rule group to a packet starting with the group that has the lowest priority setting. You must ensure that the priority settings are unique within each policy. |

### StatelessRulesAndCustomActions

- Kind: structure
- Stateless inspection criteria. Each stateless rule group uses exactly one of these data types to define its stateless rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatelessRules` | list<[StatelessRule](shapes-2.md#statelessrule)> | yes |  | Defines the set of stateless rules for use in a stateless rule group. |
| `CustomActions` | list<[CustomAction](shapes-1.md#customaction)> | no |  | Defines an array of individual custom action definitions that are available for use by the stateless rules in this `StatelessRulesAndCustomActions` specification. You name each custom action that you define, and then you can use it by name in your StatelessRule RuleDefinition `Actions` specification. |

### StreamExceptionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `DROP` |  |
| `CONTINUE` |  |
| `REJECT` |  |

### StreamExceptionPolicyV2

- Kind: enum

| Value | Description |
|---|---|
| `DROP` |  |
| `REJECT` |  |

### SubnetMapping

- Kind: structure
- The ID for a subnet that's used in an association with a firewall. This is used in `CreateFirewall`, `AssociateSubnets`, and `CreateVpcEndpointAssociation`. Network Firewall creates an instance of the associated firewall in each subnet that you specify, to filter traffic in the subnet's Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes |  | The unique identifier for the subnet. |
| `IPAddressType` | [IPAddressType](shapes-1.md#ipaddresstype) | no |  | The subnet's IP address type. You can't change the IP address type after you create the subnet. |

### SubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_SUBSCRIBED` |  |
| `SUBSCRIBED` |  |

### Summary

- Kind: structure
- A complex type containing summaries of security protections provided by a rule group.<br>Network Firewall extracts this information from selected fields in the rule group's Suricata rules, based on your SummaryConfiguration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSummaries` | list<[RuleSummary](shapes-1.md#rulesummary)> | no |  | An array of RuleSummary objects containing individual rule details that had been configured by the rulegroup's SummaryConfiguration. |

### SummaryConfiguration

- Kind: structure
- A complex type that specifies which Suricata rule metadata fields to use when displaying threat information. Contains:<br>- `RuleOptions` - The Suricata rule options fields to extract and display<br>These settings affect how threat information appears in both the console and API responses. Summaries are available for rule groups you manage and for active threat defense Amazon Web Services managed rule groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleOptions` | list<[SummaryRuleOption](shapes-2.md#summaryruleoption)> | no |  | Specifies the selected rule options returned by DescribeRuleGroupSummary. |

### SummaryRuleOption

- Kind: enum

| Value | Description |
|---|---|
| `SID` |  |
| `MSG` |  |
| `METADATA` |  |

### SyncState

- Kind: structure
- The status of the firewall endpoint and firewall policy configuration for a single VPC subnet. This is part of the FirewallStatus.<br>For each VPC subnet that you associate with a firewall, Network Firewall does the following:<br>- Instantiates a firewall endpoint in the subnet, ready to take traffic.<br>- Configures the endpoint with the current firewall policy settings, to provide the filtering behavior for the endpoint.<br>When you update a firewall, for example to add a subnet association or change a rule group in the firewall policy, the affected sync states reflect out-of-sync or not ready status until the changes are complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [Attachment](shapes-1.md#attachment) | no |  | The configuration and status for a single firewall subnet. For each configured subnet, Network Firewall creates the attachment by instantiating the firewall endpoint in the subnet so that it's ready to take traffic. |
| `Config` | map<string, [PerObjectStatus](shapes-1.md#perobjectstatus)> | no |  | The configuration status of the firewall endpoint in a single VPC subnet. Network Firewall provides each endpoint with the rules that are configured in the firewall policy. Each time you add a subnet or modify the associated firewall policy, Network Firewall synchronizes the rules in the endpoint, so it can properly filter network traffic. |
| `AddressTranslations` | [AddressTranslations](shapes-1.md#addresstranslations) | no |  | The public IP addresses that an internet gateway firewall uses for network address translation in this Availability Zone. Network Firewall allocates these addresses in your account and adds or removes addresses automatically based on traffic. This setting is only present for an internet gateway firewall. |
| `NatGatewayAttachments` | list<[NatGatewayAttachment](shapes-1.md#natgatewayattachment)> | no |  | The NAT gateway that's attached to a proxy mode firewall in the Availability Zone, and the status of the attachment. To get NAT gateway details, such as IP addresses, use the Amazon EC2 `DescribeNatGateways` action.<br>A proxy mode firewall is `READY` when at least one Availability Zone's firewall endpoint and NAT gateway attachment are `READY`. |

### TCPFlag

- Kind: enum

| Value | Description |
|---|---|
| `FIN` |  |
| `SYN` |  |
| `RST` |  |
| `PSH` |  |
| `ACK` |  |
| `URG` |  |
| `ECE` |  |
| `CWR` |  |

### TCPFlagField

- Kind: structure
- TCP flags and masks to inspect packets for, used in stateless rules MatchAttributes settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Flags` | list<[TCPFlag](shapes-2.md#tcpflag)> | yes |  | Used in conjunction with the `Masks` setting to define the flags that must be set and flags that must not be set in order for the packet to match. This setting can only specify values that are also specified in the `Masks` setting.<br>For the flags that are specified in the masks setting, the following must be true for the packet to match:<br>- The ones that are set in this flags setting must be set in the packet.<br>- The ones that are not set in this flags setting must also not be set in the packet. |
| `Masks` | list<[TCPFlag](shapes-2.md#tcpflag)> | no |  | The set of flags to consider in the inspection. To inspect all flags in the valid values list, leave this with no setting. |

### TLSInspectionConfiguration

- Kind: structure
- The object that defines a TLS inspection configuration. This, along with TLSInspectionConfigurationResponse, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration.<br>Network Firewall uses a TLS inspection configuration to decrypt traffic. Network Firewall re-encrypts the traffic before sending it to its destination.<br>To use a TLS inspection configuration, you add it to a new Network Firewall firewall policy, then you apply the firewall policy to a firewall. Network Firewall acts as a proxy service to decrypt and inspect the traffic traveling through your firewalls. You can reference a TLS inspection configuration from more than one firewall policy, and you can use a firewall policy in more than one firewall. For more information about using TLS inspection configurations, see [Inspecting SSL/TLS traffic with TLS inspection configurations](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerCertificateConfigurations` | list<[ServerCertificateConfiguration](shapes-2.md#servercertificateconfiguration)> | no |  | Lists the server certificate configurations that are associated with the TLS configuration. |

### TLSInspectionConfigurationMetadata

- Kind: structure
- High-level information about a TLS inspection configuration, returned by `ListTLSInspectionConfigurations`. You can use the information provided in the metadata to retrieve and manage a TLS configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it. |
| `Arn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration. |

### TLSInspectionConfigurationResponse

- Kind: structure
- The high-level properties of a TLS inspection configuration. This, along with the `TLSInspectionConfiguration`, define the TLS inspection configuration. You can retrieve all objects for a TLS inspection configuration by calling `DescribeTLSInspectionConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TLSInspectionConfigurationArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the TLS inspection configuration. |
| `TLSInspectionConfigurationName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The descriptive name of the TLS inspection configuration. You can't change the name of a TLS inspection configuration after you create it. |
| `TLSInspectionConfigurationId` | string | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A unique identifier for the TLS inspection configuration. This ID is returned in the responses to create and list commands. You provide it to operations such as update and delete. |
| `TLSInspectionConfigurationStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | Detailed information about the current status of a TLSInspectionConfiguration. You can retrieve this for a TLS inspection configuration by calling DescribeTLSInspectionConfiguration and providing the TLS inspection configuration name and ARN. |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the TLS inspection configuration. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |
| `LastModifiedTime` | timestamp | no |  | The last time that the TLS inspection configuration was changed. |
| `NumberOfAssociations` | integer | no |  | The number of firewall policies that use this TLS inspection configuration. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | A complex type that contains the Amazon Web Services KMS encryption configuration settings for your TLS inspection configuration. |
| `Certificates` | list<[TlsCertificateData](shapes-2.md#tlscertificatedata)> | no |  | A list of the certificates associated with the TLS inspection configuration. |
| `CertificateAuthority` | [TlsCertificateData](shapes-2.md#tlscertificatedata) | no |  |  |

### TLSInspectionScopeDeploymentMode

- Kind: enum

| Value | Description |
|---|---|
| `TRANSPARENT_FIREWALL_ONLY` |  |
| `EXPLICIT_PROXY_ONLY` |  |
| `ALL` |  |

### Tag

- Kind: structure
- A key:value pair associated with an Amazon Web Services resource. The key:value pair can be anything you define. Typically, the tag key represents a category (such as "environment") and the tag value represents a specific value within that category (such as "test," "development," or "production"). You can add up to 50 tags to each Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^.*$` | The part of the key:value pair that defines a tag. You can use a tag key to describe a category of information, such as "customer." Tag keys are case-sensitive. |
| `Value` | string | yes | length 0..256; pattern `^.*$` | The part of the key:value pair that defines a tag. You can use a tag value to describe a specific value within a category, such as "companyA" or "companyB." Tag values are case-sensitive. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `TLS_SNI` |  |
| `HTTP_HOST` |  |
| `AWS_ROUTE_53_RESOLVED_DOMAIN` |  |

### ThrottlingException

- Kind: structure (error, client)
- Unable to process the request due to throttling limitations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TlsCertificateData

- Kind: structure
- Contains metadata about an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the certificate. |
| `CertificateSerial` | string | no |  | The serial number of the certificate. |
| `Status` | string | no |  | The status of the certificate. |
| `StatusMessage` | string | no | length 1..256; pattern `^[a-zA-Z0-9- ]+$` | Contains details about the certificate status, including information about certificate errors. |

### TlsInterceptMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### TlsInterceptProperties

- Kind: structure
- TLS decryption on traffic to filter on attributes in the HTTP header.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PcaArn` | string | no | length 1..256; pattern `^arn:aws` | Private Certificate Authority (PCA) used to issue private TLS certificates so that the proxy can present PCA-signed certificates which applications trust through the same root, establishing a secure and consistent trust model for encrypted communication. |
| `TlsInterceptMode` | [TlsInterceptMode](shapes-2.md#tlsinterceptmode) | no |  | Specifies whether to enable or disable TLS Intercept Mode. |

### TransitGatewayAttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `FAILED` |  |
| `ERROR` |  |
| `READY` |  |
| `PENDING_ACCEPTANCE` |  |
| `REJECTING` |  |
| `REJECTED` |  |

### TransitGatewayAttachmentSyncState

- Kind: structure
- Contains information about the synchronization state of a transit gateway attachment, including its current status and any error messages. Network Firewall uses this to track the state of your transit gateway configuration changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachmentId` | string | no |  | The unique identifier of the transit gateway attachment. |
| `TransitGatewayAttachmentStatus` | [TransitGatewayAttachmentStatus](shapes-2.md#transitgatewayattachmentstatus) | no |  | The current status of the transit gateway attachment.<br>Valid values are:<br>- `CREATING` - The attachment is being created<br>- `DELETING` - The attachment is being deleted<br>- `DELETED` - The attachment has been deleted<br>- `FAILED` - The attachment creation has failed and cannot be recovered<br>- `ERROR` - The attachment is in an error state that might be recoverable<br>- `READY` - The attachment is active and processing traffic<br>- `PENDING_ACCEPTANCE` - The attachment is waiting to be accepted<br>- `REJECTING` - The attachment is in the process of being rejected<br>- `REJECTED` - The attachment has been rejected |
| `StatusMessage` | string | no |  | A message providing additional information about the current status, particularly useful when the transit gateway attachment is in a non-`READY` state.<br>Valid values are:<br>- `CREATING` - The attachment is being created<br>- `DELETING` - The attachment is being deleted<br>- `DELETED` - The attachment has been deleted<br>- `FAILED` - The attachment creation has failed and cannot be recovered<br>- `ERROR` - The attachment is in an error state that might be recoverable<br>- `READY` - The attachment is active and processing traffic<br>- `PENDING_ACCEPTANCE` - The attachment is waiting to be accepted<br>- `REJECTING` - The attachment is in the process of being rejected<br>- `REJECTED` - The attachment has been rejected<br>For information about troubleshooting endpoint failures, see [Troubleshooting firewall endpoint failures](https://docs.aws.amazon.com/network-firewall/latest/developerguide/firewall-troubleshooting-endpoint-failures.html) in the Network Firewall Developer Guide. |

### TransparentFilteringNatScope

- Kind: enum

| Value | Description |
|---|---|
| `NAT_ALL` |  |
| `NAT_NONE` |  |

### UniqueSources

- Kind: structure
- A unique source IP address that connected to a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no | model default `0` | The number of unique source IP addresses that connected to a domain. |

### UnsupportedOperationException

- Kind: structure (error, client)
- The operation you requested isn't supported by Network Firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### VpcEndpoint

- Kind: structure
- The VPC and subnets for the endpoints of a proxy mode firewall. You use this in `CreateFirewall`. Network Firewall creates the firewall endpoints and the firewall's NAT gateways in this VPC.<br>This differs from `VpcEndpointAssociation`, which defines additional endpoints for a firewall in other VPCs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | length 1..128; pattern `^vpc-[0-9a-f]+$` | The ID of the VPC where Network Firewall creates the endpoints and NAT gateways of a proxy mode firewall. |
| `SubnetMappings` | list<[SubnetMapping](shapes-2.md#subnetmapping)> | yes |  | The subnets where Network Firewall creates the firewall endpoints of a proxy mode firewall. Specify one subnet for each Availability Zone, and a NAT gateway mapping in each of those Availability Zones. |

### VpcEndpointAssociation

- Kind: structure
- A VPC endpoint association defines a single subnet to use for a firewall endpoint for a `Firewall`. You can define VPC endpoint associations only in the Availability Zones that already have a subnet mapping defined in the `Firewall` resource.<br>Note:<br>You can retrieve the list of Availability Zones that are available for use by calling `DescribeFirewallMetadata`.<br>To manage firewall endpoints, first, in the `Firewall` specification, you specify a single VPC and one subnet for each of the Availability Zones where you want to use the firewall. Then you can define additional endpoints as VPC endpoint associations.<br>You can use VPC endpoint associations to expand the protections of the firewall as follows:<br>- Protect multiple VPCs with a single firewall - You can use the firewall to protect other VPCs, either in your account or in accounts where the firewall is shared. You can only specify Availability Zones that already have a firewall endpoint defined in the `Firewall` subnet mappings.<br>- Define multiple firewall endpoints for a VPC in an Availability Zone - You can create additional firewall endpoints for the VPC that you have defined in the firewall, in any Availability Zone that already has an endpoint defined in the `Firewall` subnet mappings. You can create multiple VPC endpoint associations for any other VPC where you use the firewall.<br>You can use Resource Access Manager to share a `Firewall` that you own with other accounts, which gives them the ability to use the firewall to create VPC endpoint associations. For information about sharing a firewall, see `PutResourcePolicy` in this guide and see [Sharing Network Firewall resources](https://docs.aws.amazon.com/network-firewall/latest/developerguide/sharing.html) in the Network Firewall Developer Guide.<br>The status of the VPC endpoint association, which indicates whether it's ready to filter network traffic, is provided in the corresponding VpcEndpointAssociationStatus. You can retrieve both the association and its status by calling DescribeVpcEndpointAssociation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointAssociationId` | string | no | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | The unique identifier of the VPC endpoint association. |
| `VpcEndpointAssociationArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |
| `FirewallArn` | string | yes | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of the firewall. |
| `VpcId` | string | yes | length 1..128; pattern `^vpc-[0-9a-f]+$` | The unique identifier of the VPC for the endpoint association. |
| `SubnetMapping` | [SubnetMapping](shapes-2.md#subnetmapping) | yes |  |  |
| `Description` | string | no | length 0..512; pattern `^.*$` | A description of the VPC endpoint association. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..200 | The key:value pairs to associate with the resource. |

### VpcEndpointAssociationMetadata

- Kind: structure
- High-level information about a VPC endpoint association, returned by `ListVpcEndpointAssociations`. You can use the information provided in the metadata to retrieve and manage a VPC endpoint association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointAssociationArn` | string | no | length 1..256; pattern `^arn:aws` | The Amazon Resource Name (ARN) of a VPC endpoint association. |

### VpcEndpointAssociationStatus

- Kind: structure
- Detailed information about the current status of a VpcEndpointAssociation. You can retrieve this by calling DescribeVpcEndpointAssociation and providing the VPC endpoint association ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FirewallStatusValue](shapes-1.md#firewallstatusvalue) | yes |  | The readiness of the configured firewall endpoint to handle network traffic. |
| `AssociationSyncState` | map<string, [AZSyncState](shapes-1.md#azsyncstate)> | no |  | The list of the Availability Zone sync states for all subnets that are defined by the firewall. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/network-firewall/service/2020-11-12/network-firewall-2020-11-12.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
