---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html
---

# Amazon Route 53 IAM actions, resources and condition keys (`route53`)

## Signature / Usage

Use `route53:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html (lines 18-44 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "DenyAllOutsideRequestedRegions",
            "Effect": "Deny",
            "NotAction": [
                "{{cloudfront:*",
                "iam:*",
                "organizations:*",
                "route53:*",
                "support:*}}"
            ],
            "Resource": "*",
            "Condition": {
                "StringNotEquals": {
                    "aws:RequestedRegion": [
                        "{{eu-central-1",
                        "eu-west-1",
                        "eu-west-2",
                        "eu-west-3}}"
                    ]
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `route53:ActivateKeySigningKey` | Grants permission to activate a key-signing key so that it can be used for signing by DNSSEC | Write | hostedzone\* | not listed |
| `route53:AssociateVPCWithHostedZone` | Grants permission to associate an additional Amazon VPC with a private hosted zone | Write | hostedzone | `route53:VPCs` |
| `route53:ChangeCidrCollection` | Grants permission to create or delete CIDR blocks within a CIDR collection | Write | cidrcollection\* | not listed |
| `route53:ChangeResourceRecordSets` | Grants permission to create, update, or delete a record, which contains authoritative DNS information for a specified domain or subdomain name | Write | hostedzone\* | `route53:ChangeResourceRecordSetsActions`, `route53:ChangeResourceRecordSetsNormalizedRecordNames`, `route53:ChangeResourceRecordSetsRecordTypes` |
| `route53:ChangeTagsForResource` | Grants permission to add, edit, or delete tags for a health check, health check source, or hosted zone | Tagging, Write | healthcheck\*, healthchecksource\*, hostedzone\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53:CreateCidrCollection` | Grants permission to create a new CIDR collection | Write | not listed | not listed |
| `route53:CreateHealthCheck` | Grants permission to create a new health check, which monitors the health and performance of your web applications, web servers, and other resources | Write | not listed | not listed |
| `route53:CreateHealthCheckSource` | Grants permission to create a health check source, which Route 53 uses to run health checks against private endpoints in a VPC | Write | healthchecksource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53:CreateHostedZone` | Grants permission to create a public hosted zone, which you use to specify how the Domain Name System (DNS) routes traffic on the Internet for a domain, such as example.com, and its subdomains | Write | not listed | `route53:VPCs` |
| `route53:CreateIpGuardrailPolicy` | Grants permission to create an IP guardrail policy | Write | not listed | not listed |
| `route53:CreateKeySigningKey` | Grants permission to create a new key-signing key associated with a hosted zone | Write | hostedzone\* | not listed |
| `route53:CreateQueryLoggingConfig` | Grants permission to create a configuration for DNS query logging | Write | hostedzone\* | not listed |
| `route53:CreateResourceRecordSetProtections` | Grants permission to create protections that block changes to specified records in a hosted zone | Write | hostedzone\* | not listed |
| `route53:CreateReusableDelegationSet` | Grants permission to create a delegation set (a group of four name servers) that can be reused by multiple hosted zones | Write | not listed | not listed |
| `route53:CreateTrafficPolicy` | Grants permission to create a traffic policy, which you use to create multiple DNS records for one domain name (such as example.com) or one subdomain name (such as www.example.com) | Write | not listed | not listed |
| `route53:CreateTrafficPolicyInstance` | Grants permission to create records in a specified hosted zone based on the settings in a specified traffic policy version | Write | hostedzone\*, trafficpolicy\* | not listed |
| `route53:CreateTrafficPolicyVersion` | Grants permission to create a new version of an existing traffic policy | Write | trafficpolicy\* | not listed |
| `route53:CreateVPCAssociationAuthorization` | Grants permission to authorize the AWS account that created a specified VPC to submit an AssociateVPCWithHostedZone request, which associates the VPC with a specified hosted zone that was created by a different account | Write | hostedzone\* | `route53:VPCs` |
| `route53:DeactivateKeySigningKey` | Grants permission to deactivate a key-signing key so that it will not be used for signing by DNSSEC | Write | hostedzone\* | not listed |
| `route53:DeleteCidrCollection` | Grants permission to delete a CIDR collection | Write | cidrcollection\* | not listed |
| `route53:DeleteHealthCheck` | Grants permission to delete a health check | Write | healthcheck\* | not listed |
| `route53:DeleteHealthCheckSource` | Grants permission to delete a health check source | Write | healthchecksource\* | `aws:ResourceTag/${TagKey}` |
| `route53:DeleteHostedZone` | Grants permission to delete a hosted zone | Write | hostedzone\* | not listed |
| `route53:DeleteIpGuardrailPolicy` | Grants permission to delete an IP guardrail policy | Write | not listed | not listed |
| `route53:DeleteKeySigningKey` | Grants permission to delete a key-signing key | Write | hostedzone\* | not listed |
| `route53:DeleteQueryLoggingConfig` | Grants permission to delete a configuration for DNS query logging | Write | queryloggingconfig\* | not listed |
| `route53:DeleteResourceRecordSetProtections` | Grants permission to delete protections from specified records in a hosted zone | Write | hostedzone\* | not listed |
| `route53:DeleteReusableDelegationSet` | Grants permission to delete a reusable delegation set | Write | delegationset\* | not listed |
| `route53:DeleteTrafficPolicy` | Grants permission to delete a traffic policy | Write | trafficpolicy\* | not listed |
| `route53:DeleteTrafficPolicyInstance` | Grants permission to delete a traffic policy instance and all the records that Route 53 created when you created the instance | Write | trafficpolicyinstance\* | not listed |
| `route53:DeleteVPCAssociationAuthorization` | Grants permission to remove authorization for associating an Amazon Virtual Private Cloud with a Route 53 private hosted zone | Write | hostedzone\* | `route53:VPCs` |
| `route53:DisableHostedZoneDNSSEC` | Grants permission to disable DNSSEC signing in a specific hosted zone | Write | hostedzone\* | not listed |
| `route53:DisassociateVPCFromHostedZone` | Grants permission to disassociate an Amazon Virtual Private Cloud from a Route 53 private hosted zone | Write | hostedzone | `route53:VPCs` |
| `route53:EnableHostedZoneDNSSEC` | Grants permission to enable DNSSEC signing in a specific hosted zone | Write | hostedzone\* | not listed |
| `route53:GetAccountLimit` | Grants permission to get the specified limit for the current account, for example, the maximum number of health checks that you can create using the account | Read | not listed | not listed |
| `route53:GetChange` | Grants permission to get the current status of a request to create, update, or delete one or more records | List | change\* | not listed |
| `route53:GetCheckerIpRanges` | Grants permission to get a list of the IP ranges that are used by Route 53 health checkers to check the health of your resources | List | not listed | not listed |
| `route53:GetDNSSEC` | Grants permission to get information about DNSSEC for a specific hosted zone, including the key-signing keys in the hosted zone | Read | hostedzone\* | not listed |
| `route53:GetGeoLocation` | Grants permission to get information about whether a specified geographic location is supported for Route 53 geolocation records | List | not listed | not listed |
| `route53:GetHealthCheck` | Grants permission to get information about a specified health check | Read | healthcheck\* | not listed |
| `route53:GetHealthCheckCount` | Grants permission to get the number of health checks that are associated with the current AWS account | List | not listed | not listed |
| `route53:GetHealthCheckLastFailureReason` | Grants permission to get the reason that a specified health check failed most recently | List | healthcheck\* | not listed |
| `route53:GetHealthCheckSource` | Grants permission to get information about a specified health check source | Read | healthchecksource\* | `aws:ResourceTag/${TagKey}` |
| `route53:GetHealthCheckStatus` | Grants permission to get the status of a specified health check | List | healthcheck\* | not listed |
| `route53:GetHostedZone` | Grants permission to get information about a specified hosted zone including the four name servers that Route 53 assigned to the hosted zone | List | hostedzone\* | not listed |
| `route53:GetHostedZoneChangeBatch` | Grants permission to get the records that a specified change batch created, updated, or deleted in a hosted zone, and to list the changes to a specified record in a hosted zone's change history | List | hostedzone\* | not listed |
| `route53:GetHostedZoneCount` | Grants permission to get the number of hosted zones that are associated with the current AWS account | List | not listed | not listed |
| `route53:GetHostedZoneLimit` | Grants permission to get the specified limit for a specified hosted zone | Read | hostedzone\* | not listed |
| `route53:GetIpGuardrailPolicy` | Grants permission to get information about an IP guardrail policy | Read | not listed | not listed |
| `route53:GetQueryLoggingConfig` | Grants permission to get information about a specified configuration for DNS query logging | Read | queryloggingconfig\* | not listed |
| `route53:GetReusableDelegationSet` | Grants permission to get information about a specified reusable delegation set, including the four name servers that are assigned to the delegation set | List | delegationset\* | not listed |
| `route53:GetReusableDelegationSetLimit` | Grants permission to get the maximum number of hosted zones that you can associate with the specified reusable delegation set | Read | delegationset\* | not listed |
| `route53:GetTrafficPolicy` | Grants permission to get information about a specified traffic policy version | Read | trafficpolicy\* | not listed |
| `route53:GetTrafficPolicyInstance` | Grants permission to get information about a specified traffic policy instance | Read | trafficpolicyinstance\* | not listed |
| `route53:GetTrafficPolicyInstanceCount` | Grants permission to get the number of traffic policy instances that are associated with the current AWS account | Read | not listed | not listed |
| `route53:ListCidrBlocks` | Grants permission to get a list of the CIDR blocks within a specified CIDR collection | List | cidrcollection\* | not listed |
| `route53:ListCidrCollections` | Grants permission to get a list of the CIDR collections that are associated with the current AWS account | List | not listed | not listed |
| `route53:ListCidrLocations` | Grants permission to get a list of the CIDR locations that belong to a specified CIDR collection | List | cidrcollection\* | not listed |
| `route53:ListGeoLocations` | Grants permission to get a list of geographic locations that Route 53 supports for geolocation | Read | not listed | not listed |
| `route53:ListHealthCheckSources` | Grants permission to get a list of the health check sources that are associated with the current AWS account | List | not listed | not listed |
| `route53:ListHealthChecks` | Grants permission to get a list of the health checks that are associated with the current AWS account | Read | not listed | not listed |
| `route53:ListHealthChecksBySource` | Grants permission to get a list of the health checks that use a specified health check source | List | healthchecksource\* | `aws:ResourceTag/${TagKey}` |
| `route53:ListHostedZoneChangeBatches` | Grants permission to get a list of the change batches in a specified hosted zone's change history | List | hostedzone\* | not listed |
| `route53:ListHostedZones` | Grants permission to get a list of the public and private hosted zones that are associated with the current AWS account | List | not listed | not listed |
| `route53:ListHostedZonesByName` | Grants permission to get a list of your hosted zones in lexicographic order. Hosted zones are sorted by name with the labels reversed, for example, com.example.www | List | not listed | not listed |
| `route53:ListHostedZonesByVPC` | Grants permission to get a list of all the private hosted zones that a specified VPC is associated with | List | not listed | `route53:VPCs` |
| `route53:ListIpGuardrailPolicies` | Grants permission to list the IP guardrail policies in an organization | List | not listed | not listed |
| `route53:ListQueryLoggingConfigs` | Grants permission to list the configurations for DNS query logging that are associated with the current AWS account or the configuration that is associated with a specified hosted zone | List | hostedzone | not listed |
| `route53:ListResourceRecordSetProtections` | Grants permission to list the record protections in a specified hosted zone | List | hostedzone\* | not listed |
| `route53:ListResourceRecordSets` | Grants permission to list the records in a specified hosted zone | List | hostedzone\* | not listed |
| `route53:ListReusableDelegationSets` | Grants permission to list the reusable delegation sets that are associated with the current AWS account. | Read | not listed | not listed |
| `route53:ListTagsForResource` | Grants permission to list tags for one health check, health check source, or hosted zone | Read | healthcheck, healthchecksource, hostedzone | `aws:ResourceTag/${TagKey}` |
| `route53:ListTagsForResources` | Grants permission to list tags for up to 10 health checks, health check sources, or hosted zones | Read | healthcheck, healthchecksource, hostedzone | `aws:ResourceTag/${TagKey}` |
| `route53:ListTrafficPolicies` | Grants permission to get information about the latest version for every traffic policy that is associated with the current AWS account. Policies are listed in the order in which they were created | List | not listed | not listed |
| `route53:ListTrafficPolicyInstances` | Grants permission to get information about the traffic policy instances that you created by using the current AWS account | Read | not listed | not listed |
| `route53:ListTrafficPolicyInstancesByHostedZone` | Grants permission to get information about the traffic policy instances that you created in a specified hosted zone | List | hostedzone\* | not listed |
| `route53:ListTrafficPolicyInstancesByPolicy` | Grants permission to get information about the traffic policy instances that you created using a specified traffic policy version | List | trafficpolicy\* | not listed |
| `route53:ListTrafficPolicyVersions` | Grants permission to get information about all the versions for a specified traffic policy | List | trafficpolicy\* | not listed |
| `route53:ListVPCAssociationAuthorizations` | Grants permission to get a list of the VPCs that were created by other accounts and that can be associated with a specified hosted zone | List | hostedzone\* | not listed |
| `route53:TestDNSAnswer` | Grants permission to get the value that Route 53 returns in response to a DNS query for a specified record name and type | Read | not listed | not listed |
| `route53:UpdateHealthCheck` | Grants permission to update an existing health check | Write | healthcheck\* | not listed |
| `route53:UpdateHostedZoneComment` | Grants permission to update the comment for a specified hosted zone | Write | hostedzone\* | not listed |
| `route53:UpdateHostedZoneFeatures` | Grants permission to update features for a specified hosted zone | Write | hostedzone\* | not listed |
| `route53:UpdateHostedZoneTier` | Grants permission to update the tier for a specified hosted zone | Write | hostedzone\* | not listed |
| `route53:UpdateIpGuardrailPolicy` | Grants permission to update the rules of an IP guardrail policy | Write | not listed | not listed |
| `route53:UpdateTrafficPolicyComment` | Grants permission to update the comment for a specified traffic policy version | Write | trafficpolicy\* | not listed |
| `route53:UpdateTrafficPolicyInstance` | Grants permission to update the records in a specified hosted zone that were created based on the settings in a specified traffic policy version | Write | trafficpolicyinstance\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `change` | `arn:${Partition}:route53:::change/${Id}` | not listed |
| `cidrcollection` | `arn:${Partition}:route53:::cidrcollection/${Id}` | not listed |
| `delegationset` | `arn:${Partition}:route53:::delegationset/${Id}` | not listed |
| `healthcheck` | `arn:${Partition}:route53:::healthcheck/${Id}` | not listed |
| `healthchecksource` | `arn:${Partition}:route53:::healthchecksource/${Id}` | `aws:ResourceTag/${TagKey}` |
| `hostedzone` | `arn:${Partition}:route53:::hostedzone/${Id}` | not listed |
| `queryloggingconfig` | `arn:${Partition}:route53:::queryloggingconfig/${Id}` | not listed |
| `trafficpolicy` | `arn:${Partition}:route53:::trafficpolicy/${Id}` | not listed |
| `trafficpolicyinstance` | `arn:${Partition}:route53:::trafficpolicyinstance/${Id}` | not listed |
| `vpc` | `arn:${Partition}:ec2:${Region}:${Account}:vpc/${VpcId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |
| `route53:ChangeResourceRecordSetsActions` | Filters access by the change actions, CREATE, UPSERT, or DELETE, in a ChangeResourceRecordSets request | ArrayOfString |
| `route53:ChangeResourceRecordSetsNormalizedRecordNames` | Filters access by the normalized DNS record names in a ChangeResourceRecordSets request | ArrayOfString |
| `route53:ChangeResourceRecordSetsRecordTypes` | Filters access by the DNS record types in a ChangeResourceRecordSets request | ArrayOfString |
| `route53:VPCs` | Filters access by VPCs in request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivateKeySigningKey` | not listed | `route53:ActivateKeySigningKey` |
| `AssociateVPCWithHostedZone` | not listed | `route53:AssociateVPCWithHostedZone` |
| `ChangeCidrCollection` | not listed | `route53:ChangeCidrCollection` |
| `ChangeResourceRecordSets` | not listed | `route53:ChangeResourceRecordSets` |
| `ChangeTagsForResource` | not listed | `route53:ChangeTagsForResource` |
| `CreateCidrCollection` | not listed | `route53:CreateCidrCollection` |
| `CreateHealthCheck` | not listed | `route53:CreateHealthCheck` |
| `CreateHealthCheckSource` | not listed | `route53:ChangeTagsForResource`, `route53:CreateHealthCheckSource` |
| `CreateHostedZone` | not listed | `route53:CreateHostedZone` |
| `CreateKeySigningKey` | not listed | `route53:CreateKeySigningKey` |
| `CreateQueryLoggingConfig` | not listed | `route53:CreateQueryLoggingConfig` |
| `CreateResourceRecordSetProtections` | not listed | `route53:CreateResourceRecordSetProtections` |
| `CreateReusableDelegationSet` | not listed | `route53:CreateReusableDelegationSet` |
| `CreateTrafficPolicy` | not listed | `route53:CreateTrafficPolicy` |
| `CreateTrafficPolicyInstance` | not listed | `route53:CreateTrafficPolicyInstance` |
| `CreateTrafficPolicyVersion` | not listed | `route53:CreateTrafficPolicyVersion` |
| `CreateVPCAssociationAuthorization` | not listed | `route53:CreateVPCAssociationAuthorization` |
| `DeactivateKeySigningKey` | not listed | `route53:DeactivateKeySigningKey` |
| `DeleteCidrCollection` | not listed | `route53:DeleteCidrCollection` |
| `DeleteHealthCheck` | not listed | `route53:DeleteHealthCheck` |
| `DeleteHealthCheckSource` | not listed | `route53:DeleteHealthCheckSource` |
| `DeleteHostedZone` | not listed | `route53:DeleteHostedZone` |
| `DeleteKeySigningKey` | not listed | `route53:DeleteKeySigningKey` |
| `DeleteQueryLoggingConfig` | not listed | `route53:DeleteQueryLoggingConfig` |
| `DeleteResourceRecordSetProtections` | not listed | `route53:DeleteResourceRecordSetProtections` |
| `DeleteReusableDelegationSet` | not listed | `route53:DeleteReusableDelegationSet` |
| `DeleteTrafficPolicy` | not listed | `route53:DeleteTrafficPolicy` |
| `DeleteTrafficPolicyInstance` | not listed | `route53:DeleteTrafficPolicyInstance` |
| `DeleteVPCAssociationAuthorization` | not listed | `route53:DeleteVPCAssociationAuthorization` |
| `DisableHostedZoneDNSSEC` | not listed | `route53:DisableHostedZoneDNSSEC` |
| `DisassociateVPCFromHostedZone` | not listed | `route53:DisassociateVPCFromHostedZone` |
| `EnableHostedZoneDNSSEC` | not listed | `route53:EnableHostedZoneDNSSEC` |
| `GetAccountLimit` | not listed | `route53:GetAccountLimit` |
| `GetChange` | not listed | `route53:GetChange` |
| `GetCheckerIpRanges` | not listed | `route53:GetCheckerIpRanges` |
| `GetDNSSEC` | not listed | `route53:GetDNSSEC` |
| `GetGeoLocation` | not listed | `route53:GetGeoLocation` |
| `GetHealthCheck` | not listed | `route53:GetHealthCheck` |
| `GetHealthCheckCount` | not listed | `route53:GetHealthCheckCount` |
| `GetHealthCheckLastFailureReason` | not listed | `route53:GetHealthCheckLastFailureReason` |
| `GetHealthCheckSource` | not listed | `route53:GetHealthCheckSource` |
| `GetHealthCheckStatus` | not listed | `route53:GetHealthCheckStatus` |
| `GetHostedZone` | not listed | `route53:GetHostedZone` |
| `GetHostedZoneChangeBatch` | not listed | `route53:GetHostedZoneChangeBatch`, `route53:ListResourceRecordSets` |
| `GetHostedZoneCount` | not listed | `route53:GetHostedZoneCount` |
| `GetHostedZoneLimit` | not listed | `route53:GetHostedZoneLimit` |
| `GetQueryLoggingConfig` | not listed | `route53:GetQueryLoggingConfig` |
| `GetReusableDelegationSet` | not listed | `route53:GetReusableDelegationSet` |
| `GetReusableDelegationSetLimit` | not listed | `route53:GetReusableDelegationSetLimit` |
| `GetTrafficPolicy` | not listed | `route53:GetTrafficPolicy` |
| `GetTrafficPolicyInstance` | not listed | `route53:GetTrafficPolicyInstance` |
| `GetTrafficPolicyInstanceCount` | not listed | `route53:GetTrafficPolicyInstanceCount` |
| `ListCidrBlocks` | not listed | `route53:ListCidrBlocks` |
| `ListCidrCollections` | not listed | `route53:ListCidrCollections` |
| `ListCidrLocations` | not listed | `route53:ListCidrLocations` |
| `ListGeoLocations` | not listed | `route53:ListGeoLocations` |
| `ListHealthCheckSources` | not listed | `route53:ListHealthCheckSources` |
| `ListHealthChecks` | not listed | `route53:ListHealthChecks` |
| `ListHealthChecksBySource` | not listed | `route53:ListHealthChecksBySource` |
| `ListHostedZoneChangeBatches` | not listed | `route53:ListHostedZoneChangeBatches` |
| `ListHostedZones` | not listed | `route53:ListHostedZones` |
| `ListHostedZonesByName` | not listed | `route53:ListHostedZonesByName` |
| `ListHostedZonesByVPC` | not listed | `route53:ListHostedZonesByVPC` |
| `ListQueryLoggingConfigs` | not listed | `route53:ListQueryLoggingConfigs` |
| `ListResourceRecordSetChanges` | not listed | `route53:GetHostedZoneChangeBatch`, `route53:ListResourceRecordSets` |
| `ListResourceRecordSetProtections` | not listed | `route53:ListResourceRecordSetProtections` |
| `ListResourceRecordSets` | not listed | `route53:ListResourceRecordSets` |
| `ListReusableDelegationSets` | not listed | `route53:ListReusableDelegationSets` |
| `ListTagsForResource` | not listed | `route53:ListTagsForResource` |
| `ListTagsForResources` | not listed | `route53:ListTagsForResources` |
| `ListTrafficPolicies` | not listed | `route53:ListTrafficPolicies` |
| `ListTrafficPolicyInstances` | not listed | `route53:ListTrafficPolicyInstances` |
| `ListTrafficPolicyInstancesByHostedZone` | not listed | `route53:ListTrafficPolicyInstancesByHostedZone` |
| `ListTrafficPolicyInstancesByPolicy` | not listed | `route53:ListTrafficPolicyInstancesByPolicy` |
| `ListTrafficPolicyVersions` | not listed | `route53:ListTrafficPolicyVersions` |
| `ListVPCAssociationAuthorizations` | not listed | `route53:ListVPCAssociationAuthorizations` |
| `TestDNSAnswer` | not listed | `route53:TestDNSAnswer` |
| `UpdateHealthCheck` | not listed | `route53:UpdateHealthCheck` |
| `UpdateHostedZoneComment` | not listed | `route53:UpdateHostedZoneComment` |
| `UpdateHostedZoneFeatures` | not listed | `route53:UpdateHostedZoneFeatures` |
| `UpdateHostedZoneTier` | not listed | `route53:UpdateHostedZoneTier` |
| `UpdateTrafficPolicyComment` | not listed | `route53:UpdateTrafficPolicyComment` |
| `UpdateTrafficPolicyInstance` | not listed | `route53:UpdateTrafficPolicyInstance` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
