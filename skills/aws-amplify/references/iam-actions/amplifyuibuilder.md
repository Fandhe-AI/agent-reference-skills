---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifyuibuilder.html
---

# AWS Amplify UI Builder IAM actions, resources and condition keys (`amplifyuibuilder`)

## Signature / Usage

Use `amplifyuibuilder:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `amplifyuibuilder` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `amplifyuibuilder:CreateComponent` | Grants permission to create a component | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `amplifyuibuilder:CreateForm` | Grants permission to create a form | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `amplifyuibuilder:CreateTheme` | Grants permission to create a theme | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `amplifyuibuilder:DeleteComponent` | Grants permission to delete a component | Write | ComponentResource\* | `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:DeleteForm` | Grants permission to delete a form | Write | FormResource\* | `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:DeleteTheme` | Grants permission to delete a theme | Write | ThemeResource\* | `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:ExchangeCodeForToken` | Grants permission to exchange a code for a token | Write | not listed | not listed |
| `amplifyuibuilder:ExportComponents` | Grants permission to export components | Read | not listed | not listed |
| `amplifyuibuilder:ExportForms` | Grants permission to export forms | Read | not listed | not listed |
| `amplifyuibuilder:ExportThemes` | Grants permission to export themes | Read | not listed | not listed |
| `amplifyuibuilder:GetCodegenJob` | Grants permission to get an existing codegen job | Read | CodegenJobResource\* | `amplifyuibuilder:CodegenJobResourceAppId`, `amplifyuibuilder:CodegenJobResourceEnvironmentName`, `amplifyuibuilder:CodegenJobResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:GetComponent` | Grants permission to get an existing component | Read | ComponentResource\* | `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:GetForm` | Grants permission to get an existing form | Read | FormResource\* | `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:GetMetadata` | Grants permission to get an existing metadata | Read | not listed | not listed |
| `amplifyuibuilder:GetTheme` | Grants permission to get an existing theme | Read | ThemeResource\* | `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:ListCodegenJobs` | Grants permission to list codegen jobs | List | not listed | not listed |
| `amplifyuibuilder:ListComponents` | Grants permission to list components | List | not listed | not listed |
| `amplifyuibuilder:ListForms` | Grants permission to list forms | List | not listed | not listed |
| `amplifyuibuilder:ListTagsForResource` | Grants permission to list tags for a specified Amazon Resource Name (ARN) | List | CodegenJobResource, ComponentResource, FormResource, ThemeResource | `amplifyuibuilder:CodegenJobResourceAppId`, `amplifyuibuilder:CodegenJobResourceEnvironmentName`, `amplifyuibuilder:CodegenJobResourceId`, `aws:ResourceTag/${TagKey}`, `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId` |
| `amplifyuibuilder:ListThemes` | Grants permission to list themes | List | not listed | not listed |
| `amplifyuibuilder:PutMetadataFlag` | Grants permission to put an existing metadata | Write | not listed | not listed |
| `amplifyuibuilder:RefreshToken` | Grants permission to refresh an access token | Write | not listed | not listed |
| `amplifyuibuilder:ResetMetadataFlag` | Grants permission to reset an existing metadata | Write | not listed | not listed |
| `amplifyuibuilder:StartCodegenJob` | Grants permission to start a codegen job | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `amplifyuibuilder:TagResource` | Grants permission to tag the resource with a tag key and value | Tagging, Write | CodegenJobResource, ComponentResource, FormResource, ThemeResource | `amplifyuibuilder:CodegenJobResourceAppId`, `amplifyuibuilder:CodegenJobResourceEnvironmentName`, `amplifyuibuilder:CodegenJobResourceId`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId` |
| `amplifyuibuilder:UntagResource` | Grants permission to untag a resource with a specified Amazon Resource Name (ARN) | Tagging, Write | CodegenJobResource, ComponentResource, FormResource, ThemeResource | `amplifyuibuilder:CodegenJobResourceAppId`, `amplifyuibuilder:CodegenJobResourceEnvironmentName`, `amplifyuibuilder:CodegenJobResourceId`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId` |
| `amplifyuibuilder:UpdateComponent` | Grants permission to update a component | Write | ComponentResource\* | `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:UpdateForm` | Grants permission to update a form | Write | FormResource\* | `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `aws:ResourceTag/${TagKey}` |
| `amplifyuibuilder:UpdateTheme` | Grants permission to update a theme | Write | ThemeResource\* | `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId`, `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `CodegenJobResource` | `arn:${Partition}:amplifyuibuilder:${Region}:${Account}:app/${AppId}/environment/${EnvironmentName}/codegen-jobs/${Id}` | `amplifyuibuilder:CodegenJobResourceAppId`, `amplifyuibuilder:CodegenJobResourceEnvironmentName`, `amplifyuibuilder:CodegenJobResourceId`, `aws:ResourceTag/${TagKey}` |
| `ComponentResource` | `arn:${Partition}:amplifyuibuilder:${Region}:${Account}:app/${AppId}/environment/${EnvironmentName}/components/${Id}` | `amplifyuibuilder:ComponentResourceAppId`, `amplifyuibuilder:ComponentResourceEnvironmentName`, `amplifyuibuilder:ComponentResourceId`, `aws:ResourceTag/${TagKey}` |
| `FormResource` | `arn:${Partition}:amplifyuibuilder:${Region}:${Account}:app/${AppId}/environment/${EnvironmentName}/forms/${Id}` | `amplifyuibuilder:FormResourceAppId`, `amplifyuibuilder:FormResourceEnvironmentName`, `amplifyuibuilder:FormResourceId`, `aws:ResourceTag/${TagKey}` |
| `ThemeResource` | `arn:${Partition}:amplifyuibuilder:${Region}:${Account}:app/${AppId}/environment/${EnvironmentName}/themes/${Id}` | `amplifyuibuilder:ThemeResourceAppId`, `amplifyuibuilder:ThemeResourceEnvironmentName`, `amplifyuibuilder:ThemeResourceId`, `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `amplifyuibuilder:CodegenJobResourceAppId` | Filters access by the app ID | String |
| `amplifyuibuilder:CodegenJobResourceEnvironmentName` | Filters access by the backend environment name | String |
| `amplifyuibuilder:CodegenJobResourceId` | Filters access by the codegen job ID | String |
| `amplifyuibuilder:ComponentResourceAppId` | Filters access by the app ID | String |
| `amplifyuibuilder:ComponentResourceEnvironmentName` | Filters access by the backend environment name | String |
| `amplifyuibuilder:ComponentResourceId` | Filters access by the component ID | String |
| `amplifyuibuilder:FormResourceAppId` | Filters access by the app ID | String |
| `amplifyuibuilder:FormResourceEnvironmentName` | Filters access by the backend environment name | String |
| `amplifyuibuilder:FormResourceId` | Filters access by the form ID | String |
| `amplifyuibuilder:ThemeResourceAppId` | Filters access by the app ID | String |
| `amplifyuibuilder:ThemeResourceEnvironmentName` | Filters access by the backend environment name | String |
| `amplifyuibuilder:ThemeResourceId` | Filters access by the theme ID | String |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateComponent` | not listed | `amplifyuibuilder:CreateComponent`, `amplifyuibuilder:TagResource` |
| `CreateForm` | not listed | `amplifyuibuilder:CreateForm`, `amplifyuibuilder:TagResource` |
| `CreateTheme` | not listed | `amplifyuibuilder:CreateTheme`, `amplifyuibuilder:TagResource` |
| `DeleteComponent` | not listed | `amplifyuibuilder:DeleteComponent` |
| `DeleteForm` | not listed | `amplifyuibuilder:DeleteForm` |
| `DeleteTheme` | not listed | `amplifyuibuilder:DeleteTheme` |
| `ExchangeCodeForToken` | not listed | `amplifyuibuilder:ExchangeCodeForToken` |
| `ExportComponents` | not listed | `amplifyuibuilder:ExportComponents` |
| `ExportForms` | not listed | `amplifyuibuilder:ExportForms` |
| `ExportThemes` | not listed | `amplifyuibuilder:ExportThemes` |
| `GetCodegenJob` | not listed | `amplifyuibuilder:GetCodegenJob` |
| `GetComponent` | not listed | `amplifyuibuilder:GetComponent` |
| `GetForm` | not listed | `amplifyuibuilder:GetForm` |
| `GetMetadata` | not listed | `amplifyuibuilder:GetMetadata` |
| `GetTheme` | not listed | `amplifyuibuilder:GetTheme` |
| `ListCodegenJobs` | not listed | `amplifyuibuilder:ListCodegenJobs` |
| `ListComponents` | not listed | `amplifyuibuilder:ListComponents` |
| `ListForms` | not listed | `amplifyuibuilder:ListForms` |
| `ListTagsForResource` | not listed | `amplifyuibuilder:ListTagsForResource` |
| `ListThemes` | not listed | `amplifyuibuilder:ListThemes` |
| `PutMetadataFlag` | not listed | `amplifyuibuilder:PutMetadataFlag` |
| `RefreshToken` | not listed | `amplifyuibuilder:RefreshToken` |
| `StartCodegenJob` | not listed | `amplifyuibuilder:StartCodegenJob` |
| `TagResource` | not listed | `amplifyuibuilder:TagResource` |
| `UntagResource` | not listed | `amplifyuibuilder:UntagResource` |
| `UpdateComponent` | not listed | `amplifyuibuilder:UpdateComponent` |
| `UpdateForm` | not listed | `amplifyuibuilder:UpdateForm` |
| `UpdateTheme` | not listed | `amplifyuibuilder:UpdateTheme` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifyuibuilder.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Amplify User Guide, the AWS Amplify Hosting User Guide and the AWS Amplify UI Builder API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `amplifyuibuilder:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
