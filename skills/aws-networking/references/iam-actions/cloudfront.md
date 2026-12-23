---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html
---

# Amazon CloudFront IAM actions, resources and condition keys (`cloudfront`)

## Signature / Usage

Use `cloudfront:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudfront` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security_iam_id-based-policy-examples.html (lines 372-388 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": "cloudfront:CreateDistribution",
            "Resource": "*"
        },
        {
            "Sid": "VisualEditor1",
            "Effect": "Allow",
            "Action": "cloudfront:ListDistributions",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudfront:AssociateAlias` | Grants permission to associate an alias to a CloudFront distribution | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:AssociateDistributionTenantWebACL` | Grants permission to associate a distribution tenant with an AWS WAF web ACL | Write | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:AssociateDistributionWebACL` | Grants permission to associate a distribution with an AWS WAF web ACL | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:CopyDistribution` | Grants permission to copy an existing distribution and create a new web distribution | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:CreateAnycastIpList` | Grants permission to create an Anycast static IP list | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateCachePolicy` | Grants permission to add a new cache policy to CloudFront | Write | not listed | not listed |
| `cloudfront:CreateCloudFrontOriginAccessIdentity` | Grants permission to create a new CloudFront origin access identity | Write | not listed | not listed |
| `cloudfront:CreateConnectionFunction` | Grants permission to create a connection function | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateConnectionGroup` | Grants permission to create a connection group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateContinuousDeploymentPolicy` | Grants permission to add a new continuous-deployment policy to CloudFront | Write | not listed | not listed |
| `cloudfront:CreateDistribution` | Grants permission to create a new web distribution | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateDistributionTenant` | Grants permission to create a distribution tenant | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateFieldLevelEncryptionConfig` | Grants permission to create a new field-level encryption configuration | Write | not listed | not listed |
| `cloudfront:CreateFieldLevelEncryptionProfile` | Grants permission to create a field-level encryption profile | Write | not listed | not listed |
| `cloudfront:CreateFunction` | Grants permission to create a CloudFront function | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateInvalidation` | Grants permission to create a new invalidation batch request | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:CreateInvalidationForDistributionTenant` | Grants permission to create an invalidation for a distribution tenant | Write | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:CreateKeyGroup` | Grants permission to add a new key group to CloudFront | Write | not listed | not listed |
| `cloudfront:CreateKeyValueStore` | Grants permission to create a CloudFront KeyValueStore | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateMonitoringSubscription` | Grants permission to enable additional CloudWatch metrics for the specified CloudFront distribution. The additional metrics incur an additional cost | Write | not listed | not listed |
| `cloudfront:CreateOriginAccessControl` | Grants permission to create a new origin access control | Write | not listed | not listed |
| `cloudfront:CreateOriginRequestPolicy` | Grants permission to add a new origin request policy to CloudFront | Write | not listed | not listed |
| `cloudfront:CreatePublicKey` | Grants permission to add a new public key to CloudFront | Write | not listed | not listed |
| `cloudfront:CreateRealtimeLogConfig` | Grants permission to create a real-time log configuration | Write | not listed | not listed |
| `cloudfront:CreateResponseHeadersPolicy` | Grants permission to add a new response headers policy to CloudFront | Write | not listed | not listed |
| `cloudfront:CreateStreamingDistribution` | Grants permission to create a new RTMP distribution | Write | not listed | not listed |
| `cloudfront:CreateStreamingDistributionWithTags` | Grants permission to create a new RTMP distribution with tags | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateTrustStore` | Grants permission to create a trust store | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:CreateVpcOrigin` | Grants permission to create a VPC origin | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:DeleteAnycastIpList` | Grants permission to delete an Anycast static IP list | Write | anycast-ip-list\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteCachePolicy` | Grants permission to delete a cache policy | Write | cache-policy\* | not listed |
| `cloudfront:DeleteCloudFrontOriginAccessIdentity` | Grants permission to delete a CloudFront origin access identity | Write | origin-access-identity\* | not listed |
| `cloudfront:DeleteConnectionFunction` | Grants permission to delete a connection function | Write | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteConnectionGroup` | Grants permission to delete a connection group | Write | connection-group\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteContinuousDeploymentPolicy` | Grants permission to delete a continuous-deployment policy | Write | continuous-deployment-policy\* | not listed |
| `cloudfront:DeleteDistribution` | Grants permission to delete a web distribution | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteDistributionTenant` | Grants permission to delete a distribution tenant | Write | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteFieldLevelEncryptionConfig` | Grants permission to delete a field-level encryption configuration | Write | field-level-encryption-config\* | not listed |
| `cloudfront:DeleteFieldLevelEncryptionProfile` | Grants permission to delete a field-level encryption profile | Write | field-level-encryption-profile\* | not listed |
| `cloudfront:DeleteFunction` | Grants permission to delete a CloudFront function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteKeyGroup` | Grants permission to delete a key group | Write | not listed | not listed |
| `cloudfront:DeleteKeyValueStore` | Grants permission to delete a CloudFront KeyValueStore | Write | key-value-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteMonitoringSubscription` | Grants permission to disable additional CloudWatch metrics for the specified CloudFront distribution | Write | not listed | not listed |
| `cloudfront:DeleteOriginAccessControl` | Grants permission to delete an origin access control | Write | origin-access-control\* | not listed |
| `cloudfront:DeleteOriginRequestPolicy` | Grants permission to delete an origin request policy | Write | origin-request-policy\* | not listed |
| `cloudfront:DeletePublicKey` | Grants permission to delete a public key from CloudFront | Write | not listed | not listed |
| `cloudfront:DeleteRealtimeLogConfig` | Grants permission to delete a real-time log configuration | Write | realtime-log-config\* | not listed |
| `cloudfront:DeleteResourcePolicy` | Grants permission to delete a resource's policy document | Write | vpcorigin | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteResponseHeadersPolicy` | Grants permission to delete a response headers policy | Write | response-headers-policy\* | not listed |
| `cloudfront:DeleteStreamingDistribution` | Grants permission to delete an RTMP distribution | Write | streaming-distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteTrustStore` | Grants permission to delete a trust store | Write | trust-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DeleteVpcOrigin` | Grants permission to delete a VPC origin | Write | vpcorigin\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DescribeConnectionFunction` | Grants permission to get a connection function summary | Read | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DescribeFunction` | Grants permission to get a CloudFront function summary | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DescribeKeyValueStore` | Grants permission to get a CloudFront KeyValueStore summary | Read | key-value-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DisassociateDistributionTenantWebACL` | Grants permission to disassociate a distribution tenant from an AWS WAF web ACL | Write | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:DisassociateDistributionWebACL` | Grants permission to disassociate a distribution from an AWS WAF web ACL | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetAnycastIpList` | Grants permission to get an Anycast static IP list | Read | anycast-ip-list\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetCachePolicy` | Grants permission to get the cache policy | Read | cache-policy\* | not listed |
| `cloudfront:GetCachePolicyConfig` | Grants permission to get the cache policy configuration | Read | cache-policy\* | not listed |
| `cloudfront:GetCloudFrontOriginAccessIdentity` | Grants permission to get the information about a CloudFront origin access identity | Read | origin-access-identity\* | not listed |
| `cloudfront:GetCloudFrontOriginAccessIdentityConfig` | Grants permission to get the configuration information about a Cloudfront origin access identity | Read | origin-access-identity\* | not listed |
| `cloudfront:GetConnectionFunction` | Grants permission to get a connection function's code | Read | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetConnectionGroup` | Grants permission to get information about a connection group | Read | connection-group\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetConnectionGroupByRoutingEndpoint` | Grants permission to get information about a connection group by the specified routing endpoint | Read | connection-group\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetContinuousDeploymentPolicy` | Grants permission to get the continuous-deployment policy | Read | continuous-deployment-policy\* | not listed |
| `cloudfront:GetContinuousDeploymentPolicyConfig` | Grants permission to get the continuous-deployment policy configuration | Read | continuous-deployment-policy\* | not listed |
| `cloudfront:GetDistribution` | Grants permission to get the information about a web distribution | Read | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetDistributionConfig` | Grants permission to get the configuration information about a distribution | Read | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetDistributionTenant` | Grants permission to get information about a distribution tenant | Read | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetDistributionTenantByDomain` | Grants permission to get information about a distribution tenant by the associated domain | Read | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetFieldLevelEncryption` | Grants permission to get the field-level encryption configuration information | Read | field-level-encryption-config\* | not listed |
| `cloudfront:GetFieldLevelEncryptionConfig` | Grants permission to get the field-level encryption configuration information | Read | field-level-encryption-config\* | not listed |
| `cloudfront:GetFieldLevelEncryptionProfile` | Grants permission to get the field-level encryption configuration information | Read | field-level-encryption-profile\* | not listed |
| `cloudfront:GetFieldLevelEncryptionProfileConfig` | Grants permission to get the field-level encryption profile configuration information | Read | field-level-encryption-profile\* | not listed |
| `cloudfront:GetFunction` | Grants permission to get a CloudFront function's code | Read | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetInvalidation` | Grants permission to get the information about an invalidation | Read | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetInvalidationForDistributionTenant` | Grants permission to get information about an invalidation for a distribution tenant | Read | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetKeyGroup` | Grants permission to get a key group | Read | not listed | not listed |
| `cloudfront:GetKeyGroupConfig` | Grants permission to get a key group configuration | Read | not listed | not listed |
| `cloudfront:GetManagedCertificateDetails` | Grants permission to get details about a CloudFront managed certificate | Read | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetMonitoringSubscription` | Grants permission to get information about whether additional CloudWatch metrics are enabled for the specified CloudFront distribution | Read | not listed | not listed |
| `cloudfront:GetOriginAccessControl` | Grants permission to get the origin access control | Read | origin-access-control\* | not listed |
| `cloudfront:GetOriginAccessControlConfig` | Grants permission to get the origin access control configuration | Read | origin-access-control\* | not listed |
| `cloudfront:GetOriginRequestPolicy` | Grants permission to get the origin request policy | Read | origin-request-policy\* | not listed |
| `cloudfront:GetOriginRequestPolicyConfig` | Grants permission to get the origin request policy configuration | Read | origin-request-policy\* | not listed |
| `cloudfront:GetPublicKey` | Grants permission to get the public key information | Read | not listed | not listed |
| `cloudfront:GetPublicKeyConfig` | Grants permission to get the public key configuration information | Read | not listed | not listed |
| `cloudfront:GetRealtimeLogConfig` | Grants permission to get a real-time log configuration | Read | realtime-log-config\* | not listed |
| `cloudfront:GetResourcePolicy` | Grants permission to get the information about a resource's policy document | Read | vpcorigin | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetResponseHeadersPolicy` | Grants permission to get the response headers policy | Read | response-headers-policy\* | not listed |
| `cloudfront:GetResponseHeadersPolicyConfig` | Grants permission to get the response headers policy configuration | Read | response-headers-policy\* | not listed |
| `cloudfront:GetStreamingDistribution` | Grants permission to get the information about an RTMP distribution | Read | streaming-distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetStreamingDistributionConfig` | Grants permission to get the configuration information about a streaming distribution | Read | streaming-distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetTrustStore` | Grants permission to get information about a trust store | Read | trust-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:GetVpcOrigin` | Grants permission to get the information about a VPC origin | Read | vpcorigin\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListAnycastIpLists` | Grants permission to list your Anycast static IP lists | List | not listed | not listed |
| `cloudfront:ListCachePolicies` | Grants permission to list all cache policies that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListCloudFrontOriginAccessIdentities` | Grants permission to list your CloudFront origin access identities | List | not listed | not listed |
| `cloudfront:ListConflictingAliases` | Grants permission to list all aliases that conflict with the given alias in CloudFront | List | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListConnectionFunctions` | Grants permission to list the connection functions in your AWS account | List | not listed | not listed |
| `cloudfront:ListConnectionGroups` | Grants permission to list the connection groups in your AWS account | List | not listed | not listed |
| `cloudfront:ListContinuousDeploymentPolicies` | Grants permission to list all continuous-deployment policies in the account | List | not listed | not listed |
| `cloudfront:ListDistributionTenants` | Grants permission to list the distribution tenants in your AWS account | List | not listed | not listed |
| `cloudfront:ListDistributionTenantsByCustomization` | Grants permission to list the distribution tenants by the customization that you specify | List | not listed | not listed |
| `cloudfront:ListDistributions` | Grants permission to list the distributions associated with your AWS account | List | not listed | not listed |
| `cloudfront:ListDistributionsByAnycastIpListId` | Grants permission to list the distributions in your account that are associated with the specified AnycastIpListId | List | not listed | not listed |
| `cloudfront:ListDistributionsByCachePolicyId` | Grants permission to list distribution IDs for distributions that have a cache behavior that's associated with the specified cache policy | List | not listed | not listed |
| `cloudfront:ListDistributionsByConnectionFunction` | Grants permission to list summaries for distributions associated with the specified connection function | List | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListDistributionsByConnectionMode` | Grants permission to list the distributions by the specified connection mode | List | not listed | not listed |
| `cloudfront:ListDistributionsByKeyGroup` | Grants permission to list distribution IDs for distributions that have a cache behavior that's associated with the specified key group | List | not listed | not listed |
| `cloudfront:ListDistributionsByOriginRequestPolicyId` | Grants permission to list distribution IDs for distributions that have a cache behavior that's associated with the specified origin request policy | List | not listed | not listed |
| `cloudfront:ListDistributionsByRealtimeLogConfig` | Grants permission to get a list of distributions that have a cache behavior that's associated with the specified real-time log configuration | List | not listed | not listed |
| `cloudfront:ListDistributionsByResponseHeadersPolicyId` | Grants permission to list distribution IDs for distributions that have a cache behavior that's associated with the specified response headers policy | List | not listed | not listed |
| `cloudfront:ListDistributionsByTrustStore` | Grants permission to list summaries for distributions associated with the specified trust store | List | trust-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListDistributionsByVpcOriginId` | Grants permission to list IDs for distributions associated with the specified VPC origin | List | not listed | not listed |
| `cloudfront:ListDistributionsByWebACLId` | Grants permission to list the distributions associated with your AWS account with given AWS WAF web ACL | List | not listed | not listed |
| `cloudfront:ListDomainConflicts` | Grants permission to list domain conflicts for a specified domain | List | distribution, distribution-tenant | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListFieldLevelEncryptionConfigs` | Grants permission to list all field-level encryption configurations that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListFieldLevelEncryptionProfiles` | Grants permission to list all field-level encryption profiles that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListFunctions` | Grants permission to get a list of CloudFront functions | List | not listed | not listed |
| `cloudfront:ListInvalidations` | Grants permission to list your invalidation batches | List | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListInvalidationsForDistributionTenant` | Grants permission to list the invalidations for a distribution tenant | List | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListKeyGroups` | Grants permission to list all key groups that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListKeyValueStores` | Grants permission to get a list of CloudFront KeyValueStores | List | not listed | not listed |
| `cloudfront:ListOriginAccessControls` | Grants permission to list all origin access controls in the account | List | not listed | not listed |
| `cloudfront:ListOriginRequestPolicies` | Grants permission to list all origin request policies that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListPublicKeys` | Grants permission to list all public keys that have been added to CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListRealtimeLogConfigs` | Grants permission to get a list of real-time log configurations | List | not listed | not listed |
| `cloudfront:ListResponseHeadersPolicies` | Grants permission to list all response headers policies that have been created in CloudFront for this account | List | not listed | not listed |
| `cloudfront:ListStreamingDistributions` | Grants permission to list your RTMP distributions | List | not listed | not listed |
| `cloudfront:ListTagsForResource` | Grants permission to list tags for a CloudFront resource | Read | anycast-ip-list, connection-function, connection-group, distribution, distribution-tenant, function, key-value-store, trust-store, vpcorigin | `aws:ResourceTag/${TagKey}` |
| `cloudfront:ListTrustStores` | Grants permission to list the trust stores in your AWS account | List | not listed | not listed |
| `cloudfront:ListVpcOrigins` | Grants permission to list VPC origins | List | not listed | not listed |
| `cloudfront:PublishConnectionFunction` | Grants permission to publish a connection function | Write | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:PublishFunction` | Grants permission to publish a CloudFront function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:PutResourcePolicy` | Grants permission to update or create a resource's policy document | Write | vpcorigin | `aws:ResourceTag/${TagKey}` |
| `cloudfront:TagResource` | Grants permission to add tags to a CloudFront resource | Tagging, Write | anycast-ip-list, connection-function, connection-group, distribution, distribution-tenant, function, key-value-store, streaming-distribution, trust-store, vpcorigin | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:TestConnectionFunction` | Grants permission to test a connection function | Write | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:TestFunction` | Grants permission to test a CloudFront function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UntagResource` | Grants permission to remove tags from a CloudFront resource | Tagging, Write | anycast-ip-list, connection-function, connection-group, distribution, distribution-tenant, function, key-value-store, streaming-distribution, trust-store, vpcorigin | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudfront:UpdateAnycastIpList` | Grants permission to update an Anycast static IP list | Write | anycast-ip-list\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateCachePolicy` | Grants permission to update a cache policy | Write | cache-policy\* | not listed |
| `cloudfront:UpdateCloudFrontOriginAccessIdentity` | Grants permission to set the configuration for a CloudFront origin access identity | Write | origin-access-identity\* | not listed |
| `cloudfront:UpdateConnectionFunction` | Grants permission to update a connection function | Write | connection-function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateConnectionGroup` | Grants permission to update a connection group | Write | connection-group\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateContinuousDeploymentPolicy` | Grants permission to update a continuous-deployment policy | Write | continuous-deployment-policy\* | not listed |
| `cloudfront:UpdateDistribution` | Grants permission to update the configuration for a web distribution | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateDistributionTenant` | Grants permission to update a distribution tenant | Write | distribution-tenant\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateDistributionWithStagingConfig` | Grants permission to copy the configuration from a staging web distribution to its corresponding primary web distribution | Write | distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateDomainAssociation` | Grants permission to update a domain association | Write | distribution, distribution-tenant | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateFieldLevelEncryptionConfig` | Grants permission to update a field-level encryption configuration | Write | not listed | not listed |
| `cloudfront:UpdateFieldLevelEncryptionProfile` | Grants permission to update a field-level encryption profile | Write | field-level-encryption-profile\* | not listed |
| `cloudfront:UpdateFunction` | Grants permission to update a CloudFront function | Write | function\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateKeyGroup` | Grants permission to update a key group | Write | not listed | not listed |
| `cloudfront:UpdateKeyValueStore` | Grants permission to update a CloudFront KeyValueStore | Write | key-value-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateOriginAccessControl` | Grants permission to update an origin access control | Write | origin-access-control\* | not listed |
| `cloudfront:UpdateOriginRequestPolicy` | Grants permission to update an origin request policy | Write | origin-request-policy\* | not listed |
| `cloudfront:UpdatePublicKey` | Grants permission to update public key information | Write | not listed | not listed |
| `cloudfront:UpdateRealtimeLogConfig` | Grants permission to update a real-time log configuration | Write | realtime-log-config\* | not listed |
| `cloudfront:UpdateResponseHeadersPolicy` | Grants permission to update a response headers policy | Write | response-headers-policy\* | not listed |
| `cloudfront:UpdateStreamingDistribution` | Grants permission to update the configuration for an RTMP distribution | Write | streaming-distribution\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateTrustStore` | Grants permission to update a trust store | Write | trust-store\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:UpdateVpcOrigin` | Grants permission to update a VPC origin | Write | vpcorigin\* | `aws:ResourceTag/${TagKey}` |
| `cloudfront:VerifyDnsConfiguration` | Grants permission to verify the DNS configuration for a specified domain | Read | distribution-tenant | `aws:ResourceTag/${TagKey}` |
| `cloudfront:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for a distribution | Permissions management, Write | distribution | `aws:ResourceTag/${TagKey}` |
| `cloudfront:CreateSavingsPlan` | Grants permission to create a new savings plan | Write | not listed | not listed |
| `cloudfront:GetSavingsPlan` | Grants permission to get a savings plan | Read | not listed | not listed |
| `cloudfront:ListDistributionsByLambdaFunction` | Grants permission to list the distributions associated a Lambda function | List | not listed | not listed |
| `cloudfront:ListRateCards` | Grants permission to list CloudFront rate cards for the account | List | not listed | not listed |
| `cloudfront:ListSavingsPlans` | Grants permission to list savings plans in the account | List | not listed | not listed |
| `cloudfront:ListUsages` | Grants permission to list CloudFront usage | List | not listed | not listed |
| `cloudfront:UpdateSavingsPlan` | Grants permission to update a savings plan | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `anycast-ip-list` | `arn:${Partition}:cloudfront::${Account}:anycast-ip-list/${Id}` | `aws:ResourceTag/${TagKey}` |
| `cache-policy` | `arn:${Partition}:cloudfront::${Account}:cache-policy/${Id}` | not listed |
| `connection-function` | `arn:${Partition}:cloudfront::${Account}:connection-function/${Id}` | `aws:ResourceTag/${TagKey}` |
| `connection-group` | `arn:${Partition}:cloudfront::${Account}:connection-group/${Id}` | `aws:ResourceTag/${TagKey}` |
| `continuous-deployment-policy` | `arn:${Partition}:cloudfront::${Account}:continuous-deployment-policy/${Id}` | not listed |
| `distribution` | `arn:${Partition}:cloudfront::${Account}:distribution/${DistributionId}` | `aws:ResourceTag/${TagKey}` |
| `distribution-tenant` | `arn:${Partition}:cloudfront::${Account}:distribution-tenant/${Id}` | `aws:ResourceTag/${TagKey}` |
| `field-level-encryption-config` | `arn:${Partition}:cloudfront::${Account}:field-level-encryption-config/${Id}` | not listed |
| `field-level-encryption-profile` | `arn:${Partition}:cloudfront::${Account}:field-level-encryption-profile/${Id}` | not listed |
| `function` | `arn:${Partition}:cloudfront::${Account}:function/${Name}` | `aws:ResourceTag/${TagKey}` |
| `key-value-store` | `arn:${Partition}:cloudfront::${Account}:key-value-store/${Name}` | `aws:ResourceTag/${TagKey}` |
| `origin-access-control` | `arn:${Partition}:cloudfront::${Account}:origin-access-control/${Id}` | not listed |
| `origin-access-identity` | `arn:${Partition}:cloudfront::${Account}:origin-access-identity/${Id}` | not listed |
| `origin-request-policy` | `arn:${Partition}:cloudfront::${Account}:origin-request-policy/${Id}` | not listed |
| `realtime-log-config` | `arn:${Partition}:cloudfront::${Account}:realtime-log-config/${Name}` | not listed |
| `response-headers-policy` | `arn:${Partition}:cloudfront::${Account}:response-headers-policy/${Id}` | not listed |
| `streaming-distribution` | `arn:${Partition}:cloudfront::${Account}:streaming-distribution/${DistributionId}` | `aws:ResourceTag/${TagKey}` |
| `trust-store` | `arn:${Partition}:cloudfront::${Account}:trust-store/${Id}` | `aws:ResourceTag/${TagKey}` |
| `vpcorigin` | `arn:${Partition}:cloudfront::${Account}:vpcorigin/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateAlias` | not listed | `cloudfront:AssociateAlias`, `cloudfront:UpdateDistribution` |
| `AssociateDistributionTenantWebACL` | not listed | `cloudfront:AssociateDistributionTenantWebACL` |
| `AssociateDistributionWebACL` | not listed | `cloudfront:AssociateDistributionWebACL`, `cloudfront:GetVpcOrigin` |
| `CopyDistribution` | not listed | `cloudfront:CopyDistribution`, `cloudfront:CreateDistribution`, `cloudfront:GetDistribution`, `cloudfront:GetVpcOrigin` |
| `CreateAnycastIpList` | not listed | `cloudfront:CreateAnycastIpList`, `cloudfront:TagResource` |
| `CreateCachePolicy` | not listed | `cloudfront:CreateCachePolicy` |
| `CreateCloudFrontOriginAccessIdentity` | not listed | `cloudfront:CreateCloudFrontOriginAccessIdentity` |
| `CreateConnectionFunction` | not listed | `cloudfront:CreateConnectionFunction`, `cloudfront:TagResource` |
| `CreateConnectionGroup` | not listed | `cloudfront:CreateConnectionGroup`, `cloudfront:TagResource` |
| `CreateContinuousDeploymentPolicy` | not listed | `cloudfront:CreateContinuousDeploymentPolicy` |
| `CreateDistribution` | not listed | `cloudfront:CreateConnectionGroup`, `cloudfront:CreateDistribution`, `cloudfront:GetVpcOrigin` |
| `CreateDistributionTenant` | not listed | `cloudfront:CreateDistributionTenant`, `cloudfront:GetVpcOrigin`, `cloudfront:TagResource` |
| `CreateDistributionWithTags` | not listed | `cloudfront:CreateConnectionGroup`, `cloudfront:CreateDistribution`, `cloudfront:GetVpcOrigin`, `cloudfront:TagResource` |
| `CreateFieldLevelEncryptionConfig` | not listed | `cloudfront:CreateFieldLevelEncryptionConfig` |
| `CreateFieldLevelEncryptionProfile` | not listed | `cloudfront:CreateFieldLevelEncryptionProfile` |
| `CreateFunction` | not listed | `cloudfront:CreateFunction`, `cloudfront:TagResource` |
| `CreateInvalidation` | not listed | `cloudfront:CreateInvalidation` |
| `CreateInvalidationForDistributionTenant` | not listed | `cloudfront:CreateInvalidationForDistributionTenant` |
| `CreateKeyGroup` | not listed | `cloudfront:CreateKeyGroup` |
| `CreateKeyValueStore` | not listed | `cloudfront:CreateKeyValueStore`, `cloudfront:TagResource` |
| `CreateMonitoringSubscription` | not listed | `cloudfront:CreateMonitoringSubscription` |
| `CreateOriginAccessControl` | not listed | `cloudfront:CreateOriginAccessControl` |
| `CreateOriginRequestPolicy` | not listed | `cloudfront:CreateOriginRequestPolicy` |
| `CreatePublicKey` | not listed | `cloudfront:CreatePublicKey` |
| `CreateRealtimeLogConfig` | not listed | `cloudfront:CreateRealtimeLogConfig`, `iam:PassRole` |
| `CreateResponseHeadersPolicy` | not listed | `cloudfront:CreateResponseHeadersPolicy` |
| `CreateTrustStore` | not listed | `cloudfront:CreateTrustStore`, `cloudfront:TagResource` |
| `CreateVpcOrigin` | not listed | `cloudfront:CreateVpcOrigin`, `cloudfront:TagResource` |
| `DeleteAnycastIpList` | not listed | `cloudfront:DeleteAnycastIpList` |
| `DeleteCachePolicy` | not listed | `cloudfront:DeleteCachePolicy` |
| `DeleteCloudFrontOriginAccessIdentity` | not listed | `cloudfront:DeleteCloudFrontOriginAccessIdentity` |
| `DeleteConnectionFunction` | not listed | `cloudfront:DeleteConnectionFunction` |
| `DeleteConnectionGroup` | not listed | `cloudfront:DeleteConnectionGroup` |
| `DeleteContinuousDeploymentPolicy` | not listed | `cloudfront:DeleteContinuousDeploymentPolicy` |
| `DeleteDistribution` | not listed | `cloudfront:DeleteDistribution` |
| `DeleteDistributionTenant` | not listed | `cloudfront:DeleteDistributionTenant` |
| `DeleteFieldLevelEncryptionConfig` | not listed | `cloudfront:DeleteFieldLevelEncryptionConfig` |
| `DeleteFieldLevelEncryptionProfile` | not listed | `cloudfront:DeleteFieldLevelEncryptionProfile` |
| `DeleteFunction` | not listed | `cloudfront:DeleteFunction` |
| `DeleteKeyGroup` | not listed | `cloudfront:DeleteKeyGroup` |
| `DeleteKeyValueStore` | not listed | `cloudfront:DeleteKeyValueStore` |
| `DeleteMonitoringSubscription` | not listed | `cloudfront:DeleteMonitoringSubscription` |
| `DeleteOriginAccessControl` | not listed | `cloudfront:DeleteOriginAccessControl` |
| `DeleteOriginRequestPolicy` | not listed | `cloudfront:DeleteOriginRequestPolicy` |
| `DeletePublicKey` | not listed | `cloudfront:DeletePublicKey` |
| `DeleteRealtimeLogConfig` | not listed | `cloudfront:DeleteRealtimeLogConfig` |
| `DeleteResourcePolicy` | not listed | `cloudfront:DeleteResourcePolicy` |
| `DeleteResponseHeadersPolicy` | not listed | `cloudfront:DeleteResponseHeadersPolicy` |
| `DeleteStreamingDistribution` | not listed | `cloudfront:DeleteStreamingDistribution` |
| `DeleteTrustStore` | not listed | `cloudfront:DeleteTrustStore` |
| `DeleteVpcOrigin` | not listed | `cloudfront:DeleteVpcOrigin` |
| `DescribeConnectionFunction` | not listed | `cloudfront:DescribeConnectionFunction` |
| `DescribeFunction` | not listed | `cloudfront:DescribeFunction` |
| `DescribeKeyValueStore` | not listed | `cloudfront:DescribeKeyValueStore` |
| `DisassociateDistributionTenantWebACL` | not listed | `cloudfront:DisassociateDistributionTenantWebACL` |
| `DisassociateDistributionWebACL` | not listed | `cloudfront:DisassociateDistributionWebACL` |
| `GetAnycastIpList` | not listed | `cloudfront:GetAnycastIpList` |
| `GetCachePolicy` | not listed | `cloudfront:GetCachePolicy` |
| `GetCachePolicyConfig` | not listed | `cloudfront:GetCachePolicyConfig` |
| `GetCloudFrontOriginAccessIdentity` | not listed | `cloudfront:GetCloudFrontOriginAccessIdentity` |
| `GetCloudFrontOriginAccessIdentityConfig` | not listed | `cloudfront:GetCloudFrontOriginAccessIdentityConfig` |
| `GetConnectionFunction` | not listed | `cloudfront:GetConnectionFunction` |
| `GetConnectionGroup` | not listed | `cloudfront:GetConnectionGroup` |
| `GetConnectionGroupByRoutingEndpoint` | not listed | `cloudfront:GetConnectionGroupByRoutingEndpoint` |
| `GetContinuousDeploymentPolicy` | not listed | `cloudfront:GetContinuousDeploymentPolicy` |
| `GetContinuousDeploymentPolicyConfig` | not listed | `cloudfront:GetContinuousDeploymentPolicyConfig` |
| `GetDistribution` | not listed | `cloudfront:GetDistribution` |
| `GetDistributionConfig` | not listed | `cloudfront:GetDistributionConfig` |
| `GetDistributionTenant` | not listed | `cloudfront:GetDistributionTenant` |
| `GetDistributionTenantByDomain` | not listed | `cloudfront:GetDistributionTenantByDomain` |
| `GetFieldLevelEncryption` | not listed | `cloudfront:GetFieldLevelEncryption` |
| `GetFieldLevelEncryptionConfig` | not listed | `cloudfront:GetFieldLevelEncryptionConfig` |
| `GetFieldLevelEncryptionProfile` | not listed | `cloudfront:GetFieldLevelEncryptionProfile` |
| `GetFieldLevelEncryptionProfileConfig` | not listed | `cloudfront:GetFieldLevelEncryptionProfileConfig` |
| `GetFunction` | not listed | `cloudfront:GetFunction` |
| `GetInvalidation` | not listed | `cloudfront:GetInvalidation` |
| `GetInvalidationForDistributionTenant` | not listed | `cloudfront:GetInvalidationForDistributionTenant` |
| `GetKeyGroup` | not listed | `cloudfront:GetKeyGroup` |
| `GetKeyGroupConfig` | not listed | `cloudfront:GetKeyGroupConfig` |
| `GetManagedCertificateDetails` | not listed | `cloudfront:GetManagedCertificateDetails` |
| `GetMonitoringSubscription` | not listed | `cloudfront:GetMonitoringSubscription` |
| `GetOriginAccessControl` | not listed | `cloudfront:GetOriginAccessControl` |
| `GetOriginAccessControlConfig` | not listed | `cloudfront:GetOriginAccessControlConfig` |
| `GetOriginRequestPolicy` | not listed | `cloudfront:GetOriginRequestPolicy` |
| `GetOriginRequestPolicyConfig` | not listed | `cloudfront:GetOriginRequestPolicyConfig` |
| `GetPublicKey` | not listed | `cloudfront:GetPublicKey` |
| `GetPublicKeyConfig` | not listed | `cloudfront:GetPublicKeyConfig` |
| `GetRealtimeLogConfig` | not listed | `cloudfront:GetRealtimeLogConfig` |
| `GetResourcePolicy` | not listed | `cloudfront:GetResourcePolicy` |
| `GetResponseHeadersPolicy` | not listed | `cloudfront:GetResponseHeadersPolicy` |
| `GetResponseHeadersPolicyConfig` | not listed | `cloudfront:GetResponseHeadersPolicyConfig` |
| `GetStreamingDistribution` | not listed | `cloudfront:GetStreamingDistribution` |
| `GetStreamingDistributionConfig` | not listed | `cloudfront:GetStreamingDistributionConfig` |
| `GetTrustStore` | not listed | `cloudfront:GetTrustStore` |
| `GetVpcOrigin` | not listed | `cloudfront:GetVpcOrigin` |
| `ListAnycastIpLists` | not listed | `cloudfront:ListAnycastIpLists` |
| `ListCachePolicies` | not listed | `cloudfront:ListCachePolicies` |
| `ListCloudFrontOriginAccessIdentities` | not listed | `cloudfront:ListCloudFrontOriginAccessIdentities` |
| `ListConflictingAliases` | not listed | `cloudfront:GetDistribution`, `cloudfront:ListConflictingAliases` |
| `ListConnectionFunctions` | not listed | `cloudfront:ListConnectionFunctions` |
| `ListConnectionGroups` | not listed | `cloudfront:ListConnectionGroups` |
| `ListContinuousDeploymentPolicies` | not listed | `cloudfront:ListContinuousDeploymentPolicies` |
| `ListDistributionTenants` | not listed | `cloudfront:ListDistributionTenants` |
| `ListDistributionTenantsByCustomization` | not listed | `cloudfront:ListDistributionTenantsByCustomization` |
| `ListDistributions` | not listed | `cloudfront:ListDistributions` |
| `ListDistributionsByAnycastIpListId` | not listed | `cloudfront:ListDistributionsByAnycastIpListId` |
| `ListDistributionsByCachePolicyId` | not listed | `cloudfront:ListDistributionsByCachePolicyId` |
| `ListDistributionsByConnectionFunction` | not listed | `cloudfront:ListDistributionsByConnectionFunction` |
| `ListDistributionsByConnectionMode` | not listed | `cloudfront:ListDistributionsByConnectionMode` |
| `ListDistributionsByKeyGroup` | not listed | `cloudfront:ListDistributionsByKeyGroup` |
| `ListDistributionsByOriginRequestPolicyId` | not listed | `cloudfront:ListDistributionsByOriginRequestPolicyId` |
| `ListDistributionsByRealtimeLogConfig` | not listed | `cloudfront:ListDistributionsByRealtimeLogConfig` |
| `ListDistributionsByResponseHeadersPolicyId` | not listed | `cloudfront:ListDistributionsByResponseHeadersPolicyId` |
| `ListDistributionsByTrustStore` | not listed | `cloudfront:ListDistributionsByTrustStore` |
| `ListDistributionsByVpcOriginId` | not listed | `cloudfront:ListDistributionsByVpcOriginId` |
| `ListDistributionsByWebACLId` | not listed | `cloudfront:ListDistributionsByWebACLId` |
| `ListDomainConflicts` | not listed | `cloudfront:GetDistribution`, `cloudfront:GetDistributionTenant`, `cloudfront:ListDomainConflicts` |
| `ListFieldLevelEncryptionConfigs` | not listed | `cloudfront:ListFieldLevelEncryptionConfigs` |
| `ListFieldLevelEncryptionProfiles` | not listed | `cloudfront:ListFieldLevelEncryptionProfiles` |
| `ListFunctions` | not listed | `cloudfront:ListFunctions` |
| `ListInvalidations` | not listed | `cloudfront:ListInvalidations` |
| `ListInvalidationsForDistributionTenant` | not listed | `cloudfront:ListInvalidationsForDistributionTenant` |
| `ListKeyGroups` | not listed | `cloudfront:ListKeyGroups` |
| `ListKeyValueStores` | not listed | `cloudfront:ListKeyValueStores` |
| `ListOriginAccessControls` | not listed | `cloudfront:ListOriginAccessControls` |
| `ListOriginRequestPolicies` | not listed | `cloudfront:ListOriginRequestPolicies` |
| `ListPublicKeys` | not listed | `cloudfront:ListPublicKeys` |
| `ListRealtimeLogConfigs` | not listed | `cloudfront:ListRealtimeLogConfigs` |
| `ListResponseHeadersPolicies` | not listed | `cloudfront:ListResponseHeadersPolicies` |
| `ListStreamingDistributions` | not listed | `cloudfront:ListStreamingDistributions` |
| `ListTagsForResource` | not listed | `cloudfront:ListTagsForResource` |
| `ListTrustStores` | not listed | `cloudfront:ListTrustStores` |
| `ListVpcOrigins` | not listed | `cloudfront:ListVpcOrigins` |
| `PublishConnectionFunction` | not listed | `cloudfront:PublishConnectionFunction` |
| `PublishFunction` | not listed | `cloudfront:PublishFunction` |
| `PutResourcePolicy` | not listed | `cloudfront:PutResourcePolicy` |
| `TagResource` | not listed | `cloudfront:TagResource` |
| `TestConnectionFunction` | not listed | `cloudfront:TestConnectionFunction` |
| `TestFunction` | not listed | `cloudfront:TestFunction` |
| `UntagResource` | not listed | `cloudfront:UntagResource` |
| `UpdateAnycastIpList` | not listed | `cloudfront:UpdateAnycastIpList` |
| `UpdateCachePolicy` | not listed | `cloudfront:UpdateCachePolicy` |
| `UpdateCloudFrontOriginAccessIdentity` | not listed | `cloudfront:UpdateCloudFrontOriginAccessIdentity` |
| `UpdateConnectionFunction` | not listed | `cloudfront:UpdateConnectionFunction` |
| `UpdateConnectionGroup` | not listed | `cloudfront:UpdateConnectionGroup` |
| `UpdateContinuousDeploymentPolicy` | not listed | `cloudfront:UpdateContinuousDeploymentPolicy` |
| `UpdateDistribution` | not listed | `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistribution` |
| `UpdateDistributionTenant` | not listed | `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistributionTenant` |
| `UpdateDistributionWithStagingConfig` | not listed | `cloudfront:GetDistribution`, `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistribution`, `cloudfront:UpdateDistributionWithStagingConfig` |
| `UpdateDomainAssociation` | not listed | `cloudfront:UpdateDistribution`, `cloudfront:UpdateDistributionTenant`, `cloudfront:UpdateDomainAssociation` |
| `UpdateFieldLevelEncryptionConfig` | not listed | `cloudfront:UpdateFieldLevelEncryptionConfig` |
| `UpdateFieldLevelEncryptionProfile` | not listed | `cloudfront:UpdateFieldLevelEncryptionProfile` |
| `UpdateFunction` | not listed | `cloudfront:UpdateFunction` |
| `UpdateKeyGroup` | not listed | `cloudfront:UpdateKeyGroup` |
| `UpdateKeyValueStore` | not listed | `cloudfront:UpdateKeyValueStore` |
| `UpdateOriginAccessControl` | not listed | `cloudfront:UpdateOriginAccessControl` |
| `UpdateOriginRequestPolicy` | not listed | `cloudfront:UpdateOriginRequestPolicy` |
| `UpdatePublicKey` | not listed | `cloudfront:UpdatePublicKey` |
| `UpdateRealtimeLogConfig` | not listed | `cloudfront:UpdateRealtimeLogConfig`, `iam:PassRole` |
| `UpdateResponseHeadersPolicy` | not listed | `cloudfront:UpdateResponseHeadersPolicy` |
| `UpdateTrustStore` | not listed | `cloudfront:UpdateTrustStore` |
| `UpdateVpcOrigin` | not listed | `cloudfront:UpdateVpcOrigin` |
| `VerifyDnsConfiguration` | not listed | `cloudfront:VerifyDnsConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `UpdateDistributionWithStagingConfig` (SDK client not listed): `cloudfront:UpdateDistributionWithStagingConfig` (linked to https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistributionWithStagingConfig.html).
- API operations without an entry: the "API operations defined by" section of the reference has 163 entries for this prefix (the rows of "API operations and the actions they authorize"). For 3 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
