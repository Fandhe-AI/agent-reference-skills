---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json
---

# Firewall Management Service data types (fms) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json#L5882-L5892 (shape `NetworkFirewallOverrideAction`, lines 5882-5892 of the model file, verbatim):

```json
    "com.amazonaws.fms#NetworkFirewallOverrideAction": {
      "type": "enum",
      "members": {
        "DROP_TO_ALERT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DROP_TO_ALERT"
          }
        }
      }
    },
```

## Options / Props

### AccountRoleStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `CREATING` |  |
| `PENDING_DELETION` |  |
| `DELETING` |  |
| `DELETED` |  |

### AccountScope

- Kind: structure
- Configures the accounts within the administrator's Organizations organization that the specified Firewall Manager administrator can apply policies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accounts` | list<string> | no |  | The list of accounts within the organization that the specified Firewall Manager administrator either can or cannot apply policies to, based on the value of `ExcludeSpecifiedAccounts`. If `ExcludeSpecifiedAccounts` is set to `true`, then the Firewall Manager administrator can apply policies to all members of the organization except for the accounts in this list. If `ExcludeSpecifiedAccounts` is set to `false`, then the Firewall Manager administrator can only apply policies to the accounts in this list. |
| `AllAccountsEnabled` | boolean | no | model default `false` | A boolean value that indicates if the administrator can apply policies to all accounts within an organization. If true, the administrator can apply policies to all accounts within the organization. You can either enable management of all accounts through this operation, or you can specify a list of accounts to manage in `AccountScope$Accounts`. You cannot specify both. |
| `ExcludeSpecifiedAccounts` | boolean | no | model default `false` | A boolean value that excludes the accounts in `AccountScope$Accounts` from the administrator's scope. If true, the Firewall Manager administrator can apply policies to all members of the organization except for the accounts listed in `AccountScope$Accounts`. You can either specify a list of accounts to exclude by `AccountScope$Accounts`, or you can enable management of all accounts by `AccountScope$AllAccountsEnabled`. You cannot specify both. |

### ActionTarget

- Kind: structure
- Describes a remediation action target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the remediation target. |
| `Description` | string | no | length 0..1024 | A description of the remediation action target. |

### AdminAccountSummary

- Kind: structure
- Contains high level information about the Firewall Manager administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdminAccount` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID of the Firewall Manager administrator's account. |
| `DefaultAdmin` | boolean | no | model default `false` | A boolean value that indicates if the administrator is the default administrator. If true, then this is the default administrator account. The default administrator can manage third-party firewalls and has full administrative scope. There is only one default administrator account per organization. For information about Firewall Manager default administrator accounts, see [Managing Firewall Manager administrators](https://docs.aws.amazon.com/waf/latest/developerguide/fms-administrators.html) in the Firewall Manager Developer Guide. |
| `Status` | [OrganizationStatus](shapes-1.md#organizationstatus) | no |  | The current status of the request to onboard a member account as an Firewall Manager administrator.<br>- `ONBOARDING` - The account is onboarding to Firewall Manager as an administrator.<br>- `ONBOARDING_COMPLETE` - Firewall Manager The account is onboarded to Firewall Manager as an administrator, and can perform actions on the resources defined in their AdminScope.<br>- `OFFBOARDING` - The account is being removed as an Firewall Manager administrator.<br>- `OFFBOARDING_COMPLETE` - The account has been removed as an Firewall Manager administrator. |

### AdminScope

- Kind: structure
- Defines the resources that the Firewall Manager administrator can manage. For more information about administrative scope, see [Managing Firewall Manager administrators](https://docs.aws.amazon.com/waf/latest/developerguide/fms-administrators.html) in the Firewall Manager Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | Defines the accounts that the specified Firewall Manager administrator can apply policies to. |
| `OrganizationalUnitScope` | [OrganizationalUnitScope](shapes-1.md#organizationalunitscope) | no |  | Defines the Organizations organizational units that the specified Firewall Manager administrator can apply policies to. For more information about OUs in Organizations, see [Managing organizational units (OUs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_ous.html) in the Organizations User Guide. |
| `RegionScope` | [RegionScope](shapes-1.md#regionscope) | no |  | Defines the Amazon Web Services Regions that the specified Firewall Manager administrator can perform actions in. |
| `PolicyTypeScope` | [PolicyTypeScope](shapes-1.md#policytypescope) | no |  | Defines the Firewall Manager policy types that the specified Firewall Manager administrator can create and manage. |

### App

- Kind: structure
- An individual Firewall Manager application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The application's name. |
| `Protocol` | string | yes | length 1..20; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The IP protocol name or number. The name can be one of `tcp`, `udp`, or `icmp`. For information on possible numbers, see [Protocol Numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml). |
| `Port` | long | yes | range 0..65535 | The application's port number, for example `80`. |

### AppsListData

- Kind: structure
- An Firewall Manager applications list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager applications list. |
| `ListName` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the Firewall Manager applications list. |
| `ListUpdateToken` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for each update to the list. When you update the list, the update token must match the token of the current version of the application list. You can retrieve the update token by getting the list. |
| `CreateTime` | timestamp | no |  | The time that the Firewall Manager applications list was created. |
| `LastUpdateTime` | timestamp | no |  | The time that the Firewall Manager applications list was last updated. |
| `AppsList` | list<[App](shapes-1.md#app)> | yes |  | An array of applications in the Firewall Manager applications list. |
| `PreviousAppsList` | map<string, list<[App](shapes-1.md#app)>> | no |  | A map of previous version numbers to their corresponding `App` object arrays. |

### AppsListDataSummary

- Kind: structure
- Details of the Firewall Manager applications list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListArn` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the applications list. |
| `ListId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the applications list. |
| `ListName` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the applications list. |
| `AppsList` | list<[App](shapes-1.md#app)> | no |  | An array of `App` objects in the Firewall Manager applications list. |

### AwsEc2InstanceViolation

- Kind: structure
- Violation detail for an EC2 instance resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The resource ID of the EC2 instance. |
| `AwsEc2NetworkInterfaceViolations` | list<[AwsEc2NetworkInterfaceViolation](shapes-1.md#awsec2networkinterfaceviolation)> | no |  | Violation detail for network interfaces associated with the EC2 instance. |

### AwsEc2NetworkInterfaceViolation

- Kind: structure
- Violation detail for network interfaces associated with an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The resource ID of the network interface. |
| `ViolatingSecurityGroups` | list<string> | no |  | List of security groups that violate the rules specified in the primary security group of the Firewall Manager policy. |

### AwsVPCSecurityGroupViolation

- Kind: structure
- Violation detail for the rule violation in a security group when compared to the primary security group of the Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The security group rule that is being evaluated. |
| `ViolationTargetDescription` | string | no | length 0..1024 | A description of the security group that violates the policy. |
| `PartialMatches` | list<[PartialMatch](shapes-1.md#partialmatch)> | no |  | List of rules specified in the security group of the Firewall Manager policy that partially match the `ViolationTarget` rule. |
| `PossibleSecurityGroupRemediationActions` | list<[SecurityGroupRemediationAction](shapes-1.md#securitygroupremediationaction)> | no |  | Remediation options for the rule specified in the `ViolationTarget`. |

### ComplianceViolator

- Kind: structure
- Details of the resource that is not protected by the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID. |
| `ViolationReason` | [ViolationReason](shapes-1.md#violationreason) | no |  | The reason that the resource is not protected by the policy. |
| `ResourceType` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource type. This is in the format shown in the [Amazon Web Services Resource Types Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html). For example: `AWS::ElasticLoadBalancingV2::LoadBalancer`, `AWS::CloudFront::Distribution`, or `AWS::NetworkFirewall::FirewallPolicy`. |
| `Metadata` | map<string, string> | no |  | Metadata about the resource that doesn't comply with the policy scope. |

### CreateNetworkAclAction

- Kind: structure
- Information about the `CreateNetworkAcl` action in Amazon EC2. This is a remediation option in `RemediationAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Brief description of this remediation action. |
| `Vpc` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The VPC that's associated with the remediation action. |
| `FMSCanRemediate` | boolean | no | model default `false` | Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some kind. |

### CreateNetworkAclEntriesAction

- Kind: structure
- Information about the `CreateNetworkAclEntries` action in Amazon EC2. This is a remediation option in `RemediationAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Brief description of this remediation action. |
| `NetworkAclId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The network ACL that's associated with the remediation action. |
| `NetworkAclEntriesToBeCreated` | list<[EntryDescription](shapes-1.md#entrydescription)> | no |  | Lists the entries that the remediation action would create. |
| `FMSCanRemediate` | boolean | no | model default `false` | Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some kind. |

### CustomerPolicyScopeIdType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORG_UNIT` |  |

### CustomerPolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `OUT_OF_ADMIN_SCOPE` |  |

### DeleteNetworkAclEntriesAction

- Kind: structure
- Information about the `DeleteNetworkAclEntries` action in Amazon EC2. This is a remediation option in `RemediationAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Brief description of this remediation action. |
| `NetworkAclId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The network ACL that's associated with the remediation action. |
| `NetworkAclEntriesToBeDeleted` | list<[EntryDescription](shapes-1.md#entrydescription)> | no |  | Lists the entries that the remediation action would delete. |
| `FMSCanRemediate` | boolean | no | model default `false` | Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some kind. |

### DependentServiceName

- Kind: enum

| Value | Description |
|---|---|
| `AWSCONFIG` |  |
| `AWSWAF` |  |
| `AWSSHIELD_ADVANCED` |  |
| `AWSVPC` |  |

### DestinationType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |
| `PREFIX_LIST` |  |

### DiscoveredResource

- Kind: structure
- A resource in the organization that's available to be associated with a Firewall Manager resource set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `URI` | string | no | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The universal resource identifier (URI) of the discovered resource. |
| `AccountId` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID associated with the discovered resource. |
| `Type` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The type of the discovered resource. |
| `Name` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the discovered resource. |

### DnsDuplicateRuleGroupViolation

- Kind: structure
- A DNS Firewall rule group that Firewall Manager tried to associate with a VPC is already associated with the VPC and can't be associated again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | Information about the VPC ID. |
| `ViolationTargetDescription` | string | no | length 0..1024 | A description of the violation that specifies the rule group and VPC. |

### DnsRuleGroupLimitExceededViolation

- Kind: structure
- The VPC that Firewall Manager was applying a DNS Fireall policy to reached the limit for associated DNS Firewall rule groups. Firewall Manager tried to associate another rule group with the VPC and failed due to the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | Information about the VPC ID. |
| `ViolationTargetDescription` | string | no | length 0..1024 | A description of the violation that specifies the rule group and VPC. |
| `NumberOfRuleGroupsAlreadyAssociated` | integer | no | range -2147483648..2147483647; model default `0` | The number of rule groups currently associated with the VPC. |

### DnsRuleGroupPriorityConflictViolation

- Kind: structure
- A rule group that Firewall Manager tried to associate with a VPC has the same priority as a rule group that's already associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | Information about the VPC ID. |
| `ViolationTargetDescription` | string | no | length 0..1024 | A description of the violation that specifies the VPC and the rule group that's already associated with it. |
| `ConflictingPriority` | integer | no | range 0..10000; model default `0` | The priority setting of the two conflicting rule groups. |
| `ConflictingPolicyId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager DNS Firewall policy that was already applied to the VPC. This policy contains the rule group that's already associated with the VPC. |
| `UnavailablePriorities` | list<integer> | no |  | The priorities of rule groups that are already associated with the VPC. To retry your operation, choose priority settings that aren't in this list for the rule groups in your new DNS Firewall policy. |

### EC2AssociateRouteTableAction

- Kind: structure
- The action of associating an EC2 resource, such as a subnet or internet gateway, with a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the EC2 route table that is associated with the remediation action. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | The ID of the EC2 route table that is associated with the remediation action. |
| `SubnetId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The ID of the subnet for the EC2 route table that is associated with the remediation action. |
| `GatewayId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The ID of the gateway to be used with the EC2 route table that is associated with the remediation action. |

### EC2CopyRouteTableAction

- Kind: structure
- An action that copies the EC2 route table for use in remediation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the copied EC2 route table that is associated with the remediation action. |
| `VpcId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | The VPC ID of the copied EC2 route table that is associated with the remediation action. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | The ID of the copied EC2 route table that is associated with the remediation action. |

### EC2CreateRouteAction

- Kind: structure
- Information about the CreateRoute action in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of CreateRoute action in Amazon EC2. |
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv4 CIDR address block used for the destination match. |
| `DestinationPrefixListId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the ID of a prefix list used for the destination match. |
| `DestinationIpv6CidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv6 CIDR block destination. |
| `VpcEndpointId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | Information about the ID of a VPC endpoint. Supported for Gateway Load Balancer endpoints only. |
| `GatewayId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | Information about the ID of an internet gateway or virtual private gateway attached to your VPC. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the ID of the route table for the route. |

### EC2CreateRouteTableAction

- Kind: structure
- Information about the CreateRouteTable action in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the CreateRouteTable action. |
| `VpcId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the ID of a VPC. |

### EC2DeleteRouteAction

- Kind: structure
- Information about the DeleteRoute action in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the DeleteRoute action. |
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv4 CIDR range for the route. The value you specify must match the CIDR for the route exactly. |
| `DestinationPrefixListId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the ID of the prefix list for the route. |
| `DestinationIpv6CidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv6 CIDR range for the route. The value you specify must match the CIDR for the route exactly. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the ID of the route table. |

### EC2ReplaceRouteAction

- Kind: structure
- Information about the ReplaceRoute action in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the ReplaceRoute action in Amazon EC2. |
| `DestinationCidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv4 CIDR address block used for the destination match. The value that you provide must match the CIDR of an existing route in the table. |
| `DestinationPrefixListId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the ID of the prefix list for the route. |
| `DestinationIpv6CidrBlock` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv6 CIDR address block used for the destination match. The value that you provide must match the CIDR of an existing route in the table. |
| `GatewayId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | Information about the ID of an internet gateway or virtual private gateway. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the ID of the route table. |

### EC2ReplaceRouteTableAssociationAction

- Kind: structure
- Information about the ReplaceRouteTableAssociation action in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the ReplaceRouteTableAssociation action in Amazon EC2. |
| `AssociationId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the association ID. |
| `RouteTableId` | [ActionTarget](shapes-1.md#actiontarget) | yes |  | Information about the ID of the new route table to associate with the subnet. |

### EntryDescription

- Kind: structure
- Describes a single rule in a network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntryDetail` | [NetworkAclEntry](shapes-1.md#networkaclentry) | no |  | Describes a rule in a network ACL.<br>Each network ACL has a set of numbered ingress rules and a separate set of numbered egress rules. When determining whether a packet should be allowed in or out of a subnet associated with the network ACL, Amazon Web Services processes the entries in the network ACL according to the rule numbers, in ascending order.<br>When you manage an individual network ACL, you explicitly specify the rule numbers. When you specify the network ACL rules in a Firewall Manager policy, you provide the rules to run first, in the order that you want them to run, and the rules to run last, in the order that you want them to run. Firewall Manager assigns the rule numbers for you when you save the network ACL policy specification. |
| `EntryRuleNumber` | integer | no | range 0..2147483647; model default `0` | The rule number for the entry. ACL entries are processed in ascending order by rule number. In a Firewall Manager network ACL policy, Firewall Manager assigns rule numbers. |
| `EntryType` | [EntryType](shapes-1.md#entrytype) | no |  | Specifies whether the entry is managed by Firewall Manager or by a user, and, for Firewall Manager-managed entries, specifies whether the entry is among those that run first in the network ACL or those that run last. |

### EntryType

- Kind: enum

| Value | Description |
|---|---|
| `FMS_MANAGED_FIRST_ENTRY` |  |
| `FMS_MANAGED_LAST_ENTRY` |  |
| `CUSTOM_ENTRY` |  |

### EntryViolation

- Kind: structure
- Detailed information about an entry violation in a network ACL. The violation is against the network ACL specification inside the Firewall Manager network ACL policy. This data object is part of `InvalidNetworkAclEntriesViolation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpectedEntry` | [EntryDescription](shapes-1.md#entrydescription) | no |  | The Firewall Manager-managed network ACL entry that is involved in the entry violation. |
| `ExpectedEvaluationOrder` | string | no | length 0..1024 | The evaluation location within the ordered list of entries where the `ExpectedEntry` should be, according to the network ACL policy specifications. |
| `ActualEvaluationOrder` | string | no | length 0..1024 | The evaluation location within the ordered list of entries where the `ExpectedEntry` is currently located. |
| `EntryAtExpectedEvaluationOrder` | [EntryDescription](shapes-1.md#entrydescription) | no |  | The entry that's currently in the `ExpectedEvaluationOrder` location, in place of the expected entry. |
| `EntriesWithConflicts` | list<[EntryDescription](shapes-1.md#entrydescription)> | no |  | The list of entries that are in conflict with `ExpectedEntry`. |
| `EntryViolationReasons` | list<[EntryViolationReason](shapes-1.md#entryviolationreason)> | no |  | Descriptions of the violations that Firewall Manager found for these entries. |

### EntryViolationReason

- Kind: enum

| Value | Description |
|---|---|
| `MISSING_EXPECTED_ENTRY` |  |
| `INCORRECT_ENTRY_ORDER` |  |
| `ENTRY_CONFLICT` |  |

### EvaluationResult

- Kind: structure
- Describes the compliance status for the account. An account is considered noncompliant if it includes resources that are not protected by the specified policy or that don't comply with the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceStatus` | [PolicyComplianceStatusType](shapes-1.md#policycompliancestatustype) | no |  | Describes an Amazon Web Services account's compliance with the Firewall Manager policy. |
| `ViolatorCount` | long | no | range 0..; model default `0` | The number of resources that are noncompliant with the specified policy. For WAF and Shield Advanced policies, a resource is considered noncompliant if it is not associated with the policy. For security group policies, a resource is considered noncompliant if it doesn't comply with the rules of the policy and remediation is disabled or not possible. |
| `EvaluationLimitExceeded` | boolean | no | model default `false` | Indicates that over 100 resources are noncompliant with the Firewall Manager policy. |

### ExpectedRoute

- Kind: structure
- Information about the expected route in the route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpV4Cidr` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv4 CIDR block. |
| `PrefixListId` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the ID of the prefix list for the route. |
| `IpV6Cidr` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | Information about the IPv6 CIDR block. |
| `ContributingSubnets` | list<string> | no |  | Information about the contributing subnets. |
| `AllowedTargets` | list<string> | no |  | Information about the allowed targets. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the route table ID. |

### FMSPolicyUpdateFirewallCreationConfigAction

- Kind: structure
- Contains information about the actions that you can take to remediate scope violations caused by your policy's `FirewallCreationConfig`. `FirewallCreationConfig` is an optional configuration that you can use to choose which Availability Zones Firewall Manager creates Network Firewall endpoints in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Describes the remedial action. |
| `FirewallCreationConfig` | string | no | length 1..30000; pattern `^((?!\\[nr]).)+$` | A `FirewallCreationConfig` that you can copy into your current policy's [SecurityServiceData](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_SecurityServicePolicyData.html) in order to remedy scope violations. |

### FailedItem

- Kind: structure
- Details of a resource that failed when trying to update it's association to a resource set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `URI` | string | no | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The univeral resource indicator (URI) of the resource that failed. |
| `Reason` | [FailedItemReason](shapes-1.md#faileditemreason) | no |  | The reason the resource's association could not be updated. |

### FailedItemReason

- Kind: enum

| Value | Description |
|---|---|
| `NOT_VALID_ARN` |  |
| `NOT_VALID_PARTITION` |  |
| `NOT_VALID_REGION` |  |
| `NOT_VALID_SERVICE` |  |
| `NOT_VALID_RESOURCE_TYPE` |  |
| `NOT_VALID_ACCOUNT_ID` |  |

### FirewallDeploymentModel

- Kind: enum

| Value | Description |
|---|---|
| `CENTRALIZED` |  |
| `DISTRIBUTED` |  |

### FirewallSubnetIsOutOfScopeViolation

- Kind: structure
- Contains details about the firewall subnet that violates the policy scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the firewall subnet that violates the policy scope. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The VPC ID of the firewall subnet that violates the policy scope. |
| `SubnetAvailabilityZone` | string | no | length 0..1024 | The Availability Zone of the firewall subnet that violates the policy scope. |
| `SubnetAvailabilityZoneId` | string | no | length 0..1024 | The Availability Zone ID of the firewall subnet that violates the policy scope. |
| `VpcEndpointId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The VPC endpoint ID of the firewall subnet that violates the policy scope. |

### FirewallSubnetMissingVPCEndpointViolation

- Kind: structure
- The violation details for a firewall subnet's VPC endpoint that's deleted or missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the firewall that this VPC endpoint is associated with. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with the deleted VPC subnet. |
| `SubnetAvailabilityZone` | string | no | length 0..1024 | The name of the Availability Zone of the deleted VPC subnet. |
| `SubnetAvailabilityZoneId` | string | no | length 0..1024 | The ID of the Availability Zone of the deleted VPC subnet. |

### InternalErrorException

- Kind: structure (error, client)
- The operation failed because of a system problem, even though the request was valid. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidInputException

- Kind: structure (error, client)
- The parameters of the request were invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNetworkAclEntriesViolation

- Kind: structure
- Violation detail for the entries in a network ACL resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Vpc` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The VPC where the violation was found. |
| `Subnet` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The subnet that's associated with the network ACL. |
| `SubnetAvailabilityZone` | string | no | length 0..1024 | The Availability Zone where the network ACL is in use. |
| `CurrentAssociatedNetworkAcl` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The network ACL containing the entry violations. |
| `EntryViolations` | list<[EntryViolation](shapes-1.md#entryviolation)> | no |  | Detailed information about the entry violations in the network ACL. |

### InvalidOperationException

- Kind: structure (error, client)
- The operation failed because there was nothing to do or the operation wasn't possible. For example, you might have submitted an `AssociateAdminAccount` request for an account ID that was already set as the Firewall Manager administrator. Or you might have tried to access a Region that's disabled by default, and that you need to enable for the Firewall Manager administrator account and for Organizations before you can access it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTypeException

- Kind: structure (error, client)
- The value of the `Type` parameter is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client)
- The operation exceeds a resource limit, for example, the maximum number of `policy` objects that you can create for an Amazon Web Services account. For more information, see [Firewall Manager Limits](https://docs.aws.amazon.com/waf/latest/developerguide/fms-limits.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MarketplaceSubscriptionOnboardingStatus

- Kind: enum

| Value | Description |
|---|---|
| `NO_SUBSCRIPTION` |  |
| `NOT_COMPLETE` |  |
| `COMPLETE` |  |

### NetworkAclCommonPolicy

- Kind: structure
- Defines a Firewall Manager network ACL policy. This is used in the `PolicyOption` of a `SecurityServicePolicyData` for a `Policy`, when the `SecurityServicePolicyData` type is set to `NETWORK_ACL_COMMON`.<br>For information about network ACLs, see [Control traffic to subnets using network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon Virtual Private Cloud User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkAclEntrySet` | [NetworkAclEntrySet](shapes-1.md#networkaclentryset) | yes |  | The definition of the first and last rules for the network ACL policy. |

### NetworkAclEntry

- Kind: structure
- Describes a rule in a network ACL.<br>Each network ACL has a set of numbered ingress rules and a separate set of numbered egress rules. When determining whether a packet should be allowed in or out of a subnet associated with the network ACL, Amazon Web Services processes the entries in the network ACL according to the rule numbers, in ascending order.<br>When you manage an individual network ACL, you explicitly specify the rule numbers. When you specify the network ACL rules in a Firewall Manager policy, you provide the rules to run first, in the order that you want them to run, and the rules to run last, in the order that you want them to run. Firewall Manager assigns the rule numbers for you when you save the network ACL policy specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IcmpTypeCode` | [NetworkAclIcmpTypeCode](shapes-1.md#networkaclicmptypecode) | no |  | ICMP protocol: The ICMP type and code. |
| `Protocol` | string | yes | length 0..1024 | The protocol number. A value of "-1" means all protocols. |
| `PortRange` | [NetworkAclPortRange](shapes-1.md#networkaclportrange) | no |  | TCP or UDP protocols: The range of ports the rule applies to. |
| `CidrBlock` | string | no | length 1..1024 | The IPv4 network range to allow or deny, in CIDR notation. |
| `Ipv6CidrBlock` | string | no | length 1..1024 | The IPv6 network range to allow or deny, in CIDR notation. |
| `RuleAction` | [NetworkAclRuleAction](shapes-1.md#networkaclruleaction) | yes |  | Indicates whether to allow or deny the traffic that matches the rule. |
| `Egress` | boolean | yes |  | Indicates whether the rule is an egress, or outbound, rule (applied to traffic leaving the subnet). If it's not an egress rule, then it's an ingress, or inbound, rule. |

### NetworkAclEntrySet

- Kind: structure
- The configuration of the first and last rules for the network ACL policy, and the remediation settings for each.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirstEntries` | list<[NetworkAclEntry](shapes-1.md#networkaclentry)> | no |  | The rules that you want to run first in the Firewall Manager managed network ACLs.<br>Note:<br>Provide these in the order in which you want them to run. Firewall Manager will assign the specific rule numbers for you, in the network ACLs that it creates.<br>You must specify at least one first entry or one last entry in any network ACL policy. |
| `ForceRemediateForFirstEntries` | boolean | yes |  | Applies only when remediation is enabled for the policy as a whole. Firewall Manager uses this setting when it finds policy violations that involve conflicts between the custom entries and the policy entries.<br>If forced remediation is disabled, Firewall Manager marks the network ACL as noncompliant and does not try to remediate. For more information about the remediation behavior, see [Remediation for managed network ACLs](https://docs.aws.amazon.com/waf/latest/developerguide/network-acl-policies.html#network-acls-remediation) in the Firewall Manager Developer Guide. |
| `LastEntries` | list<[NetworkAclEntry](shapes-1.md#networkaclentry)> | no |  | The rules that you want to run last in the Firewall Manager managed network ACLs.<br>Note:<br>Provide these in the order in which you want them to run. Firewall Manager will assign the specific rule numbers for you, in the network ACLs that it creates.<br>You must specify at least one first entry or one last entry in any network ACL policy. |
| `ForceRemediateForLastEntries` | boolean | yes |  | Applies only when remediation is enabled for the policy as a whole. Firewall Manager uses this setting when it finds policy violations that involve conflicts between the custom entries and the policy entries.<br>If forced remediation is disabled, Firewall Manager marks the network ACL as noncompliant and does not try to remediate. For more information about the remediation behavior, see [Remediation for managed network ACLs](https://docs.aws.amazon.com/waf/latest/developerguide/network-acl-policies.html#network-acls-remediation) in the Firewall Manager Developer Guide. |

### NetworkAclIcmpTypeCode

- Kind: structure
- ICMP protocol: The ICMP type and code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no | range -2147483648..2147483647 | ICMP code. |
| `Type` | integer | no | range -2147483648..2147483647 | ICMP type. |

### NetworkAclPortRange

- Kind: structure
- TCP or UDP protocols: The range of ports the rule applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no | range 0..65535 | The beginning port number of the range. |
| `To` | integer | no | range 0..65535 | The ending port number of the range. |

### NetworkAclRuleAction

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `deny` |  |

### NetworkFirewallBlackHoleRouteDetectedViolation

- Kind: structure
- Violation detail for an internet gateway route with an inactive state in the customer subnet route table or Network Firewall subnet route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The subnet that has an inactive state. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the route table ID. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |
| `ViolatingRoutes` | list<[Route](shapes-1.md#route)> | no |  | Information about the route or routes that are in violation. |

### NetworkFirewallInternetTrafficNotInspectedViolation

- Kind: structure
- Violation detail for the subnet for which internet traffic that hasn't been inspected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The subnet ID. |
| `SubnetAvailabilityZone` | string | no | length 0..1024 | The subnet Availability Zone. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the route table ID. |
| `ViolatingRoutes` | list<[Route](shapes-1.md#route)> | no |  | The route or routes that are in violation. |
| `IsRouteTableUsedInDifferentAZ` | boolean | no | model default `false` | Information about whether the route table is used in another Availability Zone. |
| `CurrentFirewallSubnetRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the subnet route table for the current firewall. |
| `ExpectedFirewallEndpoint` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The expected endpoint for the current firewall. |
| `FirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The firewall subnet ID. |
| `ExpectedFirewallSubnetRoutes` | list<[ExpectedRoute](shapes-1.md#expectedroute)> | no |  | The firewall subnet routes that are expected. |
| `ActualFirewallSubnetRoutes` | list<[Route](shapes-1.md#route)> | no |  | The actual firewall subnet routes. |
| `InternetGatewayId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The internet gateway ID. |
| `CurrentInternetGatewayRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The current route table for the internet gateway. |
| `ExpectedInternetGatewayRoutes` | list<[ExpectedRoute](shapes-1.md#expectedroute)> | no |  | The internet gateway routes that are expected. |
| `ActualInternetGatewayRoutes` | list<[Route](shapes-1.md#route)> | no |  | The actual internet gateway routes. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |

### NetworkFirewallInvalidRouteConfigurationViolation

- Kind: structure
- Violation detail for the improperly configured subnet route. It's possible there is a missing route table route, or a configuration that causes traffic to cross an Availability Zone boundary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AffectedSubnets` | list<string> | no |  | The subnets that are affected. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The route table ID. |
| `IsRouteTableUsedInDifferentAZ` | boolean | no | model default `false` | Information about whether the route table is used in another Availability Zone. |
| `ViolatingRoute` | [Route](shapes-1.md#route) | no |  | The route that's in violation. |
| `CurrentFirewallSubnetRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The subnet route table for the current firewall. |
| `ExpectedFirewallEndpoint` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The firewall endpoint that's expected. |
| `ActualFirewallEndpoint` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The actual firewall endpoint. |
| `ExpectedFirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The expected subnet ID for the firewall. |
| `ActualFirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The actual subnet ID for the firewall. |
| `ExpectedFirewallSubnetRoutes` | list<[ExpectedRoute](shapes-1.md#expectedroute)> | no |  | The firewall subnet routes that are expected. |
| `ActualFirewallSubnetRoutes` | list<[Route](shapes-1.md#route)> | no |  | The actual firewall subnet routes that are expected. |
| `InternetGatewayId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The internet gateway ID. |
| `CurrentInternetGatewayRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The route table for the current internet gateway. |
| `ExpectedInternetGatewayRoutes` | list<[ExpectedRoute](shapes-1.md#expectedroute)> | no |  | The expected routes for the internet gateway. |
| `ActualInternetGatewayRoutes` | list<[Route](shapes-1.md#route)> | no |  | The actual internet gateway routes. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |

### NetworkFirewallMissingExpectedRTViolation

- Kind: structure
- Violation detail for Network Firewall for a subnet that's not associated to the expected Firewall Manager managed route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the Network Firewall or VPC resource that's in violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a violating subnet. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of a violating subnet. |
| `CurrentRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the current route table that's associated with the subnet, if one is available. |
| `ExpectedRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the route table that should be associated with the subnet. |

### NetworkFirewallMissingExpectedRoutesViolation

- Kind: structure
- Violation detail for an expected route missing in Network Firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The target of the violation. |
| `ExpectedRoutes` | list<[ExpectedRoute](shapes-1.md#expectedroute)> | no |  | The expected routes. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |

### NetworkFirewallMissingFirewallViolation

- Kind: structure
- Violation detail for Network Firewall for a subnet that doesn't have a Firewall Manager managed firewall in its VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the Network Firewall or VPC resource that's in violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a violating subnet. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of a violating subnet. |
| `TargetViolationReason` | string | no | length 0..256; pattern `^\w+$` | The reason the resource has this violation, if one is available. |

### NetworkFirewallMissingSubnetViolation

- Kind: structure
- Violation detail for Network Firewall for an Availability Zone that's missing the expected Firewall Manager managed subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the Network Firewall or VPC resource that's in violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a violating subnet. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of a violating subnet. |
| `TargetViolationReason` | string | no | length 0..256; pattern `^\w+$` | The reason the resource has this violation, if one is available. |

### NetworkFirewallOverrideAction

- Kind: enum

| Value | Description |
|---|---|
| `DROP_TO_ALERT` |  |

### NetworkFirewallPolicy

- Kind: structure
- Configures the firewall policy deployment model of Network Firewall. For information about Network Firewall deployment models, see [Network Firewall example architectures with routing](https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html) in the Network Firewall Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDeploymentModel` | [FirewallDeploymentModel](shapes-1.md#firewalldeploymentmodel) | no |  | Defines the deployment model to use for the firewall policy. To use a distributed model, set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `NULL`. |

### NetworkFirewallPolicyDescription

- Kind: structure
- The definition of the Network Firewall firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatelessRuleGroups` | list<[StatelessRuleGroup](shapes-1.md#statelessrulegroup)> | no |  | The stateless rule groups that are used in the Network Firewall firewall policy. |
| `StatelessDefaultActions` | list<string> | no |  | The actions to take on packets that don't match any of the stateless rule groups. |
| `StatelessFragmentDefaultActions` | list<string> | no |  | The actions to take on packet fragments that don't match any of the stateless rule groups. |
| `StatelessCustomActions` | list<string> | no |  | Names of custom actions that are available for use in the stateless default actions settings. |
| `StatefulRuleGroups` | list<[StatefulRuleGroup](shapes-1.md#statefulrulegroup)> | no |  | The stateful rule groups that are used in the Network Firewall firewall policy. |
| `StatefulDefaultActions` | list<string> | no |  | The default actions to take on a packet that doesn't match any stateful rules. The stateful default action is optional, and is only valid when using the strict rule order.<br>Valid values of the stateful default action:<br>- aws:drop_strict<br>- aws:drop_established<br>- aws:alert_strict<br>- aws:alert_established |
| `StatefulEngineOptions` | [StatefulEngineOptions](shapes-1.md#statefulengineoptions) | no |  | Additional options governing how Network Firewall handles stateful rules. The stateful rule groups that you use in your policy must have stateful rule options settings that are compatible with these settings. |

### NetworkFirewallPolicyModifiedViolation

- Kind: structure
- Violation detail for Network Firewall for a firewall policy that has a different NetworkFirewallPolicyDescription than is required by the Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the Network Firewall or VPC resource that's in violation. |
| `CurrentPolicyDescription` | [NetworkFirewallPolicyDescription](shapes-1.md#networkfirewallpolicydescription) | no |  | The policy that's currently in use in the individual account. |
| `ExpectedPolicyDescription` | [NetworkFirewallPolicyDescription](shapes-1.md#networkfirewallpolicydescription) | no |  | The policy that should be in use in the individual account in order to be compliant. |

### NetworkFirewallStatefulRuleGroupOverride

- Kind: structure
- The setting that allows the policy owner to change the behavior of the rule group within a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [NetworkFirewallOverrideAction](shapes-1.md#networkfirewalloverrideaction) | no |  | The action that changes the rule group from `DROP` to `ALERT`. This only applies to managed rule groups. |

### NetworkFirewallUnexpectedFirewallRoutesViolation

- Kind: structure
- Violation detail for an unexpected route that's present in a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The subnet ID for the firewall. |
| `ViolatingRoutes` | list<[Route](shapes-1.md#route)> | no |  | The routes that are in violation. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the route table. |
| `FirewallEndpoint` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The endpoint of the firewall. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |

### NetworkFirewallUnexpectedGatewayRoutesViolation

- Kind: structure
- Violation detail for an unexpected gateway route that’s present in a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the gateway ID. |
| `ViolatingRoutes` | list<[Route](shapes-1.md#route)> | no |  | The routes that are in violation. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the route table. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Information about the VPC ID. |

### OrganizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONBOARDING` |  |
| `ONBOARDING_COMPLETE` |  |
| `OFFBOARDING` |  |
| `OFFBOARDING_COMPLETE` |  |

### OrganizationalUnitScope

- Kind: structure
- Defines the Organizations organizational units (OUs) that the specified Firewall Manager administrator can apply policies to. For more information about OUs in Organizations, see [Managing organizational units (OUs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_ous.html) in the Organizations User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnits` | list<string> | no |  | The list of OUs within the organization that the specified Firewall Manager administrator either can or cannot apply policies to, based on the value of `OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits`. If `OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits` is set to `true`, then the Firewall Manager administrator can apply policies to all OUs in the organization except for the OUs in this list. If `OrganizationalUnitScope$ExcludeSpecifiedOrganizationalUnits` is set to `false`, then the Firewall Manager administrator can only apply policies to the OUs in this list. |
| `AllOrganizationalUnitsEnabled` | boolean | no | model default `false` | A boolean value that indicates if the administrator can apply policies to all OUs within an organization. If true, the administrator can manage all OUs within the organization. You can either enable management of all OUs through this operation, or you can specify OUs to manage in `OrganizationalUnitScope$OrganizationalUnits`. You cannot specify both. |
| `ExcludeSpecifiedOrganizationalUnits` | boolean | no | model default `false` | A boolean value that excludes the OUs in `OrganizationalUnitScope$OrganizationalUnits` from the administrator's scope. If true, the Firewall Manager administrator can apply policies to all OUs in the organization except for the OUs listed in `OrganizationalUnitScope$OrganizationalUnits`. You can either specify a list of OUs to exclude by `OrganizationalUnitScope$OrganizationalUnits`, or you can enable management of all OUs by `OrganizationalUnitScope$AllOrganizationalUnitsEnabled`. You cannot specify both. |

### PartialMatch

- Kind: structure
- The reference rule that partially matches the `ViolationTarget` rule and violation reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reference` | string | no |  | The reference rule from the primary security group of the Firewall Manager policy. |
| `TargetViolationReasons` | list<string> | no |  | The violation reason. |

### Policy

- Kind: structure
- An Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy. |
| `PolicyName` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the Firewall Manager policy. |
| `PolicyUpdateToken` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for each update to the policy. When issuing a `PutPolicy` request, the `PolicyUpdateToken` in the request must match the `PolicyUpdateToken` of the current policy version. To get the `PolicyUpdateToken` of the current policy version, use a `GetPolicy` request. |
| `SecurityServicePolicyData` | [SecurityServicePolicyData](shapes-1.md#securityservicepolicydata) | yes |  | Details about the security service that is being used to protect the resources. |
| `ResourceType` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The type of resource protected by or in scope of the policy. This is in the format shown in the [Amazon Web Services Resource Types Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html). To apply this policy to multiple resource types, specify a resource type of `ResourceTypeList` and then specify the resource types in a `ResourceTypeList`.<br>The following are valid resource types for each Firewall Manager policy type:<br>- Amazon Web Services WAF Classic - `AWS::ApiGateway::Stage`, `AWS::CloudFront::Distribution`, and `AWS::ElasticLoadBalancingV2::LoadBalancer`.<br>- WAF - `AWS::ApiGateway::Stage`, `AWS::ElasticLoadBalancingV2::LoadBalancer`, and `AWS::CloudFront::Distribution`.<br>- Shield Advanced - `AWS::ElasticLoadBalancingV2::LoadBalancer`, `AWS::ElasticLoadBalancing::LoadBalancer`, `AWS::EC2::EIP`, and `AWS::CloudFront::Distribution`.<br>- Network ACL - `AWS::EC2::Subnet`.<br>- Security group usage audit - `AWS::EC2::SecurityGroup`.<br>- Security group content audit - `AWS::EC2::SecurityGroup`, `AWS::EC2::NetworkInterface`, and `AWS::EC2::Instance`.<br>- DNS Firewall, Network Firewall, and third-party firewall - `AWS::EC2::VPC`. |
| `ResourceTypeList` | list<string> | no |  | An array of `ResourceType` objects. Use this only to specify multiple resource types. To specify a single resource type, use `ResourceType`. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..50 | An array of `ResourceTag` objects. |
| `ExcludeResourceTags` | boolean | yes | model default `false` | If set to `True`, resources with the tags that are specified in the `ResourceTag` array are not in scope of the policy. If set to `False`, and the `ResourceTag` array is not null, only resources with the specified tags are in scope of the policy. |
| `RemediationEnabled` | boolean | yes | model default `false` | Indicates if the policy should be automatically applied to new resources. |
| `DeleteUnusedFMManagedResources` | boolean | no | model default `false` | Indicates whether Firewall Manager should automatically remove protections from resources that leave the policy scope and clean up resources that Firewall Manager is managing for accounts when those accounts leave policy scope. For example, Firewall Manager will disassociate a Firewall Manager managed web ACL from a protected customer resource when the customer resource leaves policy scope.<br>By default, Firewall Manager doesn't remove protections or delete Firewall Manager managed resources.<br>This option is not available for Shield Advanced or WAF Classic policies. |
| `IncludeMap` | map<[CustomerPolicyScopeIdType](shapes-1.md#customerpolicyscopeidtype), list<string>> | no |  | Specifies the Amazon Web Services account IDs and Organizations organizational units (OUs) to include in the policy. Specifying an OU is the equivalent of specifying all accounts in the OU and in any of its child OUs, including any child OUs and accounts that are added at a later time.<br>You can specify inclusions or exclusions, but not both. If you specify an `IncludeMap`, Firewall Manager applies the policy to all accounts specified by the `IncludeMap`, and does not evaluate any `ExcludeMap` specifications. If you do not specify an `IncludeMap`, then Firewall Manager applies the policy to all accounts except for those specified by the `ExcludeMap`.<br>You can specify account IDs, OUs, or a combination:<br>- Specify account IDs by setting the key to `ACCOUNT`. For example, the following is a valid map: `{“ACCOUNT” : [“accountID1”, “accountID2”]}`.<br>- Specify OUs by setting the key to `ORG_UNIT`. For example, the following is a valid map: `{“ORG_UNIT” : [“ouid111”, “ouid112”]}`.<br>- Specify accounts and OUs together in a single map, separated with a comma. For example, the following is a valid map: `{“ACCOUNT” : [“accountID1”, “accountID2”], “ORG_UNIT” : [“ouid111”, “ouid112”]}`. |
| `ExcludeMap` | map<[CustomerPolicyScopeIdType](shapes-1.md#customerpolicyscopeidtype), list<string>> | no |  | Specifies the Amazon Web Services account IDs and Organizations organizational units (OUs) to exclude from the policy. Specifying an OU is the equivalent of specifying all accounts in the OU and in any of its child OUs, including any child OUs and accounts that are added at a later time.<br>You can specify inclusions or exclusions, but not both. If you specify an `IncludeMap`, Firewall Manager applies the policy to all accounts specified by the `IncludeMap`, and does not evaluate any `ExcludeMap` specifications. If you do not specify an `IncludeMap`, then Firewall Manager applies the policy to all accounts except for those specified by the `ExcludeMap`.<br>You can specify account IDs, OUs, or a combination:<br>- Specify account IDs by setting the key to `ACCOUNT`. For example, the following is a valid map: `{“ACCOUNT” : [“accountID1”, “accountID2”]}`.<br>- Specify OUs by setting the key to `ORG_UNIT`. For example, the following is a valid map: `{“ORG_UNIT” : [“ouid111”, “ouid112”]}`.<br>- Specify accounts and OUs together in a single map, separated with a comma. For example, the following is a valid map: `{“ACCOUNT” : [“accountID1”, “accountID2”], “ORG_UNIT” : [“ouid111”, “ouid112”]}`. |
| `ResourceSetIds` | list<string> | no |  | The unique identifiers of the resource sets used by the policy. |
| `PolicyDescription` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Your description of the Firewall Manager policy. |
| `PolicyStatus` | [CustomerPolicyStatus](shapes-1.md#customerpolicystatus) | no |  | Indicates whether the policy is in or out of an admin's policy or Region scope.<br>- `ACTIVE` - The administrator can manage and delete the policy.<br>- `OUT_OF_ADMIN_SCOPE` - The administrator can view the policy, but they can't edit or delete the policy. Existing policy protections stay in place. Any new resources that come into scope of the policy won't be protected. |
| `ResourceTagLogicalOperator` | [ResourceTagLogicalOperator](shapes-1.md#resourcetaglogicaloperator) | no |  | Specifies whether to combine multiple resource tags with AND, so that a resource must have all tags to be included or excluded, or OR, so that a resource must have at least one tag.<br>Default: `AND` |

### PolicyComplianceDetail

- Kind: structure
- Describes the noncompliant resources in a member account for a specific Firewall Manager policy. A maximum of 100 entries are displayed. If more than 100 resources are noncompliant, `EvaluationLimitExceeded` is set to `True`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyOwner` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account that created the Firewall Manager policy. |
| `PolicyId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy. |
| `MemberAccount` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID. |
| `Violators` | list<[ComplianceViolator](shapes-1.md#complianceviolator)> | no |  | An array of resources that aren't protected by the WAF or Shield Advanced policy or that aren't in compliance with the security group policy. |
| `EvaluationLimitExceeded` | boolean | no | model default `false` | Indicates if over 100 resources are noncompliant with the Firewall Manager policy. |
| `ExpiredAt` | timestamp | no |  | A timestamp that indicates when the returned information should be considered out of date. |
| `IssueInfoMap` | map<[DependentServiceName](shapes-1.md#dependentservicename), string> | no |  | Details about problems with dependent services, such as WAF or Config, and the error message received that indicates the problem with the service. |

### PolicyComplianceStatus

- Kind: structure
- Indicates whether the account is compliant with the specified policy. An account is considered noncompliant if it includes resources that are not protected by the policy, for WAF and Shield Advanced policies, or that are noncompliant with the policy, for security group policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyOwner` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account that created the Firewall Manager policy. |
| `PolicyId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy. |
| `PolicyName` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the Firewall Manager policy. |
| `MemberAccount` | string | no | length 1..1024; pattern `^[0-9]+$` | The member account ID. |
| `EvaluationResults` | list<[EvaluationResult](shapes-1.md#evaluationresult)> | no |  | An array of `EvaluationResult` objects. |
| `LastUpdated` | timestamp | no |  | Timestamp of the last update to the `EvaluationResult` objects. |
| `IssueInfoMap` | map<[DependentServiceName](shapes-1.md#dependentservicename), string> | no |  | Details about problems with dependent services, such as WAF or Config, and the error message received that indicates the problem with the service. |

### PolicyComplianceStatusType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |

### PolicyOption

- Kind: structure
- Contains the settings to configure a network ACL policy, a Network Firewall firewall policy deployment model, or a third-party firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkFirewallPolicy` | [NetworkFirewallPolicy](shapes-1.md#networkfirewallpolicy) | no |  | Defines the deployment model to use for the firewall policy. |
| `ThirdPartyFirewallPolicy` | [ThirdPartyFirewallPolicy](shapes-1.md#thirdpartyfirewallpolicy) | no |  | Defines the policy options for a third-party firewall policy. |
| `NetworkAclCommonPolicy` | [NetworkAclCommonPolicy](shapes-1.md#networkaclcommonpolicy) | no |  | Defines a Firewall Manager network ACL policy. |

### PolicySummary

- Kind: structure
- Details of the Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyArn` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the specified policy. |
| `PolicyId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the specified policy. |
| `PolicyName` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the specified policy. |
| `ResourceType` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The type of resource protected by or in scope of the policy. This is in the format shown in the [Amazon Web Services Resource Types Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html). |
| `SecurityServiceType` | [SecurityServiceType](shapes-1.md#securityservicetype) | no |  | The service that the policy is using to protect the resources. This specifies the type of policy that is created, either an WAF policy, a Shield Advanced policy, or a security group policy. |
| `RemediationEnabled` | boolean | no | model default `false` | Indicates if the policy should be automatically applied to new resources. |
| `DeleteUnusedFMManagedResources` | boolean | no | model default `false` | Indicates whether Firewall Manager should automatically remove protections from resources that leave the policy scope and clean up resources that Firewall Manager is managing for accounts when those accounts leave policy scope. For example, Firewall Manager will disassociate a Firewall Manager managed web ACL from a protected customer resource when the customer resource leaves policy scope.<br>By default, Firewall Manager doesn't remove protections or delete Firewall Manager managed resources.<br>This option is not available for Shield Advanced or WAF Classic policies. |
| `PolicyStatus` | [CustomerPolicyStatus](shapes-1.md#customerpolicystatus) | no |  | Indicates whether the policy is in or out of an admin's policy or Region scope.<br>- `ACTIVE` - The administrator can manage and delete the policy.<br>- `OUT_OF_ADMIN_SCOPE` - The administrator can view the policy, but they can't edit or delete the policy. Existing policy protections stay in place. Any new resources that come into scope of the policy won't be protected. |

### PolicyTypeScope

- Kind: structure
- Defines the policy types that the specified Firewall Manager administrator can manage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyTypes` | list<[SecurityServiceType](shapes-1.md#securityservicetype)> | no | length 0..32 | The list of policy types that the specified Firewall Manager administrator can manage. |
| `AllPolicyTypesEnabled` | boolean | no | model default `false` | Allows the specified Firewall Manager administrator to manage all Firewall Manager policy types, except for third-party policy types. Third-party policy types can only be managed by the Firewall Manager default administrator. |

### PossibleRemediationAction

- Kind: structure
- A list of remediation actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the list of remediation actions. |
| `OrderedRemediationActions` | list<[RemediationActionWithOrder](shapes-1.md#remediationactionwithorder)> | yes |  | The ordered list of remediation actions. |
| `IsDefaultAction` | boolean | no | model default `false` | Information about whether an action is taken by default. |

### PossibleRemediationActions

- Kind: structure
- A list of possible remediation action lists. Each individual possible remediation action is a list of individual remediation actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of the possible remediation actions list. |
| `Actions` | list<[PossibleRemediationAction](shapes-1.md#possibleremediationaction)> | no |  | Information about the actions. |

### ProtocolsListData

- Kind: structure
- An Firewall Manager protocols list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager protocols list. |
| `ListName` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the Firewall Manager protocols list. |
| `ListUpdateToken` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A unique identifier for each update to the list. When you update the list, the update token must match the token of the current version of the application list. You can retrieve the update token by getting the list. |
| `CreateTime` | timestamp | no |  | The time that the Firewall Manager protocols list was created. |
| `LastUpdateTime` | timestamp | no |  | The time that the Firewall Manager protocols list was last updated. |
| `ProtocolsList` | list<string> | yes |  | An array of protocols in the Firewall Manager protocols list. |
| `PreviousProtocolsList` | map<string, list<string>> | no |  | A map of previous version numbers to their corresponding protocol arrays. |

### ProtocolsListDataSummary

- Kind: structure
- Details of the Firewall Manager protocols list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListArn` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the specified protocols list. |
| `ListId` | string | no | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the specified protocols list. |
| `ListName` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the specified protocols list. |
| `ProtocolsList` | list<string> | no |  | An array of protocols in the Firewall Manager protocols list. |

### RegionScope

- Kind: structure
- Defines the Amazon Web Services Regions that the specified Firewall Manager administrator can manage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Regions` | list<string> | no | length 0..64 | The Amazon Web Services Regions that the specified Firewall Manager administrator can perform actions in. |
| `AllRegionsEnabled` | boolean | no | model default `false` | Allows the specified Firewall Manager administrator to manage all Amazon Web Services Regions. |

### RemediationAction

- Kind: structure
- Information about an individual action you can take to remediate a violation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | A description of a remediation action. |
| `EC2CreateRouteAction` | [EC2CreateRouteAction](shapes-1.md#ec2createrouteaction) | no |  | Information about the CreateRoute action in the Amazon EC2 API. |
| `EC2ReplaceRouteAction` | [EC2ReplaceRouteAction](shapes-1.md#ec2replacerouteaction) | no |  | Information about the ReplaceRoute action in the Amazon EC2 API. |
| `EC2DeleteRouteAction` | [EC2DeleteRouteAction](shapes-1.md#ec2deleterouteaction) | no |  | Information about the DeleteRoute action in the Amazon EC2 API. |
| `EC2CopyRouteTableAction` | [EC2CopyRouteTableAction](shapes-1.md#ec2copyroutetableaction) | no |  | Information about the CopyRouteTable action in the Amazon EC2 API. |
| `EC2ReplaceRouteTableAssociationAction` | [EC2ReplaceRouteTableAssociationAction](shapes-1.md#ec2replaceroutetableassociationaction) | no |  | Information about the ReplaceRouteTableAssociation action in the Amazon EC2 API. |
| `EC2AssociateRouteTableAction` | [EC2AssociateRouteTableAction](shapes-1.md#ec2associateroutetableaction) | no |  | Information about the AssociateRouteTable action in the Amazon EC2 API. |
| `EC2CreateRouteTableAction` | [EC2CreateRouteTableAction](shapes-1.md#ec2createroutetableaction) | no |  | Information about the CreateRouteTable action in the Amazon EC2 API. |
| `FMSPolicyUpdateFirewallCreationConfigAction` | [FMSPolicyUpdateFirewallCreationConfigAction](shapes-1.md#fmspolicyupdatefirewallcreationconfigaction) | no |  | The remedial action to take when updating a firewall configuration. |
| `CreateNetworkAclAction` | [CreateNetworkAclAction](shapes-1.md#createnetworkaclaction) | no |  | Information about the `CreateNetworkAcl` action in Amazon EC2. |
| `ReplaceNetworkAclAssociationAction` | [ReplaceNetworkAclAssociationAction](shapes-1.md#replacenetworkaclassociationaction) | no |  | Information about the `ReplaceNetworkAclAssociation` action in Amazon EC2. |
| `CreateNetworkAclEntriesAction` | [CreateNetworkAclEntriesAction](shapes-1.md#createnetworkaclentriesaction) | no |  | Information about the `CreateNetworkAclEntries` action in Amazon EC2. |
| `DeleteNetworkAclEntriesAction` | [DeleteNetworkAclEntriesAction](shapes-1.md#deletenetworkaclentriesaction) | no |  | Information about the `DeleteNetworkAclEntries` action in Amazon EC2. |

### RemediationActionType

- Kind: enum

| Value | Description |
|---|---|
| `REMOVE` |  |
| `MODIFY` |  |

### RemediationActionWithOrder

- Kind: structure
- An ordered list of actions you can take to remediate a violation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RemediationAction` | [RemediationAction](shapes-1.md#remediationaction) | no |  | Information about an action you can take to remediate a violation. |
| `Order` | integer | no | range -2147483648..2147483647; model default `0` | The order of the remediation actions in the list. |

### ReplaceNetworkAclAssociationAction

- Kind: structure
- Information about the `ReplaceNetworkAclAssociation` action in Amazon EC2. This is a remediation option in `RemediationAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024 | Brief description of this remediation action. |
| `AssociationId` | [ActionTarget](shapes-1.md#actiontarget) | no |  |  |
| `NetworkAclId` | [ActionTarget](shapes-1.md#actiontarget) | no |  | The network ACL that's associated with the remediation action. |
| `FMSCanRemediate` | boolean | no | model default `false` | Indicates whether it is possible for Firewall Manager to perform this remediation action. A false value indicates that auto remediation is disabled or Firewall Manager is unable to perform the action due to a conflict of some kind. |

### Resource

- Kind: structure
- Details of a resource that is associated to an Firewall Manager resource set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `URI` | string | yes | length 1..2048; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource's universal resource indicator (URI). |
| `AccountId` | string | no | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account ID that the associated resource belongs to. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceSet

- Kind: structure
- A set of resources to include in a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 22..22; pattern `^[a-z0-9A-Z]{22}$` | A unique identifier for the resource set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Name` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The descriptive name of the resource set. You can't change the name of a resource set after you create it. |
| `Description` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A description of the resource set. |
| `UpdateToken` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An optional token that you can use for optimistic locking. Firewall Manager returns a token to your requests that access the resource set. The token marks the state of the resource set resource at the time of the request. Update tokens are not allowed when creating a resource set. After creation, each subsequent update call to the resource set requires the update token.<br>To make an unconditional change to the resource set, omit the token in your update request. Without the token, Firewall Manager performs your updates regardless of whether the resource set has changed since you last retrieved it.<br>To make a conditional change to the resource set, provide the token in your update request. Firewall Manager uses the token to ensure that the resource set hasn't changed since you last retrieved it. If it has changed, the operation fails with an `InvalidTokenException`. If this happens, retrieve the resource set again to get a current copy of it with a new token. Reapply your changes as needed, then try the operation again using the new token. |
| `ResourceTypeList` | list<string> | yes |  | Determines the resources that can be associated to the resource set. Depending on your setting for max results and the number of resource sets, a single call might not return the full list. |
| `LastUpdateTime` | timestamp | no |  | The last time that the resource set was changed. |
| `ResourceSetStatus` | [ResourceSetStatus](shapes-1.md#resourcesetstatus) | no |  | Indicates whether the resource set is in or out of an admin's Region scope.<br>- `ACTIVE` - The administrator can manage and delete the resource set.<br>- `OUT_OF_ADMIN_SCOPE` - The administrator can view the resource set, but they can't edit or delete the resource set. Existing protections stay in place. Any new resource that come into scope of the resource set won't be protected. |

### ResourceSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `OUT_OF_ADMIN_SCOPE` |  |

### ResourceSetSummary

- Kind: structure
- Summarizes the resource sets used in a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 22..22; pattern `^[a-z0-9A-Z]{22}$` | A unique identifier for the resource set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Name` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The descriptive name of the resource set. You can't change the name of a resource set after you create it. |
| `Description` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A description of the resource set. |
| `LastUpdateTime` | timestamp | no |  | The last time that the resource set was changed. |
| `ResourceSetStatus` | [ResourceSetStatus](shapes-1.md#resourcesetstatus) | no |  | Indicates whether the resource set is in or out of an admin's Region scope.<br>- `ACTIVE` - The administrator can manage and delete the resource set.<br>- `OUT_OF_ADMIN_SCOPE` - The administrator can view the resource set, but they can't edit or delete the resource set. Existing protections stay in place. Any new resource that come into scope of the resource set won't be protected. |

### ResourceTag

- Kind: structure
- The resource tags that Firewall Manager uses to determine if a particular resource should be included or excluded from the Firewall Manager policy. Tags enable you to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. Each tag consists of a key and an optional value. If you add more than one tag to a policy, you can specify whether to combine them using the logical AND operator or the logical OR operator. For more information, see [Working with Tag Editor](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/tag-editor.html).<br>Every resource tag must have a string value, either a non-empty string or an empty string. If you don't provide a value for a resource tag, Firewall Manager saves the value as an empty string: "". When Firewall Manager compares tags, it only matches two tags if they have the same key and the same value. A tag with an empty string value only matches with tags that also have an empty string value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@*\\]*)$` | The resource tag key. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@*\\]*)$` | The resource tag value. To specify an empty string value, either don't provide this or specify it as "". |

### ResourceTagLogicalOperator

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### Route

- Kind: structure
- Describes a route in a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | no |  | The type of destination for the route. |
| `TargetType` | [TargetType](shapes-1.md#targettype) | no |  | The type of target for the route. |
| `Destination` | string | no | length 0..1024 | The destination of the route. |
| `Target` | string | no | length 0..1024 | The route's target. |

### RouteHasOutOfScopeEndpointViolation

- Kind: structure
- Contains details about the route endpoint that violates the policy scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the subnet associated with the route that violates the policy scope. |
| `VpcId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The VPC ID of the route that violates the policy scope. |
| `RouteTableId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the route table. |
| `ViolatingRoutes` | list<[Route](shapes-1.md#route)> | no |  | The list of routes that violate the route table. |
| `SubnetAvailabilityZone` | string | no | length 0..1024 | The subnet's Availability Zone. |
| `SubnetAvailabilityZoneId` | string | no | length 0..1024 | The ID of the subnet's Availability Zone. |
| `CurrentFirewallSubnetRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The route table associated with the current firewall subnet. |
| `FirewallSubnetId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the firewall subnet. |
| `FirewallSubnetRoutes` | list<[Route](shapes-1.md#route)> | no |  | The list of firewall subnet routes. |
| `InternetGatewayId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the Internet Gateway. |
| `CurrentInternetGatewayRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The current route table associated with the Internet Gateway. |
| `InternetGatewayRoutes` | list<[Route](shapes-1.md#route)> | no |  | The routes in the route table associated with the Internet Gateway. |

### RuleOrder

- Kind: enum

| Value | Description |
|---|---|
| `STRICT_ORDER` |  |
| `DEFAULT_ACTION_ORDER` |  |

### SecurityGroupRemediationAction

- Kind: structure
- Remediation option for the rule specified in the `ViolationTarget`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RemediationActionType` | [RemediationActionType](shapes-1.md#remediationactiontype) | no |  | The remediation action that will be performed. |
| `Description` | string | no | length 0..1024; pattern `.*` | Brief description of the action that will be performed. |
| `RemediationResult` | [SecurityGroupRuleDescription](shapes-1.md#securitygroupruledescription) | no |  | The final state of the rule specified in the `ViolationTarget` after it is remediated. |
| `IsDefaultAction` | boolean | no | model default `false` | Indicates if the current action is the default action. |

### SecurityGroupRuleDescription

- Kind: structure
- Describes a set of permissions for a security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPV4Range` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | The IPv4 ranges for the security group rule. |
| `IPV6Range` | string | no | length 0..256; pattern `^[a-f0-9:./]+$` | The IPv6 ranges for the security group rule. |
| `PrefixListId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the prefix list for the security group rule. |
| `Protocol` | string | no | length 0..1024 | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number. |
| `FromPort` | long | no | range 0..65535 | The start of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 type number. A value of `-1` indicates all ICMP/ICMPv6 types. |
| `ToPort` | long | no | range 0..65535 | The end of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 code. A value of `-1` indicates all ICMP/ICMPv6 codes. |

### SecurityServicePolicyData

- Kind: structure
- Details about the security service that is being used to protect the resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SecurityServiceType](shapes-1.md#securityservicetype) | yes |  | The service that the policy is using to protect the resources. This specifies the type of policy that is created, either an WAF policy, a Shield Advanced policy, or a security group policy. For security group policies, Firewall Manager supports one security group for each common policy and for each content audit policy. This is an adjustable limit that you can increase by contacting Amazon Web Services Support. |
| `ManagedServiceData` | string | no | length 1..30000; pattern `^((?!\\[nr]).)+$` | Details about the service that are specific to the service type, in JSON format.<br>- Example: `DNS_FIREWALL`<br>`"{\"type\":\"DNS_FIREWALL\",\"preProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-1\",\"priority\":10}],\"postProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-2\",\"priority\":9911}]}"`<br>Note:<br>Valid values for `preProcessRuleGroups` are between 1 and 99. Valid values for `postProcessRuleGroups` are between 9901 and 10000.<br>- Example: `IMPORT_NETWORK_FIREWALL`<br>`"{\"type\":\"IMPORT_NETWORK_FIREWALL\",\"awsNetworkFirewallConfig\":{\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-west-2:000000000000:stateless-rulegroup\/rg1\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:drop\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:pass\"],\"networkFirewallStatelessCustomActions\":[],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-west-2:aws-managed:stateful-rulegroup\/ThreatSignaturesEmergingEventsStrictOrder\",\"priority\":8}],\"networkFirewallStatefulEngineOptions\":{\"ruleOrder\":\"STRICT_ORDER\"},\"networkFirewallStatefulDefaultActions\":[\"aws:drop_strict\"]}}"`<br>`"{\"type\":\"DNS_FIREWALL\",\"preProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-1\",\"priority\":10}],\"postProcessRuleGroups\":[{\"ruleGroupId\":\"rslvr-frg-2\",\"priority\":9911}]}"`<br>Note:<br>Valid values for `preProcessRuleGroups` are between 1 and 99. Valid values for `postProcessRuleGroups` are between 9901 and 10000.<br>- Example: `NETWORK_FIREWALL` - Centralized deployment model<br>`"{\"type\":\"NETWORK_FIREWALL\",\"awsNetworkFirewallConfig\":{\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateless-rulegroup/test\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessCustomActions\":[{\"actionName\":\"customActionName\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"metricdimensionvalue\"}]}}}],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateful-rulegroup/test\"}],\"networkFirewallLoggingConfiguration\":{\"logDestinationConfigs\":[{\"logDestinationType\":\"S3\",\"logType\":\"ALERT\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}},{\"logDestinationType\":\"S3\",\"logType\":\"FLOW\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}}],\"overrideExistingConfig\":true}},\"firewallDeploymentModel\":{\"centralizedFirewallDeploymentModel\":{\"centralizedFirewallOrchestrationConfig\":{\"inspectionVpcIds\":[{\"resourceId\":\"vpc-1234\",\"accountId\":\"123456789011\"}],\"firewallCreationConfig\":{\"endpointLocation\":{\"availabilityZoneConfigList\":[{\"availabilityZoneId\":null,\"availabilityZoneName\":\"us-east-1a\",\"allowedIPV4CidrList\":[\"10.0.0.0/28\"]}]}},\"allowedIPV4CidrList\":[]}}}}"`<br>To use the centralized deployment model, you must set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `CENTRALIZED`.<br>- Example: `NETWORK_FIREWALL` - Distributed deployment model with automatic Availability Zone configuration<br>`"{\"type\":\"NETWORK_FIREWALL\",\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateless-rulegroup/test\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessCustomActions\":[{\"actionName\":\"customActionName\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"metricdimensionvalue\"}]}}}],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateful-rulegroup/test\"}],\"networkFirewallOrchestrationConfig\":{\"singleFirewallEndpointPerVPC\":false,\"allowedIPV4CidrList\":[\"10.0.0.0/28\",\"192.168.0.0/28\"],\"routeManagementAction\":\"OFF\"},\"networkFirewallLoggingConfiguration\":{\"logDestinationConfigs\":[{\"logDestinationType\":\"S3\",\"logType\":\"ALERT\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}},{\"logDestinationType\":\"S3\",\"logType\":\"FLOW\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}}],\"overrideExistingConfig\":true}}"`<br>With automatic Availbility Zone configuration, Firewall Manager chooses which Availability Zones to create the endpoints in. To use the distributed deployment model, you must set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `NULL`.<br>- Example: `NETWORK_FIREWALL` - Distributed deployment model with automatic Availability Zone configuration and route management<br>`"{\"type\":\"NETWORK_FIREWALL\",\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateless-rulegroup/test\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessCustomActions\":[{\"actionName\":\"customActionName\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"metricdimensionvalue\"}]}}}],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateful-rulegroup/test\"}],\"networkFirewallOrchestrationConfig\":{\"singleFirewallEndpointPerVPC\":false,\"allowedIPV4CidrList\":[\"10.0.0.0/28\",\"192.168.0.0/28\"],\"routeManagementAction\":\"MONITOR\",\"routeManagementTargetTypes\":[\"InternetGateway\"]},\"networkFirewallLoggingConfiguration\":{\"logDestinationConfigs\":[{\"logDestinationType\":\"S3\",\"logType\":\"ALERT\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}},{\"logDestinationType\":\"S3\",\"logType\": \"FLOW\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}}],\"overrideExistingConfig\":true}}"`<br>To use the distributed deployment model, you must set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `NULL`.<br>- Example: `NETWORK_FIREWALL` - Distributed deployment model with custom Availability Zone configuration<br>`"{\"type\":\"NETWORK_FIREWALL\",\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateless-rulegroup/test\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:forward_to_sfe\",\"fragmentcustomactionname\"],\"networkFirewallStatelessCustomActions\":[{\"actionName\":\"customActionName\", \"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"metricdimensionvalue\"}]}}},{\"actionName\":\"fragmentcustomactionname\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"fragmentmetricdimensionvalue\"}]}}}],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateful-rulegroup/test\"}],\"networkFirewallOrchestrationConfig\":{\"firewallCreationConfig\":{ \"endpointLocation\":{\"availabilityZoneConfigList\":[{\"availabilityZoneName\":\"us-east-1a\",\"allowedIPV4CidrList\":[\"10.0.0.0/28\"]},{\"availabilityZoneName\":\"us-east-1b\",\"allowedIPV4CidrList\":[ \"10.0.0.0/28\"]}]} },\"singleFirewallEndpointPerVPC\":false,\"allowedIPV4CidrList\":null,\"routeManagementAction\":\"OFF\",\"networkFirewallLoggingConfiguration\":{\"logDestinationConfigs\":[{\"logDestinationType\":\"S3\",\"logType\":\"ALERT\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}},{\"logDestinationType\":\"S3\",\"logType\":\"FLOW\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}}],\"overrideExistingConfig\":boolean}}"`<br>With custom Availability Zone configuration, you define which specific Availability Zones to create endpoints in by configuring `firewallCreationConfig`. To configure the Availability Zones in `firewallCreationConfig`, specify either the `availabilityZoneName` or `availabilityZoneId` parameter, not both parameters.<br>To use the distributed deployment model, you must set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `NULL`.<br>- Example: `NETWORK_FIREWALL` - Distributed deployment model with custom Availability Zone configuration and route management<br>`"{\"type\":\"NETWORK_FIREWALL\",\"networkFirewallStatelessRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateless-rulegroup/test\",\"priority\":1}],\"networkFirewallStatelessDefaultActions\":[\"aws:forward_to_sfe\",\"customActionName\"],\"networkFirewallStatelessFragmentDefaultActions\":[\"aws:forward_to_sfe\",\"fragmentcustomactionname\"],\"networkFirewallStatelessCustomActions\":[{\"actionName\":\"customActionName\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"metricdimensionvalue\"}]}}},{\"actionName\":\"fragmentcustomactionname\",\"actionDefinition\":{\"publishMetricAction\":{\"dimensions\":[{\"value\":\"fragmentmetricdimensionvalue\"}]}}}],\"networkFirewallStatefulRuleGroupReferences\":[{\"resourceARN\":\"arn:aws:network-firewall:us-east-1:123456789011:stateful-rulegroup/test\"}],\"networkFirewallOrchestrationConfig\":{\"firewallCreationConfig\":{\"endpointLocation\":{\"availabilityZoneConfigList\":[{\"availabilityZoneName\":\"us-east-1a\",\"allowedIPV4CidrList\":[\"10.0.0.0/28\"]},{\"availabilityZoneName\":\"us-east-1b\",\"allowedIPV4CidrList\":[\"10.0.0.0/28\"]}]}},\"singleFirewallEndpointPerVPC\":false,\"allowedIPV4CidrList\":null,\"routeManagementAction\":\"MONITOR\",\"routeManagementTargetTypes\":[\"InternetGateway\"],\"routeManagementConfig\":{\"allowCrossAZTrafficIfNoEndpoint\":true}},\"networkFirewallLoggingConfiguration\":{\"logDestinationConfigs\":[{\"logDestinationType\":\"S3\",\"logType\":\"ALERT\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}},{\"logDestinationType\":\"S3\",\"logType\":\"FLOW\",\"logDestination\":{\"bucketName\":\"s3-bucket-name\"}}],\"overrideExistingConfig\":boolean}}"`<br>To use the distributed deployment model, you must set [PolicyOption](https://docs.aws.amazon.com/fms/2018-01-01/APIReference/API_PolicyOption.html) to `NULL`.<br>- Example: `SECURITY_GROUPS_COMMON`<br>`"{\"type\":\"SECURITY_GROUPS_COMMON\",\"securityGroups\":[{\"id\":\"sg-03b1f67d69ed00197\"}],\"revertManualSecurityGroupChanges\":true,\"exclusiveResourceSecurityGroupManagement\":true,\"applyToAllEC2InstanceENIs\":false,\"includeSharedVPC\":true,\"enableSecurityGroupReferencesDistribution\":true}"`<br>- Example: `SECURITY_GROUPS_COMMON` - Security group tag distribution<br>`""{\"type\":\"SECURITY_GROUPS_COMMON\",\"securityGroups\":[{\"id\":\"sg-000e55995d61a06bd\"}],\"revertManualSecurityGroupChanges\":true,\"exclusiveResourceSecurityGroupManagement\":false,\"applyToAllEC2InstanceENIs\":false,\"includeSharedVPC\":false,\"enableTagDistribution\":true}""`<br>Firewall Manager automatically distributes tags from the primary group to the security groups created by this policy. To use security group tag distribution, you must also set `revertManualSecurityGroupChanges` to `true`, otherwise Firewall Manager won't be able to create the policy. When you enable `revertManualSecurityGroupChanges`, Firewall Manager identifies and reports when the security groups created by this policy become non-compliant.<br>Firewall Manager won't distribute system tags added by Amazon Web Services services into the replica security groups. System tags begin with the `aws:` prefix.<br>- Example: Shared VPCs. Apply the preceding policy to resources in shared VPCs as well as to those in VPCs that the account owns<br>`"{\"type\":\"SECURITY_GROUPS_COMMON\",\"revertManualSecurityGroupChanges\":false,\"exclusiveResourceSecurityGroupManagement\":false, \"applyToAllEC2InstanceENIs\":false,\"includeSharedVPC\":true,\"securityGroups\":[{\"id\":\" sg-000e55995d61a06bd\"}]}"`<br>- Example: `SECURITY_GROUPS_CONTENT_AUDIT`<br>`"{\"type\":\"SECURITY_GROUPS_CONTENT_AUDIT\",\"preManagedOptions\":[{\"denyProtocolAllValue\":true},{\"auditSgDirection\":{\"type\":\"ALL\"}}],\"securityGroups\":[{\"id\":\"sg-049b2393a25468971\"}],\"securityGroupAction\":{\"type\":\"ALLOW\"}}"`<br>The security group action for content audit can be `ALLOW` or `DENY`. For `ALLOW`, all in-scope security group rules must be within the allowed range of the policy's security group rules. For `DENY`, all in-scope security group rules must not contain a value or a range that matches a rule value or range in the policy security group.<br>- Example: `SECURITY_GROUPS_USAGE_AUDIT`<br>`"{\"type\":\"SECURITY_GROUPS_USAGE_AUDIT\",\"deleteUnusedSecurityGroups\":true,\"coalesceRedundantSecurityGroups\":true,\"optionalDelayForUnusedInMinutes\":60}"`<br>- Example: `SHIELD_ADVANCED` with web ACL management<br>`"{\"type\":\"SHIELD_ADVANCED\",\"optimizeUnassociatedWebACL\":true}"`<br>If you set `optimizeUnassociatedWebACL` to `true`, Firewall Manager creates web ACLs in accounts within the policy scope if the web ACLs will be used by at least one resource. Firewall Manager creates web ACLs in the accounts within policy scope only if the web ACLs will be used by at least one resource. If at any time an account comes into policy scope, Firewall Manager automatically creates a web ACL in the account if at least one resource will use the web ACL.<br>Upon enablement, Firewall Manager performs a one-time cleanup of unused web ACLs in your account. The cleanup process can take several hours. If a resource leaves policy scope after Firewall Manager creates a web ACL, Firewall Manager doesn't disassociate the resource from the web ACL. If you want Firewall Manager to clean up the web ACL, you must first manually disassociate the resources from the web ACL, and then enable the manage unused web ACLs option in your policy.<br>If you set `optimizeUnassociatedWebACL` to `false`, and Firewall Manager automatically creates an empty web ACL in each account that's within policy scope.<br>- Specification for `SHIELD_ADVANCED` for Amazon CloudFront distributions<br>`"{\"type\":\"SHIELD_ADVANCED\",\"automaticResponseConfiguration\": {\"automaticResponseStatus\":\"ENABLED\|IGNORED\|DISABLED\", \"automaticResponseAction\":\"BLOCK\|COUNT\"}, \"overrideCustomerWebaclClassic\":true\|false, \"optimizeUnassociatedWebACL\":true\|false}"`<br>For example: `"{\"type\":\"SHIELD_ADVANCED\",\"automaticResponseConfiguration\": {\"automaticResponseStatus\":\"ENABLED\", \"automaticResponseAction\":\"COUNT\"}}"`<br>The default value for `automaticResponseStatus` is `IGNORED`. The value for `automaticResponseAction` is only required when `automaticResponseStatus` is set to `ENABLED`. The default value for `overrideCustomerWebaclClassic` is `false`.<br>For other resource types that you can protect with a Shield Advanced policy, this `ManagedServiceData` configuration is an empty string.<br>- Example: `THIRD_PARTY_FIREWALL`<br>Replace `THIRD_PARTY_FIREWALL_NAME` with the name of the third-party firewall.<br>`"{ "type":"THIRD_PARTY_FIREWALL", "thirdPartyFirewall":"THIRD_PARTY_FIREWALL_NAME", "thirdPartyFirewallConfig":{ "thirdPartyFirewallPolicyList":["global-1"] }, "firewallDeploymentModel":{ "distributedFirewallDeploymentModel":{ "distributedFirewallOrchestrationConfig":{ "firewallCreationConfig":{ "endpointLocation":{ "availabilityZoneConfigList":[ { "availabilityZoneName":"${AvailabilityZone}" } ] } }, "allowedIPV4CidrList":[ ] } } } }"`<br>- Example: `WAFV2` - Account takeover prevention, Bot Control managed rule groups, optimize unassociated web ACL, and rule action override<br>`"{\"type\":\"WAFV2\",\"preProcessRuleGroups\":[{\"ruleGroupArn\":null,\"overrideAction\":{\"type\":\"NONE\"},\"managedRuleGroupIdentifier\":{\"versionEnabled\":null,\"version\":null,\"vendorName\":\"AWS\",\"managedRuleGroupName\":\"AWSManagedRulesATPRuleSet\",\"managedRuleGroupConfigs\":[{\"awsmanagedRulesATPRuleSet\":{\"loginPath\":\"/loginpath\",\"requestInspection\":{\"payloadType\":\"FORM_ENCODED\|JSON\",\"usernameField\":{\"identifier\":\"/form/username\"},\"passwordField\":{\"identifier\":\"/form/password\"}}}}]},\"ruleGroupType\":\"ManagedRuleGroup\",\"excludeRules\":[],\"sampledRequestsEnabled\":true},{\"ruleGroupArn\":null,\"overrideAction\":{\"type\":\"NONE\"},\"managedRuleGroupIdentifier\":{\"versionEnabled\":null,\"version\":null,\"vendorName\":\"AWS\",\"managedRuleGroupName\":\"AWSManagedRulesBotControlRuleSet\",\"managedRuleGroupConfigs\":[{\"awsmanagedRulesBotControlRuleSet\":{\"inspectionLevel\":\"TARGETED\|COMMON\"}}]},\"ruleGroupType\":\"ManagedRuleGroup\",\"excludeRules\":[],\"sampledRequestsEnabled\":true,\"ruleActionOverrides\":[{\"name\":\"Rule1\",\"actionToUse\":{\"allow\|block\|count\|captcha\|challenge\":{}}},{\"name\":\"Rule2\",\"actionToUse\":{\"allow\|block\|count\|captcha\|challenge\":{}}}]}],\"postProcessRuleGroups\":[],\"defaultAction\":{\"type\":\"ALLOW\"},\"customRequestHandling\":null,\"customResponse\":null,\"overrideCustomerWebACLAssociation\":false,\"loggingConfiguration\":null,\"sampledRequestsEnabledForDefaultActions\":true,\"optimizeUnassociatedWebACL\":true}"`<br>- Bot Control - For information about `AWSManagedRulesBotControlRuleSet` managed rule groups, see [AWSManagedRulesBotControlRuleSet](https://docs.aws.amazon.com/waf/latest/APIReference/API_AWSManagedRulesBotControlRuleSet.html) in the WAF API Reference.<br>- Fraud Control account takeover prevention (ATP) - For information about the properties available for `AWSManagedRulesATPRuleSet` managed rule groups, see [AWSManagedRulesATPRuleSet](https://docs.aws.amazon.com/waf/latest/APIReference/API_AWSManagedRulesATPRuleSet.html) in the WAF API Reference.<br>- Optimize unassociated web ACL - If you set `optimizeUnassociatedWebACL` to `true`, Firewall Manager creates web ACLs in accounts within the policy scope if the web ACLs will be used by at least one resource. Firewall Manager creates web ACLs in the accounts within policy scope only if the web ACLs will be used by at least one resource. If at any time an account comes into policy scope, Firewall Manager automatically creates a web ACL in the account if at least one resource will use the web ACL.<br>Upon enablement, Firewall Manager performs a one-time cleanup of unused web ACLs in your account. The cleanup process can take several hours. If a resource leaves policy scope after Firewall Manager creates a web ACL, Firewall Manager disassociates the resource from the web ACL, but won't clean up the unused web ACL. Firewall Manager only cleans up unused web ACLs when you first enable management of unused web ACLs in a policy.<br>If you set `optimizeUnassociatedWebACL` to `false` Firewall Manager doesn't manage unused web ACLs, and Firewall Manager automatically creates an empty web ACL in each account that's within policy scope.<br>- Rule action overrides - Firewall Manager supports rule action overrides only for managed rule groups. To configure a `RuleActionOverrides` add the `Name` of the rule to override, and `ActionToUse`, which is the new action to use for the rule. For information about using rule action override, see [RuleActionOverride](https://docs.aws.amazon.com/waf/latest/APIReference/API_RuleActionOverride.html) in the WAF API Reference.<br>- Example: `WAFV2` - `CAPTCHA` and `Challenge` configs<br>`"{\"type\":\"WAFV2\",\"preProcessRuleGroups\":[{\"ruleGroupArn\":null,\"overrideAction\":{\"type\":\"NONE\"},\"managedRuleGroupIdentifier\":{\"versionEnabled\":null,\"version\":null,\"vendorName\":\"AWS\",\"managedRuleGroupName\":\"AWSManagedRulesAdminProtectionRuleSet\"},\"ruleGroupType\":\"ManagedRuleGroup\",\"excludeRules\":[],\"sampledRequestsEnabled\":true}],\"postProcessRuleGroups\":[],\"defaultAction\":{\"type\":\"ALLOW\"},\"customRequestHandling\":null,\"customResponse\":null,\"overrideCustomerWebACLAssociation\":false,\"loggingConfiguration\":null,\"sampledRequestsEnabledForDefaultActions\":true,\"captchaConfig\":{\"immunityTimeProperty\":{\"immunityTime\":500}},\"challengeConfig\":{\"immunityTimeProperty\":{\"immunityTime\":800}},\"tokenDomains\":[\"google.com\",\"amazon.com\"],\"associationConfig\":{\"requestBody\":{\"CLOUDFRONT\":{\"defaultSizeInspectionLimit\":\"KB_16\"}}}}"`<br>- `CAPTCHA` and `Challenge` configs - If you update the policy's values for `associationConfig`, `captchaConfig`, `challengeConfig`, or `tokenDomains`, Firewall Manager will overwrite your local web ACLs to contain the new value(s). However, if you don't update the policy's `associationConfig`, `captchaConfig`, `challengeConfig`, or `tokenDomains` values, the values in your local web ACLs will remain unchanged. For information about association configs, see [AssociationConfig](https://docs.aws.amazon.com/waf/latest/APIReference/API_AssociationConfig.html). For information about CAPTCHA and Challenge configs, see [CaptchaConfig](https://docs.aws.amazon.com/waf/latest/APIReference/API_CaptchaConfig.html) and [ChallengeConfig](https://docs.aws.amazon.com/waf/latest/APIReference/API_ChallengeConfig.html) in the WAF API Reference.<br>- `defaultSizeInspectionLimit` - Specifies the maximum size of the web request body component that an associated Amazon CloudFront distribution should send to WAF for inspection. For more information, see [DefaultSizeInspectionLimit](https://docs.aws.amazon.com/waf/latest/APIReference/API_RequestBodyAssociatedResourceTypeConfig.html#WAF-Type-RequestBodyAssociatedResourceTypeConfig-DefaultSizeInspectionLimit) in the WAF API Reference.<br>- Example: `WAFV2` - Firewall Manager support for WAF managed rule group versioning<br>`"{\"preProcessRuleGroups\":[{\"ruleGroupType\":\"ManagedRuleGroup\",\"overrideAction\":{\"type\":\"NONE\"},\"sampledRequestsEnabled\":true,\"managedRuleGroupIdentifier\":{\"managedRuleGroupName\":\"AWSManagedRulesAdminProtectionRuleSet\",\"vendorName\":\"AWS\",\"managedRuleGroupConfigs\":null}}],\"postProcessRuleGroups\":[],\"defaultAction\":{\"type\":\"ALLOW\"},\"customRequestHandling\":null,\"tokenDomains\":null,\"customResponse\":null,\"type\":\"WAFV2\",\"overrideCustomerWebACLAssociation\":false,\"sampledRequestsEnabledForDefaultActions\":true,\"optimizeUnassociatedWebACL\":true,\"webACLSource\":\"RETROFIT_EXISTING\"}"`<br>To use a specific version of a WAF managed rule group in your Firewall Manager policy, you must set `versionEnabled` to `true`, and set `version` to the version you'd like to use. If you don't set `versionEnabled` to `true`, or if you omit `versionEnabled`, then Firewall Manager uses the default version of the WAF managed rule group.<br>- Example: `WAFV2` - Logging configurations<br>`"{\"type\":\"WAFV2\",\"preProcessRuleGroups\":[{\"ruleGroupArn\":null, \"overrideAction\":{\"type\":\"NONE\"},\"managedRuleGroupIdentifier\": {\"versionEnabled\":null,\"version\":null,\"vendorName\":\"AWS\", \"managedRuleGroupName\":\"AWSManagedRulesAdminProtectionRuleSet\"} ,\"ruleGroupType\":\"ManagedRuleGroup\",\"excludeRules\":[], \"sampledRequestsEnabled\":true}],\"postProcessRuleGroups\":[], \"defaultAction\":{\"type\":\"ALLOW\"},\"customRequestHandling\" :null,\"customResponse\":null,\"overrideCustomerWebACLAssociation\" :false,\"loggingConfiguration\":{\"logDestinationConfigs\": [\"arn:aws:s3:::aws-waf-logs-example-bucket\"] ,\"redactedFields\":[],\"loggingFilterConfigs\":{\"defaultBehavior\":\"KEEP\", \"filters\":[{\"behavior\":\"KEEP\",\"requirement\":\"MEETS_ALL\", \"conditions\":[{\"actionCondition\":\"CAPTCHA\"},{\"actionCondition\": \"CHALLENGE\"}, {\"actionCondition\":\"EXCLUDED_AS_COUNT\"}]}]}},\"sampledRequestsEnabledForDefaultActions\":true}"`<br>Firewall Manager supports Amazon Kinesis Data Firehose and Amazon S3 as the `logDestinationConfigs` in your `loggingConfiguration`. For information about WAF logging configurations, see [LoggingConfiguration](https://docs.aws.amazon.com/waf/latest/APIReference/API_LoggingConfiguration.html) in the WAF API Reference<br>In the `loggingConfiguration`, you can specify one `logDestinationConfigs`. Optionally provide as many as 20 `redactedFields`. The `RedactedFieldType` must be one of `URI`, `QUERY_STRING`, `HEADER`, or `METHOD`.<br>- Example: `WAF Classic`<br>`"{\"ruleGroups\":[{\"id\":\"78cb36c0-1b5e-4d7d-82b2-cf48d3ad9659\",\"overrideAction\":{\"type\":\"NONE\"}}],\"overrideCustomerWebACLAssociation\":true,\"defaultAction\":{\"type\":\"ALLOW\"},\"type\":\"WAF\"}"` |
| `PolicyOption` | [PolicyOption](shapes-1.md#policyoption) | no |  | Contains the settings to configure a network ACL policy, a Network Firewall firewall policy deployment model, or a third-party firewall policy. |

### SecurityServiceType

- Kind: enum

| Value | Description |
|---|---|
| `WAF` |  |
| `WAFV2` |  |
| `SHIELD_ADVANCED` |  |
| `SECURITY_GROUPS_COMMON` |  |
| `SECURITY_GROUPS_CONTENT_AUDIT` |  |
| `SECURITY_GROUPS_USAGE_AUDIT` |  |
| `NETWORK_FIREWALL` |  |
| `DNS_FIREWALL` |  |
| `THIRD_PARTY_FIREWALL` |  |
| `IMPORT_NETWORK_FIREWALL` |  |
| `NETWORK_ACL_COMMON` |  |

### StatefulEngineOptions

- Kind: structure
- Configuration settings for the handling of the stateful rule groups in a Network Firewall firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleOrder` | [RuleOrder](shapes-1.md#ruleorder) | no |  | Indicates how to manage the order of stateful rule evaluation for the policy. Stateful rules are provided to the rule engine as Suricata compatible strings, and Suricata evaluates them based on certain settings. For more information, see [Evaluation order for stateful rules](https://docs.aws.amazon.com/network-firewall/latest/developerguide/suricata-rule-evaluation-order.html) in the Network Firewall Developer Guide.<br>Default: `DEFAULT_ACTION_ORDER` |
| `StreamExceptionPolicy` | [StreamExceptionPolicy](shapes-1.md#streamexceptionpolicy) | no |  | Indicates how Network Firewall should handle traffic when a network connection breaks midstream.<br>- `DROP` - Fail closed and drop all subsequent traffic going to the firewall.<br>- `CONTINUE` - Continue to apply rules to subsequent traffic without context from traffic before the break. This impacts the behavior of rules that depend on context. For example, with a stateful rule that drops HTTP traffic, Network Firewall won't match subsequent traffic because the it won't have the context from session initialization, which defines the application layer protocol as HTTP. However, a TCP-layer rule using a `flow:stateless` rule would still match, and so would the `aws:drop_strict` default action.<br>- `REJECT` - Fail closed and drop all subsequent traffic going to the firewall. With this option, Network Firewall also sends a TCP reject packet back to the client so the client can immediately establish a new session. With the new session, Network Firewall will have context and will apply rules appropriately.<br>For applications that are reliant on long-lived TCP connections that trigger Gateway Load Balancer idle timeouts, this is the recommended setting.<br>- `FMS_IGNORE` - Firewall Manager doesn't monitor or modify the Network Firewall stream exception policy settings.<br>For more information, see [Stream exception policy in your firewall policy](https://docs.aws.amazon.com/network-firewall/latest/developerguide/stream-exception-policy.html) in the Network Firewall Developer Guide.<br>Default: `FMS_IGNORE` |

### StatefulRuleGroup

- Kind: structure
- Network Firewall stateful rule group, used in a NetworkFirewallPolicyDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The name of the rule group. |
| `ResourceId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the rule group. |
| `Priority` | integer | no |  | An integer setting that indicates the order in which to run the stateful rule groups in a single Network Firewall firewall policy. This setting only applies to firewall policies that specify the `STRICT_ORDER` rule order in the stateful engine options settings.<br>Network Firewall evalutes each stateful rule group against a packet starting with the group that has the lowest priority setting. You must ensure that the priority settings are unique within each policy. For information about<br>You can change the priority settings of your rule groups at any time. To make it easier to insert rule groups later, number them so there's a wide range in between, for example use 100, 200, and so on. |
| `Override` | [NetworkFirewallStatefulRuleGroupOverride](shapes-1.md#networkfirewallstatefulrulegroupoverride) | no |  | The action that allows the policy owner to override the behavior of the rule group within a policy. |

### StatelessRuleGroup

- Kind: structure
- Network Firewall stateless rule group, used in a NetworkFirewallPolicyDescription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The name of the rule group. |
| `ResourceId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the rule group. |
| `Priority` | integer | no | range 1..65535 | The priority of the rule group. Network Firewall evaluates the stateless rule groups in a firewall policy starting from the lowest priority setting. |

### StreamExceptionPolicy

- Kind: enum

| Value | Description |
|---|---|
| `DROP` |  |
| `CONTINUE` |  |
| `REJECT` |  |
| `FMS_IGNORE` |  |

### Tag

- Kind: structure
- A collection of key:value pairs associated with an Amazon Web Services resource. The key:value pair can be anything you define. Typically, the tag key represents a category (such as "environment") and the tag value represents a specific value within that category (such as "test," "development," or "production"). You can add up to 50 tags to each Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Part of the key:value pair that defines a tag. You can use a tag key to describe a category of information, such as "customer." Tag keys are case-sensitive. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Part of the key:value pair that defines a tag. You can use a tag value to describe a specific value within a category, such as "companyA" or "companyB." Tag values are case-sensitive. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `GATEWAY` |  |
| `CARRIER_GATEWAY` |  |
| `INSTANCE` |  |
| `LOCAL_GATEWAY` |  |
| `NAT_GATEWAY` |  |
| `NETWORK_INTERFACE` |  |
| `VPC_ENDPOINT` |  |
| `VPC_PEERING_CONNECTION` |  |
| `EGRESS_ONLY_INTERNET_GATEWAY` |  |
| `TRANSIT_GATEWAY` |  |

### ThirdPartyFirewall

- Kind: enum

| Value | Description |
|---|---|
| `PALO_ALTO_NETWORKS_CLOUD_NGFW` |  |
| `FORTIGATE_CLOUD_NATIVE_FIREWALL` |  |

### ThirdPartyFirewallAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONBOARDING` |  |
| `ONBOARD_COMPLETE` |  |
| `OFFBOARDING` |  |
| `OFFBOARD_COMPLETE` |  |
| `NOT_EXIST` |  |

### ThirdPartyFirewallFirewallPolicy

- Kind: structure
- Configures the third-party firewall's firewall policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallPolicyId` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The ID of the specified firewall policy. |
| `FirewallPolicyName` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the specified firewall policy. |

### ThirdPartyFirewallMissingExpectedRouteTableViolation

- Kind: structure
- The violation details for a third-party firewall that's not associated with an Firewall Manager managed route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the third-party firewall or VPC resource that's causing the violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a fireawll subnet that's causing the violation. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of the firewall subnet that's causing the violation. |
| `CurrentRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the current route table that's associated with the subnet, if one is available. |
| `ExpectedRouteTable` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the route table that should be associated with the subnet. |

### ThirdPartyFirewallMissingFirewallViolation

- Kind: structure
- The violation details about a third-party firewall's subnet that doesn't have a Firewall Manager managed firewall in its VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the third-party firewall that's causing the violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a third-party firewall. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of the third-party firewall that's causing the violation. |
| `TargetViolationReason` | string | no | length 0..256; pattern `^\w+$` | The reason the resource is causing this violation, if a reason is available. |

### ThirdPartyFirewallMissingSubnetViolation

- Kind: structure
- The violation details for a third-party firewall for an Availability Zone that's missing the Firewall Manager managed subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationTarget` | string | no | length 0..1024; pattern `.*` | The ID of the third-party firewall or VPC resource that's causing the violation. |
| `VPC` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID of the VPC associated with a subnet that's causing the violation. |
| `AvailabilityZone` | string | no | length 0..1024 | The Availability Zone of a subnet that's causing the violation. |
| `TargetViolationReason` | string | no | length 0..256; pattern `^\w+$` | The reason the resource is causing the violation, if a reason is available. |

### ThirdPartyFirewallPolicy

- Kind: structure
- Configures the deployment model for the third-party firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallDeploymentModel` | [FirewallDeploymentModel](shapes-1.md#firewalldeploymentmodel) | no |  | Defines the deployment model to use for the third-party firewall policy. |

### ViolationReason

- Kind: enum

| Value | Description |
|---|---|
| `WEB_ACL_MISSING_RULE_GROUP` |  |
| `RESOURCE_MISSING_WEB_ACL` |  |
| `RESOURCE_INCORRECT_WEB_ACL` |  |
| `RESOURCE_MISSING_SHIELD_PROTECTION` |  |
| `RESOURCE_MISSING_WEB_ACL_OR_SHIELD_PROTECTION` |  |
| `RESOURCE_MISSING_SECURITY_GROUP` |  |
| `RESOURCE_VIOLATES_AUDIT_SECURITY_GROUP` |  |
| `SECURITY_GROUP_UNUSED` |  |
| `SECURITY_GROUP_REDUNDANT` |  |
| `FMS_CREATED_SECURITY_GROUP_EDITED` |  |
| `MISSING_FIREWALL` |  |
| `MISSING_FIREWALL_SUBNET_IN_AZ` |  |
| `MISSING_EXPECTED_ROUTE_TABLE` |  |
| `NETWORK_FIREWALL_POLICY_MODIFIED` |  |
| `FIREWALL_SUBNET_IS_OUT_OF_SCOPE` |  |
| `INTERNET_GATEWAY_MISSING_EXPECTED_ROUTE` |  |
| `FIREWALL_SUBNET_MISSING_EXPECTED_ROUTE` |  |
| `UNEXPECTED_FIREWALL_ROUTES` |  |
| `UNEXPECTED_TARGET_GATEWAY_ROUTES` |  |
| `TRAFFIC_INSPECTION_CROSSES_AZ_BOUNDARY` |  |
| `INVALID_ROUTE_CONFIGURATION` |  |
| `MISSING_TARGET_GATEWAY` |  |
| `INTERNET_TRAFFIC_NOT_INSPECTED` |  |
| `BLACK_HOLE_ROUTE_DETECTED` |  |
| `BLACK_HOLE_ROUTE_DETECTED_IN_FIREWALL_SUBNET` |  |
| `RESOURCE_MISSING_DNS_FIREWALL` |  |
| `ROUTE_HAS_OUT_OF_SCOPE_ENDPOINT` |  |
| `FIREWALL_SUBNET_MISSING_VPCE_ENDPOINT` |  |
| `INVALID_NETWORK_ACL_ENTRY` |  |
| `WEB_ACL_CONFIGURATION_OR_SCOPE_OF_USE` |  |

### WebACLHasIncompatibleConfigurationViolation

- Kind: structure
- The violation details for a web ACL whose configuration is incompatible with the Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLArn` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the web ACL. |
| `Description` | string | no | length 0..1024 | Information about the problems that Firewall Manager encountered with the web ACL configuration. |

### WebACLHasOutOfScopeResourcesViolation

- Kind: structure
- The violation details for a web ACL that's associated with at least one resource that's out of scope of the Firewall Manager policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLArn` | string | no | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The Amazon Resource Name (ARN) of the web ACL. |
| `OutOfScopeResourceList` | list<string> | no |  | An array of Amazon Resource Name (ARN) for the resources that are out of scope of the policy and are associated with the web ACL. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
