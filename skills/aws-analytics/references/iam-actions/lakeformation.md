---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html
---

# AWS Lake Formation IAM actions, resources and condition keys (`lakeformation`)

## Signature / Usage

Use `lakeformation:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `lakeformation` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/lake-formation/latest/dg/access-control-underlying-data.html (lines 79-88 of its Markdown twin https://docs.aws.amazon.com/lake-formation/latest/dg/access-control-underlying-data.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lakeformation:GetDataAccess",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `lakeformation:AddLFTagsToResource` | Grants permission to attach Lake Formation tags to catalog resources | Tagging, Write | not listed | not listed |
| `lakeformation:AnalyzeAccess` | Grants permission to analyze a principal's effective Lake Formation permissions on a resource | Read | not listed | not listed |
| `lakeformation:AttachRLSPolicy` | Grants permission to attach a Lake Formation row-level security policy to a resource for one or more principals | Permissions management, Write | not listed | not listed |
| `lakeformation:BatchGrantPermissions` | Grants permission to data lake permissions to one or more principals in a batch | Permissions management, Write | not listed | not listed |
| `lakeformation:BatchRevokePermissions` | Grants permission to revoke data lake permissions from one or more principals in a batch | Permissions management, Write | not listed | not listed |
| `lakeformation:CancelTransaction` | Grants permission to cancel the given transaction | Write | not listed | not listed |
| `lakeformation:CommitTransaction` | Grants permission to commit the given transaction | Write | not listed | not listed |
| `lakeformation:CreateDataCellsFilter` | Grants permission to create a Lake Formation data cell filter | Write | not listed | not listed |
| `lakeformation:CreateLFTag` | Grants permission to create a Lake Formation tag | Write | not listed | not listed |
| `lakeformation:CreateLFTagExpression` | Grants permission to create a Lake Formation tag expression | Write | not listed | not listed |
| `lakeformation:CreateLakeFormationIdentityCenterConfiguration` | Grants permission to create an IAM Identity Center connection with Lake Formation to allow IAM Identity Center users and groups to access Data Catalog resources | Write | not listed | not listed |
| `lakeformation:CreateLakeFormationOptIn` | Grants permission to enforce Lake Formation permissions for the given databases, tables, and principals | Write | not listed | not listed |
| `lakeformation:CreateRLSPolicy` | Grants permission to create a Lake Formation row-level security policy | Write | not listed | not listed |
| `lakeformation:DeleteDataCellsFilter` | Grants permission to delete a Lake Formation data cell filter | Write | not listed | not listed |
| `lakeformation:DeleteLFTag` | Grants permission to delete a Lake Formation tag | Write | not listed | not listed |
| `lakeformation:DeleteLFTagExpression` | Grants permission to delete a Lake Formation expression | Write | not listed | not listed |
| `lakeformation:DeleteLakeFormationIdentityCenterConfiguration` | Grants permission to delete an IAM Identity Center connection with Lake Formation | Write | not listed | not listed |
| `lakeformation:DeleteLakeFormationOptIn` | Grants permission to remove the Lake Formation permissions enforcement of the given databases, tables, and principals | Write | not listed | not listed |
| `lakeformation:DeleteObjectsOnCancel` | Grants permission to delete the specified objects if the transaction is canceled | Write | not listed | not listed |
| `lakeformation:DeleteRLSPolicy` | Grants permission to delete a Lake Formation row-level security policy | Write | not listed | not listed |
| `lakeformation:DeregisterResource` | Grants permission to deregister a registered location | Write | not listed | not listed |
| `lakeformation:DescribeLakeFormationIdentityCenterConfiguration` | Grants permission to describe the IAM Identity Center connection with Lake Formation | Read | not listed | not listed |
| `lakeformation:DescribeResource` | Grants permission to describe a registered location | Read | not listed | not listed |
| `lakeformation:DescribeTransaction` | Grants permission to get status of the given transaction | Read | not listed | not listed |
| `lakeformation:DetachRLSPolicy` | Grants permission to detach a Lake Formation row-level security policy from a resource for one or more principals | Permissions management, Write | not listed | not listed |
| `lakeformation:ExtendTransaction` | Grants permission to extend the timeout of the given transaction | Write | not listed | not listed |
| `lakeformation:GetDataAccess` | Grants permission to virtual data lake access | Write | not listed | `lakeformation:EnabledOnlyForMetaDataAccess` |
| `lakeformation:GetDataCellsFilter` | Grants permission to retrieve a Lake Formation data cell filter | Read | not listed | not listed |
| `lakeformation:GetDataLakePrincipal` | Grants permission to retrieve the identity of the invoking principal | Read | not listed | not listed |
| `lakeformation:GetDataLakeSettings` | Grants permission to retrieve data lake settings such as the list of data lake administrators and database and table default permissions | Read | not listed | not listed |
| `lakeformation:GetEffectivePermissionsForPath` | Grants permission to retrieve permissions attached to resources in the given path | Read | not listed | not listed |
| `lakeformation:GetLFTag` | Grants permission to retrieve a Lake Formation tag | Read | not listed | not listed |
| `lakeformation:GetLFTagExpression` | Grants permission to retrieve a Lake Formation tag expression | Read | not listed | not listed |
| `lakeformation:GetQueryState` | Grants permission to retrieve the state of the given query | Read | not listed | not listed |
| `lakeformation:GetQueryStatistics` | Grants permission to retrieve the statistics for the given query | Read | not listed | not listed |
| `lakeformation:GetRLSPolicy` | Grants permission to retrieve a Lake Formation row-level security policy | Read | not listed | not listed |
| `lakeformation:GetResourceLFTags` | Grants permission to retrieve lakeformation tags on a catalog resource | Read | not listed | not listed |
| `lakeformation:GetTableObjects` | Grants permission to retrieve objects from a table | Read | not listed | not listed |
| `lakeformation:GetTemporaryGlueFunctionCredentials` | Grants permission to get temporary credentials to download the artifacts of a Glue user-defined function through Lake Formation | Read | not listed | not listed |
| `lakeformation:GetTemporaryGluePartitionCredentials` | Grants permission to get temporary credentials to access Glue partition data through Lake Formation | Read | not listed | not listed |
| `lakeformation:GetTemporaryGlueTableCredentials` | Grants permission to get temporary credentials to access Glue table data through Lake Formation | Read | not listed | not listed |
| `lakeformation:GetWorkUnitResults` | Grants permission to retrieve the results for the given work units | Read | not listed | not listed |
| `lakeformation:GetWorkUnits` | Grants permission to retrieve the work units for the given query | Read | not listed | not listed |
| `lakeformation:GrantPermissions` | Grants permission to data lake permissions to a principal | Permissions management, Write | not listed | not listed |
| `lakeformation:ListDataCellsFilter` | Grants permission to list cell filters | List | not listed | not listed |
| `lakeformation:ListLFTagExpressions` | Grants permission to list Lake Foramtion tag expressions | Read | not listed | not listed |
| `lakeformation:ListLFTags` | Grants permission to list Lake Formation tags | Read | not listed | not listed |
| `lakeformation:ListLakeFormationOptIns` | Grants permission to retrieve the current list of resources and principals that are opt in to enforce Lake Formation permissions | List | not listed | not listed |
| `lakeformation:ListPermissions` | Grants permission to list permissions filtered by principal or resource | List | not listed | not listed |
| `lakeformation:ListRLSPolicies` | Grants permission to list Lake Formation row-level security policies | List | not listed | not listed |
| `lakeformation:ListRLSPolicyAttachments` | Grants permission to list the resource and principal attachments of Lake Formation row-level security policies | List | not listed | not listed |
| `lakeformation:ListResources` | Grants permission to List registered locations | List | not listed | not listed |
| `lakeformation:ListTableStorageOptimizers` | Grants permission to list all the storage optimizers for the Governed table | List | not listed | not listed |
| `lakeformation:ListTransactions` | Grants permission to list all transactions in the system | List | not listed | not listed |
| `lakeformation:PutDataLakeSettings` | Grants permission to overwrite data lake settings such as the list of data lake administrators and database and table default permissions | Permissions management, Write | not listed | not listed |
| `lakeformation:RegisterResource` | Grants permission to register a new location to be managed by Lake Formation | Write | not listed | not listed |
| `lakeformation:RegisterResourceWithPrivilegedAccess` | Grants permission to register a new location to be managed by Lake Formation, with privileged access | Write | not listed | not listed |
| `lakeformation:RemoveLFTagsFromResource` | Grants permission to remove lakeformation tags from catalog resources | Tagging, Write | not listed | not listed |
| `lakeformation:RevokePermissions` | Grants permission to revoke data lake permissions from a principal | Permissions management, Write | not listed | not listed |
| `lakeformation:SearchDatabasesByLFTags` | Grants permission to list catalog databases with Lake Formation tags | Read | not listed | not listed |
| `lakeformation:SearchTablesByLFTags` | Grants permission to list catalog tables with Lake Formation tags | Read | not listed | not listed |
| `lakeformation:StartQueryPlanning` | Grants permission to initiate the planning of the given query | Write | not listed | not listed |
| `lakeformation:StartTransaction` | Grants permission to start a new transaction | Write | not listed | not listed |
| `lakeformation:UpdateDataCellsFilter` | Grants permission to update a Lake Formation data cell filter | Write | not listed | not listed |
| `lakeformation:UpdateLFTag` | Grants permission to update a Lake Formation tag | Write | not listed | not listed |
| `lakeformation:UpdateLFTagExpression` | Grants permission to update a Lake Formation expression | Write | not listed | not listed |
| `lakeformation:UpdateLakeFormationIdentityCenterConfiguration` | Grants permission to update the IAM Identity Center connection parameters | Write | not listed | not listed |
| `lakeformation:UpdateRLSPolicy` | Grants permission to update the filter expression of a Lake Formation row-level security policy | Write | not listed | not listed |
| `lakeformation:UpdateResource` | Grants permission to update a registered location | Write | not listed | not listed |
| `lakeformation:UpdateTableObjects` | Grants permission to add or delete the specified objects to or from a table | Write | not listed | not listed |
| `lakeformation:UpdateTableStorageOptimizer` | Grants permission to update the configuration of the storage optimizer for the Governed table | Write | not listed | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `lakeformation:EnabledOnlyForMetaDataAccess` | Filters access by the presence of the key configured for role's identity-based policy | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AnalyzeAccess` | not listed | `lakeformation:AnalyzeAccess` |
| `AttachRLSPolicy` | not listed | `lakeformation:AttachRLSPolicy` |
| `BatchGrantPermissions` | not listed | `lakeformation:BatchGrantPermissions` |
| `BatchRevokePermissions` | not listed | `lakeformation:BatchRevokePermissions` |
| `CreateDataCellsFilter` | not listed | `lakeformation:CreateDataCellsFilter` |
| `CreateLFTagExpression` | not listed | `lakeformation:CreateLFTagExpression` |
| `CreateLakeFormationIdentityCenterConfiguration` | not listed | `lakeformation:CreateLakeFormationIdentityCenterConfiguration` |
| `CreateLakeFormationOptIn` | not listed | `lakeformation:CreateLakeFormationOptIn` |
| `CreateRLSPolicy` | not listed | `lakeformation:CreateRLSPolicy` |
| `DeleteDataCellsFilter` | not listed | `lakeformation:DeleteDataCellsFilter` |
| `DeleteLFTagExpression` | not listed | `lakeformation:DeleteLFTagExpression` |
| `DeleteLakeFormationIdentityCenterConfiguration` | not listed | `lakeformation:DeleteLakeFormationIdentityCenterConfiguration` |
| `DeleteLakeFormationOptIn` | not listed | `lakeformation:DeleteLakeFormationOptIn` |
| `DeleteRLSPolicy` | not listed | `lakeformation:DeleteRLSPolicy` |
| `DescribeLakeFormationIdentityCenterConfiguration` | not listed | `lakeformation:DescribeLakeFormationIdentityCenterConfiguration` |
| `DetachRLSPolicy` | not listed | `lakeformation:DetachRLSPolicy` |
| `GetDataCellsFilter` | not listed | `lakeformation:GetDataCellsFilter` |
| `GetDataLakePrincipal` | not listed | `lakeformation:GetDataLakePrincipal` |
| `GetDataLakeSettings` | not listed | `lakeformation:GetDataLakeSettings` |
| `GetEffectivePermissionsForPath` | not listed | `lakeformation:GetEffectivePermissionsForPath` |
| `GetGlueFunctionSessionContext` | not listed | `lakeformation:GetDataAccess` |
| `GetLFTagExpression` | not listed | `lakeformation:GetLFTagExpression` |
| `GetQueryState` | not listed | `lakeformation:GetQueryState` |
| `GetQueryStatistics` | not listed | `lakeformation:GetQueryStatistics` |
| `GetRLSPolicy` | not listed | `lakeformation:GetRLSPolicy` |
| `GetTemporaryDataLocationCredentials` | not listed | `lakeformation:GetDataAccess` |
| `GetTemporaryGlueFunctionCredentials` | not listed | `lakeformation:GetDataAccess`, `lakeformation:GetTemporaryGlueFunctionCredentials` |
| `GetWorkUnitResults` | not listed | `lakeformation:GetWorkUnitResults` |
| `GetWorkUnits` | not listed | `lakeformation:GetWorkUnits` |
| `ListDataCellsFilter` | not listed | `lakeformation:ListDataCellsFilter` |
| `ListLFTagExpressions` | not listed | `lakeformation:ListLFTagExpressions` |
| `ListLakeFormationOptIns` | not listed | `lakeformation:ListLakeFormationOptIns` |
| `ListPermissions` | not listed | `lakeformation:ListPermissions` |
| `ListRLSPolicies` | not listed | `lakeformation:ListRLSPolicies` |
| `ListRLSPolicyAttachments` | not listed | `lakeformation:ListRLSPolicyAttachments` |
| `PutDataLakeSettings` | not listed | `lakeformation:PutDataLakeSettings` |
| `StartQueryPlanning` | not listed | `lakeformation:StartQueryPlanning` |
| `UpdateDataCellsFilter` | not listed | `lakeformation:UpdateDataCellsFilter` |
| `UpdateLFTagExpression` | not listed | `lakeformation:UpdateLFTagExpression` |
| `UpdateLakeFormationIdentityCenterConfiguration` | not listed | `lakeformation:UpdateLakeFormationIdentityCenterConfiguration` |
| `UpdateRLSPolicy` | not listed | `lakeformation:UpdateRLSPolicy` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/lake-formation/latest/dg/access-control-underlying-data.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/lake-formation/latest/dg/access-control-underlying-data.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 41 entries for this prefix (the rows of "API operations and the actions they authorize"). For 29 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
