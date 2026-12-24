---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra-ranking.html
---

# Amazon Kendra Intelligent Ranking IAM actions, resources and condition keys (`kendra-ranking`)

## Signature / Usage

Use `kendra-ranking:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kendra-ranking` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/kendra/latest/dg/vpc-interface-endpoints.html (lines 73-84 of its Markdown twin https://docs.aws.amazon.com/kendra/latest/dg/vpc-interface-endpoints.md, retrieved 2026-12-24, verbatim: a VPC endpoint policy example, not an identity-based policy, from the service's own documentation):

```json
{
   "Statement":[
      {
         "Principal":"*",
         "Effect":"Allow",
         "Action":[
            "kendra-ranking:*"
         ],
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kendra-ranking:CreateRescoreExecutionPlan` | Grants permission to create a RescoreExecutionPlan | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `kendra-ranking:DeleteRescoreExecutionPlan` | Grants permission to delete a RescoreExecutionPlan | Write | rescore-execution-plan\* | `aws:ResourceTag/${TagKey}` |
| `kendra-ranking:DescribeRescoreExecutionPlan` | Grants permission to describe a RescoreExecutionPlan | Read | rescore-execution-plan\* | `aws:ResourceTag/${TagKey}` |
| `kendra-ranking:ListRescoreExecutionPlans` | Grants permission to list all RescoreExecutionPlans | List | not listed | not listed |
| `kendra-ranking:ListTagsForResource` | Grants permission to list tags for a resource | Read | rescore-execution-plan | `aws:ResourceTag/${TagKey}` |
| `kendra-ranking:Rescore` | Grants permission to Rescore documents with Kendra Intelligent Ranking | Read | rescore-execution-plan\* | `aws:ResourceTag/${TagKey}` |
| `kendra-ranking:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | rescore-execution-plan | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra-ranking:UntagResource` | Grants permission to remove the tag with the given key from a resource | Tagging, Write | rescore-execution-plan | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra-ranking:UpdateRescoreExecutionPlan` | Grants permission to update a RescoreExecutionPlan | Write | rescore-execution-plan\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `rescore-execution-plan` | `arn:${Partition}:kendra-ranking:${Region}:${Account}:rescore-execution-plan/${RescoreExecutionPlanId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateRescoreExecutionPlan` | not listed | `kendra-ranking:CreateRescoreExecutionPlan`, `kendra-ranking:TagResource` |
| `DeleteRescoreExecutionPlan` | not listed | `kendra-ranking:DeleteRescoreExecutionPlan` |
| `DescribeRescoreExecutionPlan` | not listed | `kendra-ranking:DescribeRescoreExecutionPlan` |
| `ListRescoreExecutionPlans` | not listed | `kendra-ranking:ListRescoreExecutionPlans` |
| `ListTagsForResource` | not listed | `kendra-ranking:ListTagsForResource` |
| `Rescore` | not listed | `kendra-ranking:Rescore` |
| `TagResource` | not listed | `kendra-ranking:TagResource` |
| `UntagResource` | not listed | `kendra-ranking:UntagResource` |
| `UpdateRescoreExecutionPlan` | not listed | `kendra-ranking:UpdateRescoreExecutionPlan` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra-ranking.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/kendra/latest/dg/vpc-interface-endpoints.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/kendra/latest/dg/vpc-interface-endpoints.md). The policy example in Signature / Usage (a VPC endpoint policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/kendra/latest/dg/vpc-interface-endpoints.html): it allows `kendra-ranking:*` on `*` for every principal (`"Principal":"*"`), that is, every action of the service through the VPC endpoint. List only the principals and actions you need.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
