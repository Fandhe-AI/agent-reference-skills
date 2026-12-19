---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html
---

# AWS Systems Manager Quick Setup IAM actions, resources and condition keys (`ssm-quicksetup`)

## Signature / Usage

Use `ssm-quicksetup:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm-quicksetup` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssm-quicksetup:CreateConfigurationManager` | Grants permission to create a Quick Setup configuration manager resource | Write | configuration-manager\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-quicksetup:DeleteConfigurationManager` | Grants permission to delete a configuration manager | Write | configuration-manager\* | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:GetConfiguration` | Grants permission to get Quick Setup configuration | Read | configuration-manager | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:GetConfigurationManager` | Grants permission to get a configuration manager | Read | configuration-manager\* | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:GetServiceSettings` | Grants permission to get settings configured for Quick Setup in the requesting AWS account and AWS Region | Read | not listed | not listed |
| `ssm-quicksetup:ListConfigurationManagers` | Grants permission to list Quick Setup configuration managers | List | not listed | not listed |
| `ssm-quicksetup:ListConfigurations` | Grants permission to list Quick Setup configurations | List | configuration-manager | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:ListQuickSetupTypes` | Grants permission to list the available Quick Setup types | Read | not listed | not listed |
| `ssm-quicksetup:ListTagsForResource` | Grants permission to list tags assigned to the resource | Read | configuration-manager\* | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:TagResource` | Grants permission to Assign key-value pairs of metadata to AWS resources | Tagging, Write | configuration-manager\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-quicksetup:UntagResource` | Grants permission to remove tags from the specified resource | Tagging, Write | configuration-manager\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-quicksetup:UpdateConfigurationDefinition` | Grants permission to update a Quick Setup configuration definition | Write | configuration-manager\* | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:UpdateConfigurationManager` | Grants permission to update a Quick Setup configuration manager | Write | configuration-manager\* | `aws:ResourceTag/${TagKey}` |
| `ssm-quicksetup:UpdateServiceSettings` | Grants permission to update settings configured for Quick Setup | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `configuration-manager` | `arn:${Partition}:ssm-quicksetup:${Region}:${Account}:configuration-manager/${ConfigurationManagerId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConfigurationManager` | not listed | `ssm-quicksetup:CreateConfigurationManager`, `ssm-quicksetup:TagResource`, `iam:PassRole` |
| `DeleteConfigurationManager` | not listed | `ssm-quicksetup:DeleteConfigurationManager`, `iam:PassRole` |
| `GetConfiguration` | not listed | `ssm-quicksetup:GetConfiguration` |
| `GetConfigurationManager` | not listed | `ssm-quicksetup:GetConfigurationManager` |
| `GetServiceSettings` | not listed | `ssm-quicksetup:GetServiceSettings` |
| `ListConfigurationManagers` | not listed | `ssm-quicksetup:ListConfigurationManagers` |
| `ListConfigurations` | not listed | `ssm-quicksetup:ListConfigurations` |
| `ListQuickSetupTypes` | not listed | `ssm-quicksetup:ListQuickSetupTypes` |
| `ListTagsForResource` | not listed | `ssm-quicksetup:ListTagsForResource` |
| `TagResource` | not listed | `ssm-quicksetup:TagResource`, `iam:PassRole` |
| `UntagResource` | not listed | `ssm-quicksetup:UntagResource`, `iam:PassRole` |
| `UpdateConfigurationDefinition` | not listed | `ssm-quicksetup:UpdateConfigurationDefinition`, `iam:PassRole` |
| `UpdateConfigurationManager` | not listed | `ssm-quicksetup:UpdateConfigurationManager` |
| `UpdateServiceSettings` | not listed | `ssm-quicksetup:UpdateServiceSettings`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-quicksetup.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `ssm-quicksetup:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
