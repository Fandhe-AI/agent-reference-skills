---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html
---

# Amazon Route 53 Resolver IAM actions, resources and condition keys (`route53resolver`)

## Signature / Usage

Use `route53resolver:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53resolver` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (lines 321-340 of its Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AmazonRoute53ResolverReadOnlyAccess",
            "Effect": "Allow",
            "Action": [
                "route53resolver:Get*",
                "route53resolver:List*",
                "ec2:DescribeNetworkInterfaces",
                "ec2:DescribeSecurityGroups",
                "ec2:DescribeVpcs",
                "ec2:DescribeSubnets"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `route53resolver:AssociateFirewallRuleGroup` | Grants permission to associate an Amazon VPC with a specified firewall rule group | Write | firewall-rule-group-association\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:AssociateResolverEndpointIpAddress` | Grants permission to associate a specified IP address with a Resolver endpoint. This is an IP address that DNS queries pass through on the way to your network (outbound) or your VPCs (inbound) | Write | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:AssociateResolverQueryLogConfig` | Grants permission to associate an Amazon VPC with a specified query logging configuration | Write | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:AssociateResolverRule` | Grants permission to associate a specified Resolver rule with a specified VPC | Write | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:CreateFirewallDomainList` | Grants permission to create a Firewall domain list | Write | firewall-domain-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:CreateFirewallRule` | Grants permission to create a Firewall rule within a Firewall rule group | Write | firewall-domain-list\*, firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:CreateFirewallRuleGroup` | Grants permission to create a Firewall rule group | Write | firewall-rule-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:CreateOutpostResolver` | Grants permission to create a Route 53 Resolver on Outposts | Write | outpost-resolver\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:CreateResolverEndpoint` | Grants permission to create a Resolver endpoint. There are two types of Resolver endpoints, inbound and outbound | Write | resolver-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:CreateResolverQueryLogConfig` | Grants permission to create a Resolver query logging configuration, which defines where you want Resolver to save DNS query logs that originate in your VPCs | Write | resolver-query-log-config\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:CreateResolverRule` | Grants permission to define how to route queries originating from your VPC out of the VPC | Write | resolver-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:DeleteFirewallDomainList` | Grants permission to delete a Firewall domain list | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteFirewallRule` | Grants permission to delete a Firewall rule within a Firewall rule group | Write | firewall-domain-list\*, firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteFirewallRuleGroup` | Grants permission to delete a Firewall rule group | Write | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteOutpostResolver` | Grants permission to delete a Route 53 Resolver on Outposts | Write | outpost-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteResolverEndpoint` | Grants permission to delete a Resolver endpoint. The effect of deleting a Resolver endpoint depends on whether it's an inbound or an outbound endpoint | Write | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteResolverQueryLogConfig` | Grants permission to delete a Resolver query logging configuration | Write | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DeleteResolverRule` | Grants permission to delete a Resolver rule | Write | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DisassociateFirewallRuleGroup` | Grants permission to remove the association between a specified Firewall rule group and a specified VPC | Write | firewall-rule-group-association\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DisassociateResolverEndpointIpAddress` | Grants permission to remove a specified IP address from a Resolver endpoint. This is an IP address that DNS queries pass through on the way to your network (outbound) or your VPCs (inbound) | Write | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DisassociateResolverQueryLogConfig` | Grants permission to remove the association between a specified Resolver query logging configuration and a specified VPC | Write | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:DisassociateResolverRule` | Grants permission to remove the association between a specified Resolver rule and a specified VPC | Write | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetFirewallConfig` | Grants permission to get information about a specified Firewall config | Read | firewall-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetFirewallDomainList` | Grants permission to get information about a specified Firewall domain list | Read | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetFirewallRuleGroup` | Grants permission to get information about a specified Firewall rule group | Read | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetFirewallRuleGroupAssociation` | Grants permission to get information about an association between a specified Firewall rule group and a VPC | Read | firewall-rule-group-association\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetFirewallRuleGroupPolicy` | Grants permission to get information about a specified Firewall rule group policy, which specifies the Firewall rule group operations and resources that you want to allow another AWS account to use | Read | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetOutpostResolver` | Grants permission to get information about a specified Route 53 Resolver on Outposts | Read | outpost-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverConfig` | Grants permission to get the Resolver Config status within the specified resource | Read | resolver-config\* | not listed |
| `route53resolver:GetResolverDnssecConfig` | Grants permission to get the DNSSEC validation support status for DNS queries within the specified resource | Read | resolver-dnssec-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverEndpoint` | Grants permission to get information about a specified Resolver endpoint, such as whether it's an inbound or an outbound endpoint, and the IP addresses in your VPC that DNS queries are forwarded to on the way into or out of your VPC | Read | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverQueryLogConfig` | Grants permission to get information about a specified Resolver query logging configuration, such as the number of VPCs that the configuration is logging queries for and the location that logs are sent to | Read | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverQueryLogConfigAssociation` | Grants permission to get information about a specified association between a Resolver query logging configuration and an Amazon VPC. When you associate a VPC with a query logging configuration, Resolver logs DNS queries that originate in that VPC | Read | not listed | not listed |
| `route53resolver:GetResolverQueryLogConfigPolicy` | Grants permission to get information about a specified Resolver query logging policy, which specifies the Resolver query logging operations and resources that you want to allow another AWS account to use | Read | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverRule` | Grants permission to get information about a specified Resolver rule, such as the domain name that the rule forwards DNS queries for and the IP address that queries are forwarded to | Read | autodefined-rule, resolver-rule | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverRuleAssociation` | Grants permission to get information about an association between a specified Resolver rule and a VPC | Read | autodefined-rule, resolver-rule | `aws:ResourceTag/${TagKey}` |
| `route53resolver:GetResolverRulePolicy` | Grants permission to get information about a Resolver rule policy, which specifies the Resolver operations and resources that you want to allow another AWS account to use | Read | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ImportFirewallDomains` | Grants permission to add, remove or replace Firewall domains in a Firewall domain list | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListFirewallConfigs` | Grants permission to list all the Firewall config that current AWS account is able to check | List | not listed | not listed |
| `route53resolver:ListFirewallDomainLists` | Grants permission to list all the Firewall domain list that current AWS account is able to use | List | not listed | not listed |
| `route53resolver:ListFirewallDomains` | Grants permission to list all the Firewall domain under a specified Firewall domain list | List | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListFirewallRuleDomains` | Grants permission to list the domains of a specified Firewall rule in a Firewall rule group, including the domains suggested for an AutoAllowlist Firewall rule | List | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListFirewallRuleGroupAssociations` | Grants permission to list information about associations between Amazon VPCs and Firewall rule group | List | not listed | not listed |
| `route53resolver:ListFirewallRuleGroups` | Grants permission to list all the Firewall rule group that current AWS account is able to use | List | not listed | not listed |
| `route53resolver:ListFirewallRuleTypes` | Grants permission to list the types of Firewall rules that are available for use, including firewall advanced content category | List | not listed | not listed |
| `route53resolver:ListFirewallRules` | Grants permission to list all the Firewall rule under a specified Firewall rule group | List | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListOutpostResolvers` | Grants permission to list all instances of Route 53 Resolver on Outposts that were created using the current AWS account | List | not listed | not listed |
| `route53resolver:ListResolverConfigs` | Grants permission to list Resolver Config statuses | List | resolver-config\* | not listed |
| `route53resolver:ListResolverDnssecConfigs` | Grants permission to list the DNSSEC validation support status for DNS queries | List | resolver-dnssec-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListResolverEndpointIpAddresses` | Grants permission to list the IP addresses that DNS queries pass through on the way to your network (outbound) or your VPCs (inbound) for a specified Resolver endpoint | List | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:ListResolverEndpoints` | Grants permission to list all the Resolver endpoints that were created using the current AWS account | List | not listed | not listed |
| `route53resolver:ListResolverQueryLogConfigAssociations` | Grants permission to list information about associations between Amazon VPCs and query logging configurations | List | not listed | not listed |
| `route53resolver:ListResolverQueryLogConfigs` | Grants permission to list information about the specified query logging configurations, which define where you want Resolver to save DNS query logs and specify the VPCs that you want to log queries for | List | not listed | not listed |
| `route53resolver:ListResolverRuleAssociations` | Grants permission to list the associations that were created between Resolver rules and VPCs using the current AWS account | List | not listed | not listed |
| `route53resolver:ListResolverRules` | Grants permission to list the Resolver rules that were created using the current AWS account | List | not listed | not listed |
| `route53resolver:ListTagsForResource` | Grants permission to list the tags that you associated with the specified resource | Read | firewall-domain-list, firewall-rule-group, firewall-rule-group-association, outpost-resolver, resolver-endpoint, resolver-query-log-config, resolver-rule | `aws:ResourceTag/${TagKey}` |
| `route53resolver:PutFirewallRuleGroupPolicy` | Grants permission to specify an AWS account that you want to share a Firewall rule group with, the Firewall rule group that you want to share, and the operations that you want the account to be able to perform on the configuration | Permissions management, Write | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:PutResolverQueryLogConfigPolicy` | Grants permission to specify an AWS account that you want to share a query logging configuration with, the query logging configuration that you want to share, and the operations that you want the account to be able to perform on the configuration | Permissions management, Write | resolver-query-log-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:PutResolverRulePolicy` | Grants permission to specify an AWS account that you want to share rules with, the Resolver rules that you want to share, and the operations that you want the account to be able to perform on those rules | Permissions management, Write | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:TagResource` | Grants permission to add one or more tags to a specified resource | Tagging, Write | firewall-config, firewall-domain-list, firewall-rule-group, firewall-rule-group-association, outpost-resolver, resolver-dnssec-config, resolver-endpoint, resolver-query-log-config, resolver-rule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:UntagResource` | Grants permission to remove one or more tags from a specified resource | Tagging, Write | firewall-config, firewall-domain-list, firewall-rule-group, firewall-rule-group-association, outpost-resolver, resolver-dnssec-config, resolver-endpoint, resolver-query-log-config, resolver-rule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53resolver:UpdateFirewallConfig` | Grants permission to update selected settings for an Firewall config | Write | firewall-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateFirewallDomains` | Grants permission to add, remove or replace Firewall domains in a Firewall domain list | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateFirewallRule` | Grants permission to update selected settings for an Firewall rule in a Firewall rule group | Write | firewall-domain-list\*, firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateFirewallRuleGroupAssociation` | Grants permission to update selected settings for an Firewall rule group association | Write | firewall-rule-group-association\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateOutpostResolver` | Grants permission to update seletected settings for a specified Route 53 Resolver on Outposts | Write | outpost-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateResolverConfig` | Grants permission to update the Resolver Config status within the specified resource | Write | resolver-config\* | not listed |
| `route53resolver:UpdateResolverDnssecConfig` | Grants permission to update the DNSSEC validation support status for DNS queries within the specified resource | Write | resolver-dnssec-config\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateResolverEndpoint` | Grants permission to update selected settings for an inbound or an outbound Resolver endpoint | Write | resolver-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:UpdateResolverRule` | Grants permission to update settings for a specified Resolver rule | Write | resolver-rule\* | `aws:ResourceTag/${TagKey}` |
| `route53resolver:AssociateFirewallRuleGroupWithService` | Grants permission to associate a Firewall rule group with other AWS services, such as Network Firewall | Write | firewall-rule-group\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `autodefined-rule` | `arn:${Partition}:route53resolver:${Region}:${Account}:autodefined-rule/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `firewall-config` | `arn:${Partition}:route53resolver:${Region}:${Account}:firewall-config/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `firewall-domain-list` | `arn:${Partition}:route53resolver:${Region}:${Account}:firewall-domain-list/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `firewall-rule-group` | `arn:${Partition}:route53resolver:${Region}:${Account}:firewall-rule-group/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `firewall-rule-group-association` | `arn:${Partition}:route53resolver:${Region}:${Account}:firewall-rule-group-association/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `outpost-resolver` | `arn:${Partition}:route53resolver:${Region}:${Account}:outpost-resolver/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `resolver-config` | `arn:${Partition}:route53resolver:${Region}:${Account}:resolver-config/${ResourceId}` | not listed |
| `resolver-dnssec-config` | `arn:${Partition}:route53resolver:${Region}:${Account}:resolver-dnssec-config/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `resolver-endpoint` | `arn:${Partition}:route53resolver:${Region}:${Account}:resolver-endpoint/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `resolver-query-log-config` | `arn:${Partition}:route53resolver:${Region}:${Account}:resolver-query-log-config/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `resolver-rule` | `arn:${Partition}:route53resolver:${Region}:${Account}:resolver-rule/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateFirewallRuleGroup` | not listed | `route53resolver:AssociateFirewallRuleGroup`, `route53resolver:TagResource` |
| `AssociateResolverEndpointIpAddress` | not listed | `route53resolver:AssociateResolverEndpointIpAddress` |
| `AssociateResolverQueryLogConfig` | not listed | `route53resolver:AssociateResolverQueryLogConfig` |
| `AssociateResolverRule` | not listed | `route53resolver:AssociateResolverRule` |
| `BatchCreateFirewallRule` | not listed | `route53resolver:CreateFirewallRule` |
| `BatchDeleteFirewallRule` | not listed | `route53resolver:DeleteFirewallRule` |
| `BatchUpdateFirewallRule` | not listed | `route53resolver:UpdateFirewallRule` |
| `CreateFirewallDomainList` | not listed | `route53resolver:CreateFirewallDomainList`, `route53resolver:TagResource` |
| `CreateFirewallRule` | not listed | `route53resolver:CreateFirewallRule` |
| `CreateFirewallRuleGroup` | not listed | `route53resolver:CreateFirewallRuleGroup`, `route53resolver:TagResource` |
| `CreateOutpostResolver` | not listed | `route53resolver:CreateOutpostResolver`, `route53resolver:TagResource` |
| `CreateResolverEndpoint` | not listed | `route53resolver:CreateResolverEndpoint`, `route53resolver:TagResource` |
| `CreateResolverQueryLogConfig` | not listed | `route53resolver:CreateResolverQueryLogConfig`, `route53resolver:TagResource` |
| `CreateResolverRule` | not listed | `route53resolver:CreateResolverRule`, `route53resolver:TagResource` |
| `DeleteFirewallDomainList` | not listed | `route53resolver:DeleteFirewallDomainList` |
| `DeleteFirewallRule` | not listed | `route53resolver:DeleteFirewallRule` |
| `DeleteFirewallRuleGroup` | not listed | `route53resolver:DeleteFirewallRuleGroup` |
| `DeleteOutpostResolver` | not listed | `route53resolver:DeleteOutpostResolver` |
| `DeleteResolverEndpoint` | not listed | `route53resolver:DeleteResolverEndpoint` |
| `DeleteResolverQueryLogConfig` | not listed | `route53resolver:DeleteResolverQueryLogConfig` |
| `DeleteResolverRule` | not listed | `route53resolver:DeleteResolverRule` |
| `DisassociateFirewallRuleGroup` | not listed | `route53resolver:DisassociateFirewallRuleGroup` |
| `DisassociateResolverEndpointIpAddress` | not listed | `route53resolver:DisassociateResolverEndpointIpAddress` |
| `DisassociateResolverQueryLogConfig` | not listed | `route53resolver:DisassociateResolverQueryLogConfig` |
| `DisassociateResolverRule` | not listed | `route53resolver:DisassociateResolverRule` |
| `GetFirewallConfig` | not listed | `route53resolver:GetFirewallConfig` |
| `GetFirewallDomainList` | not listed | `route53resolver:GetFirewallDomainList` |
| `GetFirewallRuleGroup` | not listed | `route53resolver:AssociateFirewallRuleGroupWithService`, `route53resolver:GetFirewallRuleGroup` |
| `GetFirewallRuleGroupAssociation` | not listed | `route53resolver:GetFirewallRuleGroupAssociation` |
| `GetFirewallRuleGroupPolicy` | not listed | `route53resolver:GetFirewallRuleGroupPolicy` |
| `GetOutpostResolver` | not listed | `route53resolver:GetOutpostResolver` |
| `GetResolverConfig` | not listed | `route53resolver:GetResolverConfig` |
| `GetResolverDnssecConfig` | not listed | `route53resolver:GetResolverDnssecConfig` |
| `GetResolverEndpoint` | not listed | `route53resolver:GetResolverEndpoint` |
| `GetResolverQueryLogConfig` | not listed | `route53resolver:GetResolverQueryLogConfig` |
| `GetResolverQueryLogConfigAssociation` | not listed | `route53resolver:GetResolverQueryLogConfigAssociation` |
| `GetResolverQueryLogConfigPolicy` | not listed | `route53resolver:GetResolverQueryLogConfigPolicy` |
| `GetResolverRule` | not listed | `route53resolver:GetResolverRule` |
| `GetResolverRuleAssociation` | not listed | `route53resolver:GetResolverRuleAssociation` |
| `GetResolverRulePolicy` | not listed | `route53resolver:GetResolverRulePolicy` |
| `ImportFirewallDomains` | not listed | `route53resolver:ImportFirewallDomains` |
| `ListFirewallConfigs` | not listed | `route53resolver:ListFirewallConfigs` |
| `ListFirewallDomainLists` | not listed | `route53resolver:ListFirewallDomainLists` |
| `ListFirewallDomains` | not listed | `route53resolver:ListFirewallDomains` |
| `ListFirewallRuleDomains` | not listed | `route53resolver:ListFirewallRuleDomains` |
| `ListFirewallRuleGroupAssociations` | not listed | `route53resolver:ListFirewallRuleGroupAssociations` |
| `ListFirewallRuleGroups` | not listed | `route53resolver:ListFirewallRuleGroups` |
| `ListFirewallRuleTypes` | not listed | `route53resolver:ListFirewallRuleTypes` |
| `ListFirewallRules` | not listed | `route53resolver:ListFirewallRules` |
| `ListOutpostResolvers` | not listed | `route53resolver:ListOutpostResolvers` |
| `ListResolverConfigs` | not listed | `route53resolver:ListResolverConfigs` |
| `ListResolverDnssecConfigs` | not listed | `route53resolver:ListResolverDnssecConfigs` |
| `ListResolverEndpointIpAddresses` | not listed | `route53resolver:ListResolverEndpointIpAddresses` |
| `ListResolverEndpoints` | not listed | `route53resolver:ListResolverEndpoints` |
| `ListResolverQueryLogConfigAssociations` | not listed | `route53resolver:ListResolverQueryLogConfigAssociations` |
| `ListResolverQueryLogConfigs` | not listed | `route53resolver:ListResolverQueryLogConfigs` |
| `ListResolverRuleAssociations` | not listed | `route53resolver:ListResolverRuleAssociations` |
| `ListResolverRules` | not listed | `route53resolver:ListResolverRules` |
| `ListTagsForResource` | not listed | `route53resolver:ListTagsForResource` |
| `PutFirewallRuleGroupPolicy` | not listed | `route53resolver:PutFirewallRuleGroupPolicy` |
| `PutResolverQueryLogConfigPolicy` | not listed | `route53resolver:PutResolverQueryLogConfigPolicy` |
| `PutResolverRulePolicy` | not listed | `route53resolver:PutResolverRulePolicy` |
| `TagResource` | not listed | `route53resolver:TagResource` |
| `UntagResource` | not listed | `route53resolver:UntagResource` |
| `UpdateFirewallConfig` | not listed | `route53resolver:UpdateFirewallConfig` |
| `UpdateFirewallDomains` | not listed | `route53resolver:UpdateFirewallDomains` |
| `UpdateFirewallRule` | not listed | `route53resolver:UpdateFirewallRule` |
| `UpdateFirewallRuleGroupAssociation` | not listed | `route53resolver:UpdateFirewallRuleGroupAssociation` |
| `UpdateOutpostResolver` | not listed | `route53resolver:UpdateOutpostResolver` |
| `UpdateResolverConfig` | not listed | `route53resolver:UpdateResolverConfig` |
| `UpdateResolverDnssecConfig` | not listed | `route53resolver:UpdateResolverDnssecConfig` |
| `UpdateResolverEndpoint` | not listed | `route53resolver:UpdateResolverEndpoint` |
| `UpdateResolverRule` | not listed | `route53resolver:UpdateResolverRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53resolver.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
