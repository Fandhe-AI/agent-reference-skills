---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html
---

# AWS IAM Access Analyzer IAM actions, resources and condition keys (`access-analyzer`)

## Signature / Usage

Use `access-analyzer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `access-analyzer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (lines 119-135 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
  "Version":"2012-10-17",		 	 	 
  "Statement": [
    {
      "Sid": "IAMAccessAnalyzerReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "access-analyzer:CheckAccessNotGranted",
        "access-analyzer:CheckNoNewAccess",
        "access-analyzer:Get*",
        "access-analyzer:List*",
        "access-analyzer:ValidatePolicy"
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
| `access-analyzer:ApplyArchiveRule` | Grants permission to apply an archive rule | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:CancelPolicyGeneration` | Grants permission to cancel a policy generation | Write | not listed | not listed |
| `access-analyzer:CheckAccessNotGranted` | Grants permission to check that specified access is not allowed by a policy | Read | not listed | not listed |
| `access-analyzer:CheckNoNewAccess` | Grants permission to check that no new access is allowed when compared to an existing policy | Read | not listed | not listed |
| `access-analyzer:CheckNoPublicAccess` | Grants permission to check that public access is not allowed by a resource policy | Read | not listed | not listed |
| `access-analyzer:CreateAccessPreview` | Grants permission to create an access preview for the specified analyzer | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:CreateAnalyzer` | Grants permission to create an analyzer | Write | Analyzer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:CreateArchiveRule` | Grants permission to create an archive rule for the specified analyzer | Write | ArchiveRule\* | not listed |
| `access-analyzer:CreateServiceLinkedAnalyzer` | Grants permission to create a service-linked analyzer | Write | Analyzer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:DeleteAnalyzer` | Grants permission to delete the specified analyzer | Write | Analyzer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:DeleteArchiveRule` | Grants permission to delete archive rules for the specified analyzer | Write | ArchiveRule\* | not listed |
| `access-analyzer:DeleteServiceLinkedAnalyzer` | Grants permission to delete the specified service-linked analyzer | Write | Analyzer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:GenerateFindingRecommendation` | Grants permission to generate recommendation steps to resolve a finding | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetAccessPreview` | Grants permission to retrieve information about an access preview | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetAnalyzedResource` | Grants permission to retrieve information about an analyzed resource | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetAnalyzer` | Grants permission to retrieve information about analyzers | Read | Analyzer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:GetArchiveRule` | Grants permission to retrieve information about archive rules for the specified analyzer | Read | ArchiveRule\* | not listed |
| `access-analyzer:GetFinding` | Grants permission to retrieve findings | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetFindingRecommendation` | Grants permission to retrieve recommendation steps to resolve a finding | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetFindingsStatistics` | Grants permission to retrieve statistics for findings | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:GetGeneratedPolicy` | Grants permission to retrieve a policy that was generated using StartPolicyGeneration | Read | not listed | not listed |
| `access-analyzer:ListAccessPreviewFindings` | Grants permission to retrieve a list of findings from an access preview | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ListAccessPreviews` | Grants permission to retrieve a list of access previews | List | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ListAnalyzedResources` | Grants permission to retrieve a list of resources that have been analyzed | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ListAnalyzers` | Grants permission to retrieves a list of analyzers | List | not listed | not listed |
| `access-analyzer:ListArchiveRules` | Grants permission to retrieve a list of archive rules from an analyzer | List | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ListFindings` | Grants permission to retrieve a list of findings from an analyzer | Read | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ListPolicyGenerations` | Grants permission to list all the recently started policy generations | Read | not listed | not listed |
| `access-analyzer:ListTagsForResource` | Grants permission to retrieve a list of tags applied to a resource | Read | Analyzer | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:StartPolicyGeneration` | Grants permission to start a policy generation | Write | not listed | not listed |
| `access-analyzer:StartResourceScan` | Grants permission to start a scan of the policies applied to a resource | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:TagResource` | Grants permission to add a tag to a resource | Tagging, Write | Analyzer | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:UntagResource` | Grants permission to remove a tag from a resource | Tagging, Write | Analyzer | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `access-analyzer:UpdateAnalyzer` | Grants permission to modify an analyzer's configuration | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:UpdateArchiveRule` | Grants permission to modify an archive rule | Write | ArchiveRule\* | not listed |
| `access-analyzer:UpdateFindings` | Grants permission to modify findings | Write | Analyzer\* | `aws:ResourceTag/${TagKey}` |
| `access-analyzer:ValidatePolicy` | Grants permission to validate a policy | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Analyzer` | `arn:${Partition}:access-analyzer:${Region}:${Account}:analyzer/${AnalyzerName}` | `aws:ResourceTag/${TagKey}` |
| `ArchiveRule` | `arn:${Partition}:access-analyzer:${Region}:${Account}:analyzer/${AnalyzerName}/archive-rule/${RuleName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ApplyArchiveRule` | not listed | `access-analyzer:ApplyArchiveRule` |
| `CancelPolicyGeneration` | not listed | `access-analyzer:CancelPolicyGeneration` |
| `CheckAccessNotGranted` | not listed | `access-analyzer:CheckAccessNotGranted` |
| `CheckNoNewAccess` | not listed | `access-analyzer:CheckNoNewAccess` |
| `CheckNoPublicAccess` | not listed | `access-analyzer:CheckNoPublicAccess` |
| `CreateAccessPreview` | not listed | `access-analyzer:CreateAccessPreview` |
| `CreateAnalyzer` | not listed | `access-analyzer:CreateAnalyzer`, `access-analyzer:TagResource` |
| `CreateArchiveRule` | not listed | `access-analyzer:CreateArchiveRule` |
| `CreateServiceLinkedAnalyzer` | not listed | `access-analyzer:CreateServiceLinkedAnalyzer` |
| `DeleteAnalyzer` | not listed | `access-analyzer:DeleteAnalyzer` |
| `DeleteArchiveRule` | not listed | `access-analyzer:DeleteArchiveRule` |
| `DeleteServiceLinkedAnalyzer` | not listed | `access-analyzer:DeleteServiceLinkedAnalyzer` |
| `GenerateFindingRecommendation` | not listed | `access-analyzer:GenerateFindingRecommendation` |
| `GetAccessPreview` | not listed | `access-analyzer:GetAccessPreview` |
| `GetAnalyzedResource` | not listed | `access-analyzer:GetAnalyzedResource` |
| `GetAnalyzer` | not listed | `access-analyzer:GetAnalyzer` |
| `GetArchiveRule` | not listed | `access-analyzer:GetArchiveRule` |
| `GetFinding` | not listed | `access-analyzer:GetFinding` |
| `GetFindingRecommendation` | not listed | `access-analyzer:GetFindingRecommendation` |
| `GetFindingV2` | not listed | `access-analyzer:GetFinding` |
| `GetFindingsStatistics` | not listed | `access-analyzer:GetFindingsStatistics` |
| `GetGeneratedPolicy` | not listed | `access-analyzer:GetGeneratedPolicy` |
| `ListAccessPreviewFindings` | not listed | `access-analyzer:ListAccessPreviewFindings` |
| `ListAccessPreviews` | not listed | `access-analyzer:ListAccessPreviews` |
| `ListAnalyzedResources` | not listed | `access-analyzer:ListAnalyzedResources` |
| `ListAnalyzers` | not listed | `access-analyzer:ListAnalyzers` |
| `ListArchiveRules` | not listed | `access-analyzer:ListArchiveRules` |
| `ListFindings` | not listed | `access-analyzer:ListFindings` |
| `ListFindingsV2` | not listed | `access-analyzer:ListFindings` |
| `ListPolicyGenerations` | not listed | `access-analyzer:ListPolicyGenerations` |
| `ListTagsForResource` | not listed | `access-analyzer:ListTagsForResource` |
| `StartPolicyGeneration` | not listed | `access-analyzer:StartPolicyGeneration`, `iam:PassRole` |
| `StartResourceScan` | not listed | `access-analyzer:StartResourceScan` |
| `TagResource` | not listed | `access-analyzer:TagResource` |
| `UntagResource` | not listed | `access-analyzer:UntagResource` |
| `UpdateAnalyzer` | not listed | `access-analyzer:UpdateAnalyzer` |
| `UpdateArchiveRule` | not listed | `access-analyzer:UpdateArchiveRule` |
| `UpdateFindings` | not listed | `access-analyzer:UpdateFindings` |
| `ValidatePolicy` | not listed | `access-analyzer:ValidatePolicy` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_accessanalyzer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
