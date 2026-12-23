---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru-reviewer.html
---

# Amazon CodeGuru Reviewer IAM actions, resources and condition keys (`codeguru-reviewer`)

## Signature / Usage

Use `codeguru-reviewer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codeguru-reviewer` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codeguru-reviewer:AssociateRepository` | Grants permission to associates a repository with Amazon CodeGuru Reviewer | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-reviewer:CreateCodeReview` | Grants permission to create a code review | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:DescribeCodeReview` | Grants permission to describe a code review | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:DescribeRecommendationFeedback` | Grants permission to describe a recommendation feedback on a code review | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:DescribeRepositoryAssociation` | Grants permission to describe a repository association | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:DisassociateRepository` | Grants permission to disassociate a repository with Amazon CodeGuru Reviewer | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:ListCodeReviews` | Grants permission to list summary of code reviews | List | not listed | not listed |
| `codeguru-reviewer:ListRecommendationFeedback` | Grants permission to list summary of recommendation feedback on a code review | List | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:ListRecommendations` | Grants permission to list summary of recommendations on a code review | List | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:ListRepositoryAssociations` | Grants permission to list summary of repository associations | List | not listed | not listed |
| `codeguru-reviewer:ListTagsForResource` | Grants permission to list the resource attached to a associated repository ARN | List | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:PutRecommendationFeedback` | Grants permission to put feedback for a recommendation on a code review | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `codeguru-reviewer:TagResource` | Grants permission to attach resource tags to an associated repository ARN | Tagging, Write | association\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-reviewer:UnTagResource` | Grants permission to disassociate resource tags from an associated repository ARN | Tagging, Write | association\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeguru-reviewer:CreateConnectionToken` | Grants permission to perform webbased oauth handshake for 3rd party providers | Read | not listed | not listed |
| `codeguru-reviewer:GetMetricsData` | Grants permission to view pull request metrics in console | Read | not listed | not listed |
| `codeguru-reviewer:ListThirdPartyRepositories` | Grants permission to list 3rd party providers repositories in console | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `association` | `arn:${Partition}:codeguru-reviewer:${Region}:${Account}:association:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `codereview` | `arn:${Partition}:codeguru-reviewer:${Region}:${Account}:association:${ResourceId}:codereview:${CodeReviewId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateRepository` | not listed | `codeguru-reviewer:AssociateRepository`, `codeguru-reviewer:TagResource` |
| `CreateCodeReview` | not listed | `codeguru-reviewer:CreateCodeReview` |
| `DescribeCodeReview` | not listed | `codeguru-reviewer:DescribeCodeReview` |
| `DescribeRecommendationFeedback` | not listed | `codeguru-reviewer:DescribeRecommendationFeedback` |
| `DescribeRepositoryAssociation` | not listed | `codeguru-reviewer:DescribeRepositoryAssociation` |
| `DisassociateRepository` | not listed | `codeguru-reviewer:DisassociateRepository` |
| `ListCodeReviews` | not listed | `codeguru-reviewer:ListCodeReviews` |
| `ListRecommendationFeedback` | not listed | `codeguru-reviewer:ListRecommendationFeedback` |
| `ListRecommendations` | not listed | `codeguru-reviewer:ListRecommendations` |
| `ListRepositoryAssociations` | not listed | `codeguru-reviewer:ListRepositoryAssociations` |
| `ListTagsForResource` | not listed | `codeguru-reviewer:ListTagsForResource` |
| `PutRecommendationFeedback` | not listed | `codeguru-reviewer:PutRecommendationFeedback` |
| `TagResource` | not listed | `codeguru-reviewer:TagResource` |
| `UntagResource` | not listed | `codeguru-reviewer:UnTagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru-reviewer.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon CodeGuru Reviewer User Guide and the Amazon CodeGuru Reviewer API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `codeguru-reviewer:`. The User Guide introduces policy examples in its text, but the published pages do not contain the JSON.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
