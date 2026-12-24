---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ts.html
---

# AWS Diagnostic tools IAM actions, resources and condition keys (`ts`)

## Signature / Usage

Use `ts:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ts` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/diagnostic-tools/latest/userguide/security_iam_id-based-policy-examples.html (lines 60-74 of its Markdown twin https://docs.aws.amazon.com/diagnostic-tools/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
         "Version":"2012-10-17",
         "Statement": [
            {
               "Effect": "Allow",
               "Action": ["ts:*"],
               "Resource": "*"
            },
            {
               "Effect": "Allow",
               "Action": ["iam:PassRole"],
               "Resource": "arn:aws:iam::000000000000:role/DiagnosticToolSampleRole"
            }
         ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ts:GetExecution` | Grants permission to get details about specific execution within AWS Diagnostic tools | Read | execution\* | `aws:ResourceTag/${TagKey}` |
| `ts:GetExecutionOutput` | Grants permission to get details about specific execution output within AWS Diagnostic tools | Read | execution\* | `aws:ResourceTag/${TagKey}` |
| `ts:GetTool` | Grants permission to get details about specific tool within AWS Diagnostic tools | Read | tool\* | not listed |
| `ts:ListExecutions` | Grants permission to list all available execution within AWS Diagnostic tools | List | not listed | not listed |
| `ts:ListTagsForResource` | Grants permission to list the tags for an AWS Diagnostic tools resource | Read | execution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ts:ListTools` | Grants permission to list all available tools within AWS Diagnostic tools | List | not listed | not listed |
| `ts:StartExecution` | Grants permission to start an execution workflow of specific tool within AWS Diagnostic tools | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ts:TagResource` | Grants permission to tag an AWS Diagnostic tools resource | Tagging, Write | execution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ts:UntagResource` | Grants permission to untag an AWS Diagnostic tools resource | Tagging, Write | execution\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `execution` | `arn:${Partition}:ts::${Account}:execution/${UserId}/${ToolId}/${ExecutionId}` | `aws:ResourceTag/${TagKey}` |
| `tool` | `arn:${Partition}:ts::aws:tool/${ToolId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ts.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/diagnostic-tools/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/diagnostic-tools/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/diagnostic-tools/latest/userguide/security_iam_id-based-policy-examples.html): it allows `ts:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
