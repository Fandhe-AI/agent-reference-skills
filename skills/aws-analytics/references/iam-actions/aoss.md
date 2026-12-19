---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html
---

# Amazon OpenSearch Serverless IAM actions, resources and condition keys (`aoss`)

## Signature / Usage

Use `aoss:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aoss` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-serverless.html (lines 437-449 of its Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-serverless.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": [
                "aoss:APIAccessAll",
                "aoss:DashboardsAccessAll"
            ],
            "Resource": "arn:aws:aoss:us-east-1:111122223333:collection/collection-id"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aoss:APIAccessAll` | Grant permission to all the supported Opensearch APIs | Write | Collection\* | `aoss:collection`, `aoss:CollectionId`, `aws:ResourceTag/${TagKey}` |
| `aoss:AddCollectionToCollectionGroup` | Grants permission to add a serverless collection to a specified collection group | Write | CollectionGroup\* | `aoss:collection-group`, `aws:ResourceTag/${TagKey}` |
| `aoss:BatchGetCollection` | Grants permission to get attributes for one or more collections | Read | not listed | `aoss:collection` |
| `aoss:BatchGetCollectionGroup` | Grants permission to get attributes for one or more collection-groups | Read | not listed | `aoss:collection-group` |
| `aoss:BatchGetEffectiveLifecyclePolicy` | Grants permission to get the information about a lifecycle policy applied to one or more AOSS resources | Read | not listed | not listed |
| `aoss:BatchGetLifecyclePolicy` | Grants permission to get information about one or more lifecycle policies | Read | not listed | not listed |
| `aoss:BatchGetVpcEndpoint` | Grants permission to get attributes for one or more VPC endpoints | Read | not listed | not listed |
| `aoss:CancelIngestionJob` | Grants permission to cancel an ingestion job | Write | IngestionJob\* | `aws:ResourceTag/${TagKey}` |
| `aoss:CreateAccessPolicy` | Grants permission to create a data access policy | Write | not listed | `aoss:collection`, `aoss:index` |
| `aoss:CreateCollection` | Grants permission to create a serverless collection | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aoss:CreateCollectionGroup` | Grants permission to create a serverless collection group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `aoss:CreateIndex` | Grants permission to create an opensearch index | Write | not listed | not listed |
| `aoss:CreateIngestionJob` | Grants permission to create an ingestion job on a collection | Write | Collection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aoss:CreateIngestionStream` | Grants permission to create an ingestion stream on a collection | Write | Collection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aoss:CreateLifecyclePolicy` | Grants permission to create a lifecycle policy | Write | not listed | `aoss:index` |
| `aoss:CreateSecurityConfig` | Grants permission to create a serverless security configuration | Write | not listed | not listed |
| `aoss:CreateSecurityPolicy` | Grants permission to create a network or encryption policy | Write | not listed | `aoss:collection` |
| `aoss:CreateVpcEndpoint` | Grants permission to create an OpenSearch-Serverless-managed interface VPC endpoint | Write | not listed | not listed |
| `aoss:DashboardsAccessAll` | Grants permission to Opensearch Serverless Dashboards | Write | Dashboards\* | `aoss:collection`, `aoss:CollectionId` |
| `aoss:DeleteAccessPolicy` | Grants permission to delete a data access policy | Write | not listed | `aoss:collection`, `aoss:index` |
| `aoss:DeleteCollection` | Grants permission to delete a serverless collection | Write | Collection\* | `aws:ResourceTag/${TagKey}` |
| `aoss:DeleteCollectionGroup` | Grants permission to delete a serverless collection group | Write | CollectionGroup\* | `aws:ResourceTag/${TagKey}` |
| `aoss:DeleteIndex` | Grants permission to delete an opensearch index | Write | not listed | not listed |
| `aoss:DeleteIngestionStream` | Grants permission to delete an ingestion stream | Write | IngestionStream\* | `aws:ResourceTag/${TagKey}` |
| `aoss:DeleteLifecyclePolicy` | Grants permission to delete a lifecycle policy | Write | not listed | `aoss:index` |
| `aoss:DeleteSecurityConfig` | Grants permission to delete a security configuration | Write | not listed | not listed |
| `aoss:DeleteSecurityPolicy` | Grants permission to delete a security policy | Write | not listed | `aoss:collection` |
| `aoss:DeleteVpcEndpoint` | Grants permission to delete an OpenSearch Serverless-managed interface VPC endpoint | Write | not listed | not listed |
| `aoss:GetAccessPolicy` | Grants permission to get information about a data access policy | Read | not listed | `aoss:collection`, `aoss:index` |
| `aoss:GetAccountSettings` | Grants permission to get account settings, including capacity settings | Read | not listed | not listed |
| `aoss:GetIndex` | Grants permission to get an opensearch index | Read | not listed | not listed |
| `aoss:GetIngestionJob` | Grants permission to get information about an ingestion job | Read | IngestionJob\* | `aws:ResourceTag/${TagKey}` |
| `aoss:GetIngestionStream` | Grants permission to get information about an ingestion stream | Read | IngestionStream\* | `aws:ResourceTag/${TagKey}` |
| `aoss:GetPoliciesStats` | Grants permission to get statistis about the security policies in your account | Read | not listed | not listed |
| `aoss:GetSecurityConfig` | Grants permission to get information about a serverless security configuration | Read | not listed | not listed |
| `aoss:GetSecurityPolicy` | Grants permission to get information about a security policy | Read | not listed | `aoss:collection` |
| `aoss:ListAccessPolicies` | Grants permission to list data access policies | List | not listed | not listed |
| `aoss:ListCollectionGroups` | Grants permission to list collection-groups | List | not listed | not listed |
| `aoss:ListCollections` | Grants permission to list collections | List | not listed | not listed |
| `aoss:ListIngestionJobs` | Grants permission to list ingestion jobs for a collection | List | Collection\* | `aws:ResourceTag/${TagKey}` |
| `aoss:ListIngestionStreams` | Grants permission to list ingestion streams for a collection | List | Collection\* | `aws:ResourceTag/${TagKey}` |
| `aoss:ListLifecyclePolicies` | Grants permission to list lifecycle policies | List | not listed | not listed |
| `aoss:ListSecurityConfigs` | Grants permission to list security configurations | List | not listed | not listed |
| `aoss:ListSecurityPolicies` | Grants permission to list security policies | List | not listed | not listed |
| `aoss:ListTagsForResource` | Grants permission to list tags for a collection, collection group, ingestion job, or ingestion stream | List | Collection\*, CollectionGroup\*, IngestionJob\*, IngestionStream\* | `aws:ResourceTag/${TagKey}` |
| `aoss:ListVpcEndpoints` | Grants permission to list OpenSearch Serverless-managed VPC endpoints | List | not listed | not listed |
| `aoss:TagResource` | Grants permission to add tags to a collection, collection group, ingestion job, or ingestion stream | Tagging, Write | Collection\*, CollectionGroup\*, IngestionJob\*, IngestionStream\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aoss:UntagResource` | Grants permission to remove tags from a collection, collection group, ingestion job, or ingestion stream | Tagging, Write | Collection\*, CollectionGroup\*, IngestionJob\*, IngestionStream\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aoss:UpdateAccessPolicy` | Grants permission to update a data access policy | Write | not listed | `aoss:collection`, `aoss:index` |
| `aoss:UpdateAccountSettings` | Grants permission to update account settings, including capacity settings | Write | not listed | not listed |
| `aoss:UpdateCollection` | Grants permission to update a collection | Write | Collection\* | `aoss:DeletionProtection`, `aws:ResourceTag/${TagKey}` |
| `aoss:UpdateCollectionGroup` | Grants permission to update a collection group | Write | CollectionGroup\* | `aws:ResourceTag/${TagKey}` |
| `aoss:UpdateIndex` | Grants permission to update an opensearch index | Write | not listed | not listed |
| `aoss:UpdateLifecyclePolicy` | Grants permission to update a lifecycle policy | Write | not listed | `aoss:index` |
| `aoss:UpdateSecurityConfig` | Grants permission to update a security configuration | Write | not listed | not listed |
| `aoss:UpdateSecurityPolicy` | Grants permission to update a security policy | Write | not listed | `aoss:collection` |
| `aoss:UpdateVpcEndpoint` | Grants permission to update an OpenSearch Serverless-managed VPC endpoint | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Collection` | `arn:${Partition}:aoss:${Region}:${Account}:collection/${CollectionId}` | `aws:ResourceTag/${TagKey}` |
| `CollectionGroup` | `arn:${Partition}:aoss:${Region}:${Account}:collection-group/${CollectionGroupId}` | `aws:ResourceTag/${TagKey}` |
| `Dashboards` | `arn:${Partition}:aoss:${Region}:${Account}:dashboards/default` | not listed |
| `IngestionJob` | `arn:${Partition}:aoss:${Region}:${Account}:collection/${CollectionId}/ingestion-job/${IngestionJobId}` | `aws:ResourceTag/${TagKey}` |
| `IngestionStream` | `arn:${Partition}:aoss:${Region}:${Account}:collection/${CollectionId}/ingestion-stream/${IngestionStreamId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aoss:CollectionId` | Filters access by the identifier of the collection | String |
| `aoss:DeletionProtection` | Filters access by the deletion protection value set on a collection in the request. Valid values are enabled and disabled | String |
| `aoss:collection` | Filters access by the collection name | String |
| `aoss:collection-group` | Filters access by the collection group name | String |
| `aoss:index` | Filters access by the index | String |
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetCollection` | not listed | `aoss:BatchGetCollection` |
| `BatchGetCollectionGroup` | not listed | `aoss:BatchGetCollectionGroup` |
| `BatchGetEffectiveLifecyclePolicy` | not listed | `aoss:BatchGetEffectiveLifecyclePolicy` |
| `BatchGetLifecyclePolicy` | not listed | `aoss:BatchGetLifecyclePolicy` |
| `BatchGetVpcEndpoint` | not listed | `aoss:BatchGetVpcEndpoint` |
| `CancelIngestionJob` | not listed | `aoss:CancelIngestionJob` |
| `CreateAccessPolicy` | not listed | `aoss:CreateAccessPolicy` |
| `CreateCollection` | not listed | `aoss:AddCollectionToCollectionGroup`, `aoss:CreateCollection`, `aoss:TagResource` |
| `CreateCollectionGroup` | not listed | `aoss:CreateCollectionGroup`, `aoss:TagResource` |
| `CreateIndex` | not listed | `aoss:CreateIndex` |
| `CreateIngestionJob` | not listed | `aoss:CreateIngestionJob`, `aoss:TagResource` |
| `CreateIngestionStream` | not listed | `aoss:CreateIngestionStream`, `aoss:TagResource`, `iam:PassRole` |
| `CreateLifecyclePolicy` | not listed | `aoss:CreateLifecyclePolicy` |
| `CreateSecurityConfig` | not listed | `aoss:CreateSecurityConfig` |
| `CreateSecurityPolicy` | not listed | `aoss:CreateSecurityPolicy` |
| `CreateVpcEndpoint` | not listed | `aoss:CreateVpcEndpoint` |
| `DeleteAccessPolicy` | not listed | `aoss:DeleteAccessPolicy` |
| `DeleteCollection` | not listed | `aoss:DeleteCollection` |
| `DeleteCollectionGroup` | not listed | `aoss:DeleteCollectionGroup` |
| `DeleteIndex` | not listed | `aoss:DeleteIndex` |
| `DeleteIngestionStream` | not listed | `aoss:DeleteIngestionStream` |
| `DeleteLifecyclePolicy` | not listed | `aoss:DeleteLifecyclePolicy` |
| `DeleteSecurityConfig` | not listed | `aoss:DeleteSecurityConfig` |
| `DeleteSecurityPolicy` | not listed | `aoss:DeleteSecurityPolicy` |
| `DeleteVpcEndpoint` | not listed | `aoss:DeleteVpcEndpoint` |
| `GetAccessPolicy` | not listed | `aoss:GetAccessPolicy` |
| `GetAccountSettings` | not listed | `aoss:GetAccountSettings` |
| `GetIndex` | not listed | `aoss:GetIndex` |
| `GetIngestionJob` | not listed | `aoss:GetIngestionJob` |
| `GetIngestionStream` | not listed | `aoss:GetIngestionStream` |
| `GetPoliciesStats` | not listed | `aoss:GetPoliciesStats` |
| `GetSecurityConfig` | not listed | `aoss:GetSecurityConfig` |
| `GetSecurityPolicy` | not listed | `aoss:GetSecurityPolicy` |
| `ListAccessPolicies` | not listed | `aoss:ListAccessPolicies` |
| `ListCollectionGroups` | not listed | `aoss:ListCollectionGroups` |
| `ListCollections` | not listed | `aoss:ListCollections` |
| `ListIngestionJobs` | not listed | `aoss:ListIngestionJobs` |
| `ListIngestionStreams` | not listed | `aoss:ListIngestionStreams` |
| `ListLifecyclePolicies` | not listed | `aoss:ListLifecyclePolicies` |
| `ListSecurityConfigs` | not listed | `aoss:ListSecurityConfigs` |
| `ListSecurityPolicies` | not listed | `aoss:ListSecurityPolicies` |
| `ListTagsForResource` | not listed | `aoss:ListTagsForResource` |
| `ListVpcEndpoints` | not listed | `aoss:ListVpcEndpoints` |
| `TagResource` | not listed | `aoss:TagResource` |
| `UntagResource` | not listed | `aoss:UntagResource` |
| `UpdateAccessPolicy` | not listed | `aoss:UpdateAccessPolicy` |
| `UpdateAccountSettings` | not listed | `aoss:UpdateAccountSettings` |
| `UpdateCollection` | not listed | `aoss:UpdateCollection` |
| `UpdateCollectionGroup` | not listed | `aoss:UpdateCollectionGroup` |
| `UpdateIndex` | not listed | `aoss:UpdateIndex` |
| `UpdateLifecyclePolicy` | not listed | `aoss:UpdateLifecyclePolicy` |
| `UpdateSecurityConfig` | not listed | `aoss:UpdateSecurityConfig` |
| `UpdateSecurityPolicy` | not listed | `aoss:UpdateSecurityPolicy` |
| `UpdateVpcEndpoint` | not listed | `aoss:UpdateVpcEndpoint` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-serverless.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-serverless.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 437-449 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `ListTagsForResource` (SDK client not listed), `TagResource` (SDK client not listed), `UntagResource` (SDK client not listed), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.

## Related

- [README](README.md)
