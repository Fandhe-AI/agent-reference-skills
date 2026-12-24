---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html
---

# Amazon EventBridge Pipes IAM actions, resources and condition keys (`pipes`)

## Signature / Usage

Use `pipes:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pipes` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pipes:CreatePipe` | Grants permission to create a pipe | Write | pipe\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pipes:DeletePipe` | Grants permission to delete a pipe | Write | pipe\* | `aws:ResourceTag/${TagKey}` |
| `pipes:DescribePipe` | Grants permission to describe a pipe | Read | pipe\* | `aws:ResourceTag/${TagKey}` |
| `pipes:ListPipes` | Grants permission to list all pipes in your account | List | not listed | not listed |
| `pipes:ListTagsForResource` | Grants permission to list the tags for a resource | Read | pipe\* | `aws:ResourceTag/${TagKey}` |
| `pipes:StartPipe` | Grants permission to start a pipe | Write | pipe\* | `aws:ResourceTag/${TagKey}` |
| `pipes:StopPipe` | Grants permission to stop a pipe | Write | pipe\* | `aws:ResourceTag/${TagKey}` |
| `pipes:TagResource` | Grants permission to add tags to a resource | Tagging, Write | pipe\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pipes:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | pipe\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pipes:UpdatePipe` | Grants permission to update a pipe | Write | pipe\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `pipe` | `arn:${Partition}:pipes:${Region}:${Account}:pipe/${Name}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreatePipe` | not listed | `pipes:CreatePipe`, `pipes:TagResource`, `iam:PassRole` |
| `DeletePipe` | not listed | `pipes:DeletePipe` |
| `DescribePipe` | not listed | `pipes:DescribePipe` |
| `ListPipes` | not listed | `pipes:ListPipes` |
| `ListTagsForResource` | not listed | `pipes:ListTagsForResource` |
| `StartPipe` | not listed | `pipes:StartPipe` |
| `StopPipe` | not listed | `pipes:StopPipe` |
| `TagResource` | not listed | `pipes:TagResource` |
| `UntagResource` | not listed | `pipes:UntagResource` |
| `UpdatePipe` | not listed | `pipes:UpdatePipe`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon EventBridge User Guide, the Amazon EventBridge Onboarding Guide, the Amazon EventBridge Events Reference, the Amazon EventBridge Pipes API Reference, the Amazon EventBridge Schemas API Reference and the Amazon EventBridge API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `pipes:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
