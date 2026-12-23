---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json
---

# AWS Lake Formation operations (lakeformation) (part 2/2)

## Signature / Usage

Operations of `lakeformation` (sdkId `LakeFormation`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AnalyzeAccess`, built from the `smithy.api#http` trait; no values or body.

```http
POST /AnalyzeAccess HTTP/1.1
```

## Options / Props

### `AnalyzeAccess`

- Returns the effective access of a principal on a resource, and the Lake Formation permissions and row-level security policies that contributed to it.
- HTTP: `POST /AnalyzeAccess` (success 200)
- CLI: `aws lakeformation analyze-access`
- boto3: `analyze_access` (client `lakeformation`)
- IAM actions: `lakeformation:AnalyzeAccess`

Request (`AnalyzeAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | yes |  | The principal whose access to analyze. |
| `Groups` | list<string> | body | no | length 1..1 | For an IAM Identity Center principal, the Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that its session uses. Only one role is supported. |
| `ContextAttributes` | list<[ContextAttribute](shapes-1.md#contextattribute)> | body | no | length 0..50 | Attributes that override the principal's attributes for the analysis. You can specify up to 50 attributes. If you don't specify any, the analysis uses the principal's existing attributes. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The resource on which to analyze access. |

Response (`AnalyzeAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessDecision` | [AccessDecision](shapes-1.md#accessdecision) | body |  | The principal's access on the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`FederationSourceException`](shapes-1.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-1.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `SearchDatabasesByLFTags`

- This operation allows a search on `DATABASE` resources by `TagCondition`. This operation is used by admins who want to grant user permissions on certain `TagConditions`. Before making a grant, the admin can use `SearchDatabasesByTags` to find all resources where the given `TagConditions` are valid to verify whether the returned resources can be shared.
- HTTP: `POST /SearchDatabasesByLFTags` (success 200)
- CLI: `aws lakeformation search-databases-by-lf-tags`
- boto3: `search_databases_by_lf_tags` (client `lakeformation`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatabaseList`, pageSize `MaxResults`

Request (`SearchDatabasesByLFTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | body | yes |  | A list of conditions (`LFTag` structures) to search for in database resources. |

Response (`SearchDatabasesByLFTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A continuation token, present if the current list segment is not the last. |
| `DatabaseList` | list<[TaggedDatabase](shapes-1.md#taggeddatabase)> | body |  | A list of databases that meet the LF-tag conditions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `SearchTablesByLFTags`

- This operation allows a search on `TABLE` resources by `LFTag`s. This will be used by admins who want to grant user permissions on certain LF-tags. Before making a grant, the admin can use `SearchTablesByLFTags` to find all resources where the given `LFTag`s are valid to verify whether the returned resources can be shared.
- HTTP: `POST /SearchTablesByLFTags` (success 200)
- CLI: `aws lakeformation search-tables-by-lf-tags`
- boto3: `search_tables_by_lf_tags` (client `lakeformation`)
- IAM actions: `lakeformation:SearchTablesByLFTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TableList`, pageSize `MaxResults`

Request (`SearchTablesByLFTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | body | yes |  | A list of conditions (`LFTag` structures) to search for in table resources. |

Response (`SearchTablesByLFTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A continuation token, present if the current list segment is not the last. On the first run, if you include a not null (a value) token you can get empty pages. |
| `TableList` | list<[TaggedTable](shapes-1.md#taggedtable)> | body |  | A list of tables that meet the LF-tag conditions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `StartQueryPlanning`

- Submits a request to process a query statement.<br>This operation generates work units that can be retrieved with the `GetWorkUnits` operation as soon as the query state is WORKUNITS_AVAILABLE or FINISHED.
- HTTP: `POST /StartQueryPlanning` (success 200)
- CLI: `aws lakeformation start-query-planning`
- boto3: `start_query_planning` (client `lakeformation`)
- IAM actions: `lakeformation:StartQueryPlanning`

Request (`StartQueryPlanningRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryPlanningContext` | [QueryPlanningContext](shapes-1.md#queryplanningcontext) | body | yes |  | A structure containing information about the query plan. |
| `QueryString` | string | body | yes | length 1..; sensitive | A PartiQL query statement used as an input to the planner service. |

Response (`StartQueryPlanningResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryId` | string | body |  | The ID of the plan query operation can be used to fetch the actual work unit descriptors that are produced as the result of the operation. The ID is also used to get the query state and as an input to the `Execute` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `StartTransaction`

- Starts a new transaction and returns its transaction ID. Transaction IDs are opaque objects that you can use to identify a transaction.
- HTTP: `POST /StartTransaction` (success 200)
- CLI: `aws lakeformation start-transaction`
- boto3: `start_transaction` (client `lakeformation`)
- IAM actions: `lakeformation:StartTransaction`

Request (`StartTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TransactionType` | [TransactionType](shapes-1.md#transactiontype) | body | no |  | Indicates whether this transaction should be read only or read and write. Writes made using a read-only transaction ID will be rejected. Read-only transactions do not need to be committed. |

Response (`StartTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransactionId` | string | body | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | An opaque identifier for the transaction. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `UpdateDataCellsFilter`

- Updates a data cell filter.
- HTTP: `POST /UpdateDataCellsFilter` (success 200)
- CLI: `aws lakeformation update-data-cells-filter`
- boto3: `update_data_cells_filter` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateDataCellsFilter`

Request (`UpdateDataCellsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableData` | [DataCellsFilter](shapes-1.md#datacellsfilter) | body | yes |  | A `DataCellsFilter` structure containing information about the data cells filter. |

Response (`UpdateDataCellsFilterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `UpdateLFTag`

- Updates the list of possible values for the specified LF-tag key. If the LF-tag does not exist, the operation throws an EntityNotFoundException. The values in the delete key values will be deleted from list of possible values. If any value in the delete key values is attached to a resource, then API errors out with a 400 Exception - "Update not allowed". Untag the attribute before deleting the LF-tag key's value.
- HTTP: `POST /UpdateLFTag` (success 200)
- CLI: `aws lakeformation update-lf-tag`
- boto3: `update_lf_tag` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateLFTag`

Request (`UpdateLFTagRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | body | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag for which to add or delete values. |
| `TagValuesToDelete` | list<string> | body | no | length 1..50 | A list of LF-tag values to delete from the LF-tag. |
| `TagValuesToAdd` | list<string> | body | no | length 1..50 | A list of LF-tag values to add from the LF-tag. |

Response (`UpdateLFTagResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `UpdateLFTagExpression`

- Updates the name of the LF-Tag expression to the new description and expression body provided. Updating a LF-Tag expression immediately changes the permission boundaries of all existing `LFTagPolicy` permission grants that reference the given LF-Tag expression.
- HTTP: `POST /UpdateLFTagExpression` (success 200)
- CLI: `aws lakeformation update-lf-tag-expression`
- boto3: `update_lf_tag_expression` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateLFTagExpression`

Request (`UpdateLFTagExpressionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for the LF-Tag expression. |
| `Description` | string | body | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description with information about the saved LF-Tag expression. |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | body | yes |  | The LF-Tag expression body composed of one more LF-Tag key-value pairs. |

Response (`UpdateLFTagExpressionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `UpdateLakeFormationIdentityCenterConfiguration`

- Updates the IAM Identity Center connection parameters.
- HTTP: `POST /UpdateLakeFormationIdentityCenterConfiguration` (success 200)
- CLI: `aws lakeformation update-lake-formation-identity-center-configuration`
- boto3: `update_lake_formation_identity_center_configuration` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateLakeFormationIdentityCenterConfiguration`

Request (`UpdateLakeFormationIdentityCenterConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definitions, and other control information to manage your Lake Formation environment. |
| `ShareRecipients` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | body | no | length 0..30 | A list of Amazon Web Services account IDs or Amazon Web Services organization/organizational unit ARNs that are allowed to access to access data managed by Lake Formation.<br>If the `ShareRecipients` list includes valid values, then the resource share is updated with the principals you want to have access to the resources.<br>If the `ShareRecipients` value is null, both the list of share recipients and the resource share remain unchanged.<br>If the `ShareRecipients` value is an empty list, then the existing share recipients list will be cleared, and the resource share will be deleted. |
| `ServiceIntegrations` | list<[ServiceIntegrationUnion](shapes-1.md#serviceintegrationunion)> | body | no |  | A list of service integrations for enabling trusted identity propagation with external services such as Redshift. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | body | no |  | Allows to enable or disable the IAM Identity Center connection. |
| `ExternalFiltering` | [ExternalFilteringConfiguration](shapes-1.md#externalfilteringconfiguration) | body | no |  | A list of the account IDs of Amazon Web Services accounts of third-party applications that are allowed to access data managed by Lake Formation. |

Response (`UpdateLakeFormationIdentityCenterConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `UpdateRLSPolicy`

- Updates the filter expression of an existing row-level security policy. The change applies to all attachments of the policy.
- HTTP: `POST /UpdateRLSPolicy` (success 200)
- CLI: `aws lakeformation update-rls-policy`
- boto3: `update_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateRLSPolicy`

Request (`UpdateRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy to update. |
| `FilterExpression` | string | body | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The new filter predicate, written in a SQL-like syntax, that replaces the policy's current filter expression. |

Response (`UpdateRLSPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `UpdateResource`

- Updates the data access role used for vending access to the given (registered) resource in Lake Formation.
- HTTP: `POST /UpdateResource` (success 200)
- CLI: `aws lakeformation update-resource`
- boto3: `update_resource` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateResource`

Request (`UpdateResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoleArn` | string | body | yes | pattern `^arn:aws:iam::[0-9]*:role/` | The new role to use for the given resource registered in Lake Formation. |
| `ResourceArn` | string | body | yes |  | The resource ARN. |
| `WithFederation` | boolean | body | no |  | Whether or not the resource is a federated resource. |
| `HybridAccessEnabled` | boolean | body | no |  | Specifies whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. |
| `ExpectedResourceOwnerAccount` | string | body | no | pattern `^\d{12}$` | The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. |

Response (`UpdateResourceResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `UpdateTableObjects`

- Updates the manifest of Amazon S3 objects that make up the specified governed table.
- HTTP: `POST /UpdateTableObjects` (success 200)
- CLI: `aws lakeformation update-table-objects`
- boto3: `update_table_objects` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateTableObjects`

Request (`UpdateTableObjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog containing the governed table to update. Defaults to the caller’s account ID. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database containing the governed table to update. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The governed table to update. |
| `TransactionId` | string | body | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction at which to do the write. |
| `WriteOperations` | list<[WriteOperation](shapes-1.md#writeoperation)> | body | yes | length 1..100 | A list of `WriteOperation` objects that define an object to add to or delete from the manifest for a governed table. |

Response (`UpdateTableObjectsResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-1.md#resourcenotreadyexception), [`TransactionCanceledException`](shapes-1.md#transactioncanceledexception), [`TransactionCommitInProgressException`](shapes-1.md#transactioncommitinprogressexception), [`TransactionCommittedException`](shapes-1.md#transactioncommittedexception)

### `UpdateTableStorageOptimizer`

- Updates the configuration of the storage optimizers for a table.
- HTTP: `POST /UpdateTableStorageOptimizer` (success 200)
- CLI: `aws lakeformation update-table-storage-optimizer`
- boto3: `update_table_storage_optimizer` (client `lakeformation`)
- IAM actions: `lakeformation:UpdateTableStorageOptimizer`

Request (`UpdateTableStorageOptimizerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the database where the table is present. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the table for which to enable the storage optimizer. |
| `StorageOptimizerConfig` | map<[OptimizerType](shapes-1.md#optimizertype), map<string, string>> | body | yes |  | Name of the configuration for the storage optimizer. |

Response (`UpdateTableStorageOptimizerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Result` | string | body |  | A response indicating the success of failure of the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `SearchTablesByLFTags`: `lakeformation:SearchTablesByLFTags` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_SearchTablesByLFTags.html) | `StartTransaction`: `lakeformation:StartTransaction` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_StartTransaction.html) | `UpdateLFTag`: `lakeformation:UpdateLFTag` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_UpdateLFTag.html) | `UpdateResource`: `lakeformation:UpdateResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_UpdateResource.html) | `UpdateTableObjects`: `lakeformation:UpdateTableObjects` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_UpdateTableObjects.html) | `UpdateTableStorageOptimizer`: `lakeformation:UpdateTableStorageOptimizer` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_UpdateTableStorageOptimizer.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/lakeformation/2017-03-31/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lakeformation/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
