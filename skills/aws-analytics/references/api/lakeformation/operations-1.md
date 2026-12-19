---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json
---

# AWS Lake Formation operations (lakeformation) (part 1/2)

## Signature / Usage

Operations of `lakeformation` (sdkId `LakeFormation`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddLFTagsToResource`, built from the `smithy.api#http` trait; no values or body.

```http
POST /AddLFTagsToResource HTTP/1.1
```

## Options / Props

### `AddLFTagsToResource`

- Attaches one or more LF-tags to an existing resource.
- HTTP: `POST /AddLFTagsToResource` (success 200)
- CLI: `aws lakeformation add-lf-tags-to-resource`
- boto3: `add_lf_tags_to_resource` (client `lakeformation`)
- IAM actions: `lakeformation:AddLFTagsToResource`

Request (`AddLFTagsToResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The database, table, or column resource to which to attach an LF-tag. |
| `LFTags` | list<[LFTagPair](shapes-1.md#lftagpair)> | body | yes | length 1..50 | The LF-tags to attach to the resource. |

Response (`AddLFTagsToResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Failures` | list<[LFTagError](shapes-1.md#lftagerror)> | body |  | A list of failures to tag the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `AssumeDecoratedRoleWithSAML`

- Allows a caller to assume an IAM role decorated as the SAML user specified in the SAML assertion included in the request. This decoration allows Lake Formation to enforce access policies against the SAML users and groups. This API operation requires SAML federation setup in the caller’s account as it can only be called with valid SAML assertions. Lake Formation does not scope down the permission of the assumed role. All permissions attached to the role via the SAML federation setup will be included in the role session.<br>This decorated role is expected to access data in Amazon S3 by getting temporary access from Lake Formation which is authorized via the virtual API `GetDataAccess`. Therefore, all SAML roles that can be assumed via `AssumeDecoratedRoleWithSAML` must at a minimum include `lakeformation:GetDataAccess` in their role policies. A typical IAM policy attached to such a role would include the following actions:<br>- glue:\*Database\*<br>- glue:\*Table\*<br>- glue:\*Partition\*<br>- glue:\*UserDefinedFunction\*<br>- lakeformation:GetDataAccess
- HTTP: `POST /AssumeDecoratedRoleWithSAML` (success 200)
- CLI: `aws lakeformation assume-decorated-role-with-saml`
- boto3: `assume_decorated_role_with_saml` (client `lakeformation`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `lakeformation:GetDataAccess`

Request (`AssumeDecoratedRoleWithSAMLRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SAMLAssertion` | string | body | yes | length 4..100000 | A SAML assertion consisting of an assertion statement for the user who needs temporary credentials. This must match the SAML assertion that was issued to IAM. This must be Base64 encoded. |
| `RoleArn` | string | body | yes | pattern `^arn:aws:iam::[0-9]*:role/` | The role that represents an IAM principal whose scope down policy allows it to call credential vending APIs such as `GetTemporaryTableCredentials`. The caller must also have iam:PassRole permission on this role. |
| `PrincipalArn` | string | body | yes | pattern `^arn:aws:iam::[0-9]*:saml-provider/` | The Amazon Resource Name (ARN) of the SAML provider in IAM that describes the IdP. |
| `DurationSeconds` | integer | body | no | range 900..43200 | The time period, between 900 and 43,200 seconds, for the timeout of the temporary credentials. |

Response (`AssumeDecoratedRoleWithSAMLResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | body |  | The access key ID for the temporary credentials. (The access key consists of an access key ID and a secret key). |
| `SecretAccessKey` | string | body |  | The secret key for the temporary credentials. (The access key consists of an access key ID and a secret key). |
| `SessionToken` | string | body |  | The session token for the temporary credentials. |
| `Expiration` | timestamp | body |  | The date and time when the temporary credentials expire. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `AttachRLSPolicy`

- Attaches a row-level security policy to a resource for a principal. When the principal queries the resource, Lake Formation applies the policy's filter expression so that only the permitted rows are returned.
- HTTP: `POST /AttachRLSPolicy` (success 200)
- CLI: `aws lakeformation attach-rls-policy`
- boto3: `attach_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:AttachRLSPolicy`

Request (`AttachRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy to attach. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The resource to which the row-level security policy is attached. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | no |  | The principal to which the row-level security policy applies. |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  | A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression. |
| `SetDefault` | boolean | body | no |  | Indicates whether this policy becomes the default row-level security policy for the resource. The default policy applies to all principals by default. |

Response (`AttachRLSPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `BatchGrantPermissions`

- Batch operation to grant permissions to the principal.
- HTTP: `POST /BatchGrantPermissions` (success 200)
- CLI: `aws lakeformation batch-grant-permissions`
- boto3: `batch_grant_permissions` (client `lakeformation`)
- IAM actions: `lakeformation:BatchGrantPermissions`

Request (`BatchGrantPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Entries` | list<[BatchPermissionsRequestEntry](shapes-1.md#batchpermissionsrequestentry)> | body | yes |  | A list of up to 20 entries for resource permissions to be granted by batch operation to the principal. |

Response (`BatchGrantPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Failures` | list<[BatchPermissionsFailureEntry](shapes-1.md#batchpermissionsfailureentry)> | body |  | A list of failures to grant permissions to the resources. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `BatchRevokePermissions`

- Batch operation to revoke permissions from the principal.
- HTTP: `POST /BatchRevokePermissions` (success 200)
- CLI: `aws lakeformation batch-revoke-permissions`
- boto3: `batch_revoke_permissions` (client `lakeformation`)
- IAM actions: `lakeformation:BatchRevokePermissions`

Request (`BatchRevokePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Entries` | list<[BatchPermissionsRequestEntry](shapes-1.md#batchpermissionsrequestentry)> | body | yes |  | A list of up to 20 entries for resource permissions to be revoked by batch operation to the principal. |

Response (`BatchRevokePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Failures` | list<[BatchPermissionsFailureEntry](shapes-1.md#batchpermissionsfailureentry)> | body |  | A list of failures to revoke permissions to the resources. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `CancelTransaction`

- Attempts to cancel the specified transaction. Returns an exception if the transaction was previously committed.
- HTTP: `POST /CancelTransaction` (success 200)
- CLI: `aws lakeformation cancel-transaction`
- boto3: `cancel_transaction` (client `lakeformation`)
- IAM actions: `lakeformation:CancelTransaction`

Request (`CancelTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TransactionId` | string | body | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction to cancel. |

Response (`CancelTransactionResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`TransactionCommitInProgressException`](shapes-1.md#transactioncommitinprogressexception), [`TransactionCommittedException`](shapes-1.md#transactioncommittedexception)

### `CommitTransaction`

- Attempts to commit the specified transaction. Returns an exception if the transaction was previously aborted. This API action is idempotent if called multiple times for the same transaction.
- HTTP: `POST /CommitTransaction` (success 200)
- CLI: `aws lakeformation commit-transaction`
- boto3: `commit_transaction` (client `lakeformation`)
- IAM actions: `lakeformation:CommitTransaction`

Request (`CommitTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TransactionId` | string | body | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction to commit. |

Response (`CommitTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransactionStatus` | [TransactionStatus](shapes-1.md#transactionstatus) | body |  | The status of the transaction. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`TransactionCanceledException`](shapes-1.md#transactioncanceledexception)

### `CreateDataCellsFilter`

- Creates a data cell filter to allow one to grant access to certain columns on certain rows.
- HTTP: `POST /CreateDataCellsFilter` (success 200)
- CLI: `aws lakeformation create-data-cells-filter`
- boto3: `create_data_cells_filter` (client `lakeformation`)
- IAM actions: `lakeformation:CreateDataCellsFilter`

Request (`CreateDataCellsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableData` | [DataCellsFilter](shapes-1.md#datacellsfilter) | body | yes |  | A `DataCellsFilter` structure containing information about the data cells filter. |

Response (`CreateDataCellsFilterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `CreateLFTag`

- Creates an LF-tag with the specified name and values.
- HTTP: `POST /CreateLFTag` (success 200)
- CLI: `aws lakeformation create-lf-tag`
- boto3: `create_lf_tag` (client `lakeformation`)
- IAM actions: `lakeformation:CreateLFTag`

Request (`CreateLFTagRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | body | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag. |
| `TagValues` | list<string> | body | yes | length 1..50 | A list of possible values an attribute can take. |

Response (`CreateLFTagResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `CreateLFTagExpression`

- Creates a new LF-Tag expression with the provided name, description, catalog ID, and expression body. This call fails if a LF-Tag expression with the same name already exists in the caller’s account or if the underlying LF-Tags don't exist. To call this API operation, caller needs the following Lake Formation permissions:<br>`CREATE_LF_TAG_EXPRESSION` on the root catalog resource.<br>`GRANT_WITH_LF_TAG_EXPRESSION` on all underlying LF-Tag key:value pairs included in the expression.
- HTTP: `POST /CreateLFTagExpression` (success 200)
- CLI: `aws lakeformation create-lf-tag-expression`
- boto3: `create_lf_tag_expression` (client `lakeformation`)
- IAM actions: `lakeformation:CreateLFTagExpression`

Request (`CreateLFTagExpressionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the expression. |
| `Description` | string | body | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description with information about the LF-Tag expression. |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | body | yes |  | A list of LF-Tag conditions (key-value pairs). |

Response (`CreateLFTagExpressionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `CreateLakeFormationIdentityCenterConfiguration`

- Creates an IAM Identity Center connection with Lake Formation to allow IAM Identity Center users and groups to access Data Catalog resources.
- HTTP: `POST /CreateLakeFormationIdentityCenterConfiguration` (success 200)
- CLI: `aws lakeformation create-lake-formation-identity-center-configuration`
- boto3: `create_lake_formation_identity_center_configuration` (client `lakeformation`)
- IAM actions: `lakeformation:CreateLakeFormationIdentityCenterConfiguration`

Request (`CreateLakeFormationIdentityCenterConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definitions, and other control information to manage your Lake Formation environment. |
| `InstanceArn` | string | body | no |  | The ARN of the IAM Identity Center instance for which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference. |
| `ExternalFiltering` | [ExternalFilteringConfiguration](shapes-1.md#externalfilteringconfiguration) | body | no |  | A list of the account IDs of Amazon Web Services accounts of third-party applications that are allowed to access data managed by Lake Formation. |
| `ShareRecipients` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | body | no | length 0..30 | A list of Amazon Web Services account IDs and/or Amazon Web Services organization/organizational unit ARNs that are allowed to access data managed by Lake Formation.<br>If the `ShareRecipients` list includes valid values, a resource share is created with the principals you want to have access to the resources.<br>If the `ShareRecipients` value is null or the list is empty, no resource share is created. |
| `ServiceIntegrations` | list<[ServiceIntegrationUnion](shapes-1.md#serviceintegrationunion)> | body | no |  | A list of service integrations for enabling trusted identity propagation with external services such as Redshift. |

Response (`CreateLakeFormationIdentityCenterConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | body |  | The Amazon Resource Name (ARN) of the Lake Formation application integrated with IAM Identity Center. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `CreateLakeFormationOptIn`

- Enforce Lake Formation permissions for the given databases, tables, and principals.
- HTTP: `POST /CreateLakeFormationOptIn` (success 200)
- CLI: `aws lakeformation create-lake-formation-opt-in`
- boto3: `create_lake_formation_opt_in` (client `lakeformation`)
- IAM actions: `lakeformation:CreateLakeFormationOptIn`

Request (`CreateLakeFormationOptInRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | yes |  |  |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  |  |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  |  |

Response (`CreateLakeFormationOptInResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `CreateRLSPolicy`

- Creates a row-level security (RLS) policy. A row-level security policy defines a filter expression that Lake Formation evaluates to determine which rows of a table a principal is allowed to see. The policy is created independently of any resource, and is later associated with a resource and principal using `AttachRLSPolicy`.
- HTTP: `POST /CreateRLSPolicy` (success 200)
- CLI: `aws lakeformation create-rls-policy`
- boto3: `create_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:CreateRLSPolicy`

Request (`CreateRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A unique name for the row-level security policy within the Data Catalog. |
| `AttachmentColumns` | list<[Column](shapes-1.md#column)> | body | yes |  | The list of columns that the filter expression references. These columns define the shape of the data that the policy can be attached to. |
| `FilterExpression` | string | body | yes | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A filter predicate, written in a SQL-like syntax, that Lake Formation evaluates against each row. Only the rows for which the expression evaluates to true are returned to the principal. |

Response (`CreateRLSPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `DeleteDataCellsFilter`

- Deletes a data cell filter.
- HTTP: `POST /DeleteDataCellsFilter` (success 200)
- CLI: `aws lakeformation delete-data-cells-filter`
- boto3: `delete_data_cells_filter` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteDataCellsFilter`

Request (`DeleteDataCellsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableCatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to which the table belongs. |
| `DatabaseName` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database in the Glue Data Catalog. |
| `TableName` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A table in the database. |
| `Name` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name given by the user to the data filter cell. |

Response (`DeleteDataCellsFilterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeleteLFTag`

- Deletes an LF-tag by its key name. The operation fails if the specified tag key doesn't exist. When you delete an LF-Tag:<br>- The associated LF-Tag policy becomes invalid.<br>- Resources that had this tag assigned will no longer have the tag policy applied to them.
- HTTP: `POST /DeleteLFTag` (success 200)
- CLI: `aws lakeformation delete-lf-tag`
- boto3: `delete_lf_tag` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteLFTag`

Request (`DeleteLFTagRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | body | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag to delete. |

Response (`DeleteLFTagResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeleteLFTagExpression`

- Deletes the LF-Tag expression. The caller must be a data lake admin or have `DROP` permissions on the LF-Tag expression. Deleting a LF-Tag expression will also delete all `LFTagPolicy` permissions referencing the LF-Tag expression.
- HTTP: `POST /DeleteLFTagExpression` (success 200)
- CLI: `aws lakeformation delete-lf-tag-expression`
- boto3: `delete_lf_tag_expression` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteLFTagExpression`

Request (`DeleteLFTagExpressionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for the LF-Tag expression. |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID in which the LF-Tag expression is saved. |

Response (`DeleteLFTagExpressionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeleteLakeFormationIdentityCenterConfiguration`

- Deletes an IAM Identity Center connection with Lake Formation.
- HTTP: `POST /DeleteLakeFormationIdentityCenterConfiguration` (success 200)
- CLI: `aws lakeformation delete-lake-formation-identity-center-configuration`
- boto3: `delete_lake_formation_identity_center_configuration` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteLakeFormationIdentityCenterConfiguration`

Request (`DeleteLakeFormationIdentityCenterConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definition, and other control information to manage your Lake Formation environment. |

Response (`DeleteLakeFormationIdentityCenterConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeleteLakeFormationOptIn`

- Remove the Lake Formation permissions enforcement of the given databases, tables, and principals.
- HTTP: `POST /DeleteLakeFormationOptIn` (success 200)
- CLI: `aws lakeformation delete-lake-formation-opt-in`
- boto3: `delete_lake_formation_opt_in` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteLakeFormationOptIn`

Request (`DeleteLakeFormationOptInRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | yes |  |  |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  |  |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  |  |

Response (`DeleteLakeFormationOptInResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeleteObjectsOnCancel`

- For a specific governed table, provides a list of Amazon S3 objects that will be written during the current transaction and that can be automatically deleted if the transaction is canceled. Without this call, no Amazon S3 objects are automatically deleted when a transaction cancels.<br>The Glue ETL library function `write_dynamic_frame.from_catalog()` includes an option to automatically call `DeleteObjectsOnCancel` before writes. For more information, see [Rolling Back Amazon S3 Writes](https://docs.aws.amazon.com/lake-formation/latest/dg/transactions-data-operations.html#rolling-back-writes).
- HTTP: `POST /DeleteObjectsOnCancel` (success 200)
- CLI: `aws lakeformation delete-objects-on-cancel`
- boto3: `delete_objects_on_cancel` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteObjectsOnCancel`

Request (`DeleteObjectsOnCancelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Glue data catalog that contains the governed table. Defaults to the current account ID. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database that contains the governed table. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the governed table. |
| `TransactionId` | string | body | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | ID of the transaction that the writes occur in. |
| `Objects` | list<[VirtualObject](shapes-1.md#virtualobject)> | body | yes | length 1..100 | A list of VirtualObject structures, which indicates the Amazon S3 objects to be deleted if the transaction cancels. |

Response (`DeleteObjectsOnCancelResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-1.md#resourcenotreadyexception), [`TransactionCanceledException`](shapes-1.md#transactioncanceledexception), [`TransactionCommittedException`](shapes-1.md#transactioncommittedexception)

### `DeleteRLSPolicy`

- Deletes a row-level security policy. Any active attachments of the policy are automatically removed as part of the deletion, so you do not need to detach the policy first.
- HTTP: `POST /DeleteRLSPolicy` (success 200)
- CLI: `aws lakeformation delete-rls-policy`
- boto3: `delete_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:DeleteRLSPolicy`

Request (`DeleteRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy to delete. |

Response (`DeleteRLSPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DeregisterResource`

- Deregisters the resource as managed by the Data Catalog.<br>When you deregister a path, Lake Formation removes the path from the inline policy attached to your service-linked role.
- HTTP: `POST /DeregisterResource` (success 200)
- CLI: `aws lakeformation deregister-resource`
- boto3: `deregister_resource` (client `lakeformation`)
- IAM actions: `lakeformation:DeregisterResource`

Request (`DeregisterResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource that you want to deregister. |

Response (`DeregisterResourceResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DescribeLakeFormationIdentityCenterConfiguration`

- Retrieves the instance ARN and application ARN for the connection.
- HTTP: `POST /DescribeLakeFormationIdentityCenterConfiguration` (success 200)
- CLI: `aws lakeformation describe-lake-formation-identity-center-configuration`
- boto3: `describe_lake_formation_identity_center_configuration` (client `lakeformation`)
- IAM actions: `lakeformation:DescribeLakeFormationIdentityCenterConfiguration`

Request (`DescribeLakeFormationIdentityCenterConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |

Response (`DescribeLakeFormationIdentityCenterConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | body | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `InstanceArn` | string | body |  | The Amazon Resource Name (ARN) of the connection. |
| `ApplicationArn` | string | body |  | The Amazon Resource Name (ARN) of the Lake Formation application integrated with IAM Identity Center. |
| `ExternalFiltering` | [ExternalFilteringConfiguration](shapes-1.md#externalfilteringconfiguration) | body |  | Indicates if external filtering is enabled. |
| `ShareRecipients` | list<[DataLakePrincipal](shapes-1.md#datalakeprincipal)> | body | length 0..30 | A list of Amazon Web Services account IDs or Amazon Web Services organization/organizational unit ARNs that are allowed to access data managed by Lake Formation.<br>If the `ShareRecipients` list includes valid values, a resource share is created with the principals you want to have access to the resources as the `ShareRecipients`.<br>If the `ShareRecipients` value is null or the list is empty, no resource share is created. |
| `ServiceIntegrations` | list<[ServiceIntegrationUnion](shapes-1.md#serviceintegrationunion)> | body |  | A list of service integrations for enabling trusted identity propagation with external services such as Redshift. |
| `ResourceShare` | string | body |  | The Amazon Resource Name (ARN) of the RAM share. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DescribeResource`

- Retrieves the current data access role for the given resource registered in Lake Formation.
- HTTP: `POST /DescribeResource` (success 200)
- CLI: `aws lakeformation describe-resource`
- boto3: `describe_resource` (client `lakeformation`)
- IAM actions: `lakeformation:DescribeResource`

Request (`DescribeResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The resource ARN. |

Response (`DescribeResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceInfo` | [ResourceInfo](shapes-1.md#resourceinfo) | body |  | A structure containing information about an Lake Formation resource. |

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DescribeTransaction`

- Returns the details of a single transaction.
- HTTP: `POST /DescribeTransaction` (success 200)
- CLI: `aws lakeformation describe-transaction`
- boto3: `describe_transaction` (client `lakeformation`)
- IAM actions: `lakeformation:DescribeTransaction`

Request (`DescribeTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TransactionId` | string | body | yes | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction for which to return status. |

Response (`DescribeTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransactionDescription` | [TransactionDescription](shapes-1.md#transactiondescription) | body |  | Returns a `TransactionDescription` object containing information about the transaction. |

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `DetachRLSPolicy`

- Detaches a row-level security policy from a resource for a principal. After the policy is detached, its filter expression is no longer applied to the principal's queries on that resource.
- HTTP: `POST /DetachRLSPolicy` (success 200)
- CLI: `aws lakeformation detach-rls-policy`
- boto3: `detach_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:DetachRLSPolicy`

Request (`DetachRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy to detach. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The resource from which the row-level security policy is detached. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | no |  | The principal for which the row-level security policy is detached. |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  | A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression. |
| `RemoveDefault` | boolean | body | no |  | Indicates whether to remove this policy as the default row-level security policy for the resource. |

Response (`DetachRLSPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ExtendTransaction`

- Indicates to the service that the specified transaction is still active and should not be treated as idle and aborted.<br>Write transactions that remain idle for a long period are automatically aborted unless explicitly extended.
- HTTP: `POST /ExtendTransaction` (success 200)
- CLI: `aws lakeformation extend-transaction`
- boto3: `extend_transaction` (client `lakeformation`)
- IAM actions: `lakeformation:ExtendTransaction`

Request (`ExtendTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TransactionId` | string | body | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction to extend. |

Response (`ExtendTransactionResponse`):

(no members)

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`TransactionCanceledException`](shapes-1.md#transactioncanceledexception), [`TransactionCommitInProgressException`](shapes-1.md#transactioncommitinprogressexception), [`TransactionCommittedException`](shapes-1.md#transactioncommittedexception)

### `GetDataCellsFilter`

- Returns a data cells filter.
- HTTP: `POST /GetDataCellsFilter` (success 200)
- CLI: `aws lakeformation get-data-cells-filter`
- boto3: `get_data_cells_filter` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataCellsFilter`

Request (`GetDataCellsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableCatalogId` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to which the table belongs. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A database in the Glue Data Catalog. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A table in the database. |
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name given by the user to the data filter cell. |

Response (`GetDataCellsFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCellsFilter` | [DataCellsFilter](shapes-1.md#datacellsfilter) | body |  | A structure that describes certain columns on certain rows. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetDataLakePrincipal`

- Returns the identity of the invoking principal.
- HTTP: `POST /GetDataLakePrincipal` (success 200)
- CLI: `aws lakeformation get-data-lake-principal`
- boto3: `get_data_lake_principal` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataLakePrincipal`

Request (`GetDataLakePrincipalRequest`):

(no members)

Response (`GetDataLakePrincipalResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Identity` | string | body |  | A unique identifier of the invoking principal. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetDataLakeSettings`

- Retrieves the list of the data lake administrators of a Lake Formation-managed data lake.
- HTTP: `POST /GetDataLakeSettings` (success 200)
- CLI: `aws lakeformation get-data-lake-settings`
- boto3: `get_data_lake_settings` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataLakeSettings`

Request (`GetDataLakeSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |

Response (`GetDataLakeSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataLakeSettings` | [DataLakeSettings](shapes-1.md#datalakesettings) | body |  | A structure representing a list of Lake Formation principals designated as data lake administrators. |

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `GetEffectivePermissionsForPath`

- Returns the Lake Formation permissions for a specified table or database resource located at a path in Amazon S3. `GetEffectivePermissionsForPath` will not return databases and tables if the catalog is encrypted.
- HTTP: `POST /GetEffectivePermissionsForPath` (success 200)
- CLI: `aws lakeformation get-effective-permissions-for-path`
- boto3: `get_effective_permissions_for_path` (client `lakeformation`)
- IAM actions: `lakeformation:GetEffectivePermissionsForPath`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetEffectivePermissionsForPathRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource for which you want to get permissions. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return. |

Response (`GetEffectivePermissionsForPathResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Permissions` | list<[PrincipalResourcePermissions](shapes-1.md#principalresourcepermissions)> | body |  | A list of the permissions for the specified table or database resource located at the path in Amazon S3. |
| `NextToken` | string | body |  | A continuation token, if this is not the first call to retrieve this list. |

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetGlueFunctionSessionContext`

- Returns a session context for one or more user-defined functions that an integrated analytics engine runs together in a job. You must have the `EXECUTE` permission on every function in the list.<br>While the session context is in use, if you don't have full `SELECT` permission on a table, the job can read the table only if every function in the session has the `SELECT` permission on it. Lake Formation enforces this check.<br>To use this operation, you must have the `lakeformation:GetDataAccess` permission.
- HTTP: `POST /GetGlueFunctionSessionContext` (success 200)
- CLI: `aws lakeformation get-glue-function-session-context`
- boto3: `get_glue_function_session_context` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataAccess`

Request (`GetGlueFunctionSessionContextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserDefinedFunctionArns` | list<string> | body | yes | length 1..1000 | The ARNs of one or more user-defined functions to include in the session context, each in the format `arn:aws:glue:region:account-id:userDefinedFunction/database-name/function-name`. |
| `DurationSeconds` | integer | body | no | range 60..86400 | The number of seconds the session context is valid. The default is 86,400 (24 hours). |

Response (`GetGlueFunctionSessionContextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SessionContextId` | string | body |  | The ID of the session context. |
| `Expiration` | timestamp | body |  | The date and time when the session context expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetLFTag`

- Returns an LF-tag definition.
- HTTP: `POST /GetLFTag` (success 200)
- CLI: `aws lakeformation get-lf-tag`
- boto3: `get_lf_tag` (client `lakeformation`)
- IAM actions: `lakeformation:GetLFTag`

Request (`GetLFTagRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | body | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag. |

Response (`GetLFTagResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | body | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `TagKey` | string | body | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:\/=+\-@%]*)$` | The key-name for the LF-tag. |
| `TagValues` | list<string> | body | length 1..50 | A list of possible values an attribute can take. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetLFTagExpression`

- Returns the details about the LF-Tag expression. The caller must be a data lake admin or must have `DESCRIBE` permission on the LF-Tag expression resource.
- HTTP: `POST /GetLFTagExpression` (success 200)
- CLI: `aws lakeformation get-lf-tag-expression`
- boto3: `get_lf_tag_expression` (client `lakeformation`)
- IAM actions: `lakeformation:GetLFTagExpression`

Request (`GetLFTagExpressionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for the LF-Tag expression |
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. |

Response (`GetLFTagExpressionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name for the LF-Tag expression. |
| `Description` | string | body | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description with information about the LF-Tag expression. |
| `CatalogId` | string | body | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID in which the LF-Tag expression is saved. |
| `Expression` | list<[LFTag](shapes-1.md#lftag)> | body |  | The body of the LF-Tag expression. It is composed of one or more LF-Tag key-value pairs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetQueryState`

- Returns the state of a query previously submitted. Clients are expected to poll `GetQueryState` to monitor the current state of the planning before retrieving the work units. A query state is only visible to the principal that made the initial call to `StartQueryPlanning`.
- HTTP: `POST /GetQueryState` (success 200)
- CLI: `aws lakeformation get-query-state`
- boto3: `get_query_state` (client `lakeformation`)
- IAM actions: `lakeformation:GetQueryState`

Request (`GetQueryStateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryId` | string | body | yes | length 36..36 | The ID of the plan query operation. |

Response (`GetQueryStateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Error` | string | body |  | An error message when the operation fails. |
| `State` | [QueryStateString](shapes-1.md#querystatestring) | body |  | The state of a query previously submitted. The possible states are:<br>- PENDING: the query is pending.<br>- WORKUNITS_AVAILABLE: some work units are ready for retrieval and execution.<br>- FINISHED: the query planning finished successfully, and all work units are ready for retrieval and execution.<br>- ERROR: an error occurred with the query, such as an invalid query ID or a backend error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `GetQueryStatistics`

- Retrieves statistics on the planning and execution of a query.
- HTTP: `POST /GetQueryStatistics` (success 200)
- CLI: `aws lakeformation get-query-statistics`
- boto3: `get_query_statistics` (client `lakeformation`)
- IAM actions: `lakeformation:GetQueryStatistics`

Request (`GetQueryStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryId` | string | body | yes | length 36..36 | The ID of the plan query operation. |

Response (`GetQueryStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExecutionStatistics` | [ExecutionStatistics](shapes-1.md#executionstatistics) | body |  | An `ExecutionStatistics` structure containing execution statistics. |
| `PlanningStatistics` | [PlanningStatistics](shapes-1.md#planningstatistics) | body |  | A `PlanningStatistics` structure containing query planning statistics. |
| `QuerySubmissionTime` | timestamp | body |  | The time that the query was submitted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredException`](shapes-1.md#expiredexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`StatisticsNotReadyYetException`](shapes-1.md#statisticsnotreadyyetexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetRLSPolicy`

- Returns the definition of a row-level security policy, including its attachment columns and filter expression.
- HTTP: `POST /GetRLSPolicy` (success 200)
- CLI: `aws lakeformation get-rls-policy`
- boto3: `get_rls_policy` (client `lakeformation`)
- IAM actions: `lakeformation:GetRLSPolicy`

Request (`GetRLSPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the row-level security policy to retrieve. |

Response (`GetRLSPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RLSPolicy` | [RLSPolicy](shapes-1.md#rlspolicy) | body |  | An `RLSPolicy` structure containing the definition of the requested row-level security policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetResourceLFTags`

- Returns the LF-tags applied to a resource.
- HTTP: `POST /GetResourceLFTags` (success 200)
- CLI: `aws lakeformation get-resource-lf-tags`
- boto3: `get_resource_lf_tags` (client `lakeformation`)
- IAM actions: `lakeformation:GetResourceLFTags`

Request (`GetResourceLFTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The database, table, or column resource for which you want to return LF-tags. |
| `ShowAssignedLFTags` | boolean | body | no |  | Indicates whether to show the assigned LF-tags. |

Response (`GetResourceLFTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LFTagOnDatabase` | list<[LFTagPair](shapes-1.md#lftagpair)> | body | length 1..50 | A list of LF-tags applied to a database resource. |
| `LFTagsOnTable` | list<[LFTagPair](shapes-1.md#lftagpair)> | body | length 1..50 | A list of LF-tags applied to a table resource. |
| `LFTagsOnColumns` | list<[ColumnLFTag](shapes-1.md#columnlftag)> | body |  | A list of LF-tags applied to a column resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetTableObjects`

- Returns the set of Amazon S3 objects that make up the specified governed table. A transaction ID or timestamp can be specified for time-travel queries.
- HTTP: `POST /GetTableObjects` (success 200)
- CLI: `aws lakeformation get-table-objects`
- boto3: `get_table_objects` (client `lakeformation`)
- IAM actions: `lakeformation:GetTableObjects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetTableObjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog containing the governed table. Defaults to the caller’s account. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database containing the governed table. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The governed table for which to retrieve objects. |
| `TransactionId` | string | body | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to read the governed table contents. If this transaction has aborted, an error is returned. If not set, defaults to the most recent committed transaction. Cannot be specified along with `QueryAsOfTime`. |
| `QueryAsOfTime` | timestamp | body | no |  | The time as of when to read the governed table contents. If not set, the most recent transaction commit time is used. Cannot be specified along with `TransactionId`. |
| `PartitionPredicate` | string | body | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A predicate to filter the objects returned based on the partition keys defined in the governed table.<br>- The comparison operators supported are: =, >, \<, >=, \<=<br>- The logical operators supported are: AND<br>- The data types supported are integer, long, date(yyyy-MM-dd), timestamp(yyyy-MM-dd HH:mm:ssXXX or yyyy-MM-dd HH:mm:ss"), string and decimal. |
| `MaxResults` | integer | body | no | range 1..1000 | Specifies how many values to return in a page. |
| `NextToken` | string | body | no | length 0..4096 | A continuation token if this is not the first call to retrieve these objects. |

Response (`GetTableObjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Objects` | list<[PartitionObjects](shapes-1.md#partitionobjects)> | body |  | A list of objects organized by partition keys. |
| `NextToken` | string | body | length 0..4096 | A continuation token indicating whether additional data is available. |

Errors: [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-1.md#resourcenotreadyexception), [`TransactionCanceledException`](shapes-1.md#transactioncanceledexception), [`TransactionCommittedException`](shapes-1.md#transactioncommittedexception)

### `GetTemporaryDataLocationCredentials`

- Allows a user or application in a secure environment to access data in a specific Amazon S3 location registered with Lake Formation by providing temporary scoped credentials that are limited to the requested data location and the caller's authorized access level.<br>`GetDataAccess` is logged in CloudTrail whenever a principal requests temporary data location credentials to access data in a data lake location that is registered with Lake Formation.<br>The API operation returns an error in the following scenarios:<br>- The data location is not registered with Lake Formation.<br>- No Glue table is associated with the data location.<br>- The caller doesn't have required permissions on the associated table. The caller must have `SELECT` or `SUPER` permissions on the associated table, and credential vending for full table access must be enabled in the data lake settings.<br>For more information, see [Application integration for full table access](https://docs.aws.amazon.com/lake-formation/latest/dg/full-table-credential-vending.html).<br>- The data location is in a different Amazon Web Services Region. Lake Formation doesn't support cross-Region access when vending credentials for a data location. Lake Formation only supports Amazon S3 paths registered within the same Region as the API call.
- HTTP: `POST /GetTemporaryDataLocationCredentials` (success 200)
- CLI: `aws lakeformation get-temporary-data-location-credentials`
- boto3: `get_temporary_data_location_credentials` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataAccess`

Request (`GetTemporaryDataLocationCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DurationSeconds` | integer | body | no | range 900..43200 | The time period, between 900 and 43,200 seconds, for the timeout of the temporary credentials. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | body | no |  |  |
| `DataLocations` | list<string> | body | no |  | The Amazon S3 data location that you want to access. |
| `CredentialsScope` | [CredentialsScope](shapes-1.md#credentialsscope) | body | no |  | The credential scope is determined by the caller's Lake Formation permission on the associated table. Credential scope can be either:<br>- READ - Provides read-only access to the data location.<br>- READ_WRITE - Provides both read and write access to the data location. |

Response (`GetTemporaryDataLocationCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [TemporaryCredentials](shapes-1.md#temporarycredentials) | body |  |  |
| `AccessibleDataLocations` | list<string> | body |  | Refers to the Amazon S3 locations that can be accessed through the `GetTemporaryCredentialsForLocation` API operation. |
| `CredentialsScope` | [CredentialsScope](shapes-1.md#credentialsscope) | body |  | The credential scope is determined by the caller's Lake Formation permission on the associated table. Credential scope can be either:<br>- READ - Provides read-only access to the data location.<br>- READ_WRITE - Provides both read and write access to the data location. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetTemporaryGlueFunctionCredentials`

- Returns temporary credentials that you can use to download the artifacts of a user-defined function whose `GovernanceMode` is `LAKE_FORMATION`. Lake Formation assumes the role that you registered for the function's `ArtifactLocation`. The credentials have read-only access to that location in Amazon S3.<br>To use this operation, you must have the `EXECUTE` permission on the function.
- HTTP: `POST /GetTemporaryGlueFunctionCredentials` (success 200)
- CLI: `aws lakeformation get-temporary-glue-function-credentials`
- boto3: `get_temporary_glue_function_credentials` (client `lakeformation`)
- IAM actions: `lakeformation:GetDataAccess`

Request (`GetTemporaryGlueFunctionCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UserDefinedFunctionArn` | string | body | yes |  | The ARN of the user-defined function whose artifacts you want to download, in the format `arn:aws:glue:region:account-id:userDefinedFunction/database-name/function-name`. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | body | no |  | Context for the request, such as the column names and query ID, that Lake Formation uses for auditing. |

Response (`GetTemporaryGlueFunctionCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | body |  | The access key ID for the temporary credentials. |
| `SecretAccessKey` | string | body |  | The secret key for the temporary credentials. |
| `SessionToken` | string | body |  | The session token for the temporary credentials. |
| `Expiration` | timestamp | body |  | The date and time when the temporary credentials expire. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `GetTemporaryGluePartitionCredentials`

- This API is identical to `GetTemporaryTableCredentials` except that this is used when the target Data Catalog resource is of type Partition. Lake Formation restricts the permission of the vended credentials with the same scope down policy which restricts access to a single Amazon S3 prefix.
- HTTP: `POST /GetTemporaryGluePartitionCredentials` (success 200)
- CLI: `aws lakeformation get-temporary-glue-partition-credentials`
- boto3: `get_temporary_glue_partition_credentials` (client `lakeformation`)
- IAM actions: `lakeformation:GetTemporaryGluePartitionCredentials`

Request (`GetTemporaryGluePartitionCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableArn` | string | body | yes |  | The ARN of the partitions' table. |
| `Partition` | [PartitionValueList](shapes-1.md#partitionvaluelist) | body | yes |  | A list of partition values identifying a single partition. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | body | no |  | Filters the request based on the user having been granted a list of specified permissions on the requested resource(s). |
| `DurationSeconds` | integer | body | no | range 900..43200 | The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | body | no |  | A structure representing context to access a resource (column names, query ID, etc). |
| `SupportedPermissionTypes` | list<[PermissionType](shapes-1.md#permissiontype)> | body | no | length 1..255 | A list of supported permission types for the partition. Valid values are `COLUMN_PERMISSION` and `CELL_FILTER_PERMISSION`. |

Response (`GetTemporaryGluePartitionCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | body |  | The access key ID for the temporary credentials. |
| `SecretAccessKey` | string | body |  | The secret key for the temporary credentials. |
| `SessionToken` | string | body |  | The session token for the temporary credentials. |
| `Expiration` | timestamp | body |  | The date and time when the temporary credentials expire. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`PermissionTypeMismatchException`](shapes-1.md#permissiontypemismatchexception)

### `GetTemporaryGlueTableCredentials`

- Allows a caller in a secure environment to assume a role with permission to access Amazon S3. In order to vend such credentials, Lake Formation assumes the role associated with a registered location, for example an Amazon S3 bucket, with a scope down policy which restricts the access to a single prefix.<br>To call this API, the role that the service assumes must have `lakeformation:GetDataAccess` permission on the resource.
- HTTP: `POST /GetTemporaryGlueTableCredentials` (success 200)
- CLI: `aws lakeformation get-temporary-glue-table-credentials`
- boto3: `get_temporary_glue_table_credentials` (client `lakeformation`)
- IAM actions: `lakeformation:GetTemporaryGlueTableCredentials`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `lakeformation:GetDataAccess`

Request (`GetTemporaryGlueTableCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableArn` | string | body | yes |  | The ARN identifying a table in the Data Catalog for the temporary credentials request. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | body | no |  | Filters the request based on the user having been granted a list of specified permissions on the requested resource(s). |
| `DurationSeconds` | integer | body | no | range 900..43200 | The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | body | no |  | A structure representing context to access a resource (column names, query ID, etc). |
| `SupportedPermissionTypes` | list<[PermissionType](shapes-1.md#permissiontype)> | body | no | length 1..255 | A list of supported permission types for the table. Valid values are `COLUMN_PERMISSION` and `CELL_FILTER_PERMISSION`. |
| `S3Path` | string | body | no |  | The Amazon S3 path for the table. |
| `QuerySessionContext` | [QuerySessionContext](shapes-1.md#querysessioncontext) | body | no |  | A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context. |

Response (`GetTemporaryGlueTableCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | body |  | The access key ID for the temporary credentials. |
| `SecretAccessKey` | string | body |  | The secret key for the temporary credentials. |
| `SessionToken` | string | body |  | The session token for the temporary credentials. |
| `Expiration` | timestamp | body |  | The date and time when the temporary credentials expire. |
| `VendedS3Path` | list<string> | body |  | The Amazon S3 path for the temporary credentials. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`PermissionTypeMismatchException`](shapes-1.md#permissiontypemismatchexception)

### `GetWorkUnitResults`

- Returns the work units resulting from the query. Work units can be executed in any order and in parallel.
- HTTP: `POST /GetWorkUnitResults` (success 200)
- CLI: `aws lakeformation get-work-unit-results`
- boto3: `get_work_unit_results` (client `lakeformation`)
- IAM actions: `lakeformation:GetWorkUnitResults`

Request (`GetWorkUnitResultsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryId` | string | body | yes | length 36..36 | The ID of the plan query operation for which to get results. |
| `WorkUnitId` | long | body | yes | range 0..; model default `0` | The work unit ID for which to get results. Value generated by enumerating `WorkUnitIdMin` to `WorkUnitIdMax` (inclusive) from the `WorkUnitRange` in the output of `GetWorkUnits`. |
| `WorkUnitToken` | string | body | yes | length 1..; sensitive | A work token used to query the execution service. Token output from `GetWorkUnits`. |

Response (`GetWorkUnitResultsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResultStream` | blob | payload | model default `""` | Rows returned from the `GetWorkUnitResults` operation as a stream of Apache Arrow v1.0 messages. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredException`](shapes-1.md#expiredexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetWorkUnits`

- Retrieves the work units generated by the `StartQueryPlanning` operation.
- HTTP: `POST /GetWorkUnits` (success 200)
- CLI: `aws lakeformation get-work-units`
- boto3: `get_work_units` (client `lakeformation`)
- IAM actions: `lakeformation:GetWorkUnits`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `WorkUnitRanges`, pageSize `PageSize`

Request (`GetWorkUnitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | A continuation token, if this is a continuation call. |
| `PageSize` | integer | body | no |  | The size of each page to get in the Amazon Web Services service call. This does not affect the number of items returned in the command's output. Setting a smaller page size results in more calls to the Amazon Web Services service, retrieving fewer items in each call. This can help prevent the Amazon Web Services service calls from timing out. |
| `QueryId` | string | body | yes | length 36..36 | The ID of the plan query operation. |

Response (`GetWorkUnitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |
| `QueryId` | string | body |  | The ID of the plan query operation. |
| `WorkUnitRanges` | list<[WorkUnitRange](shapes-1.md#workunitrange)> | body |  | A `WorkUnitRangeList` object that specifies the valid range of work unit IDs for querying the execution service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredException`](shapes-1.md#expiredexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`WorkUnitsNotReadyYetException`](shapes-1.md#workunitsnotreadyyetexception)

### `GrantPermissions`

- Grants permissions to the principal to access metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3.<br>For information about permissions, see [Security and Access Control to Metadata and Data](https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html).
- HTTP: `POST /GrantPermissions` (success 200)
- CLI: `aws lakeformation grant-permissions`
- boto3: `grant_permissions` (client `lakeformation`)
- IAM actions: `lakeformation:GrantPermissions`

Request (`GrantPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | yes |  | The principal to be granted the permissions on the resource. Supported principals are IAM users or IAM roles, and they are defined by their principal type and their ARN.<br>Note that if you define a resource with a particular ARN, then later delete, and recreate a resource with that same ARN, the resource maintains the permissions already granted. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The resource to which permissions are to be granted. Resources in Lake Formation are the Data Catalog, databases, and tables. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | body | yes |  | The permissions granted to the principal on the resource. Lake Formation defines privileges to grant and revoke access to metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3. Lake Formation requires that each principal be authorized to perform a specific task on Lake Formation resources. |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  |  |
| `PermissionsWithGrantOption` | list<[Permission](shapes-1.md#permission)> | body | no |  | Indicates a list of the granted permissions that the principal may pass to other users. These permissions may only be a subset of the permissions granted in the `Privileges`. |

Response (`GrantPermissionsResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListDataCellsFilter`

- Lists all the data cell filters on a table.
- HTTP: `POST /ListDataCellsFilter` (success 200)
- CLI: `aws lakeformation list-data-cells-filter`
- boto3: `list_data_cells_filter` (client `lakeformation`)
- IAM actions: `lakeformation:ListDataCellsFilter`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataCellsFilters`, pageSize `MaxResults`

Request (`ListDataCellsFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Table` | [TableResource](shapes-1.md#tableresource) | body | no |  | A table in the Glue Data Catalog. |
| `NextToken` | string | body | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum size of the response. |

Response (`ListDataCellsFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCellsFilters` | list<[DataCellsFilter](shapes-1.md#datacellsfilter)> | body |  | A list of `DataCellFilter` structures. |
| `NextToken` | string | body |  | A continuation token, if not all requested data cell filters have been returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListLFTagExpressions`

- Returns the LF-Tag expressions in caller’s account filtered based on caller's permissions. Data Lake and read only admins implicitly can see all tag expressions in their account, else caller needs DESCRIBE permissions on tag expression.
- HTTP: `POST /ListLFTagExpressions` (success 200)
- CLI: `aws lakeformation list-lf-tag-expressions`
- boto3: `list_lf_tag_expressions` (client `lakeformation`)
- IAM actions: `lakeformation:ListLFTagExpressions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LFTagExpressions`, pageSize `MaxResults`

Request (`ListLFTagExpressionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |

Response (`ListLFTagExpressionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LFTagExpressions` | list<[LFTagExpression](shapes-1.md#lftagexpression)> | body |  | Logical expressions composed of one more LF-Tag key-value pairs. |
| `NextToken` | string | body |  | A continuation token, if this is not the first call to retrieve this list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListLFTags`

- Lists LF-tags that the requester has permission to view.
- HTTP: `POST /ListLFTags` (success 200)
- CLI: `aws lakeformation list-lf-tags`
- boto3: `list_lf_tags` (client `lakeformation`)
- IAM actions: `lakeformation:ListLFTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LFTags`, pageSize `MaxResults`

Request (`ListLFTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `ResourceShareType` | [ResourceShareType](shapes-1.md#resourcesharetype) | body | no |  | If resource share type is `ALL`, returns both in-account LF-tags and shared LF-tags that the requester has permission to view. If resource share type is `FOREIGN`, returns all share LF-tags that the requester can view. If no resource share type is passed, lists LF-tags in the given catalog ID that the requester has permission to view. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |

Response (`ListLFTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LFTags` | list<[LFTagPair](shapes-1.md#lftagpair)> | body | length 1..50 | A list of LF-tags that the requested has permission to view. |
| `NextToken` | string | body |  | A continuation token, present if the current list segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListLakeFormationOptIns`

- Retrieve the current list of resources and principals that are opt in to enforce Lake Formation permissions.
- HTTP: `POST /ListLakeFormationOptIns` (success 200)
- CLI: `aws lakeformation list-lake-formation-opt-ins`
- boto3: `list_lake_formation_opt_ins` (client `lakeformation`)
- IAM actions: `lakeformation:ListLakeFormationOptIns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLakeFormationOptInsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | no |  |  |
| `Resource` | [Resource](shapes-1.md#resource) | body | no |  | A structure for the resource. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |

Response (`ListLakeFormationOptInsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LakeFormationOptInsInfoList` | list<[LakeFormationOptInsInfo](shapes-1.md#lakeformationoptinsinfo)> | body |  | A list of principal-resource pairs that have Lake Formation permissins enforced. |
| `NextToken` | string | body |  | A continuation token, if this is not the first call to retrieve this list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListPermissions`

- Returns a list of the principal permissions on the resource, filtered by the permissions of the caller. For example, if you are granted an ALTER permission, you are able to see only the principal permissions for ALTER.<br>This operation returns only those permissions that have been explicitly granted. If both `Principal` and `Resource` parameters are provided, the response returns effective permissions rather than the explicitly granted permissions.<br>For information about permissions, see [Security and Access Control to Metadata and Data](https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html).
- HTTP: `POST /ListPermissions` (success 200)
- CLI: `aws lakeformation list-permissions`
- boto3: `list_permissions` (client `lakeformation`)
- IAM actions: `lakeformation:ListPermissions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | no |  | Specifies a principal to filter the permissions returned. |
| `ResourceType` | [DataLakeResourceType](shapes-1.md#datalakeresourcetype) | body | no |  | Specifies a resource type to filter the permissions returned. |
| `Resource` | [Resource](shapes-1.md#resource) | body | no |  | A resource where you will get a list of the principal permissions.<br>This operation does not support getting privileges on a table with columns. Instead, call this operation on the table, and the operation returns the table and the table w columns. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve this list. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results to return. |
| `IncludeRelated` | string | body | no | length 1..5; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Indicates that related permissions should be included in the results when listing permissions on a table resource.<br>Set the field to `TRUE` to show the cell filters on a table resource. Default is `FALSE`. The Principal parameter must not be specified when requesting cell filter information. |

Response (`ListPermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PrincipalResourcePermissions` | list<[PrincipalResourcePermissions](shapes-1.md#principalresourcepermissions)> | body |  | A list of principals and their permissions on the resource for the specified principal and resource types. |
| `NextToken` | string | body |  | A continuation token, if this is not the first call to retrieve this list. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListRLSPolicies`

- Lists the row-level security policies in the Data Catalog.
- HTTP: `POST /ListRLSPolicies` (success 200)
- CLI: `aws lakeformation list-rls-policies`
- boto3: `list_rls_policies` (client `lakeformation`)
- IAM actions: `lakeformation:ListRLSPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RLSPolicies`, pageSize `MaxResults`

Request (`ListRLSPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of row-level security policies to return in a single response. |
| `NextToken` | string | body | no |  | A continuation token, if this is a continuation call. |

Response (`ListRLSPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RLSPolicies` | list<[RLSPolicy](shapes-1.md#rlspolicy)> | body |  | A list of `RLSPolicy` structures. |
| `NextToken` | string | body |  | A continuation token, if not all row-level security policies have been returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListRLSPolicyAttachments`

- Lists the row-level security policy attachments in the Data Catalog. You can filter the results by resource, principal, or policy name.
- HTTP: `POST /ListRLSPolicyAttachments` (success 200)
- CLI: `aws lakeformation list-rls-policy-attachments`
- boto3: `list_rls_policy_attachments` (client `lakeformation`)
- IAM actions: `lakeformation:ListRLSPolicyAttachments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RLSPolicyAttachments`, pageSize `MaxResults`

Request (`ListRLSPolicyAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | [Resource](shapes-1.md#resource) | body | no |  | If specified, returns only the attachments for the given resource. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | no |  | If specified, returns only the attachments for the given principal. |
| `PolicyName` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | If specified, returns only the attachments for the row-level security policy with this name. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of attachments to return in a single response. |
| `NextToken` | string | body | no |  | A continuation token, if this is a continuation call. |

Response (`ListRLSPolicyAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RLSPolicyAttachments` | list<[RLSPolicyAttachment](shapes-1.md#rlspolicyattachment)> | body |  | A list of `RLSPolicyAttachment` structures. |
| `NextToken` | string | body |  | A continuation token, if not all attachments have been returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListResources`

- Lists the resources registered to be managed by the Data Catalog.
- HTTP: `POST /ListResources` (success 200)
- CLI: `aws lakeformation list-resources`
- boto3: `list_resources` (client `lakeformation`)
- IAM actions: `lakeformation:ListResources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FilterConditionList` | list<[FilterCondition](shapes-1.md#filtercondition)> | body | no | length 1..20 | Any applicable row-level and/or column-level filtering conditions for the resources. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of resource results. |
| `NextToken` | string | body | no |  | A continuation token, if this is not the first call to retrieve these resources. |

Response (`ListResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceInfoList` | list<[ResourceInfo](shapes-1.md#resourceinfo)> | body |  | A summary of the data lake resources. |
| `NextToken` | string | body |  | A continuation token, if this is not the first call to retrieve these resources. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `ListTableStorageOptimizers`

- Returns the configuration of all storage optimizers associated with a specified table.
- HTTP: `POST /ListTableStorageOptimizers` (success 200)
- CLI: `aws lakeformation list-table-storage-optimizers`
- boto3: `list_table_storage_optimizers` (client `lakeformation`)
- IAM actions: `lakeformation:ListTableStorageOptimizers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTableStorageOptimizersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the database where the table is present. |
| `TableName` | string | body | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the table. |
| `StorageOptimizerType` | [OptimizerType](shapes-1.md#optimizertype) | body | no |  | The specific type of storage optimizers to list. The supported value is `compaction`. |
| `MaxResults` | integer | body | no | range 1..1000 | The number of storage optimizers to return on each call. |
| `NextToken` | string | body | no |  | A continuation token, if this is a continuation call. |

Response (`ListTableStorageOptimizersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StorageOptimizerList` | list<[StorageOptimizer](shapes-1.md#storageoptimizer)> | body |  | A list of the storage optimizers associated with a table. |
| `NextToken` | string | body |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListTransactions`

- Returns metadata about transactions and their status. To prevent the response from growing indefinitely, only uncommitted transactions and those available for time-travel queries are returned.<br>This operation can help you identify uncommitted transactions or to get information about transactions.
- HTTP: `POST /ListTransactions` (success 200)
- CLI: `aws lakeformation list-transactions`
- boto3: `list_transactions` (client `lakeformation`)
- IAM actions: `lakeformation:ListTransactions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTransactionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog for which to list transactions. Defaults to the account ID of the caller. |
| `StatusFilter` | [TransactionStatusFilter](shapes-1.md#transactionstatusfilter) | body | no |  | A filter indicating the status of transactions to return. Options are ALL \| COMPLETED \| COMMITTED \| ABORTED \| ACTIVE. The default is `ALL`. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of transactions to return in a single call. |
| `NextToken` | string | body | no | length 0..4096 | A continuation token if this is not the first call to retrieve transactions. |

Response (`ListTransactionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Transactions` | list<[TransactionDescription](shapes-1.md#transactiondescription)> | body |  | A list of transactions. The record for each transaction is a `TransactionDescription` object. |
| `NextToken` | string | body | length 0..4096 | A continuation token indicating whether additional data is available. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `PutDataLakeSettings`

- Sets the list of data lake administrators who have admin privileges on all resources managed by Lake Formation. For more information on admin privileges, see [Granting Lake Formation Permissions](https://docs.aws.amazon.com/lake-formation/latest/dg/lake-formation-permissions.html).<br>This API replaces the current list of data lake admins with the new list being passed. To add an admin, fetch the current list and add the new admin to that list and pass that list in this API.
- HTTP: `POST /PutDataLakeSettings` (success 200)
- CLI: `aws lakeformation put-data-lake-settings`
- boto3: `put_data_lake_settings` (client `lakeformation`)
- IAM actions: `lakeformation:PutDataLakeSettings`

Request (`PutDataLakeSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `DataLakeSettings` | [DataLakeSettings](shapes-1.md#datalakesettings) | body | yes |  | A structure representing a list of Lake Formation principals designated as data lake administrators. |

Response (`PutDataLakeSettingsResponse`):

(no members)

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `RegisterResource`

- Registers the resource as managed by the Data Catalog.<br>To add or update data, Lake Formation needs read/write access to the chosen data location. Choose a role that you know has permission to do this, or choose the AWSServiceRoleForLakeFormationDataAccess service-linked role. When you register the first Amazon S3 path, the service-linked role and a new inline policy are created on your behalf. Lake Formation adds the first path to the inline policy and attaches it to the service-linked role. When you register subsequent paths, Lake Formation adds the path to the existing policy.<br>The following request registers a new location and gives Lake Formation permission to use the service-linked role to access that location.<br>`ResourceArn = arn:aws:s3:::my-bucket/ UseServiceLinkedRole = true`<br>If `UseServiceLinkedRole` is not set to true, you must provide or set the `RoleArn`:<br>`arn:aws:iam::12345:role/my-data-access-role`
- HTTP: `POST /RegisterResource` (success 200)
- CLI: `aws lakeformation register-resource`
- boto3: `register_resource` (client `lakeformation`)
- IAM actions: `lakeformation:RegisterResource`

Request (`RegisterResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the resource that you want to register. |
| `UseServiceLinkedRole` | boolean | body | no |  | Designates an Identity and Access Management (IAM) service-linked role by registering this role with the Data Catalog. A service-linked role is a unique type of IAM role that is linked directly to Lake Formation.<br>For more information, see [Using Service-Linked Roles for Lake Formation](https://docs.aws.amazon.com/lake-formation/latest/dg/service-linked-roles.html). |
| `RoleArn` | string | body | no | pattern `^arn:aws:iam::[0-9]*:role/` | The identifier for the role that registers the resource. |
| `WithFederation` | boolean | body | no |  | Whether or not the resource is a federated resource. |
| `HybridAccessEnabled` | boolean | body | no |  | Specifies whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. |
| `WithPrivilegedAccess` | boolean | body | no | model default `false` | Grants the calling principal the permissions to perform all supported Lake Formation operations on the registered data location. |
| `ExpectedResourceOwnerAccount` | string | body | no | pattern `^\d{12}$` | The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. |

Response (`RegisterResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception), [`ResourceNumberLimitExceededException`](shapes-1.md#resourcenumberlimitexceededexception)

### `RemoveLFTagsFromResource`

- Removes an LF-tag from the resource. Only database, table, or tableWithColumns resource are allowed. To tag columns, use the column inclusion list in `tableWithColumns` to specify column input.
- HTTP: `POST /RemoveLFTagsFromResource` (success 200)
- CLI: `aws lakeformation remove-lf-tags-from-resource`
- boto3: `remove_lf_tags_from_resource` (client `lakeformation`)
- IAM actions: `lakeformation:RemoveLFTagsFromResource`

Request (`RemoveLFTagsFromResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The database, table, or column resource where you want to remove an LF-tag. |
| `LFTags` | list<[LFTagPair](shapes-1.md#lftagpair)> | body | yes | length 1..50 | The LF-tags to be removed from the resource. |

Response (`RemoveLFTagsFromResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Failures` | list<[LFTagError](shapes-1.md#lftagerror)> | body |  | A list of failures to untag a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-1.md#glueencryptionexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationTimeoutException`](shapes-1.md#operationtimeoutexception)

### `RevokePermissions`

- Revokes permissions to the principal to access metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3.
- HTTP: `POST /RevokePermissions` (success 200)
- CLI: `aws lakeformation revoke-permissions`
- boto3: `revoke_permissions` (client `lakeformation`)
- IAM actions: `lakeformation:RevokePermissions`

Request (`RevokePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogId` | string | body | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. |
| `Principal` | [DataLakePrincipal](shapes-1.md#datalakeprincipal) | body | yes |  | The principal to be revoked permissions on the resource. |
| `Resource` | [Resource](shapes-1.md#resource) | body | yes |  | The resource to which permissions are to be revoked. |
| `Permissions` | list<[Permission](shapes-1.md#permission)> | body | yes |  | The permissions revoked to the principal on the resource. For information about permissions, see [Security and Access Control to Metadata and Data](https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html). |
| `Condition` | [Condition](shapes-1.md#condition) | body | no |  |  |
| `PermissionsWithGrantOption` | list<[Permission](shapes-1.md#permission)> | body | no |  | Indicates a list of permissions for which to revoke the grant option allowing the principal to pass permissions to other principals. |

Response (`RevokePermissionsResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`EntityNotFoundException`](shapes-1.md#entitynotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lakeformation/service/2017-03-31/lakeformation-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lakeformation.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `AddLFTagsToResource`: `lakeformation:AddLFTagsToResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_AddLFTagsToResource.html) | `CancelTransaction`: `lakeformation:CancelTransaction` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_CancelTransaction.html) | `CommitTransaction`: `lakeformation:CommitTransaction` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_CommitTransaction.html) | `CreateLFTag`: `lakeformation:CreateLFTag` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_CreateLFTag.html) | `DeleteLFTag`: `lakeformation:DeleteLFTag` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_DeleteLFTag.html) | `DeleteObjectsOnCancel`: `lakeformation:DeleteObjectsOnCancel` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_DeleteObjectsOnCancel.html) | `DeregisterResource`: `lakeformation:DeregisterResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_DeregisterResource.html) | `DescribeResource`: `lakeformation:DescribeResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_DescribeResource.html) | `DescribeTransaction`: `lakeformation:DescribeTransaction` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_DescribeTransaction.html) | `ExtendTransaction`: `lakeformation:ExtendTransaction` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_ExtendTransaction.html) | `GetLFTag`: `lakeformation:GetLFTag` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetLFTag.html) | `GetResourceLFTags`: `lakeformation:GetResourceLFTags` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetResourceLFTags.html) | `GetTableObjects`: `lakeformation:GetTableObjects` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTableObjects.html) | `GetTemporaryGluePartitionCredentials`: `lakeformation:GetTemporaryGluePartitionCredentials` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryGluePartitionCredentials.html) | `GetTemporaryGlueTableCredentials`: `lakeformation:GetTemporaryGlueTableCredentials` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryGlueTableCredentials.html) | `GrantPermissions`: `lakeformation:GrantPermissions` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GrantPermissions.html) | `ListLFTags`: `lakeformation:ListLFTags` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_ListLFTags.html) | `ListResources`: `lakeformation:ListResources` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_ListResources.html) | `ListTableStorageOptimizers`: `lakeformation:ListTableStorageOptimizers` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_ListTableStorageOptimizers.html) | `ListTransactions`: `lakeformation:ListTransactions` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_ListTransactions.html) | `RegisterResource`: `lakeformation:RegisterResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_RegisterResource.html) | `RemoveLFTagsFromResource`: `lakeformation:RemoveLFTagsFromResource` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_RemoveLFTagsFromResource.html) | `RevokePermissions`: `lakeformation:RevokePermissions` (linked to https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_RevokePermissions.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lakeformation/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the model documentation of `GetTemporaryDataLocationCredentialsRequest.CredentialsScope` and `GetTemporaryDataLocationCredentialsResponse.CredentialsScope` names the value `READ_WRITE`; the enum [CredentialsScope](shapes-1.md#credentialsscope) that both members target has the values `READ` and `READWRITE` (no `READ_WRITE`), and the Lake Formation API Reference page for `GetTemporaryDataLocationCredentials` (https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryDataLocationCredentials.html, retrieved 2026-12-19) lists "Valid Values: READ | READWRITE" for both. Use `READWRITE`. The tables keep the model text.
- Source inconsistency: the model documentation of `GetTemporaryGluePartitionCredentialsRequest.DurationSeconds` says "The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials.", while the member's own `smithy.api#range` (on its target `CredentialTimeoutDurationSecondInteger`) is 900..43200; the documentation of `DurationSeconds` in `AssumeDecoratedRoleWithSAMLRequest` and `GetTemporaryDataLocationCredentialsRequest`, which use the same target, says "between 900 and 43,200 seconds". The Lake Formation API Reference page for `GetTemporaryGluePartitionCredentials` (https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryGluePartitionCredentials.html, retrieved 2026-12-19) repeats the 21,600 text and gives "Valid Range: Minimum value of 900. Maximum value of 43200.". The sources do not say which limit the service enforces. The table keeps the model text.
- Source inconsistency: the model documentation of `GetTemporaryGlueTableCredentialsRequest.DurationSeconds` says "The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials.", while the member's own `smithy.api#range` (on its target `CredentialTimeoutDurationSecondInteger`) is 900..43200; the documentation of `DurationSeconds` in `AssumeDecoratedRoleWithSAMLRequest` and `GetTemporaryDataLocationCredentialsRequest`, which use the same target, says "between 900 and 43,200 seconds". The Lake Formation API Reference page for `GetTemporaryGlueTableCredentials` (https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryGlueTableCredentials.html, retrieved 2026-12-19) repeats the 21,600 text and gives "Valid Range: Minimum value of 900. Maximum value of 43200.". The sources do not say which limit the service enforces. The table keeps the model text.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lakeformation/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
