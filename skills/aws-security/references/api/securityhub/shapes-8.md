---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 8/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L23509-L23522 (shape `ConfigurationPolicyAssociation`, lines 23509-23522 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#ConfigurationPolicyAssociation": {
      "type": "structure",
      "members": {
        "Target": {
          "target": "com.amazonaws.securityhub#Target",
          "traits": {
            "smithy.api#documentation": "<p>\n            The target account, organizational unit, or the root.\n        </p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n            Provides details about the association between an Security Hub CSPM configuration and a target account, organizational unit, or\n            the root. An association can exist between a target and a configuration policy, or between a target and self-managed\n            behavior.\n        </p>"
      }
    },
```

## Options / Props

### Actor

- Kind: structure
- Information about the threat actor identified in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The ID of the threat actor. |
| `User` | [ActorUser](shapes-8.md#actoruser) | no |  | Contains information about the user credentials used by the threat actor. |
| `Session` | [ActorSession](shapes-1.md#actorsession) | no |  | Contains information about the user session where the activity initiated. |

### ActorUser

- Kind: structure
- Contains information about the credentials used by the threat actor identified in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the threat actor. |
| `Uid` | string | no | pattern `\S` | The unique identifier of the threat actor. |
| `Type` | string | no | pattern `\S` | The type of user. |
| `CredentialUid` | string | no | pattern `\S` | Unique identifier of the threat actor’s user credentials. |
| `Account` | [UserAccount](shapes-8.md#useraccount) | no |  | The account of the threat actor. |

### AutomationRulesFindingFilters

- Kind: structure
- The criteria that determine which findings a rule applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Resource Name (ARN) for a third-party product that generated a finding in Security Hub CSPM.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `AwsAccountId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Web Services account ID in which a finding was generated.<br>Array Members: Minimum number of 1 item. Maximum number of 100 items. |
| `Id` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The product-specific identifier for a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `GeneratorId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier for the solution-specific component that generated a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 100 items. |
| `Type` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | One or more finding types in the format of namespace/category/classifier that classify a finding. For a list of namespaces, classifiers, and categories, see [Types taxonomy for ASFF](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format-type-taxonomy.html) in the Security Hub CSPM User Guide.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `FirstObservedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the potential security issue captured by a finding was first observed by the security findings product.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps).<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `LastObservedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the security findings provider most recently observed a change in the resource that is involved in the finding.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps).<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `CreatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when this finding record was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps).<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `UpdatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the finding record was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps).<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `Confidence` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The likelihood that a finding accurately identifies the behavior or issue that it was intended to identify. `Confidence` is scored on a 0–100 basis using a ratio scale. A value of `0` means 0 percent confidence, and a value of `100` means 100 percent confidence. For example, a data exfiltration detection based on a statistical deviation of network traffic has low confidence because an actual exfiltration hasn't been verified. For more information, see [Confidence](https://docs.aws.amazon.com/securityhub/latest/userguide/asff-top-level-attributes.html#asff-confidence) in the Security Hub CSPM User Guide.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `Criticality` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The level of importance that is assigned to the resources that are associated with a finding. `Criticality` is scored on a 0–100 basis, using a ratio scale that supports only full integers. A score of `0` means that the underlying resources have no criticality, and a score of `100` is reserved for the most critical resources. For more information, see [Criticality](https://docs.aws.amazon.com/securityhub/latest/userguide/asff-top-level-attributes.html#asff-criticality) in the Security Hub CSPM User Guide.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `Title` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A finding's title.<br>Array Members: Minimum number of 1 item. Maximum number of 100 items. |
| `Description` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A finding's description.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `SourceUrl` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Provides a URL that links to a page about the current finding in the finding product.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ProductName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Provides the name of the product that generated the finding. For control-based findings, the product name is Security Hub CSPM.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `CompanyName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the company for the product that generated the finding. For control-based findings, the company is Amazon Web Services.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `SeverityLabel` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The severity value of the finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceType` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The type of resource that the finding pertains to.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier for the given resource type. For Amazon Web Services resources that are identified by Amazon Resource Names (ARNs), this is the ARN. For Amazon Web Services resources that lack ARNs, this is the identifier as defined by the Amazon Web Services service that created the resource. For non-Amazon Web Services resources, this is a unique identifier that is associated with the resource.<br>Array Members: Minimum number of 1 item. Maximum number of 100 items. |
| `ResourcePartition` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The partition in which the resource that the finding pertains to is located. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceRegion` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Web Services Region where the resource that a finding pertains to is located.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceTags` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | A list of Amazon Web Services tags associated with a resource at the time the finding was processed.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceDetailsOther` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | Custom fields and values about the resource that a finding pertains to.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ComplianceStatus` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The result of a security check. This field is only used for findings generated from controls.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ComplianceSecurityControlId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The security control ID for which a finding was generated. Security control IDs are the same across standards.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ComplianceAssociatedStandardsId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of a standard in which a control is enabled. This field consists of the resource portion of the Amazon Resource Name (ARN) returned for a standard in the [DescribeStandards](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_DescribeStandards.html) API response.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `VerificationState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Provides the veracity of a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `WorkflowStatus` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Provides information about the status of the investigation into a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `RecordState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Provides the current state of a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `RelatedFindingsProductArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The ARN for the product that generated a related finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `RelatedFindingsId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The product-generated identifier for a related finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `NoteText` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The text of a user-defined note that's added to a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `NoteUpdatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | The timestamp of when the note was updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps).<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `NoteUpdatedBy` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The principal that created a note.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `UserDefinedFields` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | A list of user-defined name and value string pairs added to a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceApplicationArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Resource Name (ARN) of the application that is related to a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceApplicationName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the application that is related to a finding.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `AwsAccountName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the Amazon Web Services account in which a finding was generated.<br>Array Members: Minimum number of 1 item. Maximum number of 20 items. |
| `ResourceProvider` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The cloud provider that the resource belongs to. Valid values are `AWS` and `Azure`. |
| `ResourceOwnerAccountId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of the account that owns the resource that the finding applies to, for example, Azure Subscription Id or Amazon Web Services Account Id |
| `ResourceOwnerOrgId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of the organization that owns the resource that the finding applies to, for example, Azure Tenant Id |

### AwsEc2VpcPeeringConnectionDetails

- Kind: structure
- Provides information about a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with which to create the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccepterVpcInfo` | [AwsEc2VpcPeeringConnectionVpcInfoDetails](shapes-8.md#awsec2vpcpeeringconnectionvpcinfodetails) | no |  | Information about the accepter VPC. |
| `ExpirationTime` | string | no | pattern `\S` | The time at which an unaccepted VPC peering connection will expire. |
| `RequesterVpcInfo` | [AwsEc2VpcPeeringConnectionVpcInfoDetails](shapes-8.md#awsec2vpcpeeringconnectionvpcinfodetails) | no |  | Information about the requester VPC. |
| `Status` | [AwsEc2VpcPeeringConnectionStatusDetails](shapes-2.md#awsec2vpcpeeringconnectionstatusdetails) | no |  | The status of the VPC peering connection. |
| `VpcPeeringConnectionId` | string | no | pattern `\S` | The ID of the VPC peering connection. |

### AwsEc2VpcPeeringConnectionVpcInfoDetails

- Kind: structure
- Describes a VPC in a VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no | pattern `\S` | The IPv4 CIDR block for the VPC. |
| `CidrBlockSet` | list<[VpcInfoCidrBlockSetDetails](shapes-8.md#vpcinfocidrblocksetdetails)> | no |  | Information about the IPv4 CIDR blocks for the VPC. |
| `Ipv6CidrBlockSet` | list<[VpcInfoIpv6CidrBlockSetDetails](shapes-8.md#vpcinfoipv6cidrblocksetdetails)> | no |  | The IPv6 CIDR block for the VPC. |
| `OwnerId` | string | no | pattern `\S` | The ID of the Amazon Web Services account that owns the VPC. |
| `PeeringOptions` | [VpcInfoPeeringOptionsDetails](shapes-8.md#vpcinfopeeringoptionsdetails) | no |  | Information about the VPC peering connection options for the accepter or requester VPC. |
| `Region` | string | no | pattern `\S` | The Amazon Web Services Region in which the VPC is located. |
| `VpcId` | string | no | pattern `\S` | The ID of the VPC. |

### AwsNetworkFirewallFirewallPolicyDetails

- Kind: structure
- Details about a firewall policy. A firewall policy defines the behavior of a network firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicy` | [FirewallPolicyDetails](shapes-8.md#firewallpolicydetails) | no |  | The firewall policy configuration. |
| `FirewallPolicyArn` | string | no | pattern `\S` | The ARN of the firewall policy. |
| `FirewallPolicyId` | string | no | pattern `\S` | The identifier of the firewall policy. |
| `FirewallPolicyName` | string | no | pattern `\S` | The name of the firewall policy. |
| `Description` | string | no | pattern `\S` | A description of the firewall policy. |

### AwsNetworkFirewallRuleGroupDetails

- Kind: structure
- Details about an Network Firewall rule group. Rule groups are used to inspect and control network traffic. Stateless rule groups apply to individual packets. Stateful rule groups apply to packets in the context of their traffic flow.<br>Rule groups are referenced in firewall policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Capacity` | integer | no |  | The maximum number of operating resources that this rule group can use. |
| `Description` | string | no | pattern `\S` | A description of the rule group. |
| `RuleGroup` | [RuleGroupDetails](shapes-8.md#rulegroupdetails) | no |  | Details about the rule group. |
| `RuleGroupArn` | string | no | pattern `\S` | The ARN of the rule group. |
| `RuleGroupId` | string | no | pattern `\S` | The identifier of the rule group. |
| `RuleGroupName` | string | no | pattern `\S` | The descriptive name of the rule group. |
| `Type` | string | no | pattern `\S` | The type of rule group. A rule group can be stateful or stateless. |

### AwsSecurityFindingFilters

- Kind: structure
- A collection of filters that are applied to all active findings aggregated by Security Hub CSPM.<br>You can filter by up to ten finding attributes. For each attribute, you can provide up to 20 filter values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The ARN generated by Security Hub CSPM that uniquely identifies a third-party company (security findings provider) after this provider's product (solution that generates findings) is registered with Security Hub CSPM. |
| `AwsAccountId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Web Services account ID in which a finding is generated. |
| `Id` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The security findings provider-specific identifier for a finding. |
| `GeneratorId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier for the solution-specific component (a discrete unit of logic) that generated a finding. In various security findings providers' solutions, this generator can be called a rule, a check, a detector, a plugin, etc. |
| `Region` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Region from which the finding was generated. |
| `Type` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A finding type in the format of `namespace/category/classifier` that classifies a finding. |
| `FirstObservedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the security findings provider first observed the potential security issue that a finding captured.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastObservedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the security findings provider most recently observed a change in the resource that is involved in the finding.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the security findings provider created the potential security issue that a finding reflects.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that indicates when the security findings provider last updated the finding record.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `SeverityProduct` | list<[NumberFilter](shapes-6.md#numberfilter)> | no | deprecated: This filter is deprecated. Instead, use FindingProviderSeverityOriginal. | The native severity as defined by the security findings provider's solution that generated the finding. |
| `SeverityNormalized` | list<[NumberFilter](shapes-6.md#numberfilter)> | no | deprecated: This filter is deprecated. Instead, use SeverityLabel or FindingProviderFieldsSeverityLabel. | The normalized severity of a finding. |
| `SeverityLabel` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The label of a finding's severity. |
| `Confidence` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | A finding's confidence. Confidence is defined as the likelihood that a finding accurately identifies the behavior or issue that it was intended to identify.<br>Confidence is scored on a 0-100 basis using a ratio scale, where 0 means zero percent confidence and 100 means 100 percent confidence. |
| `Criticality` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The level of importance assigned to the resources associated with the finding.<br>A score of 0 means that the underlying resources have no criticality, and a score of 100 is reserved for the most critical resources. |
| `Title` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A finding's title. |
| `Description` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A finding's description. |
| `RecommendationText` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The recommendation of what to do about the issue described in a finding. |
| `SourceUrl` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | A URL that links to a page about the current finding in the security findings provider's solution. |
| `ProductFields` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | A data type where security findings providers can include additional solution-specific details that aren't part of the defined `AwsSecurityFinding` format. |
| `ProductName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the solution (product) that generates findings. |
| `CompanyName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the findings provider (company) that owns the solution (product) that generates findings. |
| `UserDefinedFields` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | A list of name/value string pairs associated with the finding. These are custom, user-defined fields added to a finding. |
| `MalwareName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the malware that was observed. |
| `MalwareType` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The type of the malware that was observed. |
| `MalwarePath` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The filesystem path of the malware that was observed. |
| `MalwareState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The state of the malware that was observed. |
| `NetworkDirection` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Indicates the direction of network traffic associated with a finding. |
| `NetworkProtocol` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The protocol of network-related information about a finding. |
| `NetworkSourceIpV4` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The source IPv4 address of network-related information about a finding. |
| `NetworkSourceIpV6` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The source IPv6 address of network-related information about a finding. |
| `NetworkSourcePort` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The source port of network-related information about a finding. |
| `NetworkSourceDomain` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The source domain of network-related information about a finding. |
| `NetworkSourceMac` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The source media access control (MAC) address of network-related information about a finding. |
| `NetworkDestinationIpV4` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The destination IPv4 address of network-related information about a finding. |
| `NetworkDestinationIpV6` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The destination IPv6 address of network-related information about a finding. |
| `NetworkDestinationPort` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The destination port of network-related information about a finding. |
| `NetworkDestinationDomain` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The destination domain of network-related information about a finding. |
| `ProcessName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the process. |
| `ProcessPath` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The path to the process executable. |
| `ProcessPid` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The process ID. |
| `ProcessParentPid` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The parent process ID. This field accepts positive integers between `O` and `2147483647`. |
| `ProcessLaunchedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that identifies when the process was launched.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ProcessTerminatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that identifies when the process was terminated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ThreatIntelIndicatorType` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The type of a threat intelligence indicator. |
| `ThreatIntelIndicatorValue` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The value of a threat intelligence indicator. |
| `ThreatIntelIndicatorCategory` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The category of a threat intelligence indicator. |
| `ThreatIntelIndicatorLastObservedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that identifies the last observation of a threat intelligence indicator.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ThreatIntelIndicatorSource` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The source of the threat intelligence. |
| `ThreatIntelIndicatorSourceUrl` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The URL for more details from the source of the threat intelligence. |
| `ResourceType` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Specifies the type of the resource that details are provided for. |
| `ResourceId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The canonical identifier for the given resource type. |
| `ResourcePartition` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The canonical Amazon Web Services partition name that the Region is assigned to. |
| `ResourceRegion` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The canonical Amazon Web Services external Region name where this resource is located. |
| `ResourceTags` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | A list of Amazon Web Services tags associated with a resource at the time the finding was processed. |
| `ResourceAwsEc2InstanceType` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The instance type of the instance. |
| `ResourceAwsEc2InstanceImageId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The Amazon Machine Image (AMI) ID of the instance. |
| `ResourceAwsEc2InstanceIpV4Addresses` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The IPv4 addresses associated with the instance. |
| `ResourceAwsEc2InstanceIpV6Addresses` | list<[IpFilter](shapes-6.md#ipfilter)> | no |  | The IPv6 addresses associated with the instance. |
| `ResourceAwsEc2InstanceKeyName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The key name associated with the instance. |
| `ResourceAwsEc2InstanceIamInstanceProfileArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The IAM profile ARN of the instance. |
| `ResourceAwsEc2InstanceVpcId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier of the VPC that the instance was launched in. |
| `ResourceAwsEc2InstanceSubnetId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier of the subnet that the instance was launched in. |
| `ResourceAwsEc2InstanceLaunchedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | The date and time the instance was launched. |
| `ResourceAwsS3BucketOwnerId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The canonical user ID of the owner of the S3 bucket. |
| `ResourceAwsS3BucketOwnerName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The display name of the owner of the S3 bucket. |
| `ResourceAwsIamAccessKeyUserName` | list<[StringFilter](shapes-8.md#stringfilter)> | no | deprecated: This filter is deprecated. Instead, use ResourceAwsIamAccessKeyPrincipalName. | The user associated with the IAM access key related to a finding. |
| `ResourceAwsIamAccessKeyPrincipalName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the principal that is associated with an IAM access key. |
| `ResourceAwsIamAccessKeyStatus` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The status of the IAM access key related to a finding. |
| `ResourceAwsIamAccessKeyCreatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | The creation date/time of the IAM access key related to a finding. |
| `ResourceAwsIamUserUserName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of an IAM user. |
| `ResourceContainerName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the container related to a finding. |
| `ResourceContainerImageId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The identifier of the image related to a finding. |
| `ResourceContainerImageName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the image related to a finding. |
| `ResourceContainerLaunchedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | A timestamp that identifies when the container was started.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ResourceDetailsOther` | list<[MapFilter](shapes-6.md#mapfilter)> | no |  | The details of a resource that doesn't have a specific subfield for the resource type defined. |
| `ComplianceStatus` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Exclusive to findings that are generated as the result of a check run against a specific rule in a supported standard, such as CIS Amazon Web Services Foundations. Contains security standard-related finding details. |
| `VerificationState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The veracity of a finding. |
| `WorkflowState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The workflow state of a finding.<br>Note that this field is deprecated. To search for a finding based on its workflow status, use `WorkflowStatus`. |
| `WorkflowStatus` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The status of the investigation into a finding. Allowed values are the following.<br>- `NEW` - The initial state of a finding, before it is reviewed.<br>Security Hub CSPM also resets the workflow status from `NOTIFIED` or `RESOLVED` to `NEW` in the following cases:<br>- `RecordState` changes from `ARCHIVED` to `ACTIVE`.<br>- `Compliance.Status` changes from `PASSED` to either `WARNING`, `FAILED`, or `NOT_AVAILABLE`.<br>- `NOTIFIED` - Indicates that the resource owner has been notified about the security issue. Used when the initial reviewer is not the resource owner, and needs intervention from the resource owner.<br>If one of the following occurs, the workflow status is changed automatically from `NOTIFIED` to `NEW`:<br>- `RecordState` changes from `ARCHIVED` to `ACTIVE`.<br>- `Compliance.Status` changes from `PASSED` to `FAILED`, `WARNING`, or `NOT_AVAILABLE`.<br>- `SUPPRESSED` - Indicates that you reviewed the finding and don't believe that any action is needed.<br>The workflow status of a `SUPPRESSED` finding does not change if `RecordState` changes from `ARCHIVED` to `ACTIVE`.<br>- `RESOLVED` - The finding was reviewed and remediated and is now considered resolved.<br>The finding remains `RESOLVED` unless one of the following occurs:<br>- `RecordState` changes from `ARCHIVED` to `ACTIVE`.<br>- `Compliance.Status` changes from `PASSED` to `FAILED`, `WARNING`, or `NOT_AVAILABLE`.<br>In those cases, the workflow status is automatically reset to `NEW`.<br>For findings from controls, if `Compliance.Status` is `PASSED`, then Security Hub CSPM automatically sets the workflow status to `RESOLVED`. |
| `RecordState` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The updated record state for the finding. |
| `RelatedFindingsProductArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The ARN of the solution that generated a related finding. |
| `RelatedFindingsId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The solution-generated identifier for a related finding. |
| `NoteText` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The text of a note. |
| `NoteUpdatedAt` | list<[DateFilter](shapes-5.md#datefilter)> | no |  | The timestamp of when the note was updated. |
| `NoteUpdatedBy` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The principal that created a note. |
| `Keyword` | list<[KeywordFilter](shapes-6.md#keywordfilter)> | no | deprecated: The Keyword property is deprecated. | A keyword for a finding. |
| `FindingProviderFieldsConfidence` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The finding provider value for the finding confidence. Confidence is defined as the likelihood that a finding accurately identifies the behavior or issue that it was intended to identify.<br>Confidence is scored on a 0-100 basis using a ratio scale, where 0 means zero percent confidence and 100 means 100 percent confidence. |
| `FindingProviderFieldsCriticality` | list<[NumberFilter](shapes-6.md#numberfilter)> | no |  | The finding provider value for the level of importance assigned to the resources associated with the findings.<br>A score of 0 means that the underlying resources have no criticality, and a score of 100 is reserved for the most critical resources. |
| `FindingProviderFieldsRelatedFindingsId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The finding identifier of a related finding that is identified by the finding provider. |
| `FindingProviderFieldsRelatedFindingsProductArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The ARN of the solution that generated a related finding that is identified by the finding provider. |
| `FindingProviderFieldsSeverityLabel` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The finding provider value for the severity label. |
| `FindingProviderFieldsSeverityOriginal` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The finding provider's original value for the severity. |
| `FindingProviderFieldsTypes` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | One or more finding types that the finding provider assigned to the finding. Uses the format of `namespace/category/classifier` that classify a finding.<br>Valid namespace values are: Software and Configuration Checks \| TTPs \| Effects \| Unusual Behaviors \| Sensitive Data Identifications |
| `Sample` | list<[BooleanFilter](shapes-5.md#booleanfilter)> | no |  | Indicates whether or not sample findings are included in the filter results. |
| `ComplianceSecurityControlId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of a control across standards. Values for this field typically consist of an Amazon Web Services service and a number, such as APIGateway.5. |
| `ComplianceAssociatedStandardsId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of a standard in which a control is enabled. This field consists of the resource portion of the Amazon Resource Name (ARN) returned for a standard in the [DescribeStandards](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_DescribeStandards.html) API response. |
| `VulnerabilitiesExploitAvailable` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Indicates whether a software vulnerability in your environment has a known exploit. You can filter findings by this field only if you use Security Hub CSPM and Amazon Inspector. |
| `VulnerabilitiesFixAvailable` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | Indicates whether a vulnerability is fixed in a newer version of the affected software packages. You can filter findings by this field only if you use Security Hub CSPM and Amazon Inspector. |
| `ComplianceSecurityControlParametersName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of a security control parameter. |
| `ComplianceSecurityControlParametersValue` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The current value of a security control parameter. |
| `AwsAccountName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the Amazon Web Services account in which a finding is generated. |
| `ResourceApplicationName` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The name of the application that is related to a finding. |
| `ResourceApplicationArn` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The ARN of the application that is related to a finding. |
| `ResourceOwnerAccountId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of the account that owns the resource that the finding applies to, for example, Azure Subscription Id or Amazon Web Services Account Id |
| `ResourceOwnerOrgId` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The unique identifier of the organization that owns the resource that the finding applies to, for example, Azure Tenant Id |
| `ResourceProvider` | list<[StringFilter](shapes-8.md#stringfilter)> | no |  | The cloud provider that the resource belongs to. Valid values are `AWS` and `Azure`. |

### AwsWafWebAclDetails

- Kind: structure
- Provides information about an WAF web access control list (web ACL).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | A friendly name or description of the web ACL. You can't change the name of a web ACL after you create it. |
| `DefaultAction` | string | no | pattern `\S` | The action to perform if none of the rules contained in the web ACL match. |
| `Rules` | list<[AwsWafWebAclRule](shapes-8.md#awswafwebaclrule)> | no |  | An array that contains the action for each rule in a web ACL, the priority of the rule, and the ID of the rule. |
| `WebAclId` | string | no | pattern `\S` | A unique identifier for a web ACL. |

### AwsWafWebAclRule

- Kind: structure
- Details for a rule in an WAF web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [WafAction](shapes-8.md#wafaction) | no |  | Specifies the action that CloudFront or WAF takes when a web request matches the conditions in the rule. |
| `ExcludedRules` | list<[WafExcludedRule](shapes-8.md#wafexcludedrule)> | no |  | Rules to exclude from a rule group. |
| `OverrideAction` | [WafOverrideAction](shapes-8.md#wafoverrideaction) | no |  | Use the `OverrideAction` to test your `RuleGroup`.<br>Any rule in a `RuleGroup` can potentially block a request. If you set the `OverrideAction` to `None`, the `RuleGroup` blocks a request if any individual rule in the `RuleGroup` matches the request and is configured to block that request.<br>However, if you first want to test the `RuleGroup`, set the `OverrideAction` to `Count`. The `RuleGroup` then overrides any block action specified by individual rules contained within the group. Instead of blocking matching requests, those requests are counted.<br>`ActivatedRule`\|`OverrideAction` applies only when updating or adding a `RuleGroup` to a web ACL. In this case you don't use `ActivatedRule` `Action`. For all other update requests, `ActivatedRule` `Action` is used instead of `ActivatedRule` `OverrideAction`. |
| `Priority` | integer | no |  | Specifies the order in which the rules in a web ACL are evaluated. Rules with a lower value for `Priority` are evaluated before rules with a higher value. The value must be a unique integer. If you add multiple rules to a web ACL, the values don't need to be consecutive. |
| `RuleId` | string | no | pattern `\S` | The identifier for a rule. |
| `Type` | string | no | pattern `\S` | The rule type.<br>Valid values: `REGULAR` \| `RATE_BASED` \| `GROUP`<br>The default is `REGULAR`. |

### Compliance

- Kind: structure
- This object typically provides details about a control finding, such as applicable standards and the status of control checks. While finding providers can add custom content in `Compliance` object fields, they are typically used to review details of Security Hub CSPM control findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ComplianceStatus](shapes-5.md#compliancestatus) | no |  | Typically summarizes the result of a control check.<br>For Security Hub CSPM controls, valid values for `Status` are as follows.<br>- `PASSED` - Standards check passed for all evaluated resources.<br>- `WARNING` - Some information is missing or this check is not supported for your configuration.<br>- `FAILED` - Standards check failed for at least one evaluated resource.<br>- `NOT_AVAILABLE` - Check could not be performed due to a service outage, API error, or because the result of the Config evaluation was `NOT_APPLICABLE`. If the Config evaluation result was `NOT_APPLICABLE` for a Security Hub CSPM control, Security Hub CSPM automatically archives the finding after 3 days. |
| `RelatedRequirements` | list<string> | no |  | Typically provides the industry or regulatory framework requirements that are related to a control. The check for that control is aligned with these requirements.<br>Array Members: Maximum number of 32 items. |
| `StatusReasons` | list<[StatusReason](shapes-8.md#statusreason)> | no |  | Typically used to provide a list of reasons for the value of `Status`. |
| `SecurityControlId` | string | no | pattern `\S` | Typically provides the unique identifier of a control across standards. For Security Hub CSPM controls, this field consists of an Amazon Web Services service and a unique number, such as `APIGateway.5`. |
| `AssociatedStandards` | list<[AssociatedStandard](shapes-1.md#associatedstandard)> | no |  | Typically provides an array of enabled security standards in which a security control is currently enabled. |
| `SecurityControlParameters` | list<[SecurityControlParameter](shapes-7.md#securitycontrolparameter)> | no |  | Typically an object that includes security control parameter names and values. |

### CompositeFilter

- Kind: structure
- Enables the creation of filtering criteria for security findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[OcsfStringFilter](shapes-8.md#ocsfstringfilter)> | no |  | Enables filtering based on string field values. |
| `DateFilters` | list<[OcsfDateFilter](shapes-6.md#ocsfdatefilter)> | no |  | Enables filtering based on date and timestamp fields. |
| `BooleanFilters` | list<[OcsfBooleanFilter](shapes-6.md#ocsfbooleanfilter)> | no |  | Enables filtering based on boolean field values. |
| `NumberFilters` | list<[OcsfNumberFilter](shapes-6.md#ocsfnumberfilter)> | no |  | Enables filtering based on numerical field values. |
| `MapFilters` | list<[OcsfMapFilter](shapes-6.md#ocsfmapfilter)> | no |  | Enables filtering based on map field values. |
| `IpFilters` | list<[OcsfIpFilter](shapes-6.md#ocsfipfilter)> | no |  | A list of IP address filters that allowing you to filter findings based on IP address properties. |
| `NestedCompositeFilters` | list<[CompositeFilter](shapes-8.md#compositefilter)> | no |  | Provides an additional level of filtering, creating a three-layer nested structure. The first layer is a `CompositeFilters` array with a `CompositeOperator` (`AND`/`OR`). The second layer is a `CompositeFilter` object that contains direct filters and `NestedCompositeFilters`. The third layer is `NestedCompositeFilters`, which contains additional filter conditions. |
| `Operator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator used to combine multiple filter conditions. |

### ConfigurationOptions

- Kind: union
- The options for customizing a security control parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Integer` | [IntegerConfigurationOptions](shapes-6.md#integerconfigurationoptions) | no |  | The options for customizing a security control parameter that is an integer. |
| `IntegerList` | [IntegerListConfigurationOptions](shapes-6.md#integerlistconfigurationoptions) | no |  | The options for customizing a security control parameter that is a list of integers. |
| `Double` | [DoubleConfigurationOptions](shapes-5.md#doubleconfigurationoptions) | no |  | The options for customizing a security control parameter that is a double. |
| `String` | [StringConfigurationOptions](shapes-8.md#stringconfigurationoptions) | no |  | The options for customizing a security control parameter that is a string data type. |
| `StringList` | [StringListConfigurationOptions](shapes-8.md#stringlistconfigurationoptions) | no |  | The options for customizing a security control parameter that is a list of strings. |
| `Boolean` | [BooleanConfigurationOptions](shapes-5.md#booleanconfigurationoptions) | no |  | The options for customizing a security control parameter that is a boolean. For a boolean parameter, the options are `true` and `false`. |
| `Enum` | [EnumConfigurationOptions](shapes-5.md#enumconfigurationoptions) | no |  | The options for customizing a security control parameter that is an enum. |
| `EnumList` | [EnumListConfigurationOptions](shapes-5.md#enumlistconfigurationoptions) | no |  | The options for customizing a security control parameter that is a list of enums. |

### ConfigurationPolicyAssociation

- Kind: structure
- Provides details about the association between an Security Hub CSPM configuration and a target account, organizational unit, or the root. An association can exist between a target and a configuration policy, or between a target and self-managed behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [Target](shapes-8.md#target) | no |  | The target account, organizational unit, or the root. |

### ConfigurationPolicyAssociationSummary

- Kind: structure
- An object that contains the details of a configuration policy association that’s returned in a `ListConfigurationPolicyAssociations` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyId` | string | no | pattern `\S` | The universally unique identifier (UUID) of the configuration policy. |
| `TargetId` | string | no | pattern `\S` | The identifier of the target account, organizational unit, or the root. |
| `TargetType` | [TargetType](shapes-8.md#targettype) | no |  | Specifies whether the target is an Amazon Web Services account, organizational unit, or the root. |
| `AssociationType` | [AssociationType](shapes-1.md#associationtype) | no |  | Indicates whether the association between the specified target and the configuration was directly applied by the Security Hub CSPM delegated administrator or inherited from a parent. |
| `UpdatedAt` | timestamp | no |  | The date and time, in UTC and ISO 8601 format, that the configuration policy association was last updated. |
| `AssociationStatus` | [ConfigurationPolicyAssociationStatus](shapes-5.md#configurationpolicyassociationstatus) | no |  | The current status of the association between the specified target and the configuration. Possible values are:<br>- `PENDING` - The association is in progress.<br>- `SUCCESS` - The association succeeded.<br>- `FAILED` - The association failed. For details, see `AssociationStatusMessage`.<br>- `DISABLED` - Central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |
| `AssociationStatusMessage` | string | no | pattern `\S` | The explanation for a `FAILED` value for `AssociationStatus`. |

### ContainerDetails

- Kind: structure
- Container details related to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerRuntime` | string | no | pattern `\S` | The runtime of the container. |
| `Name` | string | no | pattern `\S` | The name of the container related to a finding. |
| `ImageId` | string | no | pattern `\S` | The identifier of the container image related to a finding. |
| `ImageName` | string | no | pattern `\S` | The name of the container image related to a finding. |
| `LaunchedAt` | string | no | pattern `\S` | Indicates when the container started.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `VolumeMounts` | list<[VolumeMount](shapes-8.md#volumemount)> | no |  | Provides information about the mounting of a volume in a container. |
| `Privileged` | boolean | no |  | When this parameter is `true`, the container is given elevated privileges on the host container instance (similar to the root user). |

### Criteria

- Kind: union
- Defines the parameters and conditions used to evaluate and filter security findings or resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OcsfFindingCriteria` | [OcsfFindingFilters](shapes-8.md#ocsffindingfilters) | no |  | The filtering conditions that align with OCSF standards. |
| `ResourceCriteria` | [ResourcesFilters](shapes-8.md#resourcesfilters) | no |  | The filtering conditions for resources. |

### Detection

- Kind: structure
- A top-level object field that provides details about an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sequence` | [Sequence](shapes-8.md#sequence) | no |  | Provides details about an attack sequence. |

### ExportOutput

- Kind: union
- Specifies what data to export and how to format it. This is a union: you must specify exactly one member. Currently, the only supported member is `Findings`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Findings` | [FindingsOutput](shapes-8.md#findingsoutput) | no |  | Configures an export of Security Hub findings, including the output format and any filters or selected fields. |

### FindingsOutput

- Kind: structure
- The configuration for a findings export: the output format, an optional set of filters, and the fields to include.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [FindingsExportFormat](shapes-5.md#findingsexportformat) | yes |  | The output format of the export. `CSV` produces comma-separated rows that are suitable for spreadsheets and analysis tools. `OCSF_JSON` produces newline-delimited JSON records in the Open Cybersecurity Schema Framework (OCSF) format used elsewhere in Security Hub. |
| `Filters` | [OcsfFindingFilters](shapes-8.md#ocsffindingfilters) | no |  | An optional set of OCSF finding filters that restrict which findings are exported. The filter structure is the same as the one used by `GetFindingsV2`. If you omit this member, Security Hub exports all findings available to the caller. When echoed by `GetExportJobV2`, relative date ranges are returned unresolved. |
| `SelectedFields` | list<[FindingsSelectableField](shapes-5.md#findingsselectablefield)> | no | length 1..50 | The OCSF finding fields to include in the export, specified as OCSF field paths (for example, `finding_info.title` or `severity`). You can specify from 1 to 50 fields.<br>Whether this parameter is required depends on the value of `Format`:<br>- `CSV` – Required. The field paths that you specify become the columns of the output, in the order that you provide them. If you omit this parameter, the request returns a `ValidationException`.<br>- `OCSF_JSON` – Not supported. This format includes each finding in full, so field selection doesn't apply. If you specify this parameter, the request returns a `ValidationException`. |

### FindingsTrendsCompositeFilter

- Kind: structure
- A filter structure that contains a logical combination of string filters and nested composite filters for findings trend data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[FindingsTrendsStringFilter](shapes-8.md#findingstrendsstringfilter)> | no |  | A list of string filters that apply to findings trend data fields. |
| `NestedCompositeFilters` | list<[FindingsTrendsCompositeFilter](shapes-8.md#findingstrendscompositefilter)> | no |  | A list of nested composite filters that you can use to create complex filter conditions for findings trend data. |
| `Operator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator (AND, OR) to apply between the string filters and nested composite filters. |

### FindingsTrendsFilters

- Kind: structure
- The structure that defines filters to apply to findings trend data queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[FindingsTrendsCompositeFilter](shapes-8.md#findingstrendscompositefilter)> | no |  | A list of composite filters to apply to the findings trend data. |
| `CompositeOperator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator (AND, OR) to apply between multiple composite filters. |

### FindingsTrendsStringFilter

- Kind: structure
- A filter for string-based fields in findings trend data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [FindingsTrendsStringField](shapes-5.md#findingstrendsstringfield) | no |  | The name of the findings field to filter on. You can specify one of the following fields.<br>- `account_id` – The Amazon Web Services account ID associated with the finding.<br>- `region` – The Amazon Web Services Region associated with the finding.<br>- `finding_types` – The finding types associated with the finding.<br>- `finding_status` – The status of the finding.<br>- `finding_cve_ids` – The Common Vulnerabilities and Exposures (CVE) identifiers associated with the finding.<br>- `finding_compliance_status` – The compliance status of the finding.<br>- `finding_control_id` – The identifier of the security control associated with the finding.<br>- `finding_class_name` – The finding class, such as `Compliance Finding`.<br>- `finding_provider` – The name of the product that generated the finding.<br>- `finding_activity_name` – The activity name associated with the finding.<br>- `resource_cloud_providers` – The cloud providers of the resources that the finding is associated with. Valid values are `AWS` and `Azure`.<br>- `resource_regions` – The Regions of the associated resources. For an Amazon Web Services resource, this is the Amazon Web Services Region. For an Azure resource, this is the Azure Region, such as `eastus`.<br>- `resource_owner_ids` – The identifiers of the accounts that own the associated resources. For an Amazon Web Services resource, this is the Amazon Web Services account ID. For an Azure resource, this is the Azure subscription ID.<br>- `resource_owner_organization_ids` – The identifiers of the organizations that own the associated resources. For an Amazon Web Services resource, this is the Amazon Web Services organization ID. For an Azure resource, this is the Azure tenant ID. |
| `Filter` | [StringFilter](shapes-8.md#stringfilter) | no |  |  |

### FirewallPolicyDetails

- Kind: structure
- Defines the behavior of the firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatefulRuleGroupReferences` | list<[FirewallPolicyStatefulRuleGroupReferencesDetails](shapes-5.md#firewallpolicystatefulrulegroupreferencesdetails)> | no |  | The stateful rule groups that are used in the firewall policy. |
| `StatelessCustomActions` | list<[FirewallPolicyStatelessCustomActionsDetails](shapes-8.md#firewallpolicystatelesscustomactionsdetails)> | no |  | The custom action definitions that are available to use in the firewall policy's `StatelessDefaultActions` setting. |
| `StatelessDefaultActions` | list<string> | no |  | The actions to take on a packet if it doesn't match any of the stateless rules in the policy.<br>You must specify a standard action (`aws:pass`, `aws:drop`, `aws:forward_to_sfe`), and can optionally include a custom action from `StatelessCustomActions`. |
| `StatelessFragmentDefaultActions` | list<string> | no |  | The actions to take on a fragmented UDP packet if it doesn't match any of the stateless rules in the policy.<br>You must specify a standard action (`aws:pass`, `aws:drop`, `aws:forward_to_sfe`), and can optionally include a custom action from `StatelessCustomActions`. |
| `StatelessRuleGroupReferences` | list<[FirewallPolicyStatelessRuleGroupReferencesDetails](shapes-5.md#firewallpolicystatelessrulegroupreferencesdetails)> | no |  | The stateless rule groups that are used in the firewall policy. |

### FirewallPolicyStatelessCustomActionsDetails

- Kind: structure
- A custom action that can be used for stateless packet handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionDefinition` | [StatelessCustomActionDefinition](shapes-8.md#statelesscustomactiondefinition) | no |  | The definition of the custom action. |
| `ActionName` | string | no | pattern `\S` | The name of the custom action. |

### GroupByRule

- Kind: structure
- Defines the how the finding attribute should be grouped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [OcsfFindingFilters](shapes-8.md#ocsffindingfilters) | no |  | The criteria used to select which security findings should be included in the grouping operation. |
| `GroupByField` | [GroupByField](shapes-6.md#groupbyfield) | yes |  | The attribute by which filtered findings should be grouped. |

### Insight

- Kind: structure
- Contains information about a Security Hub CSPM insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightArn` | string | yes | pattern `\S` | The ARN of a Security Hub CSPM insight. |
| `Name` | string | yes | pattern `\S` | The name of a Security Hub CSPM insight. |
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | yes |  | One or more attributes used to filter the findings included in the insight. You can filter by up to ten finding attributes. For each attribute, you can provide up to 20 filter values. The insight only includes findings that match the criteria defined in the filters. |
| `GroupByAttribute` | string | yes | pattern `\S` | The grouping attribute for the insight's findings. Indicates how to group the matching findings, and identifies the type of item that the insight applies to. For example, if an insight is grouped by resource identifier, then the insight produces a list of resource identifiers. |

### OcsfFindingFilters

- Kind: structure
- Specifies the filtering criteria for security findings using OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[CompositeFilter](shapes-8.md#compositefilter)> | no |  | Enables the creation of complex filtering conditions by combining filter criteria. |
| `CompositeOperator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operators used to combine the filtering on multiple `CompositeFilters`. |

### OcsfStringFilter

- Kind: structure
- Enables filtering of security findings based on string field values in OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfStringField](shapes-6.md#ocsfstringfield) | no |  | The name of the field. |
| `Filter` | [StringFilter](shapes-8.md#stringfilter) | no |  |  |

### ParameterDefinition

- Kind: structure
- An object that describes a security control parameter and the options for customizing it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes | pattern `\S` | Description of a control parameter. |
| `ConfigurationOptions` | [ConfigurationOptions](shapes-8.md#configurationoptions) | yes |  | The options for customizing a control parameter. Customization options vary based on the data type of the parameter. |

### RecommendationStep

- Kind: union
- Contains information about a recommended step to remediate a Security Hub finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnusedPermissions` | [UnusedPermissionsRecommendationStep](shapes-8.md#unusedpermissionsrecommendationstep) | no |  | A recommended step to remediate an unused permissions finding. |

### ResourceGroupByRule

- Kind: structure
- Defines the configuration for organizing and categorizing Amazon Web Services resources based on associated security findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupByField` | [ResourceGroupByField](shapes-7.md#resourcegroupbyfield) | yes |  | Specifies the attribute that resources should be grouped by. |
| `Filters` | [ResourcesFilters](shapes-8.md#resourcesfilters) | no |  | The criteria used to select resources and associated security findings. |

### ResourcesCompositeFilter

- Kind: structure
- Enables the creation of criteria for Amazon Web Services resources in Security Hub CSPM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[ResourcesStringFilter](shapes-8.md#resourcesstringfilter)> | no |  | Enables filtering based on string field values. |
| `DateFilters` | list<[ResourcesDateFilter](shapes-7.md#resourcesdatefilter)> | no |  | Enables filtering based on date and timestamp field values. |
| `NumberFilters` | list<[ResourcesNumberFilter](shapes-7.md#resourcesnumberfilter)> | no |  | Enables filtering based on numerical field values. |
| `MapFilters` | list<[ResourcesMapFilter](shapes-7.md#resourcesmapfilter)> | no |  | Enables filtering based on map-based field values. |
| `NestedCompositeFilters` | list<[ResourcesCompositeFilter](shapes-8.md#resourcescompositefilter)> | no |  | Provides an additional level of filtering, creating a three-layer nested structure. The first layer is a `CompositeFilters` array with a `CompositeOperator` (`AND`/`OR`). The second layer is a `CompositeFilter` object that contains direct filters and `NestedCompositeFilters`. The third layer is `NestedCompositeFilters`, which contains additional filter conditions. |
| `Operator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator used to combine multiple filter conditions. |

### ResourcesFilters

- Kind: structure
- Enables filtering of Amazon Web Services resources based on data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[ResourcesCompositeFilter](shapes-8.md#resourcescompositefilter)> | no |  | A collection of complex filtering conditions that can be applied to Amazon Web Services resources. |
| `CompositeOperator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator used to combine multiple filter conditions in the structure. |

### ResourcesStringFilter

- Kind: structure
- Enables filtering of Amazon Web Services resources based on string field values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [ResourcesStringField](shapes-7.md#resourcesstringfield) | no |  | The name of the field. |
| `Filter` | [StringFilter](shapes-8.md#stringfilter) | no |  |  |

### ResourcesTrendsCompositeFilter

- Kind: structure
- A filter structure that contains a logical combination of string filters and nested composite filters for resources trend data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[ResourcesTrendsStringFilter](shapes-8.md#resourcestrendsstringfilter)> | no |  | A list of string filters that apply to resources trend data fields. |
| `NestedCompositeFilters` | list<[ResourcesTrendsCompositeFilter](shapes-8.md#resourcestrendscompositefilter)> | no |  | A list of nested composite filters that you can use to create complex filter conditions for resources trend data. |
| `Operator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator (AND, OR) to apply between the string filters and nested composite filters. |

### ResourcesTrendsFilters

- Kind: structure
- The structure that defines filters to apply to resources trend data queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[ResourcesTrendsCompositeFilter](shapes-8.md#resourcestrendscompositefilter)> | no |  | A list of composite filters to apply to the resources trend data. |
| `CompositeOperator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator (AND, OR) to apply between multiple composite filters. |

### ResourcesTrendsStringFilter

- Kind: structure
- A filter for string-based fields in resources trend data, such as resource type or account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [ResourcesTrendsStringField](shapes-7.md#resourcestrendsstringfield) | no |  | The name of the resources field to filter on. You can specify one of the following fields.<br>- `account_id` – The Amazon Web Services account ID that owns the resource.<br>- `region` – The Amazon Web Services Region of the resource.<br>- `resource_type` – The type of the resource.<br>- `resource_category` – The category of the resource.<br>- `resource_cloud_provider` – The cloud provider of the resource. Valid values are `AWS` and `Azure`.<br>- `resource_region` – The Region of the resource. For an Amazon Web Services resource, this is the Amazon Web Services Region. For an Azure resource, this is the Azure Region, such as `eastus`.<br>- `resource_owner_id` – The identifier of the account that owns the resource. For an Amazon Web Services resource, this is the Amazon Web Services account ID. For an Azure resource, this is the Azure subscription ID.<br>- `resource_owner_organization_id` – The identifier of the organization that owns the resource. For an Amazon Web Services resource, this is the Amazon Web Services organization ID. For an Azure resource, this is the Azure tenant ID. |
| `Filter` | [StringFilter](shapes-8.md#stringfilter) | no |  |  |

### RuleGroupDetails

- Kind: structure
- Details about the rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleVariables` | [RuleGroupVariables](shapes-7.md#rulegroupvariables) | no |  | Additional settings to use in the specified rules. |
| `RulesSource` | [RuleGroupSource](shapes-8.md#rulegroupsource) | no |  | The rules and actions for the rule group.<br>For stateful rule groups, can contain `RulesString`, `RulesSourceList`, or `StatefulRules`.<br>For stateless rule groups, contains `StatelessRulesAndCustomActions`. |

### RuleGroupSource

- Kind: structure
- The rules and actions for the rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RulesSourceList` | [RuleGroupSourceListDetails](shapes-7.md#rulegroupsourcelistdetails) | no |  | Stateful inspection criteria for a domain list rule group. A domain list rule group determines access by specific protocols to specific domains. |
| `RulesString` | string | no | pattern `\S` | Stateful inspection criteria, provided in Suricata compatible intrusion prevention system (IPS) rules. |
| `StatefulRules` | list<[RuleGroupSourceStatefulRulesDetails](shapes-7.md#rulegroupsourcestatefulrulesdetails)> | no |  | Suricata rule specifications. |
| `StatelessRulesAndCustomActions` | [RuleGroupSourceStatelessRulesAndCustomActionsDetails](shapes-8.md#rulegroupsourcestatelessrulesandcustomactionsdetails) | no |  | The stateless rules and custom actions used by a stateless rule group. |

### RuleGroupSourceCustomActionsDetails

- Kind: structure
- A custom action definition. A custom action is an optional, non-standard action to use for stateless packet handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionDefinition` | [StatelessCustomActionDefinition](shapes-8.md#statelesscustomactiondefinition) | no |  | The definition of a custom action. |
| `ActionName` | string | no | pattern `\S` | A descriptive name of the custom action. |

### RuleGroupSourceStatelessRulesAndCustomActionsDetails

- Kind: structure
- Stateless rules and custom actions for a stateless rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomActions` | list<[RuleGroupSourceCustomActionsDetails](shapes-8.md#rulegroupsourcecustomactionsdetails)> | no |  | Custom actions for the rule group. |
| `StatelessRules` | list<[RuleGroupSourceStatelessRulesDetails](shapes-7.md#rulegroupsourcestatelessrulesdetails)> | no |  | Stateless rules for the rule group. |

### SecurityControl

- Kind: structure
- A security control in Security Hub CSPM describes a security best practice related to a specific resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlId` | string | yes | pattern `\S` | The unique identifier of a security control across standards. Values for this field typically consist of an Amazon Web Services service name and a number, such as APIGateway.3. |
| `SecurityControlArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) for a security control across standards, such as `arn:aws:securityhub:eu-central-1:123456789012:security-control/S3.1`. This parameter doesn't mention a specific standard. |
| `Title` | string | yes | pattern `\S` | The title of a security control. |
| `Description` | string | yes | pattern `\S` | The description of a security control across standards. This typically summarizes how Security Hub CSPM evaluates the control and the conditions under which it produces a failed finding. This parameter doesn't reference a specific standard. |
| `RemediationUrl` | string | yes | pattern `\S` | A link to Security Hub CSPM documentation that explains how to remediate a failed finding for a security control. |
| `SeverityRating` | [SeverityRating](shapes-7.md#severityrating) | yes |  | The severity of a security control. For more information about how Security Hub CSPM determines control severity, see [Assigning severity to control findings](https://docs.aws.amazon.com/securityhub/latest/userguide/controls-findings-create-update.html#control-findings-severity) in the Security Hub CSPM User Guide. |
| `SecurityControlStatus` | [ControlStatus](shapes-5.md#controlstatus) | yes |  | The enablement status of a security control in a specific standard. |
| `UpdateStatus` | [UpdateStatus](shapes-8.md#updatestatus) | no |  | Identifies whether customizable properties of a security control are reflected in Security Hub CSPM findings. A status of `READY` indicates that Security Hub CSPM uses the current control parameter values when running security checks of the control. A status of `UPDATING` indicates that all security checks might not use the current parameter values. |
| `Parameters` | map<string, [ParameterConfiguration](shapes-6.md#parameterconfiguration)> | no |  | An object that identifies the name of a control parameter, its current value, and whether it has been customized. |
| `LastUpdateReason` | string | no | pattern `^([^\u0000-\u007F]\|[-_ a-zA-Z0-9])+$` | The most recent reason for updating the customizable properties of a security control. This differs from the `UpdateReason` field of the [`BatchUpdateStandardsControlAssociations`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html) API, which tracks the reason for updating the enablement status of a control. This field accepts alphanumeric characters in addition to white spaces, dashes, and underscores. |
| `Provider` | [SecurityControlsProvider](shapes-7.md#securitycontrolsprovider) | no |  | The cloud provider whose resources the security control evaluates. For example, `AWS`, `Azure`, or `GCP`. |

### SecurityControlDefinition

- Kind: structure
- Provides metadata for a security control, including its unique standard-agnostic identifier, title, description, severity, availability in Amazon Web Services Regions, and a link to remediation steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlId` | string | yes | pattern `\S` | The unique identifier of a security control across standards. Values for this field typically consist of an Amazon Web Services service name and a number (for example, APIGateway.3). This parameter differs from `SecurityControlArn`, which is a unique Amazon Resource Name (ARN) assigned to a control. The ARN references the security control ID (for example, arn:aws:securityhub:eu-central-1:123456789012:security-control/APIGateway.3). |
| `Title` | string | yes | pattern `\S` | The title of a security control. |
| `Description` | string | yes | pattern `\S` | The description of a security control across standards. This typically summarizes how Security Hub CSPM evaluates the control and the conditions under which it produces a failed finding. This parameter doesn't reference a specific standard. |
| `RemediationUrl` | string | yes | pattern `\S` | A link to Security Hub CSPM documentation that explains how to remediate a failed finding for a security control. |
| `SeverityRating` | [SeverityRating](shapes-7.md#severityrating) | yes |  | The severity of a security control. For more information about how Security Hub CSPM determines control severity, see [Assigning severity to control findings](https://docs.aws.amazon.com/securityhub/latest/userguide/controls-findings-create-update.html#control-findings-severity) in the Security Hub CSPM User Guide. |
| `CurrentRegionAvailability` | [RegionAvailabilityStatus](shapes-6.md#regionavailabilitystatus) | yes |  | Specifies whether a security control is available in the current Amazon Web Services Region. |
| `CustomizableProperties` | list<[SecurityControlProperty](shapes-7.md#securitycontrolproperty)> | no |  | Security control properties that you can customize. Currently, only parameter customization is supported for select controls. An empty array is returned for controls that don’t support custom properties. |
| `ParameterDefinitions` | map<string, [ParameterDefinition](shapes-8.md#parameterdefinition)> | no |  | An object that provides a security control parameter name, description, and the options for customizing it. This object is excluded for a control that doesn't support custom parameters. |
| `Provider` | [SecurityControlsProvider](shapes-7.md#securitycontrolsprovider) | no |  | The cloud provider whose resources the security control evaluates. For example, `AWS`, `Azure`, or `GCP`. |

### Sequence

- Kind: structure
- Contains information about an Amazon GuardDuty Extended Threat Detection attack sequence finding. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | no | pattern `\S` | Unique identifier of the attack sequence. |
| `Actors` | list<[Actor](shapes-8.md#actor)> | no | length 0..10 | Provides information about the actors involved in the attack sequence. |
| `Endpoints` | list<[NetworkEndpoint](shapes-6.md#networkendpoint)> | no | length 0..10 | Contains information about the network endpoints that were used in the attack sequence. |
| `Signals` | list<[Signal](shapes-7.md#signal)> | no | length 1..100 | Contains information about the signals involved in the attack sequence. |
| `SequenceIndicators` | list<[Indicator](shapes-6.md#indicator)> | no | length 0..100 | Contains information about the indicators observed in the attack sequence. The values for [SignalIndicators](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_Signal.html) are a subset of the values for `SequenceIndicators`, but the values for these fields don't always match 1:1. |

### SoftwareCompositeFilter

- Kind: structure
- Enables the creation of criteria for software packages in Security Hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringFilters` | list<[SoftwareStringFilter](shapes-8.md#softwarestringfilter)> | no |  | Enables filtering based on string field values. |
| `NestedCompositeFilters` | list<[SoftwareCompositeFilter](shapes-8.md#softwarecompositefilter)> | no |  | Provides an additional level of filtering, creating a three-layer nested structure. The first layer is a `CompositeFilters` array with a `CompositeOperator` (`AND`/`OR`). The second layer is a `CompositeFilter` object that contains direct filters and `NestedCompositeFilters`. The third layer is `NestedCompositeFilters`, which contains additional filter conditions. |
| `Operator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator used to combine multiple filter conditions. |

### SoftwareFilters

- Kind: structure
- Enables filtering of software packages and the resources that contain them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompositeFilters` | list<[SoftwareCompositeFilter](shapes-8.md#softwarecompositefilter)> | no |  | A collection of complex filtering conditions that can be applied to software packages. |
| `CompositeOperator` | [AllowedOperators](shapes-1.md#allowedoperators) | no |  | The logical operator used to combine multiple filter conditions in the structure. |

### SoftwareGroupByRule

- Kind: structure
- Defines the configuration for organizing and categorizing software packages installed on your resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupByField` | [SoftwareGroupByField](shapes-7.md#softwaregroupbyfield) | yes |  | Specifies the attribute that software statistics should be grouped by. |
| `Filters` | [SoftwareFilters](shapes-8.md#softwarefilters) | no |  | The criteria used to select the software packages included in the statistics. You can nest composite filters up to three levels deep. |

### SoftwareStringFilter

- Kind: structure
- Enables filtering of software packages based on string field values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [SoftwareStringField](shapes-7.md#softwarestringfield) | no |  | The name of the field. |
| `Filter` | [StringFilter](shapes-8.md#stringfilter) | no |  | The string value and comparison operator to filter on. Supported comparisons are `EQUALS`, `NOT_EQUALS`, `PREFIX`, and `PREFIX_NOT_EQUALS`. |

### Standard

- Kind: structure
- Provides information about a specific security standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsArn` | string | no | pattern `\S` | The ARN of the standard. |
| `Name` | string | no | pattern `\S` | The name of the standard. |
| `Description` | string | no | pattern `\S` | A description of the standard. |
| `EnabledByDefault` | boolean | no |  | Whether the standard is enabled by default. When Security Hub CSPM is enabled from the console, if a standard is enabled by default, the check box for that standard is selected by default.<br>When Security Hub CSPM is enabled using the `EnableSecurityHub` API operation, the standard is enabled by default unless `EnableDefaultStandards` is set to `false`. |
| `Provider` | [StandardsProvider](shapes-8.md#standardsprovider) | no |  | The cloud provider whose resources the standard evaluates. For example, `AWS`, `Azure`, or `GCP`. |
| `StandardsManagedBy` | [StandardsManagedBy](shapes-8.md#standardsmanagedby) | no |  | Provides details about the management of a standard. |

### StandardsControl

- Kind: structure
- Details for an individual security standard control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlArn` | string | no | pattern `\S` | The ARN of the security standard control. |
| `ControlStatus` | [ControlStatus](shapes-5.md#controlstatus) | no |  | The current status of the security standard control. Indicates whether the control is enabled or disabled. Security Hub CSPM does not check against disabled controls. |
| `DisabledReason` | string | no | pattern `\S` | The reason provided for the most recent change in status for the control. |
| `ControlStatusUpdatedAt` | timestamp | no |  | The date and time that the status of the security standard control was most recently updated. |
| `ControlId` | string | no | pattern `\S` | The identifier of the security standard control. |
| `Title` | string | no | pattern `\S` | The title of the security standard control. |
| `Description` | string | no | pattern `\S` | The longer description of the security standard control. Provides information about what the control is checking for. |
| `RemediationUrl` | string | no | pattern `\S` | A link to remediation information for the control in the Security Hub CSPM user documentation. |
| `SeverityRating` | [SeverityRating](shapes-7.md#severityrating) | no |  | The severity of findings generated from this security standard control.<br>The finding severity is based on an assessment of how easy it would be to compromise Amazon Web Services resources if the issue is detected. |
| `RelatedRequirements` | list<string> | no |  | The list of requirements that are related to this control. |

### StandardsControlAssociationDetail

- Kind: structure
- Provides details about a control's enablement status in a specified standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of a security standard. |
| `SecurityControlId` | string | yes | pattern `\S` | The unique identifier of a security control across standards. Values for this field typically consist of an Amazon Web Services service name and a number, such as APIGateway.3. |
| `SecurityControlArn` | string | yes | pattern `\S` | The ARN of a security control across standards, such as `arn:aws:securityhub:eu-central-1:123456789012:security-control/S3.1`. This parameter doesn't mention a specific standard. |
| `AssociationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | Specifies whether a control is enabled or disabled in a specified standard. |
| `RelatedRequirements` | list<string> | no |  | The requirement that underlies a control in the compliance framework related to the standard. |
| `UpdatedAt` | timestamp | no |  | The time at which the enablement status of the control in the specified standard was last updated. |
| `UpdatedReason` | string | no | pattern `\S` | The reason for updating the enablement status of a control in a specified standard. |
| `StandardsControlTitle` | string | no | pattern `\S` | The title of a control. This field may reference a specific standard. |
| `StandardsControlDescription` | string | no | pattern `\S` | The description of a control. This typically summarizes how Security Hub CSPM evaluates the control and the conditions under which it produces a failed finding. This parameter may reference a specific standard. |
| `StandardsControlArns` | list<string> | no |  | Provides the input parameter that Security Hub CSPM uses to call the [UpdateStandardsControl](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_UpdateStandardsControl.html) API. This API can be used to enable or disable a control in a specified standard. |

### StandardsControlAssociationId

- Kind: structure
- An array with one or more objects that includes a security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) and the Amazon Resource Name (ARN) of a standard. The security control ID or ARN is the same across standards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlId` | string | yes | pattern `\S` | The unique identifier (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) of a security control across standards. |
| `StandardsArn` | string | yes | pattern `\S` | The ARN of a standard. |

### StandardsControlAssociationSummary

- Kind: structure
- An array that provides the enablement status and other details for each control that applies to each enabled standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of a standard. |
| `SecurityControlId` | string | yes | pattern `\S` | A unique standard-agnostic identifier for a control. Values for this field typically consist of an Amazon Web Services service and a number, such as APIGateway.5. This field doesn't reference a specific standard. |
| `SecurityControlArn` | string | yes | pattern `\S` | The ARN of a control, such as `arn:aws:securityhub:eu-central-1:123456789012:security-control/S3.1`. This parameter doesn't mention a specific standard. |
| `AssociationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | The enablement status of a control in a specific standard. |
| `RelatedRequirements` | list<string> | no |  | The requirement that underlies this control in the compliance framework related to the standard. |
| `UpdatedAt` | timestamp | no |  | The last time that a control's enablement status in a specified standard was updated. |
| `UpdatedReason` | string | no | pattern `\S` | The reason for updating a control's enablement status in a specified standard. |
| `StandardsControlTitle` | string | no | pattern `\S` | The title of a control. |
| `StandardsControlDescription` | string | no | pattern `\S` | The description of a control. This typically summarizes how Security Hub CSPM evaluates the control and the conditions under which it produces a failed finding. The parameter may reference a specific standard. |

### StandardsControlAssociationUpdate

- Kind: structure
- An array of requested updates to the enablement status of controls in specified standards. The objects in the array include a security control ID, the Amazon Resource Name (ARN) of the standard, the requested enablement status, and the reason for updating the enablement status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsArn` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of the standard in which you want to update the control's enablement status. |
| `SecurityControlId` | string | yes | pattern `\S` | The unique identifier for the security control whose enablement status you want to update. |
| `AssociationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | The desired enablement status of the control in the standard. |
| `UpdatedReason` | string | no | pattern `\S` | The reason for updating the control's enablement status in the standard. |

### StandardsControlsUpdatable

- Kind: enum

| Value | Description |
|---|---|
| `READY_FOR_UPDATES` |  |
| `NOT_READY_FOR_UPDATES` |  |

### StandardsManagedBy

- Kind: structure
- Provides details about the management of a security standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Company` | string | no | pattern `\S` | An identifier for the company that manages a specific security standard. For existing standards, the value is equal to `Amazon Web Services`. |
| `Product` | string | no | pattern `\S` | An identifier for the product that manages a specific security standard. For existing standards, the value is equal to the Amazon Web Services service that manages the standard. |

### StandardsProvider

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `Azure` |  |
| `GCP` |  |

### StandardsStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `READY` |  |
| `FAILED` |  |
| `DELETING` |  |
| `INCOMPLETE` |  |

### StandardsStatusReason

- Kind: structure
- The reason for the current status of your subscription to the standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusReasonCode` | [StatusReasonCode](shapes-8.md#statusreasoncode) | yes |  | The reason code that represents the reason for the current status of a standard subscription. |

### StandardsSubscription

- Kind: structure
- A resource that represents your subscription to a supported standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsSubscriptionArn` | string | yes | pattern `\S` | The ARN of the resource that represents your subscription to the standard. |
| `StandardsArn` | string | yes | pattern `\S` | The ARN of the standard. |
| `StandardsInput` | map<string, string> | yes |  | A key-value pair of input for the standard. |
| `StandardsStatus` | [StandardsStatus](shapes-8.md#standardsstatus) | yes |  | The status of your subscription to the standard. Possible values are:<br>- `PENDING` - The standard is in the process of being enabled. Or the standard is already enabled and Security Hub CSPM is adding new controls to the standard.<br>- `READY` - The standard is enabled.<br>- `INCOMPLETE` - The standard could not be enabled completely. One or more errors (`StandardsStatusReason`) occurred when Security Hub CSPM attempted to enable the standard.<br>- `DELETING` - The standard is in the process of being disabled.<br>- `FAILED` - The standard could not be disabled. One or more errors (`StandardsStatusReason`) occurred when Security Hub CSPM attempted to disable the standard. |
| `StandardsControlsUpdatable` | [StandardsControlsUpdatable](shapes-8.md#standardscontrolsupdatable) | no |  | Specifies whether you can retrieve information about and configure individual controls that apply to the standard. Possible values are:<br>- `READY_FOR_UPDATES` - Controls in the standard can be retrieved and configured.<br>- `NOT_READY_FOR_UPDATES` - Controls in the standard cannot be retrieved or configured. |
| `StandardsStatusReason` | [StandardsStatusReason](shapes-8.md#standardsstatusreason) | no |  | The reason for the current status. |
| `Provider` | [StandardsProvider](shapes-8.md#standardsprovider) | no |  | The cloud provider whose resources the standard evaluates. For example, `AWS`, `Azure`, or `GCP`. |

### StandardsSubscriptionRequest

- Kind: structure
- The standard that you want to enable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsArn` | string | yes | pattern `\S` | The ARN of the standard that you want to enable. To view the list of available standards and their ARNs, use the `DescribeStandards` operation. |
| `StandardsInput` | map<string, string> | no |  | A key-value pair of input for the standard. |

### StatelessCustomActionDefinition

- Kind: structure
- The definition of a custom action that can be used for stateless packet handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublishMetricAction` | [StatelessCustomPublishMetricAction](shapes-8.md#statelesscustompublishmetricaction) | no |  | Information about metrics to publish to CloudWatch. |

### StatelessCustomPublishMetricAction

- Kind: structure
- Information about metrics to publish to CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<[StatelessCustomPublishMetricActionDimension](shapes-8.md#statelesscustompublishmetricactiondimension)> | no |  | Defines CloudWatch dimension values to publish. |

### StatelessCustomPublishMetricActionDimension

- Kind: structure
- Defines a CloudWatch dimension value to publish.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `\S` | The value to use for the custom metric dimension. |

### StatusReason

- Kind: structure
- Provides additional context for the value of `Compliance.Status`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReasonCode` | string | yes | pattern `\S` | A code that represents a reason for the control status. For the list of status reason codes and their meanings, see [Compliance details for control findings](https://docs.aws.amazon.com/securityhub/latest/userguide/controls-findings-create-update.html#control-findings-asff-compliance) in the Security Hub CSPM User Guide. |
| `Description` | string | no | pattern `\S` | The corresponding description for the status reason code. |

### StatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `NO_AVAILABLE_CONFIGURATION_RECORDER` |  |
| `MAXIMUM_NUMBER_OF_CONFIG_RULES_EXCEEDED` |  |
| `NO_AVAILABLE_MULTICLOUD_CONNECTOR` |  |
| `INTERNAL_ERROR` |  |

### StringConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is a string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | pattern `\S` | The Security Hub CSPM default value for a control parameter that is a string. |
| `Re2Expression` | string | no | pattern `\S` | An RE2 regular expression that Security Hub CSPM uses to validate a user-provided control parameter string. |
| `ExpressionDescription` | string | no | pattern `\S` | The description of the RE2 regular expression. |

### StringFilter

- Kind: structure
- A string filter for filtering Security Hub CSPM findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `\S` | The string filter value. Filter values are case sensitive. For example, the product name for control-based findings is `Security Hub CSPM`. If you provide `security hub` as the filter value, there's no match. |
| `Comparison` | [StringFilterComparison](shapes-8.md#stringfiltercomparison) | no |  | The condition to apply to a string value when filtering Security Hub CSPM findings.<br>To search for values that have the filter value, use one of the following comparison operators:<br>- To search for values that include the filter value, use `CONTAINS`. For example, the filter `Title CONTAINS CloudFront` matches findings that have a `Title` that includes the string `CloudFront`.<br>- To search for values that contain a word matching the filter value, regardless of case, use `CONTAINS_WORD`. For example, the filter `Title CONTAINS_WORD lambda` matches a finding whose `Title` is `GuardDuty Lambda Protection`, because the `Title` contains the word Lambda. Including special characters in the filter value might produce unexpected search results.<br>- To search for values that exactly match the filter value, use `EQUALS`. For example, the filter `AwsAccountId EQUALS 123456789012` only matches findings that have an account ID of `123456789012`.<br>- To search for values that start with the filter value, use `PREFIX`. For example, the filter `ResourceRegion PREFIX us` matches findings that have a `ResourceRegion` that starts with `us`. A `ResourceRegion` that starts with a different value, such as `af`, `ap`, or `ca`, doesn't match.<br>`CONTAINS`, `EQUALS`, and `PREFIX` filters on the same field are joined by `OR`. A finding matches if it matches any one of those filters. For example, the filters `Title CONTAINS CloudFront OR Title CONTAINS CloudWatch` match a finding that includes either `CloudFront`, `CloudWatch`, or both strings in the title.<br>To search for values that don’t have the filter value, use one of the following comparison operators:<br>- To search for values that exclude the filter value, use `NOT_CONTAINS`. For example, the filter `Title NOT_CONTAINS CloudFront` matches findings that have a `Title` that excludes the string CloudFront.<br>- To search for values other than the filter value, use `NOT_EQUALS`. For example, the filter `AwsAccountId NOT_EQUALS 123456789012` only matches findings that have an account ID other than `123456789012`.<br>- To search for values that don't start with the filter value, use `PREFIX_NOT_EQUALS`. For example, the filter `ResourceRegion PREFIX_NOT_EQUALS us` matches findings with a `ResourceRegion` that starts with a value other than `us`.<br>`NOT_CONTAINS`, `NOT_EQUALS`, and `PREFIX_NOT_EQUALS` filters on the same field are joined by `AND`. A finding matches only if it matches all of those filters. For example, the filters `Title NOT_CONTAINS CloudFront AND Title NOT_CONTAINS CloudWatch` match a finding that excludes both `CloudFront` and `CloudWatch` in the title.<br>You can’t have both a `CONTAINS` filter and a `NOT_CONTAINS` filter on the same field. Similarly, you can't provide both an `EQUALS` filter and a `NOT_EQUALS` or `PREFIX_NOT_EQUALS` filter on the same field. Combining filters in this way returns an error. `CONTAINS` filters can only be used with other `CONTAINS` filters. `NOT_CONTAINS` filters can only be used with other `NOT_CONTAINS` filters.<br>You can combine `PREFIX` filters with `NOT_EQUALS` or `PREFIX_NOT_EQUALS` filters for the same field. Security Hub CSPM first processes the `PREFIX` filters, and then the `NOT_EQUALS` or `PREFIX_NOT_EQUALS` filters.<br>For example, for the following filters, Security Hub CSPM first identifies findings that have resource types that start with either `AwsIam` or `AwsEc2`. It then excludes findings that have a resource type of `AwsIamPolicy` and findings that have a resource type of `AwsEc2NetworkInterface`.<br>- `ResourceType PREFIX AwsIam`<br>- `ResourceType PREFIX AwsEc2`<br>- `ResourceType NOT_EQUALS AwsIamPolicy`<br>- `ResourceType NOT_EQUALS AwsEc2NetworkInterface`<br>The `CONTAINS` operator works with automation rules V1 and V2. The `NOT_CONTAINS` operator works only with automation rules V1. The `CONTAINS_WORD` operator works only in the `GetFindingsV2`, `GetFindingStatisticsV2`, `GetResourcesV2`, and `GetResourcesStatisticsV2` APIs. For more information, see [Automation rules](https://docs.aws.amazon.com/securityhub/latest/userguide/automation-rules.html) in the Security Hub CSPM User Guide. |

### StringFilterComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `PREFIX` |  |
| `NOT_EQUALS` |  |
| `PREFIX_NOT_EQUALS` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |
| `CONTAINS_WORD` |  |

### StringListConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is a list of strings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | list<string> | no |  | The Security Hub CSPM default value for a control parameter that is a list of strings. |
| `Re2Expression` | string | no | pattern `\S` | An RE2 regular expression that Security Hub CSPM uses to validate a user-provided list of strings for a control parameter. |
| `MaxItems` | integer | no |  | The maximum number of list items that a string list control parameter can accept. |
| `ExpressionDescription` | string | no | pattern `\S` | The description of the RE2 regular expression. |

### Target

- Kind: union
- The target account, organizational unit, or the root that is associated with an Security Hub CSPM configuration. The configuration can be a configuration policy or self-managed behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `\S` | The Amazon Web Services account ID of the target account. |
| `OrganizationalUnitId` | string | no | pattern `\S` | The organizational unit ID of the target organizational unit. |
| `RootId` | string | no | pattern `\S` | The ID of the organization root. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATIONAL_UNIT` |  |
| `ROOT` |  |

### Threat

- Kind: structure
- Provides information about the threat detected in a security finding and the file paths that were affected by the threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the threat.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |
| `Severity` | string | no | pattern `\S` | The severity of the threat.<br>Length Constraints: Minimum of 1 length. Maximum of 128 length. |
| `ItemCount` | integer | no |  | This total number of items in which the threat has been detected. |
| `FilePaths` | list<[FilePaths](shapes-5.md#filepaths)> | no |  | Provides information about the file paths that were affected by the threat.<br>Array Members: Minimum number of 1 item. Maximum number of 5 items. |

### ThreatIntelIndicator

- Kind: structure
- Details about the threat intelligence related to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ThreatIntelIndicatorType](shapes-8.md#threatintelindicatortype) | no |  | The type of threat intelligence indicator. |
| `Value` | string | no | pattern `\S` | The value of a threat intelligence indicator.<br>Length Constraints: Minimum of 1 length. Maximum of 512 length. |
| `Category` | [ThreatIntelIndicatorCategory](shapes-8.md#threatintelindicatorcategory) | no |  | The category of a threat intelligence indicator. |
| `LastObservedAt` | string | no | pattern `\S` | Indicates when the most recent instance of a threat intelligence indicator was observed.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Source` | string | no | pattern `\S` | The source of the threat intelligence indicator.<br>Length Constraints: Minimum of 1 length. Maximum of 64 length. |
| `SourceUrl` | string | no | pattern `\S` | The URL to the page or site where you can get more information about the threat intelligence indicator. |

### ThreatIntelIndicatorCategory

- Kind: enum

| Value | Description |
|---|---|
| `BACKDOOR` |  |
| `CARD_STEALER` |  |
| `COMMAND_AND_CONTROL` |  |
| `DROP_SITE` |  |
| `EXPLOIT_SITE` |  |
| `KEYLOGGER` |  |

### ThreatIntelIndicatorType

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN` |  |
| `EMAIL_ADDRESS` |  |
| `HASH_MD5` |  |
| `HASH_SHA1` |  |
| `HASH_SHA256` |  |
| `HASH_SHA512` |  |
| `IPV4_ADDRESS` |  |
| `IPV6_ADDRESS` |  |
| `MUTEX` |  |
| `PROCESS` |  |
| `URL` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### TicketCreationMode

- Kind: enum
- The mode for creating a ticket.

| Value | Description |
|---|---|
| `DRYRUN` |  |

### TrendsMetricsResult

- Kind: structure
- Contains the findings trend metrics data for a specific time point in the requested time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp for this data point in the findings trend metrics. |
| `TrendsValues` | [TrendsValues](shapes-8.md#trendsvalues) | yes |  | The finding trend metric values associated with this timestamp, including severity counts. |

### TrendsValues

- Kind: structure
- Contains the aggregated finding values for a specific point in the findings trend timeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SeverityTrends` | [SeverityTrendsCount](shapes-7.md#severitytrendscount) | yes |  | The count of findings organized by severity level for this data point in the trend timeline. |

### UnprocessedAutomationRule

- Kind: structure
- A list of objects containing `RuleArn`, `ErrorCode`, and `ErrorMessage`. This parameter tells you which automation rules the request didn't process and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) for the unprocessed automation rule. |
| `ErrorCode` | integer | no |  | The error code associated with the unprocessed automation rule. |
| `ErrorMessage` | string | no | pattern `\S` | An error message describing why a request didn't process a specific rule. |

### UnprocessedConfigurationPolicyAssociation

- Kind: structure
- An array of configuration policy associations, one for each configuration policy association identifier, that was specified in a `BatchGetConfigurationPolicyAssociations` request but couldn’t be processed due to an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyAssociationIdentifiers` | [ConfigurationPolicyAssociation](shapes-8.md#configurationpolicyassociation) | no |  | Configuration policy association identifiers that were specified in a `BatchGetConfigurationPolicyAssociations` request but couldn’t be processed due to an error. |
| `ErrorCode` | string | no | pattern `\S` | An HTTP status code that identifies why the configuration policy association failed. |
| `ErrorReason` | string | no | pattern `\S` | A string that identifies why the configuration policy association failed. |

### UnprocessedErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_INPUT` |  |
| `ACCESS_DENIED` |  |
| `NOT_FOUND` |  |
| `RESOURCE_NOT_FOUND` |  |
| `LIMIT_EXCEEDED` |  |

### UnprocessedSecurityControl

- Kind: structure
- Provides details about a security control for which a response couldn't be returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlId` | string | yes | pattern `\S` | The control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) for which a response couldn't be returned. |
| `ErrorCode` | [UnprocessedErrorCode](shapes-8.md#unprocessederrorcode) | yes |  | The error code for the unprocessed security control. The `NOT_FOUND` value has been deprecated and replaced by the `RESOURCE_NOT_FOUND` value. |
| `ErrorReason` | string | no | pattern `\S` | The reason why the security control was unprocessed. |

### UnprocessedStandardsControlAssociation

- Kind: structure
- Provides details about which control's enablement status couldn't be retrieved in a specified standard when calling [BatchUpdateStandardsControlAssociations](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html). This parameter also provides details about why the request was unprocessed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlAssociationId` | [StandardsControlAssociationId](shapes-8.md#standardscontrolassociationid) | yes |  | An array with one or more objects that includes a security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) and the Amazon Resource Name (ARN) of a standard. This parameter shows the specific controls for which the enablement status couldn't be retrieved in specified standards when calling [BatchUpdateStandardsControlAssociations](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html). |
| `ErrorCode` | [UnprocessedErrorCode](shapes-8.md#unprocessederrorcode) | yes |  | The error code for the unprocessed standard and control association. The `NOT_FOUND` value has been deprecated and replaced by the `RESOURCE_NOT_FOUND` value. |
| `ErrorReason` | string | no | pattern `\S` | The reason why the standard and control association was unprocessed. |

### UnprocessedStandardsControlAssociationUpdate

- Kind: structure
- Provides details about which control's enablement status could not be updated in a specified standard when calling the [BatchUpdateStandardsControlAssociations](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html) API. This parameter also provides details about why the request was unprocessed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlAssociationUpdate` | [StandardsControlAssociationUpdate](shapes-8.md#standardscontrolassociationupdate) | yes |  | An array of control and standard associations for which an update failed when calling [BatchUpdateStandardsControlAssociations](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html). |
| `ErrorCode` | [UnprocessedErrorCode](shapes-8.md#unprocessederrorcode) | yes |  | The error code for the unprocessed update of the control's enablement status in the specified standard. The `NOT_FOUND` value has been deprecated and replaced by the `RESOURCE_NOT_FOUND` value. |
| `ErrorReason` | string | no | pattern `\S` | The reason why a control's enablement status in the specified standard couldn't be updated. |

### UnusedPermissionsRecommendationStep

- Kind: structure
- Contains information about the action to take for a policy in an unused permissions finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendedAction` | string | no | pattern `\S` | A recommendation of whether to create or detach a policy for an unused permissions finding. |
| `ExistingPolicy` | string | no | pattern `\S` | The contents of the existing policy identified by `ExistingPolicyId` which needs to be replaced, when the `RecommendedAction` is `CREATE_POLICY`. |
| `ExistingPolicyId` | string | no | pattern `\S` | The ID of an existing policy to be replaced or detached. |
| `PolicyUpdatedAt` | timestamp | no |  | The time at which the existing policy for the unused permissions finding was last updated. |
| `RecommendedPolicy` | string | no | pattern `\S` | The contents of the least-privileged recommended replacement for `ExistingPolicyId`, when the `RecommendedAction` is `CREATE_POLICY`. |

### UpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `UPDATING` |  |

### UserAccount

- Kind: structure
- Provides Amazon Web Services account information of the user involved in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | no | pattern `\S` | The unique identifier of the user account involved in the attack sequence. |
| `Name` | string | no | pattern `\S` | The name of the user account involved in the attack sequence. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has failed validation because it's missing required fields or has invalid inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### VerificationState

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN` |  |
| `TRUE_POSITIVE` |  |
| `FALSE_POSITIVE` |  |
| `BENIGN_POSITIVE` |  |

### VolumeMount

- Kind: structure
- Describes the mounting of a volume in a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the volume. |
| `MountPath` | string | no | pattern `\S` | The path in the container at which the volume should be mounted. |

### VpcInfoCidrBlockSetDetails

- Kind: structure
- Provides details about the IPv4 CIDR blocks for the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no | pattern `\S` | The IPv4 CIDR block for the VPC. |

### VpcInfoIpv6CidrBlockSetDetails

- Kind: structure
- Provides details about the IPv6 CIDR blocks for the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6CidrBlock` | string | no | pattern `\S` | The IPv6 CIDR block for the VPC. |

### VpcInfoPeeringOptionsDetails

- Kind: structure
- Provides information about the VPC peering connection options for the accepter or requester VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowDnsResolutionFromRemoteVpc` | boolean | no |  | Indicates whether a local VPC can resolve public DNS hostnames to private IP addresses when queried from instances in a peer VPC. |
| `AllowEgressFromLocalClassicLinkToRemoteVpc` | boolean | no |  | Indicates whether a local ClassicLink connection can communicate with the peer VPC over the VPC peering connection. |
| `AllowEgressFromLocalVpcToRemoteClassicLink` | boolean | no |  | Indicates whether a local VPC can communicate with a ClassicLink connection in the peer VPC over the VPC peering connection. |

### Vulnerability

- Kind: structure
- A vulnerability associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `\S` | The identifier of the vulnerability. |
| `VulnerablePackages` | list<[SoftwarePackage](shapes-7.md#softwarepackage)> | no |  | List of software packages that have the vulnerability. |
| `Cvss` | list<[Cvss](shapes-5.md#cvss)> | no |  | CVSS scores from the advisory related to the vulnerability. |
| `RelatedVulnerabilities` | list<string> | no |  | List of vulnerabilities that are related to this vulnerability. |
| `Vendor` | [VulnerabilityVendor](shapes-8.md#vulnerabilityvendor) | no |  | Information about the vendor that generates the vulnerability report. |
| `ReferenceUrls` | list<string> | no |  | A list of URLs that provide additional information about the vulnerability. |
| `FixAvailable` | [VulnerabilityFixAvailable](shapes-8.md#vulnerabilityfixavailable) | no |  | Specifies if all vulnerable packages in a finding have a value for `FixedInVersion` and `Remediation`. This field is evaluated for each vulnerability `Id` based on the number of vulnerable packages that have a value for both `FixedInVersion` and `Remediation`. Valid values are as follows:<br>- `YES` if all vulnerable packages have a value for both `FixedInVersion` and `Remediation`<br>- `NO` if no vulnerable packages have a value for `FixedInVersion` and `Remediation`<br>- `PARTIAL` otherwise |
| `EpssScore` | double | no |  | The Exploit Prediction Scoring System (EPSS) score for a finding. |
| `ExploitAvailable` | [VulnerabilityExploitAvailable](shapes-8.md#vulnerabilityexploitavailable) | no |  | Whether an exploit is available for a finding. |
| `LastKnownExploitAt` | string | no | pattern `\S` | The date and time of the last exploit associated with a finding discovered in your environment. |
| `CodeVulnerabilities` | list<[VulnerabilityCodeVulnerabilities](shapes-8.md#vulnerabilitycodevulnerabilities)> | no |  | The vulnerabilities found in your Lambda function code. This field pertains to findings that Security Hub CSPM receives from Amazon Inspector. |

### VulnerabilityCodeVulnerabilities

- Kind: structure
- Provides details about the vulnerabilities found in your Lambda function code. This field pertains to findings that Security Hub CSPM receives from Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cwes` | list<string> | no |  | The Common Weakness Enumeration (CWE) item associated with the detected code vulnerability. |
| `FilePath` | [CodeVulnerabilitiesFilePath](shapes-5.md#codevulnerabilitiesfilepath) | no |  | Provides details about where a code vulnerability is located in your Lambda function. |
| `SourceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Lambda layer in which the code vulnerability is located. |

### VulnerabilityExploitAvailable

- Kind: enum

| Value | Description |
|---|---|
| `YES` |  |
| `NO` |  |

### VulnerabilityFixAvailable

- Kind: enum

| Value | Description |
|---|---|
| `YES` |  |
| `NO` |  |
| `PARTIAL` |  |

### VulnerabilityVendor

- Kind: structure
- A vendor that generates a vulnerability report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The name of the vendor. |
| `Url` | string | no | pattern `\S` | The URL of the vulnerability advisory. |
| `VendorSeverity` | string | no | pattern `\S` | The severity that the vendor assigned to the vulnerability. |
| `VendorCreatedAt` | string | no | pattern `\S` | Indicates when the vulnerability advisory was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `VendorUpdatedAt` | string | no | pattern `\S` | Indicates when the vulnerability advisory was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### WafAction

- Kind: structure
- Details about the action that CloudFront or WAF takes when a web request matches the conditions in the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | Specifies how you want WAF to respond to requests that match the settings in a rule.<br>Valid settings include the following:<br>- `ALLOW` - WAF allows requests<br>- `BLOCK` - WAF blocks requests<br>- `COUNT` - WAF increments a counter of the requests that match all of the conditions in the rule. WAF then continues to inspect the web request based on the remaining rules in the web ACL. You can't specify `COUNT` for the default action for a web ACL. |

### WafExcludedRule

- Kind: structure
- Details about a rule to exclude from a rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | no | pattern `\S` | The unique identifier for the rule to exclude from the rule group. |

### WafOverrideAction

- Kind: structure
- Details about an override action for a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | `COUNT` overrides the action specified by the individual rule within a `RuleGroup` .<br>If set to `NONE`, the rule's action takes place. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AwsSecurityFindingFilters`: `SeverityProduct` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This filter is deprecated. Instead, use FindingProviderSeverityOriginal."); `SeverityNormalized` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This filter is deprecated. Instead, use SeverityLabel or FindingProviderFieldsSeverityLabel."); `ResourceAwsIamAccessKeyUserName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This filter is deprecated. Instead, use ResourceAwsIamAccessKeyPrincipalName."); `Keyword` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "The Keyword property is deprecated.").
- Mentions deprecation: members of the data type `AwsSecurityFindingFilters`: the model description of `WorkflowState` says "Note that this field is deprecated. To search for a finding based on its workflow status, use WorkflowStatus." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `UnprocessedSecurityControl`: the model description of `ErrorCode` says "The error code for the unprocessed security control. The NOT_FOUND value has been deprecated and replaced by the RESOURCE_NOT_FOUND value." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `UnprocessedStandardsControlAssociation`: the model description of `ErrorCode` says "The error code for the unprocessed standard and control association. The NOT_FOUND value has been deprecated and replaced by the RESOURCE_NOT_FOUND value." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `UnprocessedStandardsControlAssociationUpdate`: the model description of `ErrorCode` says "The error code for the unprocessed update of the control's enablement status in the specified standard. The NOT_FOUND value has been deprecated and replaced by the RESOURCE_NOT_FOUND value." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
