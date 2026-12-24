---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html
---

# Amazon Elastic Container Registry Public IAM actions, resources and condition keys (`ecr-public`)

## Signature / Usage

Use `ecr-public:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ecr-public` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-settings-iam.html (lines 18-27 of its Markdown twin https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-settings-iam.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "ecr-public:PutRegistryCatalogData",
            "Resource": "arn:aws:ecr-public::123456789012:registry/*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ecr-public:AssociateRepositories` | Grants permission to associate a premium repository with a repository | Write | premium-repository\*, repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:BatchCheckLayerAvailability` | Grants permission to check the availability of multiple image layers in a specified registry and repository | Read | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:BatchDeleteImage` | Grants permission to delete a list of specified images within a specified repository | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:CompleteLayerUpload` | Grants permission to inform Amazon ECR that the image layer upload for a specified registry, repository name, and upload ID, has completed | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:CreatePremiumRepository` | Grants permission to create a premium repository | Write | premium-repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:CreateRepository` | Grants permission to create an image repository | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeletePremiumRepository` | Grants permission to delete a premium repository | Write | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeletePremiumRepositoryPolicy` | Grants permission to delete the repository policy from a specified premium repository | Write | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeleteRepository` | Grants permission to delete an existing image repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeleteRepositoryPolicy` | Grants permission to delete the repository policy from a specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeEntitledImageTags` | Grants permission to describe the image tags in a premium repository that the account is entitled to pull | List | entitled-repository\* | not listed |
| `ecr-public:DescribeEntitledImages` | Grants permission to describe the images in a premium repository that the account is entitled to pull | Read | entitled-repository\* | not listed |
| `ecr-public:DescribeEntitledRepositories` | Grants permission to describe the premium repositories that the account is entitled to pull | List | entitled-repository\* | not listed |
| `ecr-public:DescribeImageScanFindings` | Grants permission to describe the image scan findings for an image in a repository | Read | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeImageTags` | Grants permission to describe all the image tags for a given repository | List | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeImages` | Grants permission to get metadata about the images in a repository, including image size, image tags, and creation date | Read | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribePremiumRepositories` | Grants permission to describe premium repositories in a registry | List | premium-repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeRegistries` | Grants permission to retrieve the catalog data associated with a registry | List | registry\* | not listed |
| `ecr-public:DescribeRepositories` | Grants permission to describe image repositories in a registry | List | repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DisassociateRepositories` | Grants permission to disassociate a premium repository from a repository | Write | premium-repository\*, repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetAuthorizationToken` | Grants permission to retrieve a token that is valid for a specified registry for 12 hours | Read | not listed | not listed |
| `ecr-public:GetDownloadUrlForPublisherReport` | Grants permission to retrieve the download URL for a publisher report | Read | registry\* | not listed |
| `ecr-public:GetPremiumRepositoryCatalogData` | Grants permission to retrieve the catalog data associated with a premium repository | Read | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetPremiumRepositoryPolicy` | Grants permission to retrieve the repository policy for a specified premium repository | Read | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetRegistryCatalogData` | Grants permission to retrieve the catalog data associated with a registry | Read | registry\* | not listed |
| `ecr-public:GetRepositoryCatalogData` | Grants permission to retrieve the catalog data associated with a repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetRepositoryPolicy` | Grants permission to retrieve the repository policy for a specified repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:InitiateLayerUpload` | Grants permission to notify Amazon ECR that you intend to upload an image layer | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:ListPublisherReports` | Grants permission to list the publisher reports for a registry | List | registry\* | not listed |
| `ecr-public:ListTagsForResource` | Grants permission to list the tags for an Amazon ECR resource | Read | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutImage` | Grants permission to create or update the image manifest associated with an image | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutPremiumRepositoryCatalogData` | Grants permission to update the catalog data associated with a premium repository | Write | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutPremiumRepositoryProducts` | Grants permission to update the AWS Marketplace products associated with a premium repository | Write | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutRegistryCatalogData` | Grants permission to create and update the catalog data associated with a registry | Write | registry\* | not listed |
| `ecr-public:PutRepositoryCatalogData` | Grants permission to update the catalog data associated with a repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:SetImageStatus` | Grants permission to set the status of an image in a repository | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:SetPremiumRepositoryPolicy` | Grants permission to apply a repository policy on a specified premium repository to control access permissions | Permissions management, Write | premium-repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:SetRepositoryPolicy` | Grants permission to apply a repository policy on a specified repository to control access permissions | Permissions management, Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:SetRepositoryState` | Grants permission to set the state of a repository | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:TagResource` | Grants permission to tag an Amazon ECR resource | Tagging, Write | premium-repository, repository | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:UntagResource` | Grants permission to untag an Amazon ECR resource | Tagging, Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:UploadLayerPart` | Grants permission to upload an image layer part to Amazon ECR Public | Write | premium-repository, repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetPremiumImage` | Grants permission to pull images from a premium repository | Read | entitled-repository, premium-repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `entitled-repository` | `arn:${Partition}:ecr-public:::entitled-repository/${RegistryAlias}/${RepositoryName}` | not listed |
| `premium-repository` | `arn:${Partition}:ecr-public::${Account}:premium-repository/${RepositoryName}` | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `registry` | `arn:${Partition}:ecr-public::${Account}:registry/${RegistryId}` | not listed |
| `repository` | `arn:${Partition}:ecr-public::${Account}:repository/${RepositoryName}` | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `ecr-public:ResourceTag/${TagKey}` | Filters access by the tag value associated with the resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateRepositories` | not listed | `ecr-public:AssociateRepositories` |
| `BatchCheckLayerAvailability` | not listed | `ecr-public:BatchCheckLayerAvailability` |
| `BatchDeleteImage` | not listed | `ecr-public:BatchDeleteImage` |
| `CompleteLayerUpload` | not listed | `ecr-public:CompleteLayerUpload` |
| `CreatePremiumRepository` | not listed | `ecr-public:CreatePremiumRepository`, `ecr-public:TagResource` |
| `CreateRepository` | not listed | `ecr-public:CreateRepository`, `ecr-public:TagResource` |
| `DeletePremiumRepository` | not listed | `ecr-public:DeletePremiumRepository` |
| `DeletePremiumRepositoryPolicy` | not listed | `ecr-public:DeletePremiumRepositoryPolicy` |
| `DeleteRepository` | not listed | `ecr-public:DeleteRepository` |
| `DeleteRepositoryPolicy` | not listed | `ecr-public:DeleteRepositoryPolicy` |
| `DescribeEntitledImageTags` | not listed | `ecr-public:DescribeEntitledImageTags` |
| `DescribeEntitledImages` | not listed | `ecr-public:DescribeEntitledImages` |
| `DescribeEntitledRepositories` | not listed | `ecr-public:DescribeEntitledRepositories` |
| `DescribeImageScanFindings` | not listed | `ecr-public:DescribeImageScanFindings` |
| `DescribeImageTags` | not listed | `ecr-public:DescribeImageTags` |
| `DescribeImages` | not listed | `ecr-public:DescribeImages` |
| `DescribePremiumRepositories` | not listed | `ecr-public:DescribePremiumRepositories` |
| `DescribeRegistries` | not listed | `ecr-public:DescribeRegistries` |
| `DescribeRepositories` | not listed | `ecr-public:DescribeRepositories` |
| `DisassociateRepositories` | not listed | `ecr-public:DisassociateRepositories` |
| `GetAuthorizationToken` | not listed | `ecr-public:GetAuthorizationToken`, `sts:GetServiceBearerToken` |
| `GetDownloadUrlForPublisherReport` | not listed | `ecr-public:GetDownloadUrlForPublisherReport` |
| `GetPremiumRepositoryCatalogData` | not listed | `ecr-public:GetPremiumRepositoryCatalogData` |
| `GetPremiumRepositoryPolicy` | not listed | `ecr-public:GetPremiumRepositoryPolicy` |
| `GetRegistryCatalogData` | not listed | `ecr-public:GetRegistryCatalogData` |
| `GetRepositoryCatalogData` | not listed | `ecr-public:GetRepositoryCatalogData` |
| `GetRepositoryPolicy` | not listed | `ecr-public:GetRepositoryPolicy` |
| `InitiateLayerUpload` | not listed | `ecr-public:InitiateLayerUpload` |
| `ListPublisherReports` | not listed | `ecr-public:ListPublisherReports` |
| `ListTagsForResource` | not listed | `ecr-public:ListTagsForResource` |
| `PutImage` | not listed | `ecr-public:PutImage` |
| `PutPremiumRepositoryCatalogData` | not listed | `ecr-public:PutPremiumRepositoryCatalogData` |
| `PutPremiumRepositoryProducts` | not listed | `ecr-public:PutPremiumRepositoryProducts` |
| `PutRegistryCatalogData` | not listed | `ecr-public:PutRegistryCatalogData` |
| `PutRepositoryCatalogData` | not listed | `ecr-public:PutRepositoryCatalogData` |
| `SetImageStatus` | not listed | `ecr-public:SetImageStatus` |
| `SetPremiumRepositoryPolicy` | not listed | `ecr-public:SetPremiumRepositoryPolicy` |
| `SetRepositoryPolicy` | not listed | `ecr-public:SetRepositoryPolicy` |
| `SetRepositoryState` | not listed | `ecr-public:SetRepositoryState` |
| `TagResource` | not listed | `ecr-public:TagResource` |
| `UntagResource` | not listed | `ecr-public:UntagResource` |
| `UploadLayerPart` | not listed | `ecr-public:UploadLayerPart` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-settings-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-settings-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 18-27 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{123456789012}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
