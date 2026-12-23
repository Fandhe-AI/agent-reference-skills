---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html
---

# Amazon Elastic Container Registry IAM actions, resources and condition keys (`ecr`)

## Signature / Usage

Use `ecr:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ecr` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html (lines 59-72 of its Markdown twin https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDescribeRepoImage",
            "Effect": "Allow",
            "Action": [
                "ecr:DescribeImages",
                "ecr:DescribeRepositories"
            ],
            "Resource": ["arn:aws:ecr:us-east-1:111122223333:repository/repository-name"]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ecr:BatchCheckLayerAvailability` | Grants permission to check the availability of multiple image layers in a specified registry and repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:BatchDeleteImage` | Grants permission to delete a list of specified images within a specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:BatchGetImage` | Grants permission to get detailed information for specified images within a specified repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:BatchGetRepositoryScanningConfiguration` | Grants permission to retrieve repository scanning configuration for a list of repositories | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:CompleteLayerUpload` | Grants permission to inform Amazon ECR that the image layer upload for a specified registry, repository name, and upload ID, has completed | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:CreatePullThroughCacheRule` | Grants permission to create new pull-through cache rule | Write | not listed | not listed |
| `ecr:CreateRepository` | Grants permission to create an image repository | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr:ResourceTag/${TagKey}` |
| `ecr:CreateRepositoryCreationTemplate` | Grants permission to create the repository creation template | Write | not listed | not listed |
| `ecr:DeleteLifecyclePolicy` | Grants permission to delete the specified lifecycle policy | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DeletePullThroughCacheRule` | Grants permission to delete the pull-through cache rule | Write | not listed | not listed |
| `ecr:DeleteRegistryPolicy` | Grants permission to delete the registry policy | Permissions management, Write | not listed | not listed |
| `ecr:DeleteRepository` | Grants permission to delete an existing image repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DeleteRepositoryCreationTemplate` | Grants permission to delete the repository creation template | Write | not listed | not listed |
| `ecr:DeleteRepositoryPolicy` | Grants permission to delete the repository policy from a specified repository | Permissions management, Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DeleteSigningConfiguration` | Grants permission to delete the signing configuration for the registry | Write | not listed | not listed |
| `ecr:DeregisterPullTimeUpdateExclusion` | Grants permission to deregister a pull time update exclusion | Write | not listed | not listed |
| `ecr:DescribeImageReplicationStatus` | Grants permission to retrieve replication status about an image in a registry, including failure reason if replication fails | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DescribeImageScanFindings` | Grants permission to describe the image scan findings for the specified image | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DescribeImageSigningStatus` | Grants permission to retrieve signing status about an image in a specified registry | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DescribeImages` | Grants permission to get metadata about the images in a repository, including image size, image tags, and creation date | List | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DescribePullThroughCacheRules` | Grants permission to describe the pull-through cache rules | List | not listed | not listed |
| `ecr:DescribeRegistry` | Grants permission to describe the registry settings | Read | not listed | not listed |
| `ecr:DescribeReplicationBackfillResults` | Grants permission to retrieve the results of a replication backfill for the registry | Read | not listed | not listed |
| `ecr:DescribeRepositories` | Grants permission to describe image repositories in a registry | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:DescribeRepositoryCreationTemplates` | Grants permission to describe the repository creation template | Read | not listed | not listed |
| `ecr:GetAccountSetting` | Grants permission to retrieve account settings | Read | not listed | `ecr:AccountSetting` |
| `ecr:GetAuthorizationToken` | Grants permission to retrieve a token that is valid for a specified registry for 12 hours | Read | not listed | not listed |
| `ecr:GetDownloadUrlForLayer` | Grants permission to retrieve the download URL corresponding to an image layer | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:GetLifecyclePolicy` | Grants permission to retrieve the specified lifecycle policy | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:GetLifecyclePolicyPreview` | Grants permission to retrieve the results of the specified lifecycle policy preview request | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:GetRegistryPolicy` | Grants permission to retrieve the registry policy | Read | not listed | not listed |
| `ecr:GetRegistryScanningConfiguration` | Grants permission to retrieve registry scanning configuration | Read | not listed | not listed |
| `ecr:GetRepositoryPolicy` | Grants permission to retrieve the repository policy for a specified repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:GetSigningConfiguration` | Grants permission to retrieve the signing configuration for the registry | Read | not listed | not listed |
| `ecr:InitiateLayerUpload` | Grants permission to notify Amazon ECR that you intend to upload an image layer | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:ListImages` | Grants permission to list all the image IDs for a given repository | List | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:ListPullTimeUpdateExclusions` | Grants permission to list pull time update exclusions for the registry | List | not listed | not listed |
| `ecr:ListReplicationBackfills` | Grants permission to list the replication backfills for the registry | List | not listed | not listed |
| `ecr:ListTagsForResource` | Grants permission to list the tags for an Amazon ECR resource | Read | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr:ResourceTag/${TagKey}` |
| `ecr:PutAccountSetting` | Grants permission to update account settings | Write | not listed | `ecr:AccountSetting` |
| `ecr:PutImage` | Grants permission to create or update the image manifest associated with an image | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:PutImageScanningConfiguration` | Grants permission to update the image scanning configuration for a repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:PutImageTagMutability` | Grants permission to update the image tag mutability settings for a repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:PutLifecyclePolicy` | Grants permission to create or update a lifecycle policy | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:PutRegistryPolicy` | Grants permission to update the registry policy | Permissions management, Write | not listed | not listed |
| `ecr:PutRegistryScanningConfiguration` | Grants permission to update registry scanning configuration | Write | not listed | not listed |
| `ecr:PutReplicationConfiguration` | Grants permission to update the replication configuration for the registry | Write | not listed | not listed |
| `ecr:PutSigningConfiguration` | Grants permission to update the signing configuration for the registry | Write | not listed | not listed |
| `ecr:RegisterPullTimeUpdateExclusion` | Grants permission to register a pull time update exclusion | Write | not listed | not listed |
| `ecr:SetRepositoryPolicy` | Grants permission to apply a repository policy on a specified repository to control access permissions | Permissions management, Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:StartImageScan` | Grants permission to start an image scan | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:StartLifecyclePolicyPreview` | Grants permission to start a preview of the specified lifecycle policy | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:StartReplicationBackfill` | Grants permission to start a replication backfill to a destination region for the registry | Write | not listed | not listed |
| `ecr:StopReplicationBackfill` | Grants permission to stop an in-progress replication backfill for the registry | Write | not listed | not listed |
| `ecr:TagResource` | Grants permission to tag an Amazon ECR resource | Tagging, Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr:ResourceTag/${TagKey}` |
| `ecr:UntagResource` | Grants permission to untag an Amazon ECR resource | Tagging, Write | repository\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr:ResourceTag/${TagKey}` |
| `ecr:UpdateImageStorageClass` | Grants permission to get update the storage class of a specified image within a specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:UpdatePullThroughCacheRule` | Grants permission to update the pull-through cache rule | Write | not listed | not listed |
| `ecr:UpdateRepositoryCreationTemplate` | Grants permission to update the repository creation template | Write | not listed | not listed |
| `ecr:UploadLayerPart` | Grants permission to upload an image layer part to Amazon ECR | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:ValidatePullThroughCacheRule` | Grants permission to validate the pull-through cache rule | Read | not listed | not listed |
| `ecr:BatchImportUpstreamImage` | Grants permission to retrieve the image from the upstream registry and import it to your private registry | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:GetImageCopyStatus` | Grants permission to retrieve the status about an image copy | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:ReplicateImage` | Grants permission to replicate images to the destination registry | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |
| `ecr:ReplicateImageDelete` | Grants permission to replicate image deletions to the destination registry | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `repository` | `arn:${Partition}:ecr:${Region}:${Account}:repository/${RepositoryName}` | `aws:ResourceTag/${TagKey}`, `ecr:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |
| `ecr:AccountSetting` | Filters access by the ECR account setting name | String |
| `ecr:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCheckLayerAvailability` | not listed | `ecr:BatchCheckLayerAvailability` |
| `BatchDeleteImage` | not listed | `ecr:BatchDeleteImage` |
| `BatchGetImage` | not listed | `ecr:BatchGetImage`, `ecr:BatchImportUpstreamImage`, `ecr:CreateRepository`, `ecr:TagResource` |
| `BatchGetRepositoryScanningConfiguration` | not listed | `ecr:BatchGetRepositoryScanningConfiguration` |
| `CompleteLayerUpload` | not listed | `ecr:CompleteLayerUpload` |
| `CreatePullThroughCacheRule` | not listed | `ecr:CreatePullThroughCacheRule`, `iam:PassRole` |
| `CreateRepository` | not listed | `ecr:CreateRepository`, `ecr:TagResource` |
| `CreateRepositoryCreationTemplate` | not listed | `ecr:CreateRepository`, `ecr:CreateRepositoryCreationTemplate`, `ecr:PutLifecyclePolicy`, `ecr:SetRepositoryPolicy`, `iam:PassRole` |
| `DeleteLifecyclePolicy` | not listed | `ecr:DeleteLifecyclePolicy` |
| `DeletePullThroughCacheRule` | not listed | `ecr:DeletePullThroughCacheRule` |
| `DeleteRegistryPolicy` | not listed | `ecr:DeleteRegistryPolicy` |
| `DeleteRepository` | not listed | `ecr:DeleteRepository` |
| `DeleteRepositoryCreationTemplate` | not listed | `ecr:DeleteRepositoryCreationTemplate` |
| `DeleteRepositoryPolicy` | not listed | `ecr:DeleteRepositoryPolicy` |
| `DeleteSigningConfiguration` | not listed | `ecr:DeleteSigningConfiguration` |
| `DeregisterPullTimeUpdateExclusion` | not listed | `ecr:DeregisterPullTimeUpdateExclusion` |
| `DescribeImageReplicationStatus` | not listed | `ecr:DescribeImageReplicationStatus` |
| `DescribeImageScanFindings` | not listed | `ecr:DescribeImageScanFindings` |
| `DescribeImageSigningStatus` | not listed | `ecr:DescribeImageSigningStatus` |
| `DescribeImages` | not listed | `ecr:DescribeImages` |
| `DescribePullThroughCacheRules` | not listed | `ecr:DescribePullThroughCacheRules` |
| `DescribeRegistry` | not listed | `ecr:DescribeRegistry` |
| `DescribeReplicationBackfillResults` | not listed | `ecr:DescribeReplicationBackfillResults` |
| `DescribeRepositories` | not listed | `ecr:DescribeRepositories` |
| `DescribeRepositoryCreationTemplates` | not listed | `ecr:DescribeRepositoryCreationTemplates` |
| `GetAccountSetting` | not listed | `ecr:GetAccountSetting` |
| `GetAuthorizationToken` | not listed | `ecr:GetAuthorizationToken` |
| `GetDownloadUrlForLayer` | not listed | `ecr:BatchImportUpstreamImage`, `ecr:GetDownloadUrlForLayer` |
| `GetLifecyclePolicy` | not listed | `ecr:GetLifecyclePolicy` |
| `GetLifecyclePolicyPreview` | not listed | `ecr:GetLifecyclePolicyPreview` |
| `GetRegistryPolicy` | not listed | `ecr:GetRegistryPolicy` |
| `GetRegistryScanningConfiguration` | not listed | `ecr:GetRegistryScanningConfiguration` |
| `GetRepositoryPolicy` | not listed | `ecr:GetRepositoryPolicy` |
| `GetSigningConfiguration` | not listed | `ecr:GetSigningConfiguration` |
| `InitiateLayerUpload` | not listed | `ecr:InitiateLayerUpload` |
| `ListImageReferrers` | not listed | `ecr:BatchGetImage`, `ecr:BatchImportUpstreamImage`, `ecr:CreateRepository` |
| `ListImages` | not listed | `ecr:ListImages` |
| `ListPullTimeUpdateExclusions` | not listed | `ecr:ListPullTimeUpdateExclusions` |
| `ListReplicationBackfills` | not listed | `ecr:ListReplicationBackfills` |
| `ListTagsForResource` | not listed | `ecr:ListTagsForResource` |
| `PutAccountSetting` | not listed | `ecr:PutAccountSetting` |
| `PutImage` | not listed | `ecr:PutImage` |
| `PutImageScanningConfiguration` | not listed | `ecr:PutImageScanningConfiguration` |
| `PutImageTagMutability` | not listed | `ecr:PutImageTagMutability` |
| `PutLifecyclePolicy` | not listed | `ecr:PutLifecyclePolicy` |
| `PutRegistryPolicy` | not listed | `ecr:PutRegistryPolicy` |
| `PutRegistryScanningConfiguration` | not listed | `ecr:PutRegistryScanningConfiguration` |
| `PutReplicationConfiguration` | not listed | `ecr:PutReplicationConfiguration` |
| `PutSigningConfiguration` | not listed | `ecr:PutSigningConfiguration` |
| `RegisterPullTimeUpdateExclusion` | not listed | `ecr:RegisterPullTimeUpdateExclusion` |
| `SetRepositoryPolicy` | not listed | `ecr:SetRepositoryPolicy` |
| `StartImageScan` | not listed | `ecr:StartImageScan` |
| `StartLifecyclePolicyPreview` | not listed | `ecr:StartLifecyclePolicyPreview` |
| `StartReplicationBackfill` | not listed | `ecr:StartReplicationBackfill` |
| `StopReplicationBackfill` | not listed | `ecr:StopReplicationBackfill` |
| `TagResource` | not listed | `ecr:TagResource` |
| `UntagResource` | not listed | `ecr:UntagResource` |
| `UpdateImageStorageClass` | not listed | `ecr:UpdateImageStorageClass` |
| `UpdatePullThroughCacheRule` | not listed | `ecr:UpdatePullThroughCacheRule`, `iam:PassRole` |
| `UpdateRepositoryCreationTemplate` | not listed | `ecr:CreateRepository`, `ecr:PutLifecyclePolicy`, `ecr:SetRepositoryPolicy`, `ecr:UpdateRepositoryCreationTemplate`, `iam:PassRole` |
| `UploadLayerPart` | not listed | `ecr:UploadLayerPart` |
| `ValidatePullThroughCacheRule` | not listed | `ecr:ValidatePullThroughCacheRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 59-72 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
