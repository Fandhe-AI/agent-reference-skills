---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support-app.html
---

# AWS Support App in Slack IAM actions, resources and condition keys (`supportapp`)

## Signature / Usage

Use `supportapp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `supportapp` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `supportapp:CreateSlackChannelConfiguration` | Grants permission to create a Slack channel configuration for your account | Write | not listed | not listed |
| `supportapp:DeleteAccountAlias` | Grants permission to delete an alias from your account | Write | not listed | not listed |
| `supportapp:DeleteSlackChannelConfiguration` | Grants permission to delete a Slack channel configuration from your account | Write | not listed | not listed |
| `supportapp:DeleteSlackWorkspaceConfiguration` | Grants permission to delete a Slack workspace configuration from your account | Write | not listed | not listed |
| `supportapp:GetAccountAlias` | Grants permission to get the alias for your account | Read | not listed | not listed |
| `supportapp:ListSlackChannelConfigurations` | Grants permission to list all Slack channel configurations for your account | Read | not listed | not listed |
| `supportapp:ListSlackWorkspaceConfigurations` | Grants permission to list all Slack workspace configurations for your account | Read | not listed | not listed |
| `supportapp:PutAccountAlias` | Grants permission to create or update an alias for your account | Write | not listed | not listed |
| `supportapp:RegisterSlackWorkspaceForOrganization` | Grants permission to register a Slack workspace for an AWS account that is part of an organization | Write | not listed | not listed |
| `supportapp:UpdateSlackChannelConfiguration` | Grants permission to update a Slack channel configuration for your account | Write | not listed | not listed |
| `supportapp:DescribeSlackChannels` | Grants permission to list all public Slack channels in a workspace that have invited the AWS Support App | Read | not listed | not listed |
| `supportapp:GetSlackOauthParameters` | Grants permission to get parameters for the Slack OAuth code, which the AWS Support App uses to authorize the workspace | Read | not listed | not listed |
| `supportapp:RedeemSlackOauthCode` | Grants permission to redeem the Slack OAuth code, which the AWS Support App uses to authorize the workspace | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateSlackChannelConfiguration` | not listed | `supportapp:CreateSlackChannelConfiguration`, `iam:PassRole` |
| `DeleteAccountAlias` | not listed | `supportapp:DeleteAccountAlias` |
| `DeleteSlackChannelConfiguration` | not listed | `supportapp:DeleteSlackChannelConfiguration` |
| `DeleteSlackWorkspaceConfiguration` | not listed | `supportapp:DeleteSlackWorkspaceConfiguration` |
| `GetAccountAlias` | not listed | `supportapp:GetAccountAlias` |
| `ListSlackChannelConfigurations` | not listed | `supportapp:ListSlackChannelConfigurations` |
| `ListSlackWorkspaceConfigurations` | not listed | `supportapp:ListSlackWorkspaceConfigurations` |
| `PutAccountAlias` | not listed | `supportapp:PutAccountAlias` |
| `RegisterSlackWorkspaceForOrganization` | not listed | `supportapp:RegisterSlackWorkspaceForOrganization` |
| `UpdateSlackChannelConfiguration` | not listed | `supportapp:UpdateSlackChannelConfiguration`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support-app.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `supportapp:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
