---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json
---

# Firewall Management Service data types (fms) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `fms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json#L8719-L8773 (shape `ViolationDetail`, lines 8719-8773 of the model file, verbatim):

```json
    "com.amazonaws.fms#ViolationDetail": {
      "type": "structure",
      "members": {
        "PolicyId": {
          "target": "com.amazonaws.fms#PolicyId",
          "traits": {
            "smithy.api#documentation": "<p>The ID of the Firewall Manager policy that the violation details were requested for.</p>",
            "smithy.api#required": {}
          }
        },
        "MemberAccount": {
          "target": "com.amazonaws.fms#AWSAccountId",
          "traits": {
            "smithy.api#documentation": "<p>The Amazon Web Services account that the violation details were requested for.</p>",
            "smithy.api#required": {}
          }
        },
        "ResourceId": {
          "target": "com.amazonaws.fms#ResourceId",
          "traits": {
            "smithy.api#documentation": "<p>The resource ID that the violation details were requested for.</p>",
            "smithy.api#required": {}
          }
        },
        "ResourceType": {
          "target": "com.amazonaws.fms#ResourceType",
          "traits": {
            "smithy.api#documentation": "<p>The resource type that the violation details were requested for.</p>",
            "smithy.api#required": {}
          }
        },
        "ResourceViolations": {
          "target": "com.amazonaws.fms#ResourceViolations",
          "traits": {
            "smithy.api#documentation": "<p>List of violations for the requested resource.</p>",
            "smithy.api#required": {}
          }
        },
        "ResourceTags": {
          "target": "com.amazonaws.fms#TagList",
          "traits": {
            "smithy.api#documentation": "<p>The <code>ResourceTag</code> objects associated with the resource.</p>"
          }
        },
        "ResourceDescription": {
          "target": "com.amazonaws.fms#LengthBoundedString",
          "traits": {
            "smithy.api#documentation": "<p>Brief description for the requested resource.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Violations for a resource based on the specified Firewall Manager policy and Amazon Web Services account.</p>"
      }
    },
```

## Options / Props

### ResourceViolation

- Kind: structure
- Violation detail based on resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsVPCSecurityGroupViolation` | [AwsVPCSecurityGroupViolation](shapes-1.md#awsvpcsecuritygroupviolation) | no |  | Violation detail for security groups. |
| `AwsEc2NetworkInterfaceViolation` | [AwsEc2NetworkInterfaceViolation](shapes-1.md#awsec2networkinterfaceviolation) | no |  | Violation detail for a network interface. |
| `AwsEc2InstanceViolation` | [AwsEc2InstanceViolation](shapes-1.md#awsec2instanceviolation) | no |  | Violation detail for an EC2 instance. |
| `NetworkFirewallMissingFirewallViolation` | [NetworkFirewallMissingFirewallViolation](shapes-1.md#networkfirewallmissingfirewallviolation) | no |  | Violation detail for an Network Firewall policy that indicates that a subnet has no Firewall Manager managed firewall in its VPC. |
| `NetworkFirewallMissingSubnetViolation` | [NetworkFirewallMissingSubnetViolation](shapes-1.md#networkfirewallmissingsubnetviolation) | no |  | Violation detail for an Network Firewall policy that indicates that an Availability Zone is missing the expected Firewall Manager managed subnet. |
| `NetworkFirewallMissingExpectedRTViolation` | [NetworkFirewallMissingExpectedRTViolation](shapes-1.md#networkfirewallmissingexpectedrtviolation) | no |  | Violation detail for an Network Firewall policy that indicates that a subnet is not associated with the expected Firewall Manager managed route table. |
| `NetworkFirewallPolicyModifiedViolation` | [NetworkFirewallPolicyModifiedViolation](shapes-1.md#networkfirewallpolicymodifiedviolation) | no |  | Violation detail for an Network Firewall policy that indicates that a firewall policy in an individual account has been modified in a way that makes it noncompliant. For example, the individual account owner might have deleted a rule group, changed the priority of a stateless rule group, or changed a policy default action. |
| `NetworkFirewallInternetTrafficNotInspectedViolation` | [NetworkFirewallInternetTrafficNotInspectedViolation](shapes-1.md#networkfirewallinternettrafficnotinspectedviolation) | no |  | Violation detail for the subnet for which internet traffic hasn't been inspected. |
| `NetworkFirewallInvalidRouteConfigurationViolation` | [NetworkFirewallInvalidRouteConfigurationViolation](shapes-1.md#networkfirewallinvalidrouteconfigurationviolation) | no |  | The route configuration is invalid. |
| `NetworkFirewallBlackHoleRouteDetectedViolation` | [NetworkFirewallBlackHoleRouteDetectedViolation](shapes-1.md#networkfirewallblackholeroutedetectedviolation) | no |  |  |
| `NetworkFirewallUnexpectedFirewallRoutesViolation` | [NetworkFirewallUnexpectedFirewallRoutesViolation](shapes-1.md#networkfirewallunexpectedfirewallroutesviolation) | no |  | There's an unexpected firewall route. |
| `NetworkFirewallUnexpectedGatewayRoutesViolation` | [NetworkFirewallUnexpectedGatewayRoutesViolation](shapes-1.md#networkfirewallunexpectedgatewayroutesviolation) | no |  | There's an unexpected gateway route. |
| `NetworkFirewallMissingExpectedRoutesViolation` | [NetworkFirewallMissingExpectedRoutesViolation](shapes-1.md#networkfirewallmissingexpectedroutesviolation) | no |  | Expected routes are missing from Network Firewall. |
| `DnsRuleGroupPriorityConflictViolation` | [DnsRuleGroupPriorityConflictViolation](shapes-1.md#dnsrulegrouppriorityconflictviolation) | no |  | Violation detail for a DNS Firewall policy that indicates that a rule group that Firewall Manager tried to associate with a VPC has the same priority as a rule group that's already associated. |
| `DnsDuplicateRuleGroupViolation` | [DnsDuplicateRuleGroupViolation](shapes-1.md#dnsduplicaterulegroupviolation) | no |  | Violation detail for a DNS Firewall policy that indicates that a rule group that Firewall Manager tried to associate with a VPC is already associated with the VPC and can't be associated again. |
| `DnsRuleGroupLimitExceededViolation` | [DnsRuleGroupLimitExceededViolation](shapes-1.md#dnsrulegrouplimitexceededviolation) | no |  | Violation detail for a DNS Firewall policy that indicates that the VPC reached the limit for associated DNS Firewall rule groups. Firewall Manager tried to associate another rule group with the VPC and failed. |
| `FirewallSubnetIsOutOfScopeViolation` | [FirewallSubnetIsOutOfScopeViolation](shapes-1.md#firewallsubnetisoutofscopeviolation) | no |  | Contains details about the firewall subnet that violates the policy scope. |
| `RouteHasOutOfScopeEndpointViolation` | [RouteHasOutOfScopeEndpointViolation](shapes-1.md#routehasoutofscopeendpointviolation) | no |  | Contains details about the route endpoint that violates the policy scope. |
| `ThirdPartyFirewallMissingFirewallViolation` | [ThirdPartyFirewallMissingFirewallViolation](shapes-1.md#thirdpartyfirewallmissingfirewallviolation) | no |  | The violation details for a third-party firewall that's been deleted. |
| `ThirdPartyFirewallMissingSubnetViolation` | [ThirdPartyFirewallMissingSubnetViolation](shapes-1.md#thirdpartyfirewallmissingsubnetviolation) | no |  | The violation details for a third-party firewall's subnet that's been deleted. |
| `ThirdPartyFirewallMissingExpectedRouteTableViolation` | [ThirdPartyFirewallMissingExpectedRouteTableViolation](shapes-1.md#thirdpartyfirewallmissingexpectedroutetableviolation) | no |  | The violation details for a third-party firewall that has the Firewall Manager managed route table that was associated with the third-party firewall has been deleted. |
| `FirewallSubnetMissingVPCEndpointViolation` | [FirewallSubnetMissingVPCEndpointViolation](shapes-1.md#firewallsubnetmissingvpcendpointviolation) | no |  | The violation details for a third-party firewall's VPC endpoint subnet that was deleted. |
| `InvalidNetworkAclEntriesViolation` | [InvalidNetworkAclEntriesViolation](shapes-1.md#invalidnetworkaclentriesviolation) | no |  | Violation detail for the entries in a network ACL resource. |
| `PossibleRemediationActions` | [PossibleRemediationActions](shapes-1.md#possibleremediationactions) | no |  | A list of possible remediation action lists. Each individual possible remediation action is a list of individual remediation actions. |
| `WebACLHasIncompatibleConfigurationViolation` | [WebACLHasIncompatibleConfigurationViolation](shapes-1.md#webaclhasincompatibleconfigurationviolation) | no |  | The violation details for a web ACL whose configuration is incompatible with the Firewall Manager policy. |
| `WebACLHasOutOfScopeResourcesViolation` | [WebACLHasOutOfScopeResourcesViolation](shapes-1.md#webaclhasoutofscoperesourcesviolation) | no |  | The violation details for a web ACL that's associated with at least one resource that's out of scope of the Firewall Manager policy. |

### ViolationDetail

- Kind: structure
- Violations for a resource based on the specified Firewall Manager policy and Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 36..36; pattern `^[a-z0-9A-Z-]{36}$` | The ID of the Firewall Manager policy that the violation details were requested for. |
| `MemberAccount` | string | yes | length 1..1024; pattern `^[0-9]+$` | The Amazon Web Services account that the violation details were requested for. |
| `ResourceId` | string | yes | length 1..1024; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource ID that the violation details were requested for. |
| `ResourceType` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The resource type that the violation details were requested for. |
| `ResourceViolations` | list<[ResourceViolation](shapes-2.md#resourceviolation)> | yes |  | List of violations for the requested resource. |
| `ResourceTags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The `ResourceTag` objects associated with the resource. |
| `ResourceDescription` | string | no | length 0..1024 | Brief description for the requested resource. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fms/service/2018-01-01/fms-2018-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
