---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ts.html
---

# AWS Diagnostic tools IAM actions, resources and condition keys (`ts`)

## Signature / Usage

Use `ts:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ts` from the Service Authorization Reference.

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guide is not published at the address that the Service Authorization Reference links: that IAM page (https://docs.aws.amazon.com/ts/latest/diagnostic-tools/security-iam.html), its Markdown twin, the guide's index and its table of contents all return HTTP 404 (checked 2026-12-17), so no page of the service's own guide could be searched; none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `ts:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
