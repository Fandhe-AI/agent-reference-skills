---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html
---

# Amazon Elastic Container Registry Public IAM actions, resources and condition keys (`ecr-public`)

## Signature / Usage

Use `ecr-public:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ecr-public` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ecr-public:BatchCheckLayerAvailability` | Grants permission to check the availability of multiple image layers in a specified registry and repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:BatchDeleteImage` | Grants permission to delete a list of specified images within a specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:CompleteLayerUpload` | Grants permission to inform Amazon ECR that the image layer upload for a specified registry, repository name, and upload ID, has completed | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:CreateRepository` | Grants permission to create an image repository | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeleteRepository` | Grants permission to delete an existing image repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DeleteRepositoryPolicy` | Grants permission to delete the repository policy from a specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeImageTags` | Grants permission to describe all the image tags for a given repository | List | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeImages` | Grants permission to get metadata about the images in a repository, including image size, image tags, and creation date | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:DescribeRegistries` | Grants permission to retrieve the catalog data associated with a registry | List | registry\* | not listed |
| `ecr-public:DescribeRepositories` | Grants permission to describe image repositories in a registry | List | repository | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetAuthorizationToken` | Grants permission to retrieve a token that is valid for a specified registry for 12 hours | Read | not listed | not listed |
| `ecr-public:GetRegistryCatalogData` | Grants permission to retrieve the catalog data associated with a registry | Read | registry\* | not listed |
| `ecr-public:GetRepositoryCatalogData` | Grants permission to retrieve the catalog data associated with a repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:GetRepositoryPolicy` | Grants permission to retrieve the repository policy for a specified repository | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:InitiateLayerUpload` | Grants permission to notify Amazon ECR that you intend to upload an image layer | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:ListTagsForResource` | Grants permission to list the tags for an Amazon ECR resource | Read | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutImage` | Grants permission to create or update the image manifest associated with an image | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:PutRegistryCatalogData` | Grants permission to create and update the catalog data associated with a registry | Write | registry\* | not listed |
| `ecr-public:PutRepositoryCatalogData` | Grants permission to update the catalog data associated with a repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:SetRepositoryPolicy` | Grants permission to apply a repository policy on a specified repository to control access permissions | Permissions management, Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:TagResource` | Grants permission to tag an Amazon ECR resource | Tagging, Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:UntagResource` | Grants permission to untag an Amazon ECR resource | Tagging, Write | repository\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ecr-public:ResourceTag/${TagKey}` |
| `ecr-public:UploadLayerPart` | Grants permission to upload an image layer part to Amazon ECR Public | Write | repository\* | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `registry` | `arn:${Partition}:ecr-public::${Account}:registry/${RegistryId}` | not listed |
| `repository` | `arn:${Partition}:ecr-public::${Account}:repository/${RepositoryName}` | `aws:ResourceTag/${TagKey}`, `ecr-public:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters create requests based on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag-value associated with the resource | String |
| `aws:TagKeys` | Filters create requests based on the presence of mandatory tags in the request | ArrayOfString |
| `ecr-public:ResourceTag/${TagKey}` | Filters actions based on tag-value associated with the resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchCheckLayerAvailability` | not listed | `ecr-public:BatchCheckLayerAvailability` |
| `BatchDeleteImage` | not listed | `ecr-public:BatchDeleteImage` |
| `CompleteLayerUpload` | not listed | `ecr-public:CompleteLayerUpload` |
| `CreateRepository` | not listed | `ecr-public:CreateRepository`, `ecr-public:TagResource` |
| `DeleteRepository` | not listed | `ecr-public:DeleteRepository` |
| `DeleteRepositoryPolicy` | not listed | `ecr-public:DeleteRepositoryPolicy` |
| `DescribeImageTags` | not listed | `ecr-public:DescribeImageTags` |
| `DescribeImages` | not listed | `ecr-public:DescribeImages` |
| `DescribeRegistries` | not listed | `ecr-public:DescribeRegistries` |
| `DescribeRepositories` | not listed | `ecr-public:DescribeRepositories` |
| `GetAuthorizationToken` | not listed | `ecr-public:GetAuthorizationToken`, `sts:GetServiceBearerToken` |
| `GetRegistryCatalogData` | not listed | `ecr-public:GetRegistryCatalogData` |
| `GetRepositoryCatalogData` | not listed | `ecr-public:GetRepositoryCatalogData` |
| `GetRepositoryPolicy` | not listed | `ecr-public:GetRepositoryPolicy` |
| `InitiateLayerUpload` | not listed | `ecr-public:InitiateLayerUpload` |
| `ListTagsForResource` | not listed | `ecr-public:ListTagsForResource` |
| `PutImage` | not listed | `ecr-public:PutImage` |
| `PutRegistryCatalogData` | not listed | `ecr-public:PutRegistryCatalogData` |
| `PutRepositoryCatalogData` | not listed | `ecr-public:PutRepositoryCatalogData` |
| `SetRepositoryPolicy` | not listed | `ecr-public:SetRepositoryPolicy` |
| `TagResource` | not listed | `ecr-public:TagResource` |
| `UntagResource` | not listed | `ecr-public:UntagResource` |
| `UploadLayerPart` | not listed | `ecr-public:UploadLayerPart` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr-public.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the IAM page of the service's own guide linked from the Service Authorization Reference could not be retrieved as a Markdown twin, and none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `ecr-public:`.
- Not published: the Service Authorization Reference JSON lists 20 actions, 11 action/resource-type pairs, 2 resource types for this prefix that the documentation page does not list. They are not on this page: the JSON states no license, so it is used only for a local cross-check (counts only).

## Related

- [README](README.md)
