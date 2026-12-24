---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-readiness.html
---

# Amazon Route 53 Recovery Readiness IAM actions, resources and condition keys (`route53-recovery-readiness`)

## Signature / Usage

Use `route53-recovery-readiness:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53-recovery-readiness` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-readiness.html (lines 47-86 of its Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-readiness.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [		
                   "route53-recovery-readiness:CreateCell",
                   "route53-recovery-readiness:CreateCrossAccountAuthorization",
                   "route53-recovery-readiness:CreateReadinessCheck",
                   "route53-recovery-readiness:CreateRecoveryGroup",
                   "route53-recovery-readiness:CreateResourceSet",
                   "route53-recovery-readiness:DeleteCell",
                   "route53-recovery-readiness:DeleteCrossAccountAuthorization",
                   "route53-recovery-readiness:DeleteReadinessCheck",
                   "route53-recovery-readiness:DeleteRecoveryGroup",
                   "route53-recovery-readiness:DeleteResourceSet",
                   "route53-recovery-readiness:GetArchitectureRecommendations",
                   "route53-recovery-readiness:GetCell",
                   "route53-recovery-readiness:GetCellReadinessSummary",
                   "route53-recovery-readiness:GetReadinessCheck",
                   "route53-recovery-readiness:GetReadinessCheckResourceStatus",
                   "route53-recovery-readiness:GetReadinessCheckStatus", 
                   "route53-recovery-readiness:GetRecoveryGroup",
                   "route53-recovery-readiness:GetRecoveryGroupReadinessSummary",
                   "route53-recovery-readiness:GetResourceSet",
                   "route53-recovery-readiness:ListCells",
                   "route53-recovery-readiness:ListCrossAccountAuthorizations",
                   "route53-recovery-readiness:ListReadinessChecks",
                   "route53-recovery-readiness:ListRecoveryGroups",
                   "route53-recovery-readiness:ListResourceSets",
                   "route53-recovery-readiness:ListRules",
                   "route53-recovery-readiness:UpdateCell",
                   "route53-recovery-readiness:UpdateReadinessCheck",
                   "route53-recovery-readiness:UpdateRecoveryGroup",
                   "route53-recovery-readiness:UpdateResourceSet"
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
| `route53-recovery-readiness:CreateCell` | Grants permission to create a new cell | Write | cell\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:CreateCrossAccountAuthorization` | Grants permission to create a cross account authorization | Write | not listed | not listed |
| `route53-recovery-readiness:CreateReadinessCheck` | Grants permission to create a readiness check | Write | readinesscheck\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:CreateRecoveryGroup` | Grants permission to create a recovery group | Write | recoverygroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:CreateResourceSet` | Grants permission to create a resource set | Write | resourceset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:DeleteCell` | Grants permission to delete a cell | Write | cell\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:DeleteCrossAccountAuthorization` | Grants permission to delete a cross account authorization | Write | not listed | not listed |
| `route53-recovery-readiness:DeleteReadinessCheck` | Grants permission to delete a readiness check | Write | readinesscheck\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:DeleteRecoveryGroup` | Grants permission to delete a recovery group | Write | recoverygroup\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:DeleteResourceSet` | Grants permission to delete a resource set | Write | resourceset\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetArchitectureRecommendations` | Grants permission to get architecture recommendations for a recovery group | Read | recoverygroup\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetCell` | Grants permission to get information about a cell | Read | cell\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetCellReadinessSummary` | Grants permission to get a readiness summary for a cell | Read | cell\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetReadinessCheck` | Grants permission to get information about a readiness check | Read | readinesscheck\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetReadinessCheckResourceStatus` | Grants permission to get the readiness status for an individual resource | Read | readinesscheck\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetReadinessCheckStatus` | Grants permission to get the status of a readiness check (for a resource set) | Read | readinesscheck\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetRecoveryGroup` | Grants permission to get information about a recovery group | Read | recoverygroup\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetRecoveryGroupReadinessSummary` | Grants permission to get a readiness summary for a recovery group | Read | recoverygroup\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:GetResourceSet` | Grants permission to get information about a resource set | Read | resourceset\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-readiness:ListCells` | Grants permission to list cells | Read | not listed | not listed |
| `route53-recovery-readiness:ListCrossAccountAuthorizations` | Grants permission to list cross account authorizations | Read | not listed | not listed |
| `route53-recovery-readiness:ListReadinessChecks` | Grants permission to list readiness checks | Read | not listed | not listed |
| `route53-recovery-readiness:ListRecoveryGroups` | Grants permission to list recovery groups | Read | not listed | not listed |
| `route53-recovery-readiness:ListResourceSets` | Grants permission to list resource sets | Read | not listed | not listed |
| `route53-recovery-readiness:ListRules` | Grants permission to list readiness rules | Read | not listed | not listed |
| `route53-recovery-readiness:ListTagsForResources` | Grants permission to list tags for a resource | Read | not listed | not listed |
| `route53-recovery-readiness:TagResource` | Grants permission to add a tag to a resource | Tagging, Write | cell, readinesscheck, recoverygroup, resourceset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:UntagResource` | Grants permission to remove a tag from a resource | Tagging, Write | cell, readinesscheck, recoverygroup, resourceset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:UpdateCell` | Grants permission to update a cell | Write | cell\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:UpdateReadinessCheck` | Grants permission to update a readiness check | Write | readinesscheck\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:UpdateRecoveryGroup` | Grants permission to update a recovery group | Write | recoverygroup\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-readiness:UpdateResourceSet` | Grants permission to update a resource set | Write | resourceset\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cell` | `arn:${Partition}:route53-recovery-readiness::${Account}:cell/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `readinesscheck` | `arn:${Partition}:route53-recovery-readiness::${Account}:readiness-check/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `recoverygroup` | `arn:${Partition}:route53-recovery-readiness::${Account}:recovery-group/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `resourceset` | `arn:${Partition}:route53-recovery-readiness::${Account}:resource-set/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCell` | not listed | `route53-recovery-readiness:CreateCell`, `route53-recovery-readiness:TagResource` |
| `CreateCrossAccountAuthorization` | not listed | `route53-recovery-readiness:CreateCrossAccountAuthorization` |
| `CreateReadinessCheck` | not listed | `route53-recovery-readiness:CreateReadinessCheck`, `route53-recovery-readiness:TagResource` |
| `CreateRecoveryGroup` | not listed | `route53-recovery-readiness:CreateRecoveryGroup`, `route53-recovery-readiness:TagResource` |
| `CreateResourceSet` | not listed | `route53-recovery-readiness:CreateResourceSet`, `route53-recovery-readiness:TagResource` |
| `DeleteCell` | not listed | `route53-recovery-readiness:DeleteCell` |
| `DeleteCrossAccountAuthorization` | not listed | `route53-recovery-readiness:DeleteCrossAccountAuthorization` |
| `DeleteReadinessCheck` | not listed | `route53-recovery-readiness:DeleteReadinessCheck` |
| `DeleteRecoveryGroup` | not listed | `route53-recovery-readiness:DeleteRecoveryGroup` |
| `DeleteResourceSet` | not listed | `route53-recovery-readiness:DeleteResourceSet` |
| `GetArchitectureRecommendations` | not listed | `route53-recovery-readiness:GetArchitectureRecommendations` |
| `GetCell` | not listed | `route53-recovery-readiness:GetCell` |
| `GetCellReadinessSummary` | not listed | `route53-recovery-readiness:GetCellReadinessSummary` |
| `GetReadinessCheck` | not listed | `route53-recovery-readiness:GetReadinessCheck` |
| `GetReadinessCheckResourceStatus` | not listed | `route53-recovery-readiness:GetReadinessCheckResourceStatus` |
| `GetReadinessCheckStatus` | not listed | `route53-recovery-readiness:GetReadinessCheckStatus` |
| `GetRecoveryGroup` | not listed | `route53-recovery-readiness:GetRecoveryGroup` |
| `GetRecoveryGroupReadinessSummary` | not listed | `route53-recovery-readiness:GetRecoveryGroupReadinessSummary` |
| `GetResourceSet` | not listed | `route53-recovery-readiness:GetResourceSet` |
| `ListCells` | not listed | `route53-recovery-readiness:ListCells` |
| `ListCrossAccountAuthorizations` | not listed | `route53-recovery-readiness:ListCrossAccountAuthorizations` |
| `ListReadinessChecks` | not listed | `route53-recovery-readiness:ListReadinessChecks` |
| `ListRecoveryGroups` | not listed | `route53-recovery-readiness:ListRecoveryGroups` |
| `ListResourceSets` | not listed | `route53-recovery-readiness:ListResourceSets` |
| `ListRules` | not listed | `route53-recovery-readiness:ListRules` |
| `ListTagsForResources` | not listed | `route53-recovery-readiness:ListTagsForResources` |
| `TagResource` | not listed | `route53-recovery-readiness:TagResource` |
| `UntagResource` | not listed | `route53-recovery-readiness:UntagResource` |
| `UpdateCell` | not listed | `route53-recovery-readiness:UpdateCell` |
| `UpdateReadinessCheck` | not listed | `route53-recovery-readiness:UpdateReadinessCheck` |
| `UpdateRecoveryGroup` | not listed | `route53-recovery-readiness:UpdateRecoveryGroup` |
| `UpdateResourceSet` | not listed | `route53-recovery-readiness:UpdateResourceSet` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-readiness.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-readiness.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-readiness.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
