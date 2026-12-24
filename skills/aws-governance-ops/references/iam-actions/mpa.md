---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mpa.html
---

# Multi-party approval IAM actions, resources and condition keys (`mpa`)

## Signature / Usage

Use `mpa:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `mpa` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/mpa/latest/userguide/security_iam_id-based-policy-examples.html (lines 91-108 of its Markdown twin https://docs.aws.amazon.com/mpa/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowStartSessionOnlyForApprovalTeam",
            "Effect": "Allow",
            "Resource": "arn:aws:mpa:us-east-1:123456789012:approval-team/TeamName-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Action": [
                "mpa:StartSession"
            ],
            "Condition": {
                "StringEquals": {
                    "mpa:RequestedOperation": "backup:CreateRestoreAccessBackupVault"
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
| `mpa:CancelSession` | Grants permission to cancel an approval session | Write | session\* | `aws:ResourceTag/${TagKey}`, `mpa:ProtectedResourceAccount`, `mpa:RequestedOperation` |
| `mpa:CreateApprovalTeam` | Grants permission to create an approval team | Write | approval-team\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mpa:CreateIdentitySource` | Grants permission to create an identity source | Write | identity-source\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mpa:DeleteIdentitySource` | Grants permission to delete an identity source | Write | identity-source\* | `aws:ResourceTag/${TagKey}` |
| `mpa:DeleteInactiveApprovalTeamVersion` | Grants permission to delete an inactive approval team | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `mpa:GetApprovalTeam` | Grants permission to retrieve details for an approval team | Read | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `mpa:GetIdentitySource` | Grants permission to retrieve details for an identity source | Read | identity-source\* | `aws:ResourceTag/${TagKey}` |
| `mpa:GetPolicyVersion` | Grants permission to retrieve details for a policy | Read | not listed | not listed |
| `mpa:GetResourcePolicy` | Grants permission to retrieve details for a specific resource | Read | not listed | not listed |
| `mpa:GetSession` | Grants permission to retrieve details for an approval session | Read | session\* | `aws:ResourceTag/${TagKey}`, `mpa:ProtectedResourceAccount`, `mpa:RequestedOperation` |
| `mpa:ListApprovalTeams` | Grants permission to list approval teams | List | not listed | not listed |
| `mpa:ListIdentitySources` | Grants permission to list identity sources | List | not listed | not listed |
| `mpa:ListPolicies` | Grants permission to list policies | List | not listed | not listed |
| `mpa:ListPolicyVersions` | Grants permission to list the versions for policies | List | not listed | not listed |
| `mpa:ListResourcePolicies` | Grants permission to list policies for a resource | List | not listed | not listed |
| `mpa:ListSessions` | Grants permission to list approval sessions | List | not listed | not listed |
| `mpa:ListTagsForResource` | Grants permission to list tags for a resource | List | not listed | not listed |
| `mpa:StartActiveApprovalTeamDeletion` | Grants permission to start the deletion process for an active approval team | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `mpa:StartApprovalTeamBaseline` | Grants permission to start a baseline for an active approval team | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `mpa:TagResource` | Grants permission to tag a resource | Tagging, Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mpa:UntagResource` | Grants permission to untag a resource | Tagging, Write | not listed | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mpa:UpdateApprovalTeam` | Grants permission to update approval team | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `mpa:DeleteResourcePolicy` | Grants permission to delete a resource policy | Permissions management, Write | not listed | not listed |
| `mpa:PutResourcePolicy` | Grants permission to create or update policies for a resource | Permissions management, Write | not listed | not listed |
| `mpa:StartSession` | Grants permission to start an approval session | Write | session\* | `aws:ResourceTag/${TagKey}`, `mpa:ProtectedResourceAccount`, `mpa:RequestedOperation` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `approval-team` | `arn:${Partition}:mpa:${Region}:${Account}:approval-team/${ApprovalTeamId}` | `aws:ResourceTag/${TagKey}` |
| `identity-source` | `arn:${Partition}:mpa:${Region}:${Account}:identity-source/${IdentitySourceId}` | `aws:ResourceTag/${TagKey}` |
| `session` | `arn:${Partition}:mpa:${Region}:${Account}:session/${SessionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `mpa:ProtectedResourceAccount` | Filters access by the account that owns the resource that is the target of the operation that requires approval | String |
| `mpa:RequestedOperation` | Filters access by a requested operation that requires team approval before it can be executed | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelSession` | not listed | `mpa:CancelSession` |
| `CreateApprovalTeam` | not listed | `mpa:CreateApprovalTeam`, `mpa:TagResource` |
| `CreateIdentitySource` | not listed | `mpa:CreateIdentitySource`, `mpa:TagResource` |
| `DeleteIdentitySource` | not listed | `mpa:DeleteIdentitySource` |
| `DeleteInactiveApprovalTeamVersion` | not listed | `mpa:DeleteInactiveApprovalTeamVersion` |
| `GetApprovalTeam` | not listed | `mpa:GetApprovalTeam` |
| `GetIdentitySource` | not listed | `mpa:GetIdentitySource` |
| `GetPolicyVersion` | not listed | `mpa:GetPolicyVersion` |
| `GetResourcePolicy` | not listed | `mpa:GetResourcePolicy` |
| `GetSession` | not listed | `mpa:GetSession` |
| `ListApprovalTeams` | not listed | `mpa:ListApprovalTeams` |
| `ListIdentitySources` | not listed | `mpa:ListIdentitySources` |
| `ListPolicies` | not listed | `mpa:ListPolicies` |
| `ListPolicyVersions` | not listed | `mpa:ListPolicyVersions` |
| `ListResourcePolicies` | not listed | `mpa:ListResourcePolicies` |
| `ListSessions` | not listed | `mpa:ListSessions` |
| `ListTagsForResource` | not listed | `mpa:ListTagsForResource` |
| `StartActiveApprovalTeamDeletion` | not listed | `mpa:StartActiveApprovalTeamDeletion` |
| `StartApprovalTeamBaseline` | not listed | `mpa:StartApprovalTeamBaseline` |
| `TagResource` | not listed | `mpa:TagResource` |
| `UntagResource` | not listed | `mpa:UntagResource` |
| `UpdateApprovalTeam` | not listed | `mpa:UpdateApprovalTeam` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mpa.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/mpa/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/mpa/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 91-108 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Difference from the Service Authorization Reference: the policy example above (`AllowStartSessionOnlyForApprovalTeam`, https://docs.aws.amazon.com/mpa/latest/userguide/security_iam_id-based-policy-examples.html) allows `mpa:StartSession` on an `approval-team` ARN only (with the condition key `mpa:RequestedOperation`), whereas the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_mpa.html, retrieved 2026-12-01) lists the resource type `session*` as required for `mpa:StartSession` ("Resource types (*required): session*"; the `session` ARN is `arn:${Partition}:mpa:${Region}:${Account}:session/${SessionId}`). The example and the reference differ. This page does not check which one applies, so verify the example against the reference before using it.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
