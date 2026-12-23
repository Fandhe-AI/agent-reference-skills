---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53profiles.html
---

# Amazon Route 53 Profiles IAM actions, resources and condition keys (`route53profiles`)

## Signature / Usage

Use `route53profiles:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53profiles` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (lines 439-464 of its Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AmazonRoute53ProfilesReadOnlyAccess",
            "Effect": "Allow",
            "Action": [
                "route53profiles:GetProfile",
                "route53profiles:GetProfileAssociation",
                "route53profiles:GetProfileResourceAssociation",
                "route53profiles:GetProfilePolicy",
                "route53profiles:ListProfileAssociations",
                "route53profiles:ListProfileResourceAssociations",
                "route53profiles:ListProfiles",
                "route53profiles:ListTagsForResource",
                "route53resolver:GetFirewallConfig",
                "route53resolver:GetResolverConfig",
                "route53resolver:GetResolverDnssecConfig",
                "route53resolver:GetResolverQueryLogConfig"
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
| `route53profiles:AssociateProfile` | Grants permission to associates a Profile to the customer VPC | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `route53profiles:ResourceIds` |
| `route53profiles:AssociateResourceToProfile` | Grants permission to associates a resource, such as DNS Firewall rule group, private hosted zone, resolver rule, etc. to a specified Profile | Write | not listed | `route53profiles:FirewallRuleGroupPriority`, `route53profiles:HostedZoneDomains`, `route53profiles:ResolverRuleDomains`, `route53profiles:ResourceArns`, `route53profiles:ResourceTypes` |
| `route53profiles:CreateProfile` | Grants permission to create a new Profile resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `route53profiles:DeleteProfile` | Grants permission to delete a Profile specified by the ProfileId | Write | not listed | not listed |
| `route53profiles:DisassociateProfile` | Grants permission to delete an association between a customer VPC and the specified Profile | Write | not listed | `route53profiles:ResourceIds` |
| `route53profiles:DisassociateResourceFromProfile` | Grants permission to delete the asoociation between the resource. such as DNS Firewall rule group, private hosted zone, resolver rule, etc. and the specified Profile | Write | not listed | `route53profiles:FirewallRuleGroupPriority`, `route53profiles:HostedZoneDomains`, `route53profiles:ResolverRuleDomains`, `route53profiles:ResourceArns`, `route53profiles:ResourceTypes` |
| `route53profiles:GetProfile` | Grants permission to get a Profile | Read | not listed | not listed |
| `route53profiles:GetProfileAssociation` | Grants permission to get a Profile to a VPC association specified by the Profile association ID | Read | not listed | not listed |
| `route53profiles:GetProfileResourceAssociation` | Grants permission to get a Profile resource association based on the ProfileResourceAssociationId | Read | not listed | not listed |
| `route53profiles:ListProfileAssociations` | Grants permission to list all VPCs the specified Profile is associated to | List | not listed | not listed |
| `route53profiles:ListProfileResourceAssociations` | Grants permission to list all the associations between the resources, such as DNS Firewall rule groups, private hosted zones, resolver rules, etc. for the given Profile ID | List | not listed | not listed |
| `route53profiles:ListProfiles` | Grants permission to list all the Profiles created by, and shared to the customer | List | not listed | not listed |
| `route53profiles:ListTagsForResource` | Grants permission to list all tags associated with the resource | List | not listed | not listed |
| `route53profiles:TagResource` | Grants permission to add a tag to the given resource | Tagging, Write | profile, profile-association | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53profiles:UntagResource` | Grants permission to delete a tag from the given resource | Tagging, Write | profile, profile-association | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53profiles:UpdateProfileAssociation` | Grants permission to update the name or priority of a Profile to VPC association specified by the Profile association ID | Write | not listed | not listed |
| `route53profiles:UpdateProfileResourceAssociation` | Grants permission to update the Profile resource association name or the resource properties or both, if both name and resource properties are null, the api returns the existing Profile resource association | Write | not listed | `route53profiles:FirewallRuleGroupPriority`, `route53profiles:HostedZoneDomains`, `route53profiles:ResolverRuleDomains`, `route53profiles:ResourceTypes` |
| `route53profiles:GetProfilePolicy` | Grants permission to read the RAM access control policy for a Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `route53profiles:PutProfilePolicy` | Grants permission to define the RAM access control policy for a Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `profile` | `arn:${Partition}:route53profiles:${Region}:${Account}:profile/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `profile-association` | `arn:${Partition}:route53profiles:${Region}:${Account}:profile-association/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `route53profiles:FirewallRuleGroupPriority` | Filters access by priority range of a Firewall Rule Group | Numeric |
| `route53profiles:HostedZoneDomains` | Filters access by Hosted Zone domains | String |
| `route53profiles:ResolverRuleDomains` | Filters access by Resolver Rule domains | String |
| `route53profiles:ResourceArns` | Filters access by specific resource ARNs | ARN |
| `route53profiles:ResourceIds` | Filters access by given VPCs | String |
| `route53profiles:ResourceTypes` | Filters access by specific resource type. Possible options include 'HostedZone', 'FirewallRuleGroup', 'ResolverQueryLoggingConfig', 'ResolverRule', and 'VpcEndpoint' | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateProfile` | not listed | `route53profiles:AssociateProfile`, `route53profiles:TagResource` |
| `AssociateResourceToProfile` | not listed | `route53profiles:AssociateResourceToProfile` |
| `CreateProfile` | not listed | `route53profiles:CreateProfile`, `route53profiles:TagResource` |
| `DeleteProfile` | not listed | `route53profiles:DeleteProfile` |
| `DisassociateProfile` | not listed | `route53profiles:DisassociateProfile` |
| `DisassociateResourceFromProfile` | not listed | `route53profiles:DisassociateResourceFromProfile` |
| `GetProfile` | not listed | `route53profiles:GetProfile` |
| `GetProfileAssociation` | not listed | `route53profiles:GetProfileAssociation` |
| `GetProfileResourceAssociation` | not listed | `route53profiles:GetProfileResourceAssociation` |
| `ListProfileAssociations` | not listed | `route53profiles:ListProfileAssociations` |
| `ListProfileResourceAssociations` | not listed | `route53profiles:ListProfileResourceAssociations` |
| `ListProfiles` | not listed | `route53profiles:ListProfiles` |
| `ListTagsForResource` | not listed | `route53profiles:ListTagsForResource` |
| `TagResource` | not listed | `route53profiles:TagResource` |
| `UntagResource` | not listed | `route53profiles:UntagResource` |
| `UpdateProfileAssociation` | not listed | `route53profiles:UpdateProfileAssociation` |
| `UpdateProfileResourceAssociation` | not listed | `route53profiles:UpdateProfileResourceAssociation` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53profiles.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/security-iam-awsmanpol-route53.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
