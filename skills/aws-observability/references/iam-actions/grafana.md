---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html
---

# Amazon Managed Grafana IAM actions, resources and condition keys (`grafana`)

## Signature / Usage

Use `grafana:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `grafana` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `grafana:AssociateLicense` | Grants permission to upgrade a workspace with a license | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:CreateWorkspace` | Grants permission to create a workspace | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `grafana:CreateWorkspaceApiKey` | Grants permission to create API keys for a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:CreateWorkspaceServiceAccount` | Grants permission to create service accounts for a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:CreateWorkspaceServiceAccountToken` | Grants permission to create service account tokens for a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DeleteWorkspace` | Grants permission to delete a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DeleteWorkspaceApiKey` | Grants permission to delete API keys from a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DeleteWorkspaceServiceAccount` | Grants permission to delete service accounts for a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DeleteWorkspaceServiceAccountToken` | Grants permission to delete service account tokens for a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DescribeWorkspace` | Grants permission to describe a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DescribeWorkspaceAuthentication` | Grants permission to describe authentication providers on a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DescribeWorkspaceConfiguration` | Grants permission to describe the current configuration string for the given workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:DisassociateLicense` | Grants permission to remove a license from a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:ListPermissions` | Grants permission to list the permissions on a wokspace | List | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:ListTagsForResource` | Grants permission to list tags associated with a workspace | Read | workspace | `aws:ResourceTag/${TagKey}` |
| `grafana:ListVersions` | Grants permission to list all available supported Grafana versions. Optionally, include a workspace to list the versions to which it can be upgraded | List | workspace | `aws:ResourceTag/${TagKey}` |
| `grafana:ListWorkspaceServiceAccountTokens` | Grants permission to list service account tokens for a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:ListWorkspaceServiceAccounts` | Grants permission to list service accounts for a workspace | Read | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:ListWorkspaces` | Grants permission to list workspaces | Read | not listed | not listed |
| `grafana:TagResource` | Grants permission to add tags to, or update tag values of, a workspace | Tagging, Write | workspace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `grafana:UntagResource` | Grants permission to remove tags from a workspace | Tagging, Write | workspace\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `grafana:UpdatePermissions` | Grants permission to modify the permissions on a workspace | Permissions management, Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:UpdateWorkspace` | Grants permission to modify a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:UpdateWorkspaceAuthentication` | Grants permission to modify authentication providers on a workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |
| `grafana:UpdateWorkspaceConfiguration` | Grants permission to update the configuration string for the given workspace | Write | workspace\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `workspace` | `arn:${Partition}:grafana:${Region}:${Account}:/workspaces/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateLicense` | not listed | `grafana:AssociateLicense` |
| `CreateWorkspace` | not listed | `grafana:CreateWorkspace`, `grafana:TagResource`, `iam:PassRole` |
| `CreateWorkspaceApiKey` | not listed | `grafana:CreateWorkspaceApiKey` |
| `CreateWorkspaceServiceAccount` | not listed | `grafana:CreateWorkspaceServiceAccount` |
| `CreateWorkspaceServiceAccountToken` | not listed | `grafana:CreateWorkspaceServiceAccountToken` |
| `DeleteWorkspace` | not listed | `grafana:DeleteWorkspace` |
| `DeleteWorkspaceApiKey` | not listed | `grafana:DeleteWorkspaceApiKey` |
| `DeleteWorkspaceServiceAccount` | not listed | `grafana:DeleteWorkspaceServiceAccount` |
| `DeleteWorkspaceServiceAccountToken` | not listed | `grafana:DeleteWorkspaceServiceAccountToken` |
| `DescribeWorkspace` | not listed | `grafana:DescribeWorkspace` |
| `DescribeWorkspaceAuthentication` | not listed | `grafana:DescribeWorkspaceAuthentication` |
| `DescribeWorkspaceConfiguration` | not listed | `grafana:DescribeWorkspaceConfiguration` |
| `DisassociateLicense` | not listed | `grafana:DisassociateLicense` |
| `ListPermissions` | not listed | `grafana:ListPermissions` |
| `ListTagsForResource` | not listed | `grafana:ListTagsForResource` |
| `ListVersions` | not listed | `grafana:DescribeWorkspace`, `grafana:ListVersions` |
| `ListWorkspaceServiceAccountTokens` | not listed | `grafana:ListWorkspaceServiceAccountTokens` |
| `ListWorkspaceServiceAccounts` | not listed | `grafana:ListWorkspaceServiceAccounts` |
| `ListWorkspaces` | not listed | `grafana:ListWorkspaces` |
| `TagResource` | not listed | `grafana:TagResource` |
| `UntagResource` | not listed | `grafana:UntagResource` |
| `UpdatePermissions` | not listed | `grafana:UpdatePermissions` |
| `UpdateWorkspace` | not listed | `grafana:UpdateWorkspace`, `iam:PassRole` |
| `UpdateWorkspaceAuthentication` | not listed | `grafana:UpdateWorkspaceAuthentication` |
| `UpdateWorkspaceConfiguration` | not listed | `grafana:UpdateWorkspaceConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_grafana.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `grafana:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
