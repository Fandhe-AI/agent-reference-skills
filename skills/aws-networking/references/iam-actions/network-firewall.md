---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html
---

# AWS Network Firewall IAM actions, resources and condition keys (`network-firewall`)

## Signature / Usage

Use `network-firewall:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `network-firewall` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/network-firewall/latest/developerguide/security_iam_resource-based-policy-examples.html (lines 25-40 of its Markdown twin https://docs.aws.amazon.com/network-firewall/latest/developerguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "123456789012"
            },
            "Action": [
                "network-firewall:AssociateFirewallPolicy",
                "network-firewall:ListFirewallPolicies"
            ],
            "Resource": "arn:aws:network-firewall:us-east-1:123456789012:firewall-policy/test-action"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `network-firewall:AcceptNetworkFirewallTransitGatewayAttachment` | Grants permission to accept pending Network Firewall attachments on a transit gateway | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:AssociateAvailabilityZones` | Grants permission to associate availability zones to a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:AssociateFirewallPolicy` | Grants permission to create an association between a firewall policy and a firewall | Write | Firewall\*, FirewallPolicy\*, FirewallPolicyV2\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:AssociateSubnets` | Grants permission to associate VPC subnets to a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:AttachRuleGroupsToProxyConfiguration` | Grants permission to attach proxy rule groups to a proxy configuration | Write | ProxyConfiguration\*, ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:CreateContainerAssociation` | Grants permission to create an AWS Network Firewall container association | Write | ContainerAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateFirewall` | Grants permission to create an AWS Network Firewall firewall | Write | Firewall\*, FirewallPolicy, FirewallPolicyV2 | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateFirewallPolicy` | Grants permission to create an AWS Network Firewall firewall policy | Write | FirewallPolicy\*, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateFirewallPolicyV2` | Grants permission to create an AWS Network Firewall firewall policy v2 | Write | FirewallPolicyV2\*, FirewallRuleGroup, IpsRuleGroup, TLSInspectionConfiguration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateProxy` | Grants permission to create an AWS Network Firewall proxy | Write | Proxy\*, ProxyConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateProxyConfiguration` | Grants permission to create an AWS Network Firewall proxy configuration | Write | ProxyConfiguration\*, ProxyRuleGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateProxyRuleGroup` | Grants permission to create an AWS Network Firewall proxy rule group | Write | ProxyRuleGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateProxyRules` | Grants permission to add proxy rules to a proxy rule group | Write | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:CreateRuleGroup` | Grants permission to create an AWS Network Firewall rule group | Write | FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateTLSInspectionConfiguration` | Grants permission to create an AWS Network Firewall tls inspection configuration | Write | TLSInspectionConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:CreateVpcEndpointAssociation` | Grants permission to create an AWS Network Firewall vpc endpoint association | Write | Firewall\*, VpcEndpointAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:DeleteContainerAssociation` | Grants permission to delete an AWS Network Firewall container association | Write | ContainerAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteFirewall` | Grants permission to delete a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteFirewallPolicy` | Grants permission to delete a firewall policy | Write | FirewallPolicy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteFirewallPolicyV2` | Grants permission to delete a firewall policy v2 | Write | FirewallPolicyV2\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteNetworkFirewallTransitGatewayAttachment` | Grants permission to delete Network Firewall attachments on a transit gateway | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteProxy` | Grants permission to delete a proxy | Write | Proxy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteProxyConfiguration` | Grants permission to delete a proxy configuration | Write | ProxyConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteProxyRuleGroup` | Grants permission to delete a proxy rule group | Write | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteProxyRules` | Grants permission to remove proxy rules from a proxy rule group | Write | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteResourcePolicy` | Grants permission to delete a resource policy for a firewall policy or rule group or firewall | Write | Firewall, FirewallPolicy, FirewallPolicyV2, FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteRuleGroup` | Grants permission to delete a rule group | Write | FirewallRuleGroup\*, IpsRuleGroup\*, StatefulRuleGroup\*, StatelessRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteTLSInspectionConfiguration` | Grants permission to delete a tls inspection configuration | Write | TLSInspectionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DeleteVpcEndpointAssociation` | Grants permission to delete a vpc endpoint association | Write | VpcEndpointAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeContainerAssociation` | Grants permission to retrieve the data objects that define a container association | Read | ContainerAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeFirewall` | Grants permission to retrieve the data objects that define a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeFirewallMetadata` | Grants permission to retrieve the high-level information about a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeFirewallPolicy` | Grants permission to retrieve the data objects that define a firewall policy | Read | FirewallPolicy\*, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeFirewallPolicyV2` | Grants permission to retrieve the data objects that define a firewall policy v2 | Read | FirewallPolicyV2\*, FirewallRuleGroup, IpsRuleGroup, TLSInspectionConfiguration | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeFlowOperation` | Grants permission to describe a flow operation performed on a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeLoggingConfiguration` | Grants permission to describe the logging configuration of a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeProxy` | Grants permission to retrieve the data objects that define a proxy | Read | Proxy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeProxyConfiguration` | Grants permission to retrieve the data objects that define a proxy configuration | Read | ProxyConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeProxyRule` | Grants permission to retrieve the data objects that define a proxy rule | Read | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeProxyRuleGroup` | Grants permission to retrieve the data objects that define a proxy rule group | Read | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeResourcePolicy` | Grants permission to describe a resource policy for a firewall policy or rule group or firewall | Read | Firewall, FirewallPolicy, FirewallPolicyV2, FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeRuleGroup` | Grants permission to retrieve the data objects that define a rule group | Read | FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeRuleGroupMetadata` | Grants permission to retrieve the high-level information about a rule group | Read | FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeRuleGroupSummary` | Grants permission to retrieve the summary information about a rule group | Read | FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeTLSInspectionConfiguration` | Grants permission to retrieve the data objects that define a tls inspection configuration | Read | TLSInspectionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DescribeVpcEndpointAssociation` | Grants permission to retrieve the data objects that define a vpc endpoint association | Read | VpcEndpointAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DetachRuleGroupsFromProxyConfiguration` | Grants permission to detach proxy rule groups from a proxy configuration | Write | ProxyConfiguration\*, ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DisassociateAvailabilityZones` | Grants permission to disassociate availability zones to a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:DisassociateSubnets` | Grants permission to disassociate VPC subnets from a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:GetAnalysisReportResults` | Grants permission to retrieve analysis report results of a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListAnalysisReports` | Grants permission to list firewall analysis reports | List | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListContainerAssociations` | Grants permission to retrieve the metadata for container associations | List | not listed | not listed |
| `network-firewall:ListContextStores` | Grants permission to retrieve the context stores associated with the transit gateway firewalls in an account | List | not listed | not listed |
| `network-firewall:ListFirewallPolicies` | Grants permission to retrieve the metadata for firewall policies | List | FirewallPolicy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListFirewallPoliciesV2` | Grants permission to retrieve the metadata for firewall policies v2 | List | FirewallPolicyV2\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListFirewalls` | Grants permission to retrieve the metadata for firewalls | List | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListFlowOperationResults` | Grants permission to list results from a flow operation performed on a firewall | Read | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListFlowOperations` | Grants permission to list flow operations performed on a firewall | List | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListProxies` | Grants permission to retrieve the metadata for proxies | List | Proxy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListProxyConfigurations` | Grants permission to retrieve the metadata for proxy configurations | List | ProxyConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListProxyRuleGroups` | Grants permission to retrieve the metadata for proxy rule groups | List | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListResourcesInContextStore` | Grants permission to retrieve the resource contexts recorded in a context store | List | not listed | not listed |
| `network-firewall:ListRuleGroups` | Grants permission to retrieve the metadata for rule groups | List | not listed | not listed |
| `network-firewall:ListTLSInspectionConfigurations` | Grants permission to retrieve the metadata for tls inspection configurations | List | TLSInspectionConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListTagsForResource` | Grants permission to retrieve the tags for a resource | List | ContainerAssociation, Firewall\*, FirewallPolicy\*, FirewallPolicyV2\*, FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration, VpcEndpointAssociation | `aws:ResourceTag/${TagKey}` |
| `network-firewall:ListVpcEndpointAssociations` | Grants permission to retrieve the metadata for vpc endpoint associations | List | VpcEndpointAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:PutResourcePolicy` | Grants permission to put a resource policy for a firewall policy or rule group or firewall | Write | Firewall, FirewallPolicy, FirewallPolicyV2, FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:RejectNetworkFirewallTransitGatewayAttachment` | Grants permission to reject pending Network Firewall attachments on a transit gateway | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:StartAnalysisReport` | Grants permission to start an analysis report on a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:StartFlowCapture` | Grants permission to start capture operation on a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:StartFlowFlush` | Grants permission to start flush operation on a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:TagResource` | Grants permission to attach tags to a resource | Tagging, Write | ContainerAssociation, Firewall, FirewallPolicy, FirewallPolicyV2, FirewallRuleGroup, IpsRuleGroup, Proxy, ProxyConfiguration, ProxyRuleGroup, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration, VpcEndpointAssociation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | ContainerAssociation, Firewall, FirewallPolicy, FirewallPolicyV2, FirewallRuleGroup, IpsRuleGroup, Proxy, ProxyConfiguration, ProxyRuleGroup, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration, VpcEndpointAssociation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `network-firewall:UpdateAvailabilityZoneChangeProtection` | Grants permission to add or remove availability zone change protection for a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateContainerAssociation` | Grants permission to update an AWS Network Firewall container association | Write | ContainerAssociation\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallAnalysisSettings` | Grants permission to modify firewall analysis settings of a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallDeleteProtection` | Grants permission to add or remove delete protection for a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallDescription` | Grants permission to modify the description for a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallEncryptionConfiguration` | Grants permission to modify the encryption configuration of a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallPolicy` | Grants permission to modify a firewall policy | Write | FirewallPolicy\*, StatefulRuleGroup, StatelessRuleGroup, TLSInspectionConfiguration | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallPolicyChangeProtection` | Grants permission to add or remove firewall policy change protection for a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateFirewallPolicyV2` | Grants permission to modify a firewall policy v2 | Write | FirewallPolicyV2\*, FirewallRuleGroup, IpsRuleGroup, TLSInspectionConfiguration | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateLoggingConfiguration` | Grants permission to modify the logging configuration of a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateProxy` | Grants permission to modify a proxy | Write | Proxy\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateProxyConfiguration` | Grants permission to modify a proxy configuration | Write | ProxyConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateProxyRule` | Grants permission to update an existing proxy rule on a proxy rule group | Write | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateProxyRuleGroupPriorities` | Grants permission to modify rule group priorities on a proxy configuration | Write | ProxyConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateProxyRulePriorities` | Grants permission to update proxy rule priorities within a proxy rule group | Write | ProxyRuleGroup\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateRuleGroup` | Grants permission to modify a rule group | Write | FirewallRuleGroup, IpsRuleGroup, StatefulRuleGroup, StatelessRuleGroup | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateSubnetChangeProtection` | Grants permission to add or remove subnet change protection for a firewall | Write | Firewall\* | `aws:ResourceTag/${TagKey}` |
| `network-firewall:UpdateTLSInspectionConfiguration` | Grants permission to modify a tls inspection configuration | Write | TLSInspectionConfiguration\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ContainerAssociation` | `arn:${Partition}:network-firewall:${Region}:${Account}:container-association/${Name}` | `aws:ResourceTag/${TagKey}` |
| `Firewall` | `arn:${Partition}:network-firewall:${Region}:${Account}:firewall/${Name}` | `aws:ResourceTag/${TagKey}` |
| `FirewallPolicy` | `arn:${Partition}:network-firewall:${Region}:${Account}:firewall-policy/${Name}` | `aws:ResourceTag/${TagKey}` |
| `FirewallPolicyV2` | `arn:${Partition}:network-firewall:${Region}:${Account}:firewall-policy-v2/${Name}` | `aws:ResourceTag/${TagKey}` |
| `FirewallRuleGroup` | `arn:${Partition}:network-firewall:${Region}:${Account}:firewall-rulegroup/${Name}` | `aws:ResourceTag/${TagKey}` |
| `IpsRuleGroup` | `arn:${Partition}:network-firewall:${Region}:${Account}:ips-rulegroup/${Name}` | `aws:ResourceTag/${TagKey}` |
| `Proxy` | `arn:${Partition}:network-firewall:${Region}:${Account}:proxy/${Name}` | `aws:ResourceTag/${TagKey}` |
| `ProxyConfiguration` | `arn:${Partition}:network-firewall:${Region}:${Account}:proxy-configuration/${Name}` | `aws:ResourceTag/${TagKey}` |
| `ProxyRuleGroup` | `arn:${Partition}:network-firewall:${Region}:${Account}:proxy-rule-group/${Name}` | `aws:ResourceTag/${TagKey}` |
| `StatefulRuleGroup` | `arn:${Partition}:network-firewall:${Region}:${Account}:stateful-rulegroup/${Name}` | `aws:ResourceTag/${TagKey}` |
| `StatelessRuleGroup` | `arn:${Partition}:network-firewall:${Region}:${Account}:stateless-rulegroup/${Name}` | `aws:ResourceTag/${TagKey}` |
| `TLSInspectionConfiguration` | `arn:${Partition}:network-firewall:${Region}:${Account}:tls-configuration/${Name}` | `aws:ResourceTag/${TagKey}` |
| `VpcEndpointAssociation` | `arn:${Partition}:network-firewall:${Region}:${Account}:vpc-endpoint-association/${Name}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptNetworkFirewallTransitGatewayAttachment` | not listed | `network-firewall:AcceptNetworkFirewallTransitGatewayAttachment` |
| `AssociateAvailabilityZones` | not listed | `network-firewall:AssociateAvailabilityZones` |
| `AssociateFirewallPolicy` | not listed | `network-firewall:AssociateFirewallPolicy` |
| `AssociateSubnets` | not listed | `network-firewall:AssociateSubnets` |
| `CreateContainerAssociation` | not listed | `network-firewall:CreateContainerAssociation`, `network-firewall:TagResource` |
| `CreateFirewall` | not listed | `network-firewall:AssociateFirewallPolicy`, `network-firewall:CreateFirewall`, `network-firewall:TagResource` |
| `CreateFirewallPolicy` | not listed | `network-firewall:CreateFirewallPolicy`, `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:TagResource` |
| `CreateFirewallPolicyV2` | not listed | `network-firewall:CreateFirewallPolicyV2`, `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:TagResource` |
| `CreateRuleGroup` | not listed | `network-firewall:CreateRuleGroup`, `network-firewall:TagResource` |
| `CreateTLSInspectionConfiguration` | not listed | `network-firewall:CreateTLSInspectionConfiguration`, `network-firewall:TagResource` |
| `CreateVpcEndpointAssociation` | not listed | `network-firewall:CreateVpcEndpointAssociation`, `network-firewall:ListFirewalls`, `network-firewall:TagResource` |
| `DeleteContainerAssociation` | not listed | `network-firewall:DeleteContainerAssociation` |
| `DeleteFirewall` | not listed | `network-firewall:DeleteFirewall` |
| `DeleteFirewallPolicy` | not listed | `network-firewall:DeleteFirewallPolicy` |
| `DeleteFirewallPolicyV2` | not listed | `network-firewall:DeleteFirewallPolicyV2` |
| `DeleteNetworkFirewallTransitGatewayAttachment` | not listed | `network-firewall:DeleteNetworkFirewallTransitGatewayAttachment` |
| `DeleteProxy` | not listed | `network-firewall:DeleteProxy` |
| `DeleteResourcePolicy` | not listed | `network-firewall:DeleteResourcePolicy` |
| `DeleteRuleGroup` | not listed | `network-firewall:DeleteRuleGroup` |
| `DeleteTLSInspectionConfiguration` | not listed | `network-firewall:DeleteTLSInspectionConfiguration` |
| `DeleteVpcEndpointAssociation` | not listed | `network-firewall:DeleteVpcEndpointAssociation` |
| `DescribeContainerAssociation` | not listed | `network-firewall:DescribeContainerAssociation` |
| `DescribeFirewall` | not listed | `network-firewall:DescribeFirewall` |
| `DescribeFirewallMetadata` | not listed | `network-firewall:DescribeFirewallMetadata` |
| `DescribeFirewallPolicy` | not listed | `network-firewall:DescribeFirewallPolicy` |
| `DescribeFirewallPolicyV2` | not listed | `network-firewall:DescribeFirewallPolicyV2` |
| `DescribeFlowOperation` | not listed | `network-firewall:DescribeFlowOperation` |
| `DescribeLoggingConfiguration` | not listed | `network-firewall:DescribeLoggingConfiguration` |
| `DescribeProxy` | not listed | `network-firewall:DescribeProxy` |
| `DescribeResourcePolicy` | not listed | `network-firewall:DescribeResourcePolicy` |
| `DescribeRuleGroup` | not listed | `network-firewall:DescribeRuleGroup` |
| `DescribeRuleGroupMetadata` | not listed | `network-firewall:DescribeRuleGroupMetadata` |
| `DescribeRuleGroupSummary` | not listed | `network-firewall:DescribeRuleGroupSummary` |
| `DescribeTLSInspectionConfiguration` | not listed | `network-firewall:DescribeTLSInspectionConfiguration` |
| `DescribeVpcEndpointAssociation` | not listed | `network-firewall:DescribeVpcEndpointAssociation` |
| `DisassociateAvailabilityZones` | not listed | `network-firewall:DisassociateAvailabilityZones` |
| `DisassociateSubnets` | not listed | `network-firewall:DisassociateSubnets` |
| `GetAnalysisReportResults` | not listed | `network-firewall:GetAnalysisReportResults` |
| `ListAnalysisReports` | not listed | `network-firewall:ListAnalysisReports` |
| `ListContainerAssociations` | not listed | `network-firewall:ListContainerAssociations` |
| `ListContextStores` | not listed | `network-firewall:ListContextStores` |
| `ListFirewallPolicies` | not listed | `network-firewall:ListFirewallPolicies` |
| `ListFirewallPoliciesV2` | not listed | `network-firewall:ListFirewallPoliciesV2` |
| `ListFirewalls` | not listed | `network-firewall:ListFirewalls` |
| `ListFlowOperationResults` | not listed | `network-firewall:ListFlowOperationResults` |
| `ListFlowOperations` | not listed | `network-firewall:ListFlowOperations` |
| `ListResourcesInContextStore` | not listed | `network-firewall:ListResourcesInContextStore` |
| `ListRuleGroups` | not listed | `network-firewall:ListRuleGroups` |
| `ListTLSInspectionConfigurations` | not listed | `network-firewall:ListTLSInspectionConfigurations` |
| `ListTagsForResource` | not listed | `network-firewall:ListTagsForResource` |
| `ListVpcEndpointAssociations` | not listed | `network-firewall:ListVpcEndpointAssociations` |
| `PutResourcePolicy` | not listed | `network-firewall:PutResourcePolicy` |
| `RejectNetworkFirewallTransitGatewayAttachment` | not listed | `network-firewall:RejectNetworkFirewallTransitGatewayAttachment` |
| `StartAnalysisReport` | not listed | `network-firewall:StartAnalysisReport` |
| `StartFlowCapture` | not listed | `network-firewall:StartFlowCapture` |
| `StartFlowFlush` | not listed | `network-firewall:StartFlowFlush` |
| `TagResource` | not listed | `network-firewall:TagResource` |
| `UntagResource` | not listed | `network-firewall:UntagResource` |
| `UpdateAvailabilityZoneChangeProtection` | not listed | `network-firewall:UpdateAvailabilityZoneChangeProtection` |
| `UpdateContainerAssociation` | not listed | `network-firewall:UpdateContainerAssociation` |
| `UpdateFirewallAnalysisSettings` | not listed | `network-firewall:UpdateFirewallAnalysisSettings` |
| `UpdateFirewallDeleteProtection` | not listed | `network-firewall:UpdateFirewallDeleteProtection` |
| `UpdateFirewallDescription` | not listed | `network-firewall:UpdateFirewallDescription` |
| `UpdateFirewallEncryptionConfiguration` | not listed | `network-firewall:UpdateFirewallEncryptionConfiguration` |
| `UpdateFirewallPolicy` | not listed | `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:UpdateFirewallPolicy` |
| `UpdateFirewallPolicyChangeProtection` | not listed | `network-firewall:UpdateFirewallPolicyChangeProtection` |
| `UpdateFirewallPolicyV2` | not listed | `network-firewall:ListRuleGroups`, `network-firewall:ListTLSInspectionConfigurations`, `network-firewall:UpdateFirewallPolicyV2` |
| `UpdateLoggingConfiguration` | not listed | `network-firewall:UpdateLoggingConfiguration` |
| `UpdateRuleGroup` | not listed | `network-firewall:ListContainerAssociations`, `network-firewall:UpdateRuleGroup` |
| `UpdateSubnetChangeProtection` | not listed | `network-firewall:UpdateSubnetChangeProtection` |
| `UpdateTLSInspectionConfiguration` | not listed | `network-firewall:UpdateTLSInspectionConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-firewall.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/network-firewall/latest/developerguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/network-firewall/latest/developerguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 25-40 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{123456789012}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
