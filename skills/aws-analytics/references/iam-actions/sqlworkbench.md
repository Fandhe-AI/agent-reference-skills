---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqlworkbench.html
---

# AWS SQL Workbench IAM actions, resources and condition keys (`sqlworkbench`)

## Signature / Usage

Use `sqlworkbench:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sqlworkbench` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sqlworkbench:AssociateConnectionWithChart` | Grants permission to associate connection to a chart | Write | chart\*, connection\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:AssociateConnectionWithTab` | Grants permission to associate connection to a tab | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:AssociateNotebookWithTab` | Grants permission to associate notebook to a tab | Write | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:AssociateQueryWithTab` | Grants permission to associate query to a tab | Write | query\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:BatchDeleteFolder` | Grants permission to delete folders on your account | Write | not listed | not listed |
| `sqlworkbench:BatchGetNotebookCell` | Grants permission to get notebook cells content on your account | Read | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:CreateAccount` | Grants permission to create SQLWorkbench account | Write | not listed | not listed |
| `sqlworkbench:CreateChart` | Grants permission to create new saved chart on your account | Write | chart\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateConnection` | Grants permission to create a new connection on your account | Write | connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateFolder` | Grants permission to create folder on your account | Write | not listed | not listed |
| `sqlworkbench:CreateNotebook` | Grants permission to create a new notebook on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateNotebookCell` | Grants permission to create a notebook cell on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateNotebookFromVersion` | Grants permission to create a new notebook from a notebook version on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateNotebookVersion` | Grants permission to create a notebook version on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:CreateSavedQuery` | Grants permission to create a new saved query on your account | Write | query\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:DeleteChart` | Grants permission to remove charts on your account | Write | chart\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteConnection` | Grants permission to remove connections on your account | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteNotebook` | Grants permission to remove notebooks on your account | Write | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteNotebookCell` | Grants permission to remove notebooks cells on your account | Write | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteNotebookVersion` | Grants permission to remove notebooks cells on your account | Write | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteQCustomContext` | Grants permission to delete account-wide custom context | Write | not listed | not listed |
| `sqlworkbench:DeleteSavedQuery` | Grants permission to remove saved queries on your account | Write | query\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DeleteSqlGenerationContext` | Grants permission to delete sql generation context | Write | not listed | not listed |
| `sqlworkbench:DeleteTab` | Grants permission to remove a tab on your account | Write | not listed | not listed |
| `sqlworkbench:DriverExecute` | Grants permission to execute a query in your redshift cluster | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:DuplicateNotebook` | Grants permission to create a new notebook by duplicating an existing one on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:ExportNotebook` | Grants permission to export a notebook on your account | Read | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GenerateSession` | Grants permission to generate a new session on your account | Write | not listed | not listed |
| `sqlworkbench:GetAccountInfo` | Grants permission to get account info | Read | not listed | not listed |
| `sqlworkbench:GetAccountSettings` | Grants permission to get account settings | Read | not listed | not listed |
| `sqlworkbench:GetAutocompletionMetadata` | Grants permission to get database structure metadata for auto-completion | Read | not listed | not listed |
| `sqlworkbench:GetAutocompletionResource` | Grants permission to get database structure information for auto-completion | Read | not listed | not listed |
| `sqlworkbench:GetChart` | Grants permission to get charts on your account | Read | chart\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GetConnection` | Grants permission to get connections on your account | Read | connection\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GetNotebook` | Grants permission to get notebook metadata on your account | Read | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GetNotebookVersion` | Grants permission to get the content of a notebook version on your account | Read | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GetQCustomContext` | Grants permission to get account-wide custom context | Read | not listed | not listed |
| `sqlworkbench:GetQSqlPromptQuotas` | Grants permission to get Q generative SQL maximum prompt quotas | Read | not listed | not listed |
| `sqlworkbench:GetQSqlRecommendations` | Grants permission to get text to SQL recommendations | Read | not listed | not listed |
| `sqlworkbench:GetQueryExecutionHistory` | Grants permission to get the query execution history on your account | Read | not listed | not listed |
| `sqlworkbench:GetSavedQuery` | Grants permission to get saved query on your account | Read | query\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:GetSchemaInference` | Grants permission to get the columns and data types inferred from a file | Read | not listed | not listed |
| `sqlworkbench:GetSqlGenerationContext` | Grants permission to get sql generation context | Read | not listed | not listed |
| `sqlworkbench:GetSqlRecommendations` | Grants permission to get text to SQL recommendations | Read | not listed | not listed |
| `sqlworkbench:GetUserInfo` | Grants permission to get user info | Read | not listed | not listed |
| `sqlworkbench:GetUserWorkspaceSettings` | Grants permission to get workspace settings on your account | Read | not listed | not listed |
| `sqlworkbench:ImportNotebook` | Grants permission to import a notebook on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:ListConnections` | Grants permission to list the connections on your account | List | not listed | not listed |
| `sqlworkbench:ListDatabases` | Grants permission to list databases of your redshift cluster | List | not listed | not listed |
| `sqlworkbench:ListFiles` | Grants permission to list files and folders | List | not listed | not listed |
| `sqlworkbench:ListNotebookVersions` | Grants permission to get notebook versions metadata on your account | List | notebook\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:ListNotebooks` | Grants permission to list the notebooks on your account | List | not listed | not listed |
| `sqlworkbench:ListQueryExecutionHistory` | Grants permission to list the query execution history on your account | List | not listed | not listed |
| `sqlworkbench:ListRedshiftClusters` | Grants permission to list redshift clusters on your account | List | not listed | not listed |
| `sqlworkbench:ListSampleDatabases` | Grants permission to list sample databases | Read | not listed | not listed |
| `sqlworkbench:ListSavedQueryVersions` | Grants permission to list versions of saved query on your account | List | query\* | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:ListTabs` | Grants permission to list tabs on your account | List | not listed | not listed |
| `sqlworkbench:ListTaggedResources` | Grants permission to list tagged resources | Read | not listed | not listed |
| `sqlworkbench:ListTagsForResource` | Grants permission to list the tags of an sqlworkbench resource | Read | chart, connection, notebook, query | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:PassAccountSettings` | Grants permission to provide account settings with the request | Write | not listed | not listed |
| `sqlworkbench:PutQCustomContext` | Grants permission to update account-wide custom context | Write | not listed | not listed |
| `sqlworkbench:PutSqlGenerationContext` | Grants permission to update sql generation context | Write | not listed | not listed |
| `sqlworkbench:PutTab` | Grants permission to create or update a tab on your account | Write | not listed | not listed |
| `sqlworkbench:PutUserWorkspaceSettings` | Grants permission to update workspace settings on your account | Write | not listed | not listed |
| `sqlworkbench:RestoreNotebookVersion` | Grants permission to restore a notebook on your account to a version | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:TagResource` | Grants permission to tag an sqlworkbench resource | Tagging, Write | chart, connection, notebook, query | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UntagResource` | Grants permission to untag an sqlworkbench resource | Tagging, Write | chart, connection, notebook, query | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateAccountConnectionSettings` | Grants permission to update account-wide connection settings | Write | not listed | not listed |
| `sqlworkbench:UpdateAccountExportSettings` | Grants permission to update account-wide export settings | Write | not listed | not listed |
| `sqlworkbench:UpdateAccountGeneralSettings` | Grants permission to update account-wide general settings | Write | not listed | not listed |
| `sqlworkbench:UpdateAccountQSqlSettings` | Grants permission to update account-wide text to SQL settings | Write | not listed | not listed |
| `sqlworkbench:UpdateChart` | Grants permission to update a chart on your account | Write | chart\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateConnection` | Grants permission to update a connection on your account | Write | connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateFileFolder` | Grants permission to move files on your account | Write | chart, query | `aws:ResourceTag/${TagKey}` |
| `sqlworkbench:UpdateFolder` | Grants permission to update a folder's name and details on your account | Write | not listed | not listed |
| `sqlworkbench:UpdateNotebook` | Grants permission to update a notebook metadata on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateNotebookCellContent` | Grants permission to update a notebook cell content on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateNotebookCellLayout` | Grants permission to update a notebook cell layout on your account | Write | notebook\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sqlworkbench:UpdateSavedQuery` | Grants permission to update a saved query on your account | Write | query\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `chart` | `arn:${Partition}:sqlworkbench:${Region}:${Account}:chart/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `connection` | `arn:${Partition}:sqlworkbench:${Region}:${Account}:connection/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `notebook` | `arn:${Partition}:sqlworkbench:${Region}:${Account}:notebook/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `query` | `arn:${Partition}:sqlworkbench:${Region}:${Account}:query/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags that are associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sqlworkbench.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon Redshift Management Guide, the Amazon Redshift Database Developer Guide, the Amazon Redshift Getting Started Guide, the Amazon Redshift Data API Reference, the Amazon Redshift Serverless API Reference and the Amazon Redshift API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `sqlworkbench:`. The Amazon Q Developer User Guide, the guide of another service, has an example that names `sqlworkbench:`: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/security_iam_manage-access-with-policies.html (not copied here).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
