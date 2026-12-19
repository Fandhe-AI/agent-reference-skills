---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resourcegroupstaggingapi.html
---

# Amazon Resource Group Tagging API IAM actions, resources and condition keys (`tag`)

## Signature / Usage

Use `tag:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `tag` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `tag:DescribeReportCreation` | Grants permission to describe the status of the StartReportCreation operation | Read | not listed | not listed |
| `tag:GetComplianceSummary` | Grants permission to retrieve a summary of how many resources are noncompliant with their effective tag policies | Read | not listed | not listed |
| `tag:GetResources` | Grants permission to return tagged or previously tagged resources in the specified AWS Region for the calling account | Read | not listed | not listed |
| `tag:GetTagKeys` | Grants permission to returns tag keys currently in use in the specified AWS Region for the calling account | Read | not listed | not listed |
| `tag:GetTagValues` | Grants permission to return tag values for the specified key that are used in the specified AWS Region for the calling account | Read | not listed | not listed |
| `tag:ListRequiredTags` | Grants permission to list required tags for supported resource types in the calling account | List | not listed | not listed |
| `tag:StartReportCreation` | Grants permission to start generating a report listing all tagged resources in accounts across your organization, and whether each resource is compliant with the effective tag policy | Write | not listed | not listed |
| `tag:TagResources` | Grants permission to apply one or more tags to the specified resources | Tagging, Write | not listed | not listed |
| `tag:UntagResources` | Grants permission to remove the specified tags from the specified resources | Tagging, Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DescribeReportCreation` | not listed | `tag:DescribeReportCreation` |
| `GetComplianceSummary` | not listed | `tag:GetComplianceSummary` |
| `GetResources` | not listed | `tag:GetResources` |
| `GetTagKeys` | not listed | `tag:GetTagKeys` |
| `GetTagValues` | not listed | `tag:GetTagValues` |
| `ListRequiredTags` | not listed | `tag:ListRequiredTags` |
| `StartReportCreation` | not listed | `tag:StartReportCreation` |
| `TagResources` | not listed | `tag:TagResources` |
| `UntagResources` | not listed | `tag:UntagResources` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resourcegroupstaggingapi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `tag:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
