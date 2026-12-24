---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backupsearch.html
---

# AWS Backup Search IAM actions, resources and condition keys (`backup-search`)

## Signature / Usage

Use `backup-search:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `backup-search` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `backup-search:GetSearchJob` | Grants permission to get details of a search job | Read | searchJob\* | `aws:ResourceTag/${TagKey}` |
| `backup-search:GetSearchResultExportJob` | Grants permission to get details of a search result export job | Read | searchExportJob\* | `aws:ResourceTag/${TagKey}` |
| `backup-search:ListSearchJobBackups` | Grants permission to list backups in scope of a search job | Read | searchJob\* | `aws:ResourceTag/${TagKey}` |
| `backup-search:ListSearchJobResults` | Grants permission to list results of a search job | Read | searchJob\* | `aws:ResourceTag/${TagKey}` |
| `backup-search:ListSearchJobs` | Grants permission to list search jobs | List | not listed | not listed |
| `backup-search:ListSearchResultExportJobs` | Grants permission to list search result export jobs | List | not listed | not listed |
| `backup-search:ListTagsForResource` | Grants permission to list tags for a resource | Read | searchExportJob, searchJob | `aws:ResourceTag/${TagKey}` |
| `backup-search:StartSearchJob` | Grants permission to create a search job | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-search:StartSearchResultExportJob` | Grants permission to start an export job for an existing search job | Write | searchJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-search:StopSearchJob` | Grants permission to stop an in-progress search job | Write | searchJob\* | `aws:ResourceTag/${TagKey}` |
| `backup-search:TagResource` | Grants permission to tag a resource | Tagging, Write | searchExportJob, searchJob | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-search:UntagResource` | Grants permission to untag a resource | Tagging, Write | searchExportJob, searchJob | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `searchExportJob` | `arn:${Partition}:backup-search:${Region}:${Account}:search-export-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `searchJob` | `arn:${Partition}:backup-search:${Region}:${Account}:search-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetSearchJob` | not listed | `backup-search:GetSearchJob` |
| `GetSearchResultExportJob` | not listed | `backup-search:GetSearchResultExportJob` |
| `ListSearchJobBackups` | not listed | `backup-search:ListSearchJobBackups` |
| `ListSearchJobResults` | not listed | `backup-search:ListSearchJobResults` |
| `ListSearchJobs` | not listed | `backup-search:ListSearchJobs` |
| `ListSearchResultExportJobs` | not listed | `backup-search:ListSearchResultExportJobs` |
| `ListTagsForResource` | not listed | `backup-search:ListTagsForResource` |
| `StartSearchJob` | not listed | `backup-search:StartSearchJob`, `backup-search:TagResource` |
| `StartSearchResultExportJob` | not listed | `backup-search:StartSearchResultExportJob`, `backup-search:TagResource`, `iam:PassRole` |
| `StopSearchJob` | not listed | `backup-search:StopSearchJob` |
| `TagResource` | not listed | `backup-search:TagResource` |
| `UntagResource` | not listed | `backup-search:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backupsearch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Backup Developer Guide and the AWS Backup API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `backup-search:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
