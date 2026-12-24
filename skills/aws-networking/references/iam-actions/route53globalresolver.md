---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53globalresolver.html
---

# AWS Route 53 Global Resolver IAM actions, resources and condition keys (`route53globalresolver`)

## Signature / Usage

Use `route53globalresolver:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53globalresolver` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (lines 576-607 of its Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AmazonRoute53GlobalResolverReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "route53globalresolver:GetAccessSource",
        "route53globalresolver:GetAccessToken",
        "route53globalresolver:GetCoreNetworkEndpoint",
        "route53globalresolver:GetDNSView",
        "route53globalresolver:GetFirewallDomainList",
        "route53globalresolver:GetFirewallRule",
        "route53globalresolver:GetGlobalResolver",
        "route53globalresolver:GetHostedZoneAssociation",
        "route53globalresolver:GetManagedFirewallDomainList",
        "route53globalresolver:ListAccessSources",
        "route53globalresolver:ListAccessTokens",
        "route53globalresolver:ListCoreNetworkEndpoints",
        "route53globalresolver:ListDNSViews",
        "route53globalresolver:ListFirewallDomainLists",
        "route53globalresolver:ListFirewallDomains",
        "route53globalresolver:ListFirewallRules",
        "route53globalresolver:ListGlobalResolvers",
        "route53globalresolver:ListHostedZoneAssociations",
        "route53globalresolver:ListManagedFirewallDomainLists",
        "route53globalresolver:ListSharedDNSViews"
      ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `route53globalresolver:AssociateHostedZone` | Grants permission to associate a resource to a hosted zone | Write | not listed | not listed |
| `route53globalresolver:BatchCreateFirewallRule` | Grants permission to create multiple firewall rules | Write | not listed | not listed |
| `route53globalresolver:BatchDeleteFirewallRule` | Grants permission to delete multiple firewall rules | Write | not listed | not listed |
| `route53globalresolver:BatchUpdateFirewallRule` | Grants permission to update multiple firewall rules | Write | not listed | not listed |
| `route53globalresolver:CreateAccessSource` | Grants permission to create an access source | Write | dns-view\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:CreateAccessToken` | Grants permission to create an access token | Write | access-token\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:CreateCoreNetworkEndpoint` | Grants permission to create a core network endpoint | Write | core-network-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:CreateDNSView` | Grants permission to create a dns view | Write | dns-view\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:CreateFirewallDomainList` | Grants permission to create a firewall domain list | Write | firewall-domain-list\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:CreateFirewallRule` | Grants permission to create a firewall rule | Write | dns-view\*, firewall-domain-list | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:CreateGlobalResolver` | Grants permission to create a global resolver | Write | global-resolver\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:DeleteAccessSource` | Grants permission to delete an access source | Write | access-source\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DeleteAccessToken` | Grants permission to delete an access token | Write | access-token\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DeleteCoreNetworkEndpoint` | Grants permission to delete a core network endpoint | Write | core-network-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DeleteDNSView` | Grants permission to delete a dns view | Write | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DeleteFirewallDomainList` | Grants permission to delete a firewall domain list | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DeleteFirewallRule` | Grants permission to delete a firewall rule | Write | not listed | not listed |
| `route53globalresolver:DeleteGlobalResolver` | Grants permission to delete a global resolver | Write | global-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DisableDNSView` | Grants permission to disable a dns view | Write | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:DisassociateHostedZone` | Grants permission to disassociate a hosted zone from a resource | Write | not listed | not listed |
| `route53globalresolver:EnableDNSView` | Grants permission to enable a dns view | Write | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetAccessSource` | Grants permission to get an access source | Read | access-source\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetAccessToken` | Grants permission to get an access token | Read | access-token\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetCoreNetworkEndpoint` | Grants permission to get a core network endpoint | Read | core-network-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetDNSView` | Grants permission to get a dns view | Read | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetFirewallDomainList` | Grants permission to get a firewall domain list | Read | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetFirewallRule` | Grants permission to get a firewall rule | Read | not listed | not listed |
| `route53globalresolver:GetGlobalResolver` | Grants permission to get a global resolver | Read | global-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:GetHostedZoneAssociation` | Grants permission to get a hosted zone association | Read | not listed | not listed |
| `route53globalresolver:GetManagedFirewallDomainList` | Grants permission to get a managed firewall domain list | Read | not listed | not listed |
| `route53globalresolver:ImportFirewallDomains` | Grants permission to import firewall domains from an S3 bucket | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:ListAccessSources` | Grants permission to list access sources | List | not listed | not listed |
| `route53globalresolver:ListAccessTokens` | Grants permission to list access tokens | List | not listed | not listed |
| `route53globalresolver:ListCoreNetworkEndpoints` | Grants permission to list core network endpoints | List | not listed | not listed |
| `route53globalresolver:ListDNSViews` | Grants permission to list dns views | List | not listed | not listed |
| `route53globalresolver:ListFirewallDomainLists` | Grants permission to list firewall domain lists | List | not listed | not listed |
| `route53globalresolver:ListFirewallDomains` | Grants permission to list firewall domains | Read | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:ListFirewallRules` | Grants permission to list firewall rules | List | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:ListGlobalResolvers` | Grants permission to list global resolvers | List | not listed | not listed |
| `route53globalresolver:ListHostedZoneAssociations` | Grants permission to list hosted zone associations | List | not listed | not listed |
| `route53globalresolver:ListManagedFirewallDomainLists` | Grants permission to list managed firewall domain lists | List | not listed | not listed |
| `route53globalresolver:ListSharedDNSViews` | Grants permission to list shared dns views | List | not listed | not listed |
| `route53globalresolver:ListTagsForResource` | Grants permission to list tags for a resource | Write | access-source, access-token, core-network-endpoint, dns-view, firewall-domain-list, global-resolver | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:TagResource` | Grants permission to tag a resource | Tagging, Write | access-source, access-token, core-network-endpoint, dns-view, firewall-domain-list, global-resolver | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:UntagResource` | Grants permission to untag a resource | Tagging, Write | access-source, access-token, core-network-endpoint, dns-view, firewall-domain-list, global-resolver | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53globalresolver:UpdateAccessSource` | Grants permission to update an access source | Write | access-source\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateAccessToken` | Grants permission to update an access token | Write | access-token\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateCoreNetworkEndpoint` | Grants permission to update a core network endpoint | Write | core-network-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateDNSView` | Grants permission to update a dns view | Write | dns-view\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateFirewallDomains` | Grants permission to update firewall domains | Write | firewall-domain-list\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateFirewallRule` | Grants permission to update an firewall rule | Write | not listed | not listed |
| `route53globalresolver:UpdateGlobalResolver` | Grants permission to update a global resolver | Write | global-resolver\* | `aws:ResourceTag/${TagKey}` |
| `route53globalresolver:UpdateHostedZoneAssociation` | Grants permission to update a hosted zone association | Write | not listed | not listed |
| `route53globalresolver:AllowVendedLogDeliveryForResource` | Grants permission to deliver logs for a global resolver | Permissions management, Write | global-resolver\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-source` | `arn:${Partition}:route53globalresolver::${Account}:access-source/${Id}` | `aws:ResourceTag/${TagKey}` |
| `access-token` | `arn:${Partition}:route53globalresolver::${Account}:access-token/${Id}` | `aws:ResourceTag/${TagKey}` |
| `core-network-endpoint` | `arn:${Partition}:route53globalresolver::${Account}:core-network-endpoint/${Id}` | `aws:ResourceTag/${TagKey}` |
| `dns-view` | `arn:${Partition}:route53globalresolver::${Account}:dns-view/${Id}` | `aws:ResourceTag/${TagKey}` |
| `firewall-domain-list` | `arn:${Partition}:route53globalresolver::${Account}:firewall-domain-list/${Id}` | `aws:ResourceTag/${TagKey}` |
| `global-resolver` | `arn:${Partition}:route53globalresolver::${Account}:global-resolver/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateHostedZone` | not listed | `route53globalresolver:AssociateHostedZone` |
| `BatchCreateFirewallRule` | not listed | `route53globalresolver:BatchCreateFirewallRule` |
| `BatchDeleteFirewallRule` | not listed | `route53globalresolver:BatchDeleteFirewallRule` |
| `BatchUpdateFirewallRule` | not listed | `route53globalresolver:BatchUpdateFirewallRule` |
| `CreateAccessSource` | not listed | `route53globalresolver:CreateAccessSource`, `route53globalresolver:TagResource` |
| `CreateAccessToken` | not listed | `route53globalresolver:CreateAccessToken`, `route53globalresolver:TagResource` |
| `CreateCoreNetworkEndpoint` | not listed | `route53globalresolver:CreateCoreNetworkEndpoint`, `route53globalresolver:TagResource` |
| `CreateDNSView` | not listed | `route53globalresolver:CreateDNSView`, `route53globalresolver:TagResource` |
| `CreateFirewallDomainList` | not listed | `route53globalresolver:CreateFirewallDomainList`, `route53globalresolver:TagResource` |
| `CreateFirewallRule` | not listed | `route53globalresolver:CreateFirewallRule` |
| `CreateGlobalResolver` | not listed | `route53globalresolver:CreateGlobalResolver`, `route53globalresolver:TagResource` |
| `DeleteAccessSource` | not listed | `route53globalresolver:DeleteAccessSource` |
| `DeleteAccessToken` | not listed | `route53globalresolver:DeleteAccessToken` |
| `DeleteCoreNetworkEndpoint` | not listed | `route53globalresolver:DeleteCoreNetworkEndpoint` |
| `DeleteDNSView` | not listed | `route53globalresolver:DeleteDNSView` |
| `DeleteFirewallDomainList` | not listed | `route53globalresolver:DeleteFirewallDomainList` |
| `DeleteFirewallRule` | not listed | `route53globalresolver:DeleteFirewallRule` |
| `DeleteGlobalResolver` | not listed | `route53globalresolver:DeleteGlobalResolver` |
| `DisableDNSView` | not listed | `route53globalresolver:DisableDNSView` |
| `DisassociateHostedZone` | not listed | `route53globalresolver:DisassociateHostedZone` |
| `EnableDNSView` | not listed | `route53globalresolver:EnableDNSView` |
| `GetAccessSource` | not listed | `route53globalresolver:GetAccessSource` |
| `GetAccessToken` | not listed | `route53globalresolver:GetAccessToken` |
| `GetCoreNetworkEndpoint` | not listed | `route53globalresolver:GetCoreNetworkEndpoint` |
| `GetDNSView` | not listed | `route53globalresolver:GetDNSView` |
| `GetFirewallDomainList` | not listed | `route53globalresolver:GetFirewallDomainList` |
| `GetFirewallRule` | not listed | `route53globalresolver:GetFirewallRule` |
| `GetGlobalResolver` | not listed | `route53globalresolver:GetGlobalResolver` |
| `GetHostedZoneAssociation` | not listed | `route53globalresolver:GetHostedZoneAssociation` |
| `GetManagedFirewallDomainList` | not listed | `route53globalresolver:GetManagedFirewallDomainList` |
| `ImportFirewallDomains` | not listed | `route53globalresolver:ImportFirewallDomains` |
| `ListAccessSources` | not listed | `route53globalresolver:ListAccessSources` |
| `ListAccessTokens` | not listed | `route53globalresolver:ListAccessTokens` |
| `ListCoreNetworkEndpoints` | not listed | `route53globalresolver:ListCoreNetworkEndpoints` |
| `ListDNSViews` | not listed | `route53globalresolver:ListDNSViews` |
| `ListFirewallDomainLists` | not listed | `route53globalresolver:ListFirewallDomainLists` |
| `ListFirewallDomains` | not listed | `route53globalresolver:ListFirewallDomains` |
| `ListFirewallRules` | not listed | `route53globalresolver:ListFirewallRules` |
| `ListGlobalResolvers` | not listed | `route53globalresolver:ListGlobalResolvers` |
| `ListHostedZoneAssociations` | not listed | `route53globalresolver:ListHostedZoneAssociations` |
| `ListManagedFirewallDomainLists` | not listed | `route53globalresolver:ListManagedFirewallDomainLists` |
| `ListSharedDNSViews` | not listed | `route53globalresolver:ListSharedDNSViews` |
| `ListTagsForResource` | not listed | `route53globalresolver:ListTagsForResource` |
| `TagResource` | not listed | `route53globalresolver:TagResource` |
| `UntagResource` | not listed | `route53globalresolver:UntagResource` |
| `UpdateAccessSource` | not listed | `route53globalresolver:UpdateAccessSource` |
| `UpdateAccessToken` | not listed | `route53globalresolver:UpdateAccessToken` |
| `UpdateCoreNetworkEndpoint` | not listed | `route53globalresolver:UpdateCoreNetworkEndpoint` |
| `UpdateDNSView` | not listed | `route53globalresolver:UpdateDNSView` |
| `UpdateFirewallDomains` | not listed | `route53globalresolver:UpdateFirewallDomains` |
| `UpdateFirewallRule` | not listed | `route53globalresolver:UpdateFirewallRule` |
| `UpdateGlobalResolver` | not listed | `route53globalresolver:UpdateGlobalResolver` |
| `UpdateHostedZoneAssociation` | not listed | `route53globalresolver:UpdateHostedZoneAssociation` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53globalresolver.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
