---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json
---

# AWS Lake Formation data types (lakeformation)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lakeformation`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json#L1613-L1619 (shape `AllRowsWildcard`, lines 1613-1619 of the model file, verbatim):

```json
    "com.amazonaws.lakeformation#AllRowsWildcard": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>A structure that you pass to indicate you want all rows in a filter. </p>"
      }
    },
```

## Options / Props

### AccessContribution

- Kind: structure
- A permission that contributed to a principal's access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal that the permission was granted to. |
| `Resource` | [Resource](shapes-1.md#resource) | no |  | The resource that the permission was granted on. |
| `Actions` | list<[Permission](shapes-1.md#permission)> | no |  | The permissions that contributed to the principal's access. |
| `IssuingSource` | string | no |  | How the permission applies to the principal, for example `Explicitly Granted` or `Data Lake Administrator`. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | The condition of the permission. |

### AccessDecision

- Kind: structure
- A principal's effective access on a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal. |
| `AuthorizedActions` | list<[Permission](shapes-1.md#permission)> | no |  | The actions the principal is authorized to perform on the resource. |
| `SelectActionDetails` | [SelectActionDetails](shapes-1.md#selectactiondetails) | no |  | Details about the principal's `SELECT` access on the table. |
| `ContributingGrants` | list<[AccessContribution](shapes-1.md#accesscontribution)> | no |  | The permissions that contributed to the principal's access. |
| `ContributingRLSPolicies` | list<[RLSContribution](shapes-1.md#rlscontribution)> | no |  | The row-level security policies that filter the principal's rows. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access to a resource was denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### AddObjectInput

- Kind: structure
- A new object to add to the governed table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uri` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location of the object. |
| `ETag` | string | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The Amazon S3 ETag of the object. Returned by `GetTableObjects` for validation and used to identify changes to the underlying data. |
| `Size` | long | yes | model default `0` | The size of the Amazon S3 object in bytes. |
| `PartitionValues` | list<string> | no | length 1..100 | A list of partition values for the object. A value must be specified for each partition key associated with the table.<br>The supported data types are integer, long, date(yyyy-MM-dd), timestamp(yyyy-MM-dd HH:mm:ssXXX or yyyy-MM-dd HH:mm:ss"), string and decimal. |

### AllRowsWildcard

- Kind: structure
- A structure that you pass to indicate you want all rows in a filter.

(no members)

### AlreadyExistsException

- Kind: structure (error, client)
- A resource to be created or added already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### AnyResource

- Kind: structure
- Represents all resources of the specified type in a Data Catalog, including resources that are created after the grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog. By default, it's your account ID. |
| `ResourceType` | [AnyResourceSupportedTypes](shapes-1.md#anyresourcesupportedtypes) | yes |  | The type of resource that the grant covers. The only supported value is `TABLE`. |

### AnyResourceSupportedTypes

- Kind: enum

| Value | Description |
|---|---|
| `TABLE` |  |
| `ALL` |  |

### ApplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AuditContext

- Kind: structure
- A structure used to include auditing information on the privileged API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalAuditContext` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The filter engine can populate the 'AdditionalAuditContext' information with the request ID for you to track. This information will be displayed in CloudTrail log in your account. |

### BatchPermissionsFailureEntry

- Kind: structure
- A list of failures when performing a batch grant or batch revoke operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestEntry` | [BatchPermissionsRequestEntry](shapes-1.md#batchpermissionsrequestentry) | no |  | An identifier for an entry of the batch request. |
| `Error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | An error message that applies to the failure of the entry. |

### BatchPermissionsRequestEntry

- Kind: structure
- A permission to a resource granted by batch operation to the principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255 | A unique identifier for the batch permissions request entry. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal to be granted a permission. |
| `Resource` | [Resource](shapes-1.md#resource) | no |  | The resource to which the principal is to be granted a permission. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | no |  | The permissions to be granted. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  |  |
| `PermissionsWithGrantOption` | list<[Permission](shapes-1.md#permission)> | no |  | Indicates if the option to pass permissions is granted. |

### CatalogResource

- Kind: structure
- A structure for the catalog object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An identifier for the catalog resource. |

### CellFilter

- Kind: structure
- A row filter that applies to a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ColumnName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column. |
| `RowFilterExpression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The filter expression for the column. |

### Column

- Kind: structure
- A column in a table that a row-level security policy's filter expression can reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the column. |
| `Type` | string | no | length 0..131072; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The data type of the column. |

### ColumnLFTag

- Kind: structure
- A structure containing the name of a column resource and the LF-tags attached to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of a column resource. |
| `LFTags` | list<[LFTagPair](shapes-1.md#lftagpair)> | no | length 1..50 | The LF-tags attached to a column resource. |

### ColumnWildcard

- Kind: structure
- A wildcard object, consisting of an optional list of excluded column names or indexes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExcludedColumnNames` | list<string> | no |  | Excludes column names. Any column with this name will be excluded. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `NE` |  |
| `LE` |  |
| `LT` |  |
| `GE` |  |
| `GT` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |
| `BEGINS_WITH` |  |
| `IN` |  |
| `BETWEEN` |  |

### ConcurrentModificationException

- Kind: structure (error, client)
- Two processes are trying to modify a resource simultaneously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### Condition

- Kind: structure
- A Lake Formation condition, which applies to permissions and opt-ins that contain an expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | length 0..3000 | An expression written based on the Cedar Policy Language used to match the principal attributes. |

### ConflictException

- Kind: structure (error, client)
- Multiple resources exist with the same Amazon S3 location

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ContextAttribute

- Kind: structure
- An attribute used to analyze a principal's access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The key of the attribute. |
| `Value` | string | no | length 1..256 | The value of the attribute. |
| `ProviderType` | [ContextAttributeProviderType](shapes-1.md#contextattributeprovidertype) | no |  | The source of the attribute: `IAM` for IAM principal tags or `IDP` for identity provider claims. |

### ContextAttributeProviderType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `IDP` |  |

### CredentialsScope

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `READWRITE` |  |

### DataCellsFilter

- Kind: structure
- A structure that describes certain columns on certain rows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableCatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to which the table belongs. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database in the Glue Data Catalog. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A table in the database. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name given by the user to the data filter cell. |
| `RowFilter` | [RowFilter](shapes-1.md#rowfilter) | no |  | A PartiQL predicate. |
| `ColumnNames` | list<string> | no |  | A list of column names and/or nested column attributes. When specifying nested attributes, use a qualified dot (.) delimited format such as "address"."zip". Nested attributes within this list may not exceed a depth of 5. |
| `ColumnWildcard` | [ColumnWildcard](shapes-1.md#columnwildcard) | no |  | A wildcard with exclusions.<br>You must specify either a `ColumnNames` list or the `ColumnWildCard`. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the data cells filter version. |

### DataCellsFilterResource

- Kind: structure
- A structure for a data cells filter resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableCatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to which the table belongs. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database in the Glue Data Catalog. |
| `TableName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data cells filter. |

### DataLakePrincipal

- Kind: structure
- The Lake Formation principal. Supported principals are IAM users or IAM roles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakePrincipalIdentifier` | string | no | length 1..255 | An identifier for the Lake Formation principal. |

### DataLakeResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ANY_RESOURCE` |  |
| `CATALOG` |  |
| `DATABASE` |  |
| `TABLE` |  |
| `DATA_LOCATION` |  |
| `LF_TAG` |  |
| `LF_TAG_POLICY` |  |
| `LF_TAG_POLICY_DATABASE` |  |
| `LF_TAG_POLICY_TABLE` |  |
| `LF_NAMED_TAG_EXPRESSION` |  |
| `USER_DEFINED_FUNCTION` |  |

### DataLakeSettings

- Kind: structure
- A structure representing a list of Lake Formation principals designated as data lake administrators and lists of principal permission entries for default create database and default create table permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataLakeAdmins` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | no | length 0..30 | A list of Lake Formation principals. Supported principals are IAM users or IAM roles. |
| `ReadOnlyAdmins` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | no | length 0..30 | A list of Lake Formation principals with only view access to the resources, without the ability to make changes. Supported principals are IAM users or IAM roles. |
| `CreateDatabaseDefaultPermissions` | list<[PrincipalPermissions](shapes-1.md#principalpermissions)> | no |  | Specifies whether access control on newly created database is managed by Lake Formation permissions or exclusively by IAM permissions.<br>A null value indicates access control by Lake Formation permissions. A value that assigns ALL to IAM_ALLOWED_PRINCIPALS indicates access control by IAM permissions. This is referred to as the setting "Use only IAM access control," and is for backward compatibility with the Glue permission model implemented by IAM permissions.<br>The only permitted values are an empty array or an array that contains a single JSON object that grants ALL to IAM_ALLOWED_PRINCIPALS.<br>For more information, see [Changing the Default Security Settings for Your Data Lake](https://docs.aws.amazon.com/lake-formation/latest/dg/change-settings.html). |
| `CreateTableDefaultPermissions` | list<[PrincipalPermissions](shapes-1.md#principalpermissions)> | no |  | Specifies whether access control on newly created table is managed by Lake Formation permissions or exclusively by IAM permissions.<br>A null value indicates access control by Lake Formation permissions. A value that assigns ALL to IAM_ALLOWED_PRINCIPALS indicates access control by IAM permissions. This is referred to as the setting "Use only IAM access control," and is for backward compatibility with the Glue permission model implemented by IAM permissions.<br>The only permitted values are an empty array or an array that contains a single JSON object that grants ALL to IAM_ALLOWED_PRINCIPALS.<br>For more information, see [Changing the Default Security Settings for Your Data Lake](https://docs.aws.amazon.com/lake-formation/latest/dg/change-settings.html). |
| `Parameters` | map<string, string> | no |  | A key-value map that provides an additional configuration on your data lake. The following key-value pairs are supported:<br>- `CROSS_ACCOUNT_VERSION` - Accepted values are 1, 2, 3, 4, and 5.<br>- `SET_SOURCE_IDENTITY` - Accepted values are `TRUE` and `FALSE`. When set to `TRUE`, Lake Formation includes the IAM role identifier that was used to query in the S3 data event CloudTrail logs for `s3:GetObject` calls. For more information, see [Tracking query engine IAM roles in S3 data events](https://docs.aws.amazon.com/lake-formation/latest/dg/cloudtrail-logging.html#source-identity-cloudtrail). |
| `TrustedResourceOwners` | list<string> | no |  | A list of the resource-owning account IDs that the caller's account can use to share their user access details (user ARNs). The user ARNs can be logged in the resource owner's CloudTrail log.<br>You may want to specify this property when you are in a high-trust boundary, such as the same team or company. |
| `AllowExternalDataFiltering` | boolean | no |  | Whether to allow Amazon EMR clusters to access data managed by Lake Formation.<br>If true, you allow Amazon EMR clusters to access data in Amazon S3 locations that are registered with Lake Formation.<br>If false or null, no Amazon EMR clusters will be able to access data in Amazon S3 locations that are registered with Lake Formation.<br>For more information, see [(Optional) Allow external data filtering](https://docs.aws.amazon.com/lake-formation/latest/dg/initial-LF-setup.html#external-data-filter). |
| `AllowFullTableExternalDataAccess` | boolean | no |  | Whether to allow a third-party query engine to get data access credentials without session tags when a caller has full data access permissions. |
| `ExternalDataFilteringAllowList` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | no | length 0..30 | A list of the account IDs of Amazon Web Services accounts with Amazon EMR clusters that are to perform data filtering.> |
| `AuthorizedSessionTagValueList` | list<string> | no |  | Lake Formation relies on a privileged process secured by Amazon EMR or the third party integrator to tag the user's role while assuming it. Lake Formation will publish the acceptable key-value pair, for example key = "LakeFormationTrustedCaller" and value = "TRUE" and the third party integrator must properly tag the temporary security credentials that will be used to call Lake Formation's administrative APIs. |
| `IdpSettings` | [IdpSettings](shapes-1.md#idpsettings) | no |  | Use these settings to control access for a session with a propagated identity from an external identity provider (IdP).<br>If you omit `IdpSettings` from a `PutDataLakeSettings` request, Lake Formation preserves your stored IdP settings. |

### DataLocationResource

- Kind: structure
- A structure for a data location object where permissions are granted or revoked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog where the location is registered with Lake Formation. By default, it is the account ID of the caller. |
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the data location resource. |

### DatabaseResource

- Kind: structure
- A structure for the database object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, it is the account ID of the caller. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database resource. Unique to the Data Catalog. |

### DeleteObjectInput

- Kind: structure
- An object to delete from the governed table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uri` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location of the object to delete. |
| `ETag` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The Amazon S3 ETag of the object. Returned by `GetTableObjects` for validation and used to identify changes to the underlying data. |
| `PartitionValues` | list<string> | no | length 1..100 | A list of partition values for the object. A value must be specified for each partition key associated with the governed table. |

### DetailsMap

- Kind: structure
- A structure containing the additional details to be returned in the `AdditionalDetails` attribute of `PrincipalResourcePermissions`.<br>If a catalog resource is shared through Resource Access Manager (RAM), then there will exist a corresponding RAM resource share ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceShare` | list<string> | no |  | A resource share ARN for a catalog resource shared through RAM. |

### EnableStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EntityNotFoundException

- Kind: structure (error, client)
- A specified entity does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ErrorDetail

- Kind: structure
- Contains details about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The code associated with this error. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A message describing the error. |

### ExecutionStatistics

- Kind: structure
- Statistics related to the processing of a query statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AverageExecutionTimeMillis` | long | no | model default `0` | The average time the request took to be executed. |
| `DataScannedBytes` | long | no | model default `0` | The amount of data that was scanned in bytes. |
| `WorkUnitsExecutedCount` | long | no | model default `0` | The number of work units executed. |

### ExpiredException

- Kind: structure (error, client, HTTP 410)
- Contains details about an error where the query request expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### ExternalFilteringConfiguration

- Kind: structure
- Configuration for enabling external data filtering for third-party applications to access data managed by Lake Formation .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [EnableStatus](shapes-1.md#enablestatus) | yes |  | Allows to enable or disable the third-party applications that are allowed to access data managed by Lake Formation. |
| `AuthorizedTargets` | list<string> | yes |  | List of third-party application `ARNs` integrated with Lake Formation. |

### FederationSourceErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDeniedException` |  |
| `ThrottlingException` |  |
| `InvalidInputException` |  |
| `InvalidResponseException` |  |
| `EntityNotFoundException` |  |
| `OperationNotSupportedException` |  |
| `InternalServiceException` |  |

### FederationSourceException

- Kind: structure (error, client)
- A generic exception encapsulating exceptions from the federation source that are not actionable by query engines.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FederationSourceErrorCode` | [FederationSourceErrorCode](shapes-1.md#federationsourceerrorcode) | no |  | The error code that the federation source returned, such as `AccessDeniedException` or `ThrottlingException`. |
| `Message` | string | no |  | A message describing the problem. |

### FederationSourceRetryableException

- Kind: structure (error, client)
- The federation source failed. This failure might be temporary. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message that the federation source returned, which describes why the request failed. |

### FieldNameString

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_ARN` |  |
| `ROLE_ARN` |  |
| `LAST_MODIFIED` |  |

### FilterCondition

- Kind: structure
- This structure describes the filtering of columns in a table based on a filter condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | [FieldNameString](shapes-1.md#fieldnamestring) | no |  | The field to filter in the filter condition. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The comparison operator used in the filter condition. |
| `StringValueList` | list<string> | no |  | A string with values used in evaluating the filter condition. |

### GlueEncryptionException

- Kind: structure (error, client)
- An encryption operation failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### IdpSettings

- Kind: structure
- This structure contains settings for a session with a propagated identity from an external IdP. It includes `Scope` and `UseIAMRoleGrants`.<br>You can update the fields independently with `PutDataLakeSettings`. If you omit a field, Lake Formation preserves its stored value.<br>If you have not stored IdP settings, `GetDataLakeSettings` omits `IdpSettings`. Lake Formation uses an empty `Scope` and `true` for `UseIAMRoleGrants` as defaults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | no | length 0..100 | Use this list to identify trusted external accounts whose IAM roles carry a propagated identity. This trust applies when sessions use permissions that your account issues. Omit a scope entry for IAM roles in your own account.<br>You can include up to 100 unique entries. Each `DataLakePrincipalIdentifier` must contain one of the following:<br>- An Amazon Web Services account ID - Identifies a single account.<br>- An organization ARN - Identifies the accounts in an organization.<br>- An organizational unit (OU) ARN - Identifies the accounts in an OU.<br>For new organization or OU entries, specify your own organization or one of its OUs.<br>To replace the stored scope, supply a list in `PutDataLakeSettings`. To preserve the stored scope, omit `Scope`. To clear the scope, supply an empty list. |
| `UseIAMRoleGrants` | boolean | no |  | Specifies whether Lake Formation includes IAM role permissions when authorizing a session with a propagated identity. This setting applies to permissions that your account grants to the session's IAM role.<br>You can specify the following values:<br>- `true` (default) - Lake Formation combines applicable permissions for the session's IAM role with permissions applicable to the propagated identity.<br>- `false` - Lake Formation excludes the IAM role permissions and continues to evaluate permissions applicable to the propagated identity.<br>Lake Formation uses the setting of the account that issues each grant. If a producer account grants permissions directly to a consumer account's IAM role, Lake Formation uses the producer's setting. If the consumer account re-grants permissions to that IAM role, Lake Formation uses the consumer's setting.<br>To keep the stored value, omit `UseIAMRoleGrants` from your `PutDataLakeSettings` request. Lake Formation preserves `Scope` unless you also supply that field. |

### InternalServiceException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The input provided was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### LFTag

- Kind: structure
- A structure that allows an admin to grant user permissions on certain conditions. For example, granting a role access to all columns that do not have the LF-tag 'PII' in tables that have the LF-tag 'Prod'.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag. |
| `TagValues` | list<string> | yes | length 1..50 | A list of possible values an attribute can take.<br>The maximum number of values that can be defined for a LF-Tag is 1000. A single API call supports 50 values. You can use multiple API calls to add more values. |

### LFTagError

- Kind: structure
- A structure containing an error related to a `TagResource` or `UnTagResource` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LFTag` | [LFTagPair](shapes-1.md#lftagpair) | no |  | The key-name of the LF-tag. |
| `Error` | [ErrorDetail](shapes-1.md#errordetail) | no |  | An error that occurred with the attachment or detachment of the LF-tag. |

### LFTagExpression

- Kind: structure
- A structure consists LF-Tag expression name and catalog ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for saved the LF-Tag expression. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A structure that contains information about the LF-Tag expression. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | no |  | A logical expression composed of one or more LF-Tags. |

### LFTagExpressionResource

- Kind: structure
- A structure containing a LF-Tag expression (keys and values).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the LF-Tag expression to grant permissions on. |

### LFTagKeyResource

- Kind: structure
- A structure containing an LF-tag key and values for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The key-name for the LF-tag. |
| `TagValues` | list<string> | yes | length 1..50 | A list of possible values an attribute can take. |

### LFTagPair

- Kind: structure
- A structure containing an LF-tag key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag. |
| `TagValues` | list<string> | yes | length 1..50 | A list of possible values an attribute can take. |

### LFTagPolicyResource

- Kind: structure
- A structure containing a list of LF-tag conditions or saved LF-Tag expressions that apply to a resource's LF-tag policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The resource type for which the LF-tag policy applies. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | no | model default `[]` | A list of LF-tag conditions or a saved expression that apply to the resource's LF-tag policy. |
| `ExpressionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | If provided, permissions are granted to the Data Catalog resources whose assigned LF-Tags match the expression body of the saved expression under the provided `ExpressionName`. |

### LakeFormationOptInsInfo

- Kind: structure
- A single principal-resource pair that has Lake Formation permissins enforced.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | [Resource](shapes-1.md#resource) | no |  |  |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  |  |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | A Lake Formation condition, which applies to permissions and opt-ins that contain an expression. |
| `LastModified` | timestamp | no |  | The last modified date and time of the record. |
| `LastUpdatedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The user who updated the record. |

### OperationTimeoutException

- Kind: structure (error, client)
- The operation timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### OptimizerType

- Kind: enum

| Value | Description |
|---|---|
| `COMPACTION` |  |
| `GARBAGE_COLLECTION` |  |
| `ALL` |  |

### PartitionObjects

- Kind: structure
- A structure containing a list of partition values and table objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionValues` | list<string> | no | length 1..100 | A list of partition values. |
| `Objects` | list<[TableObject](shapes-1.md#tableobject)> | no |  | A list of table objects |

### PartitionValueList

- Kind: structure
- Contains a list of values defining partitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes | length 1.. | The list of partition values. |

### Permission

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SELECT` |  |
| `ALTER` |  |
| `DROP` |  |
| `DELETE` |  |
| `INSERT` |  |
| `DESCRIBE` |  |
| `CREATE_DATABASE` |  |
| `CREATE_TABLE` |  |
| `DATA_LOCATION_ACCESS` |  |
| `CREATE_LF_TAG` |  |
| `ASSOCIATE` |  |
| `GRANT_WITH_LF_TAG_EXPRESSION` |  |
| `CREATE_LF_TAG_EXPRESSION` |  |
| `CREATE_CATALOG` |  |
| `SUPER_USER` |  |
| `EXECUTE` |  |

### PermissionType

- Kind: enum

| Value | Description |
|---|---|
| `COLUMN_PERMISSION` |  |
| `CELL_FILTER_PERMISSION` |  |
| `NESTED_PERMISSION` |  |
| `NESTED_CELL_PERMISSION` |  |

### PermissionTypeMismatchException

- Kind: structure (error, client)
- The engine does not support filtering data based on the enforced permissions. For example, if you call the `GetTemporaryGlueTableCredentials` operation with `SupportedPermissionType` equal to `ColumnPermission`, but cell-level permissions exist on the table, this exception is thrown.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### PlanningStatistics

- Kind: structure
- Statistics related to the processing of a query statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EstimatedDataToScanBytes` | long | no | model default `0` | An estimate of the data that was scanned in bytes. |
| `PlanningTimeMillis` | long | no | model default `0` | The time that it took to process the request. |
| `QueueTimeMillis` | long | no | model default `0` | The time the request was in queue to be processed. |
| `WorkUnitsGeneratedCount` | long | no | model default `0` | The number of work units generated. |

### PrincipalPermissions

- Kind: structure
- Permissions granted to a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal who is granted permissions. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | no |  | The permissions that are granted to the principal. |

### PrincipalResourcePermissions

- Kind: structure
- The permissions granted or revoked on a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The Data Lake principal to be granted or revoked permissions. |
| `Resource` | [Resource](shapes-1.md#resource) | no |  | The resource where permissions are to be granted or revoked. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | A Lake Formation condition, which applies to permissions and opt-ins that contain an expression. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | no |  | The permissions to be granted or revoked on the resource. |
| `PermissionsWithGrantOption` | list<[Permission](shapes-1.md#permission)> | no |  | Indicates whether to grant the ability to grant permissions (as a subset of permissions granted). |
| `AdditionalDetails` | [DetailsMap](shapes-1.md#detailsmap) | no |  | This attribute can be used to return any additional details of `PrincipalResourcePermissions`. Currently returns only as a RAM resource share ARN. |
| `LastUpdated` | timestamp | no |  | The date and time when the resource was last updated. |
| `LastUpdatedBy` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The user who updated the record. |

### QueryPlanningContext

- Kind: structure
- A structure containing information about the query plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partition in question resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database containing the table. |
| `QueryAsOfTime` | timestamp | no |  | The time as of when to read the table contents. If not set, the most recent transaction commit time will be used. Cannot be specified along with `TransactionId`. |
| `QueryParameters` | map<string, string> | no |  | A map consisting of key-value pairs. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to read the table contents. If this transaction is not committed, the read will be treated as part of that transaction and will see its writes. If this transaction has aborted, an error will be returned. If not set, defaults to the most recent committed transaction. Cannot be specified along with `QueryAsOfTime`. |

### QuerySessionContext

- Kind: structure
- A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context.<br>For more information about how to utilize QuerySessionContext, see [Lake Formation workflow for application integration API operations](https://docs.aws.amazon.com/lake-formation/latest/dg/api-overview.html) in the developer guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique identifier generated by the query engine for the query. |
| `QueryStartTime` | timestamp | no |  | A timestamp provided by the query engine for when the query started. |
| `ClusterId` | string | no |  | An identifier string for the consumer cluster. |
| `QueryAuthorizationId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A cryptographically generated query identifier generated by Glue or Lake Formation. |
| `AdditionalContext` | map<string, string> | no |  | An opaque string-string map passed by the query engine. |

### QueryStateString

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `WORKUNITS_AVAILABLE` |  |
| `ERROR` |  |
| `FINISHED` |  |
| `EXPIRED` |  |

### RLSContribution

- Kind: structure
- A row-level security policy attached to a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal that the policy is attached to. |
| `Resource` | [Resource](shapes-1.md#resource) | no |  | The resource that the policy is attached to. |
| `PolicyName` | string | no |  | The name of the row-level security policy. |
| `IssuingSource` | string | no |  | How the policy applies to the principal, for example `Explicitly Attached`. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | The condition of the attachment. |

### RLSPolicy

- Kind: structure
- A structure that describes a row-level security policy, including the columns its filter expression references and the filter expression itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog that contains the policy. By default, the account ID. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy. |
| `AttachmentColumns` | list<[Column](shapes-1.md#column)> | no |  | The list of columns that the filter expression references. |
| `FilterExpression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The filter predicate, written in a SQL-like syntax, that determines which rows are returned to the principal. |
| `Status` | [RLSPolicyStatus](shapes-1.md#rlspolicystatus) | no |  | Whether the row-level security policy can be evaluated. `VALID` means that every lookup table and user-defined function the filter expression references exists. `INVALID` means that a lookup table or user-defined function the filter expression references was deleted. |
| `StatusReason` | [RLSPolicyStatusReason](shapes-1.md#rlspolicystatusreason) | no |  | The reason the row-level security policy is `INVALID`. `REFERENCED_LOOKUP_TABLE_DELETED` means that a lookup table the filter expression references was deleted. `REFERENCED_UDF_DELETED` means that a user-defined function the filter expression references was deleted. Not returned when the status is `VALID`. |

### RLSPolicyAttachment

- Kind: structure
- A structure that describes the attachment of a row-level security policy to a resource for a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog that contains the attachment. By default, the account ID. |
| `PolicyName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the attached row-level security policy. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | no |  | The principal to which the attached policy applies. |
| `Resource` | [Resource](shapes-1.md#resource) | no |  | The resource to which the policy is attached. |
| `Condition` | [Condition](shapes-1.md#condition) | no |  | A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression. |
| `DefaultRLSPolicy` | boolean | no |  | Indicates whether this attachment is the default row-level security policy for the resource. |

### RLSPolicyResource

- Kind: structure
- A structure that identifies a row-level security policy as a resource, used when granting permissions on the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog that contains the policy. By default, the account ID. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy. |

### RLSPolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `INVALID` |  |

### RLSPolicyStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `REFERENCED_UDF_DELETED` |  |
| `REFERENCED_LOOKUP_TABLE_DELETED` |  |

### RedshiftConnect

- Kind: structure
- Configuration for enabling trusted identity propagation with Redshift Connect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authorization` | [ServiceAuthorization](shapes-1.md#serviceauthorization) | yes |  | The authorization status for Redshift Connect. Valid values are ENABLED or DISABLED. |

### RedshiftScopeUnion

- Kind: union
- A union structure representing different Redshift integration scopes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftConnect` | [RedshiftConnect](shapes-1.md#redshiftconnect) | no |  | Configuration for Redshift Connect integration. |

### Resource

- Kind: structure
- A structure for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnyResource` | [AnyResource](shapes-1.md#anyresource) | no |  | All resources of the specified type in a Data Catalog. When you grant or revoke permissions on this resource, the principal must be a user-defined function whose `GovernanceMode` is `LAKE_FORMATION`, and the Data Catalog must be in your account. |
| `Catalog` | [CatalogResource](shapes-1.md#catalogresource) | no |  | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Database` | [DatabaseResource](shapes-1.md#databaseresource) | no |  | The database for the resource. Unique to the Data Catalog. A database is a set of associated table definitions organized into a logical group. You can Grant and Revoke database permissions to a principal. |
| `Table` | [TableResource](shapes-1.md#tableresource) | no |  | The table for the resource. A table is a metadata definition that represents your data. You can Grant and Revoke table privileges to a principal. |
| `TableWithColumns` | [TableWithColumnsResource](shapes-1.md#tablewithcolumnsresource) | no |  | The table with columns for the resource. A principal with permissions to this resource can select metadata from the columns of a table in the Data Catalog and the underlying data in Amazon S3. |
| `DataLocation` | [DataLocationResource](shapes-1.md#datalocationresource) | no |  | The location of an Amazon S3 path where permissions are granted or revoked. |
| `DataCellsFilter` | [DataCellsFilterResource](shapes-1.md#datacellsfilterresource) | no |  | A data cell filter. |
| `LFTag` | [LFTagKeyResource](shapes-1.md#lftagkeyresource) | no |  | The LF-Tag key and values attached to a resource. |
| `LFTagPolicy` | [LFTagPolicyResource](shapes-1.md#lftagpolicyresource) | no |  | A list of LF-tag conditions or saved LF-Tag expressions that define a resource's LF-tag policy. |
| `LFTagExpression` | [LFTagExpressionResource](shapes-1.md#lftagexpressionresource) | no |  | LF-Tag expression resource. A logical expression composed of one or more LF-Tag key:value pairs. |
| `RLSPolicy` | [RLSPolicyResource](shapes-1.md#rlspolicyresource) | no |  | A row-level security policy resource. Specify this when granting or revoking permissions on a row-level security policy. |
| `UserDefinedFunction` | [UserDefinedFunctionResource](shapes-1.md#userdefinedfunctionresource) | no |  | The user-defined function that you want to grant or revoke permissions on. The function's `GovernanceMode` must be `LAKE_FORMATION`. You can grant the following permissions:<br>- `EXECUTE` – Use the function in a job, and get credentials to download its artifacts.<br>- `DESCRIBE` – View the function's definition.<br>- `ALTER` – Update the function.<br>- `DROP` – Delete the function.<br>- `ALL` – All of the preceding permissions. |

### ResourceInfo

- Kind: structure
- A structure containing information about an Lake Formation resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `RoleArn` | string | no | pattern `^arn:aws:iam::[0-9]*:role/` | The IAM role that registered a resource. |
| `LastModified` | timestamp | no |  | The date and time the resource was last modified. |
| `WithFederation` | boolean | no |  | Whether or not the resource is a federated resource. |
| `HybridAccessEnabled` | boolean | no |  | Indicates whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. |
| `WithPrivilegedAccess` | boolean | no |  | Grants the calling principal the permissions to perform all supported Lake Formation operations on the registered data location. |
| `VerificationStatus` | [VerificationStatus](shapes-1.md#verificationstatus) | no |  | Indicates whether the registered role has sufficient permissions to access registered Amazon S3 location. Verification Status can be one of the following:<br>- VERIFIED - Registered role has sufficient permissions to access registered Amazon S3 location.<br>- NOT_VERIFIED - Registered role does not have sufficient permissions to access registered Amazon S3 location.<br>- VERIFICATION_FAILED - Unable to verify if the registered role can access the registered Amazon S3 location. |
| `ExpectedResourceOwnerAccount` | string | no | pattern `^\d{12}$` | The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. |

### ResourceNotReadyException

- Kind: structure (error, client, HTTP 400)
- Contains details about an error related to a resource which is not ready for a transaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### ResourceNumberLimitExceededException

- Kind: structure (error, client)
- A resource numerical limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the problem. |

### ResourceShareType

- Kind: enum

| Value | Description |
|---|---|
| `FOREIGN` |  |
| `ALL` |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `DATABASE` |  |
| `TABLE` |  |

### RowFilter

- Kind: structure
- A PartiQL predicate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterExpression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A filter expression. |
| `AllRowsWildcard` | [AllRowsWildcard](shapes-1.md#allrowswildcard) | no |  | A wildcard for all rows. |

### SelectActionDetails

- Kind: structure
- Details about a principal's `SELECT` access on a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedColumns` | list<string> | no |  | The columns the principal can access. Present only when access is limited to some columns. |
| `RowFilter` | [RowFilter](shapes-1.md#rowfilter) | no |  | The row filter that applies to the principal's access. Present only when access is limited to some rows. |
| `CellFilters` | list<[CellFilter](shapes-1.md#cellfilter)> | no |  | The row filter that applies to each column. Present only when different row filters apply to different columns. |

### ServiceAuthorization

- Kind: enum
- Authorization status for service integrations. Specify a value of `ENABLED` or `DISABLED`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ServiceIntegrationUnion

- Kind: union
- A union structure representing different service integration types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Redshift` | list<[RedshiftScopeUnion](shapes-1.md#redshiftscopeunion)> | no |  | Redshift service integration configuration. |

### StatisticsNotReadyYetException

- Kind: structure (error, client, HTTP 420)
- Contains details about an error related to statistics not being ready.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### StorageOptimizer

- Kind: structure
- A structure describing the configuration and details of a storage optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageOptimizerType` | [OptimizerType](shapes-1.md#optimizertype) | no |  | The specific type of storage optimizer. The supported value is `compaction`. |
| `Config` | map<string, string> | no |  | A map of the storage optimizer configuration. Currently contains only one key-value pair: `is_enabled` indicates true or false for acceleration. |
| `ErrorMessage` | string | no |  | A message that contains information about any error (if present).<br>When an acceleration result has an enabled status, the error message is empty.<br>When an acceleration result has a disabled status, the message describes an error or simply indicates "disabled by the user". |
| `Warnings` | string | no |  | A message that contains information about any warnings (if present). |
| `LastRunDetails` | string | no |  | When an acceleration result has an enabled status, contains the details of the last job run. |

### TableObject

- Kind: structure
- Specifies the details of a governed table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uri` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon S3 location of the object. |
| `ETag` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The Amazon S3 ETag of the object. Returned by `GetTableObjects` for validation and used to identify changes to the underlying data. |
| `Size` | long | no | model default `0` | The size of the Amazon S3 object in bytes. |

### TableResource

- Kind: structure
- A structure for the table object. A table is a metadata definition that represents your data. You can Grant and Revoke table privileges to a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, it is the account ID of the caller. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database for the table. Unique to a Data Catalog. A database is a set of associated table definitions organized into a logical group. You can Grant and Revoke database privileges to a principal. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `TableWildcard` | [TableWildcard](shapes-1.md#tablewildcard) | no |  | A wildcard object representing every table under a database.<br>At least one of `TableResource$Name` or `TableResource$TableWildcard` is required. |

### TableWildcard

- Kind: structure
- A wildcard object representing every table under a database.

(no members)

### TableWithColumnsResource

- Kind: structure
- A structure for a table with columns object. This object is only used when granting a SELECT permission.<br>This object must take a value for at least one of `ColumnsNames`, `ColumnsIndexes`, or `ColumnsWildcard`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, it is the account ID of the caller. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database for the table with columns resource. Unique to the Data Catalog. A database is a set of associated table definitions organized into a logical group. You can Grant and Revoke database privileges to a principal. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table resource. A table is a metadata definition that represents your data. You can Grant and Revoke table privileges to a principal. |
| `ColumnNames` | list<string> | no |  | The list of column names for the table. At least one of `ColumnNames` or `ColumnWildcard` is required. |
| `ColumnWildcard` | [ColumnWildcard](shapes-1.md#columnwildcard) | no |  | A wildcard specified by a `ColumnWildcard` object. At least one of `ColumnNames` or `ColumnWildcard` is required. |

### TaggedDatabase

- Kind: structure
- A structure describing a database resource with LF-tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Database` | [DatabaseResource](shapes-1.md#databaseresource) | no |  | A database that has LF-tags attached to it. |
| `LFTags` | list<[LFTagPair](shapes-1.md#lftagpair)> | no | length 1..50 | A list of LF-tags attached to the database. |

### TaggedTable

- Kind: structure
- A structure describing a table resource with LF-tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Table` | [TableResource](shapes-1.md#tableresource) | no |  | A table that has LF-tags attached to it. |
| `LFTagOnDatabase` | list<[LFTagPair](shapes-1.md#lftagpair)> | no | length 1..50 | A list of LF-tags attached to the database where the table resides. |
| `LFTagsOnTable` | list<[LFTagPair](shapes-1.md#lftagpair)> | no | length 1..50 | A list of LF-tags attached to the table. |
| `LFTagsOnColumns` | list<[ColumnLFTag](shapes-1.md#columnlftag)> | no |  | A list of LF-tags attached to columns in the table. |

### TemporaryCredentials

- Kind: structure
- A temporary set of credentials for an Lake Formation user. These credentials are scoped down to only access the raw data sources that the user has access to.<br>The temporary security credentials consist of an access key and a session token. The access key consists of an access key ID and a secret key. When the credentials are created, they are associated with an IAM access control policy that limits what the user can do when using the credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | no |  | The access key ID for the temporary credentials. |
| `SecretAccessKey` | string | no |  | The secret key for the temporary credentials. |
| `SessionToken` | string | no |  | The session token for the temporary credentials. |
| `Expiration` | timestamp | no |  | The date and time when the temporary credentials expire. |

### ThrottledException

- Kind: structure (error, client, HTTP 429)
- Contains details about an error where the query request was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### TransactionCanceledException

- Kind: structure (error, client, HTTP 400)
- Contains details about an error related to a transaction that was cancelled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### TransactionCommitInProgressException

- Kind: structure (error, client, HTTP 400)
- Contains details about an error related to a transaction commit that was in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### TransactionCommittedException

- Kind: structure (error, client, HTTP 400)
- Contains details about an error where the specified transaction has already been committed and cannot be used for `UpdateTableObjects`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### TransactionDescription

- Kind: structure
- A structure that contains information about a transaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The ID of the transaction. |
| `TransactionStatus` | [TransactionStatus](shapes-1.md#transactionstatus) | no |  | A status of ACTIVE, COMMITTED, or ABORTED. |
| `TransactionStartTime` | timestamp | no |  | The time when the transaction started. |
| `TransactionEndTime` | timestamp | no |  | The time when the transaction committed or aborted, if it is not currently active. |

### TransactionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `COMMITTED` |  |
| `ABORTED` |  |
| `COMMIT_IN_PROGRESS` |  |

### TransactionStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `COMPLETED` |  |
| `ACTIVE` |  |
| `COMMITTED` |  |
| `ABORTED` |  |

### TransactionType

- Kind: enum

| Value | Description |
|---|---|
| `READ_AND_WRITE` |  |
| `READ_ONLY` |  |

### UserDefinedFunctionResource

- Kind: structure
- Identifies a user-defined function, or all user-defined functions in a database, as a resource that you can grant permissions on. You can grant permissions only on functions whose `GovernanceMode` is `LAKE_FORMATION`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog. By default, it's your account ID. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database that contains the function. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function.<br>Exactly one of `UserDefinedFunctionResource$Name` or `UserDefinedFunctionResource$UserDefinedFunctionWildcard` is required. |
| `UserDefinedFunctionWildcard` | [UserDefinedFunctionWildcard](shapes-1.md#userdefinedfunctionwildcard) | no |  | A wildcard object representing every user-defined function in the database, including functions created after the grant.<br>Exactly one of `UserDefinedFunctionResource$Name` or `UserDefinedFunctionResource$UserDefinedFunctionWildcard` is required. |

### UserDefinedFunctionWildcard

- Kind: structure
- A wildcard object representing every user-defined function in a database.

(no members)

### VerificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `VERIFIED` |  |
| `VERIFICATION_FAILED` |  |
| `NOT_VERIFIED` |  |

### VirtualObject

- Kind: structure
- An object that defines an Amazon S3 object to be deleted if a transaction cancels, provided that `VirtualPut` was called before writing the object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uri` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The path to the Amazon S3 object. Must start with s3:// |
| `ETag` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The ETag of the Amazon S3 object. |

### WorkUnitRange

- Kind: structure
- Defines the valid range of work unit IDs for querying the execution service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkUnitIdMax` | long | yes | model default `0` | Defines the maximum work unit ID in the range. The maximum value is inclusive. |
| `WorkUnitIdMin` | long | yes | model default `0` | Defines the minimum work unit ID in the range. |
| `WorkUnitToken` | string | yes |  | A work token used to query the execution service. |

### WorkUnitsNotReadyYetException

- Kind: structure (error, client, HTTP 420)
- Contains details about an error related to work units not being ready.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error. |

### WriteOperation

- Kind: structure
- Defines an object to add to or delete from a governed table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddObject` | [AddObjectInput](shapes-1.md#addobjectinput) | no |  | A new object to add to the governed table. |
| `DeleteObject` | [DeleteObjectInput](shapes-1.md#deleteobjectinput) | no |  | An object to delete from the governed table. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
