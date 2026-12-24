---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_security-ir.html
---

# AWS Security Incident Response IAM actions, resources and condition keys (`security-ir`)

## Signature / Usage

Use `security-ir:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `security-ir` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/security-ir/latest/userguide/ai-investigative-agent.html (lines 87-101 of its Markdown twin https://docs.aws.amazon.com/security-ir/latest/userguide/ai-investigative-agent.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "security-ir:CreateCase",
                "security-ir:GetCase",
                "security-ir:ListCases",
                "security-ir:UpdateCase"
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
| `security-ir:BatchGetMemberAccountDetails` | Grants permission to get member account details in batch | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:CancelMembership` | Grants permission to cancel a membership | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:CloseCase` | Grants permission to close a case | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:CreateCase` | Grants permission to create a case | Write | case\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `security-ir:CreateCaseComment` | Grants permission to create a case comment | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:CreateMembership` | Grants permission to create a membership | Write | membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `security-ir:GetCase` | Grants permission to get a case | Read | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:GetCaseAttachmentDownloadUrl` | Grants permission to get a case attachment download URL | Read | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:GetCaseAttachmentUploadUrl` | Grants permission to get a case attachment upload URL | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:GetFindingMetrics` | Grants permission to retrieve finding-lifecycle metrics for a membership over a date range | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:GetMembership` | Grants permission to get a membership | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:ListCaseEdits` | Grants permission to list case edits | Read | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:ListCases` | Grants permission to list cases | List | not listed | not listed |
| `security-ir:ListComments` | Grants permission to list case comments | Read | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:ListInvestigations` | Grants permission to list investigations for a case | Read | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:ListMemberships` | Grants permission to list memberships | List | not listed | not listed |
| `security-ir:ListTagsForResource` | Grants permission to list the tags attached to the specified resource | Read | case, membership | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `security-ir:SendFeedback` | Grants permission to send feedback for investigation results | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:TagResource` | Grants permission to add tags to the specified resource | Tagging, Write | case, membership | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `security-ir:UntagResource` | Grants permission to remove tags from the specified resource | Tagging, Write | case, membership | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `security-ir:UpdateCase` | Grants permission to update a case | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:UpdateCaseComment` | Grants permission to update a case comment | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:UpdateCaseStatus` | Grants permission to update a case status | Write | case\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:UpdateMembership` | Grants permission to update memberships | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `security-ir:UpdateResolverType` | Grants permission to update case resolver type | Write | case\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `case` | `arn:${Partition}:security-ir:${Region}:${Account}:case/${CaseId}` | `aws:ResourceTag/${TagKey}` |
| `membership` | `arn:${Partition}:security-ir:${Region}:${Account}:membership/${MembershipId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetMemberAccountDetails` | not listed | `security-ir:BatchGetMemberAccountDetails` |
| `CancelMembership` | not listed | `security-ir:CancelMembership` |
| `CloseCase` | not listed | `security-ir:CloseCase` |
| `CreateCase` | not listed | `security-ir:CreateCase`, `security-ir:TagResource` |
| `CreateCaseComment` | not listed | `security-ir:CreateCaseComment` |
| `CreateMembership` | not listed | `security-ir:CreateMembership`, `security-ir:TagResource` |
| `GetCase` | not listed | `security-ir:GetCase` |
| `GetCaseAttachmentDownloadUrl` | not listed | `security-ir:GetCaseAttachmentDownloadUrl` |
| `GetCaseAttachmentUploadUrl` | not listed | `security-ir:GetCaseAttachmentUploadUrl` |
| `GetFindingMetrics` | not listed | `security-ir:GetFindingMetrics` |
| `GetMembership` | not listed | `security-ir:GetMembership` |
| `ListCaseEdits` | not listed | `security-ir:ListCaseEdits` |
| `ListCases` | not listed | `security-ir:ListCases` |
| `ListComments` | not listed | `security-ir:ListComments` |
| `ListInvestigations` | not listed | `security-ir:ListInvestigations` |
| `ListMemberships` | not listed | `security-ir:ListMemberships` |
| `ListTagsForResource` | not listed | `security-ir:ListTagsForResource` |
| `SendFeedback` | not listed | `security-ir:SendFeedback` |
| `TagResource` | not listed | `security-ir:TagResource` |
| `UntagResource` | not listed | `security-ir:UntagResource` |
| `UpdateCase` | not listed | `security-ir:UpdateCase` |
| `UpdateCaseComment` | not listed | `security-ir:UpdateCaseComment` |
| `UpdateCaseStatus` | not listed | `security-ir:UpdateCaseStatus` |
| `UpdateMembership` | not listed | `security-ir:UpdateMembership` |
| `UpdateResolverType` | not listed | `security-ir:UpdateResolverType` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_security-ir.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/security-ir/latest/userguide/ai-investigative-agent.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/security-ir/latest/userguide/ai-investigative-agent.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
