---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/athena/service/2017-05-18/athena-2017-05-18.json
---

# Amazon Athena operations (athena) (part 1/2)

## Signature / Usage

Operations of `athena` (sdkId `Athena`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetNamedQuery`, built from the `smithy.api#http` trait; no values or body.

```http
POST /batch-get-named-queries HTTP/1.1
```

## Options / Props

### `BatchGetNamedQuery`

- Returns the details of a single named query or a list of up to 50 queries, which you provide as an array of query ID strings. Requires you to have access to the workgroup in which the queries were saved. Use ListNamedQueriesInput to get the list of named query IDs in the specified workgroup. If information could not be retrieved for a submitted query ID, information about the query ID submitted is listed under UnprocessedNamedQueryId. Named queries differ from executed queries. Use BatchGetQueryExecutionInput to get details about each unique query execution, and ListQueryExecutionsInput to get a list of query execution IDs.
- HTTP: `POST /batch-get-named-queries` (success 200)
- CLI: `aws athena batch-get-named-query`
- boto3: `batch_get_named_query` (client `athena`)
- IAM actions: `athena:BatchGetNamedQuery`

Request (`BatchGetNamedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NamedQueryIds` | list<string> | body | yes | length 1..50 | An array of query IDs. |

Response (`BatchGetNamedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NamedQueries` | list<[NamedQuery](shapes-1.md#namedquery)> | body |  | Information about the named query IDs submitted. |
| `UnprocessedNamedQueryIds` | list<[UnprocessedNamedQueryId](shapes-1.md#unprocessednamedqueryid)> | body |  | Information about provided query IDs. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `BatchGetPreparedStatement`

- Returns the details of a single prepared statement or a list of up to 256 prepared statements for the array of prepared statement names that you provide. Requires you to have access to the workgroup to which the prepared statements belong. If a prepared statement cannot be retrieved for the name specified, the statement is listed in `UnprocessedPreparedStatementNames`.
- HTTP: `POST /workgroups/{WorkGroup}/batch-get-prepared-statements` (success 200)
- CLI: `aws athena batch-get-prepared-statement`
- boto3: `batch_get_prepared_statement` (client `athena`)
- IAM actions: `athena:BatchGetPreparedStatement`

Request (`BatchGetPreparedStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PreparedStatementNames` | list<string> | body | yes |  | A list of prepared statement names to return. |
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup to which the prepared statements belong. |

Response (`BatchGetPreparedStatementOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PreparedStatements` | list<[PreparedStatement](shapes-1.md#preparedstatement)> | body |  | The list of prepared statements returned. |
| `UnprocessedPreparedStatementNames` | list<[UnprocessedPreparedStatementName](shapes-1.md#unprocessedpreparedstatementname)> | body |  | A list of one or more prepared statements that were requested but could not be returned. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `BatchGetQueryExecution`

- Returns the details of a single query execution or a list of up to 50 query executions, which you provide as an array of query execution ID strings. Requires you to have access to the workgroup in which the queries ran. To get a list of query execution IDs, use ListQueryExecutionsInput$WorkGroup. Query executions differ from named (saved) queries. Use BatchGetNamedQueryInput to get details about named queries.
- HTTP: `POST /batch-get-query-executions` (success 200)
- CLI: `aws athena batch-get-query-execution`
- boto3: `batch_get_query_execution` (client `athena`)
- IAM actions: `athena:BatchGetQueryExecution`

Request (`BatchGetQueryExecutionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryExecutionIds` | list<string> | body | yes | length 1..50 | An array of query execution IDs. |

Response (`BatchGetQueryExecutionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutions` | list<[QueryExecution](shapes-1.md#queryexecution)> | body |  | Information about a query execution. |
| `UnprocessedQueryExecutionIds` | list<[UnprocessedQueryExecutionId](shapes-1.md#unprocessedqueryexecutionid)> | body |  | Information about the query executions that failed to run. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CancelCapacityReservation`

- Cancels the capacity reservation with the specified name. Cancelled reservations remain in your account and will be deleted 45 days after cancellation. During the 45 days, you cannot re-purpose or reuse a reservation that has been cancelled, but you can refer to its tags and view it for historical reference.
- HTTP: `POST /capacity-reservations/{Name}/cancel` (success 200)
- CLI: `aws athena cancel-capacity-reservation`
- boto3: `cancel_capacity_reservation` (client `athena`)
- IAM actions: `athena:CancelCapacityReservation`
- Idempotent

Request (`CancelCapacityReservationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation to cancel. |

Response (`CancelCapacityReservationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateCapacityReservation`

- Creates a capacity reservation with the specified name and number of requested data processing units.
- HTTP: `POST /capacity-reservations` (success 200)
- CLI: `aws athena create-capacity-reservation`
- boto3: `create_capacity_reservation` (client `athena`)
- IAM actions: `athena:CreateCapacityReservation`, `athena:TagResource`
- Idempotent

Request (`CreateCapacityReservationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetDpus` | integer | body | yes | range 4.. | The number of requested data processing units. |
| `Name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation to create. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags for the capacity reservation. |

Response (`CreateCapacityReservationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateDataCatalog`

- Creates (registers) a data catalog with the specified name and properties. Catalogs created are visible to all users of the same Amazon Web Services account.<br>For a `FEDERATED` catalog, this API operation creates the following resources.<br>- CFN Stack Name with a maximum length of 128 characters and prefix `athenafederatedcatalog-CATALOG_NAME_SANITIZED` with length 23 characters.<br>- Lambda Function Name with a maximum length of 64 characters and prefix `athenafederatedcatalog_CATALOG_NAME_SANITIZED` with length 23 characters.<br>- Glue Connection Name with a maximum length of 255 characters and a prefix `athenafederatedcatalog_CATALOG_NAME_SANITIZED` with length 23 characters.
- HTTP: `POST /data-catalogs` (success 200)
- CLI: `aws athena create-data-catalog`
- boto3: `create_data_catalog` (client `athena`)
- IAM actions: `athena:CreateDataCatalog`, `athena:TagResource`

Request (`CreateDataCatalogInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog to create. The catalog name must be unique for the Amazon Web Services account and can use a maximum of 127 alphanumeric, underscore, at sign, or hyphen characters. The remainder of the length constraint of 256 is reserved for use by Athena.<br>For `FEDERATED` type the catalog name has following considerations and limits:<br>- The catalog name allows special characters such as `_ , @ , \ , -`. These characters are replaced with a hyphen (-) when creating the CFN Stack Name and with an underscore (\_) when creating the Lambda Function and Glue Connection Name.<br>- The catalog name has a theoretical limit of 128 characters. However, since we use it to create other resources that allow less characters and we prepend a prefix to it, the actual catalog name limit for `FEDERATED` catalog is 64 - 23 = 41 characters. |
| `Type` | [DataCatalogType](shapes-1.md#datacatalogtype) | body | yes |  | The type of data catalog to create: `LAMBDA` for a federated catalog, `GLUE` for an Glue Data Catalog, and `HIVE` for an external Apache Hive metastore. `FEDERATED` is a federated catalog for which Athena creates the connection and the Lambda function for you based on the parameters that you pass.<br>For `FEDERATED` type, we do not support IAM identity center. |
| `Description` | string | body | no | length 1..1024 | A description of the data catalog to be created. |
| `Parameters` | map<string, string> | body | no |  | Specifies the Lambda function or functions to use for creating the data catalog. This is a mapping whose values depend on the catalog type.<br>- For the `HIVE` data catalog type, use the following syntax. The `metadata-function` parameter is required. `The sdk-version` parameter is optional and defaults to the currently supported version.<br>`metadata-function=lambda_arn, sdk-version=version_number`<br>- For the `LAMBDA` data catalog type, use one of the following sets of required parameters, but not both.<br>- If you have one Lambda function that processes metadata and another for reading the actual data, use the following syntax. Both parameters are required.<br>`metadata-function=lambda_arn, record-function=lambda_arn`<br>- If you have a composite Lambda function that processes both metadata and data, use the following syntax to specify your Lambda function.<br>`function=lambda_arn`<br>- The `GLUE` type takes a catalog ID parameter and is required. The `catalog_id` is the account ID of the Amazon Web Services account to which the Glue Data Catalog belongs.<br>`catalog-id=catalog_id`<br>- The `GLUE` data catalog type also applies to the default `AwsDataCatalog` that already exists in your account, of which you can have only one and cannot modify.<br>- The `FEDERATED` data catalog type uses one of the following parameters, but not both. Use `connection-arn` for an existing Glue connection. Use `connection-type` and `connection-properties` to specify the configuration setting for a new connection.<br>- `connection-arn:<glue_connection_arn_to_reuse>`<br>- `lambda-role-arn` (optional): The execution role to use for the Lambda function. If not provided, one is created.<br>- `connection-type:MYSQL\|REDSHIFT\|...., connection-properties:"<json_string>"`<br>For `<json_string>` , use escaped JSON text, as in the following example.<br>`"{\"spill_bucket\":\"my_spill\",\"spill_prefix\":\"athena-spill\",\"host\":\"abc12345.snowflakecomputing.com\",\"port\":\"1234\",\"warehouse\":\"DEV_WH\",\"database\":\"TEST\",\"schema\":\"PUBLIC\",\"SecretArn\":\"arn:aws:secretsmanager:ap-south-1:111122223333:secret:snowflake-XHb67j\"}"` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | A list of comma separated tags to add to the data catalog that is created. All the resources that are created by the `CreateDataCatalog` API operation with `FEDERATED` type will have the tag `federated_athena_datacatalog="true"`. This includes the CFN Stack, Glue Connection, Athena DataCatalog, and all the resources created as part of the CFN Stack (Lambda Function, IAM policies/roles). |

Response (`CreateDataCatalogOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCatalog` | [DataCatalog](shapes-1.md#datacatalog) | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateNamedQuery`

- Creates a named query in the specified workgroup. Requires that you have access to the workgroup.
- HTTP: `POST /named-queries` (success 200)
- CLI: `aws athena create-named-query`
- boto3: `create_named_query` (client `athena`)
- IAM actions: `athena:CreateNamedQuery`
- Idempotent

Request (`CreateNamedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..128 | The query name. |
| `Description` | string | body | no | length 1..1024 | The query description. |
| `Database` | string | body | yes | length 1..255 | The database to which the query belongs. |
| `QueryString` | string | body | yes | length 1..262144 | The contents of the query with all query statements. |
| `ClientRequestToken` | string | body | no | length 32..128 | A unique case-sensitive string used to ensure the request to create the query is idempotent (executes only once). If another `CreateNamedQuery` request is received, the same response is returned and another query is not created. If a parameter has changed, for example, the `QueryString`, an error is returned.<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |
| `WorkGroup` | string | body | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup in which the named query is being created. |

Response (`CreateNamedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NamedQueryId` | string | body | length 1..128; pattern `^\S+$` | The unique ID of the query. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateNotebook`

- Creates an empty `ipynb` file in the specified Apache Spark enabled workgroup. Throws an error if a file in the workgroup with the same name already exists.
- HTTP: `POST /workgroups/{WorkGroup}/notebooks` (success 200)
- CLI: `aws athena create-notebook`
- boto3: `create_notebook` (client `athena`)
- IAM actions: `athena:CreateNotebook`

Request (`CreateNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the Spark enabled workgroup in which the notebook will be created. |
| `Name` | string | body | yes | length 1..255; pattern `^(?!.*[/:\\])[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]+$` | The name of the `ipynb` file to be created in the Spark workgroup, without the `.ipynb` extension. |
| `ClientRequestToken` | string | body | no | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique case-sensitive string used to ensure the request to create the notebook is idempotent (executes only once).<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |

Response (`CreateNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookId` | string | body | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the notebook. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreatePreparedStatement`

- Creates a prepared statement for use with SQL queries in Athena.
- HTTP: `POST /workgroups/{WorkGroup}/prepared-statements` (success 200)
- CLI: `aws athena create-prepared-statement`
- boto3: `create_prepared_statement` (client `athena`)
- IAM actions: `athena:CreatePreparedStatement`

Request (`CreatePreparedStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatementName` | string | body | yes | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement. |
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup to which the prepared statement belongs. |
| `QueryStatement` | string | body | yes | length 1..262144 | The query string for the prepared statement. |
| `Description` | string | body | no | length 1..1024 | The description of the prepared statement. |

Response (`CreatePreparedStatementOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreatePresignedNotebookUrl`

- Gets an authentication token and the URL at which the notebook can be accessed. During programmatic access, `CreatePresignedNotebookUrl` must be called every 10 minutes to refresh the authentication token. For information about granting programmatic access, see [Grant programmatic access](https://docs.aws.amazon.com/athena/latest/ug/setting-up.html#setting-up-grant-programmatic-access).
- HTTP: `POST /sessions/{SessionId}/presigned-notebook-url` (success 200)
- CLI: `aws athena create-presigned-notebook-url`
- boto3: `create_presigned_notebook_url` (client `athena`)
- IAM actions: `athena:CreatePresignedNotebookUrl`

Request (`CreatePresignedNotebookUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |

Response (`CreatePresignedNotebookUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookUrl` | string | body |  | The URL of the notebook. The URL includes the authentication token and notebook file name and points directly to the opened notebook. |
| `AuthToken` | string | body | length 0..2048; sensitive | The authentication token for the notebook. |
| `AuthTokenExpirationTime` | long | body |  | The UTC epoch time when the authentication token expires. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateSystemTableConfiguration`

- Enables system tables for the current account. System tables are enabled or disabled for the entire account: creating this configuration enables them. If a configuration already exists, use UpdateSystemTableConfiguration to update it.
- HTTP: `POST /system-tables/configurations` (success 200)
- CLI: `aws athena create-system-table-configuration`
- boto3: `create_system_table_configuration` (client `athena`)
- IAM actions: `athena:CreateSystemTableConfiguration`, `athena:TagResource`

Request (`CreateSystemTableConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientRequestToken` | string | body | no | length 32..128 | A unique case-sensitive string used to ensure the request to create the system table configuration is idempotent (executes only once). If another `CreateSystemTableConfiguration` request is received with the same client token but different parameters, the request fails with an `InvalidRequestException`. |
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | body | yes |  | The system table configuration to create. The only accepted value is `ALL`, the reserved keyword that enables all system tables for the account. |
| `KmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:\d{12}:(key/(mrk-)?[0-9a-f\-]+\|alias/[a-zA-Z0-9/_\-]+)$` | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key to use for encrypting the system table data. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | The tags to add to the system table configuration. |

Response (`CreateSystemTableConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | body |  | The system table configuration that was created. Always `ALL`. |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:\d{12}:(key/(mrk-)?[0-9a-f\-]+\|alias/[a-zA-Z0-9/_\-]+)$` | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used for encrypting the system table data. |
| `CreatedAt` | timestamp | body |  | The date and time the system table configuration was created. |
| `LastModifiedAt` | timestamp | body |  | The date and time the system table configuration was last modified. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `CreateWorkGroup`

- Creates a workgroup with the specified name. A workgroup can be an Apache Spark enabled workgroup or an Athena SQL workgroup.
- HTTP: `POST /workgroups` (success 200)
- CLI: `aws athena create-work-group`
- boto3: `create_work_group` (client `athena`)
- IAM actions: `athena:CreateWorkGroup`, `athena:TagResource`, `iam:PassRole`

Request (`CreateWorkGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup name. |
| `Configuration` | [WorkGroupConfiguration](shapes-1.md#workgroupconfiguration) | body | no |  | Contains configuration information for creating an Athena SQL workgroup or Spark enabled Athena workgroup. Athena SQL workgroup configuration includes the location in Amazon S3 where query and calculation results are stored, the encryption configuration, if any, used for encrypting query results, whether the Amazon CloudWatch Metrics are enabled for the workgroup, the limit for the amount of bytes scanned (cutoff) per query, if it is specified, and whether workgroup's settings (specified with `EnforceWorkGroupConfiguration`) in the `WorkGroupConfiguration` override client-side settings. See WorkGroupConfiguration$EnforceWorkGroupConfiguration. |
| `Description` | string | body | no | length 0..1024 | The workgroup description. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | A list of comma separated tags to add to the workgroup that is created. |

Response (`CreateWorkGroupOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteCapacityReservation`

- Deletes a cancelled capacity reservation. A reservation must be cancelled before it can be deleted. A deleted reservation is immediately removed from your account and can no longer be referenced, including by its ARN. A deleted reservation cannot be called by `GetCapacityReservation`, and deleted reservations do not appear in the output of `ListCapacityReservations`.
- HTTP: `DELETE /capacity-reservations/{Name}` (success 200)
- CLI: `aws athena delete-capacity-reservation`
- boto3: `delete_capacity_reservation` (client `athena`)
- IAM actions: `athena:DeleteCapacityReservation`
- Idempotent

Request (`DeleteCapacityReservationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation to delete. |

Response (`DeleteCapacityReservationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteDataCatalog`

- Deletes a data catalog.
- HTTP: `DELETE /data-catalogs/{Name}` (success 200)
- CLI: `aws athena delete-data-catalog`
- boto3: `delete_data_catalog` (client `athena`)
- IAM actions: `athena:DeleteDataCatalog`
- Idempotent

Request (`DeleteDataCatalogInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog to delete. |
| `DeleteCatalogOnly` | boolean | query `DeleteCatalogOnly` | no | model default `false` | Deletes the Athena Data Catalog. You can only use this with the `FEDERATED` catalogs. You usually perform this before registering the connector with Glue Data Catalog. After deletion, you will have to manage the Glue Connection and Lambda function. |

Response (`DeleteDataCatalogOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCatalog` | [DataCatalog](shapes-1.md#datacatalog) | body |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteNamedQuery`

- Deletes the named query if you have access to the workgroup in which the query was saved.
- HTTP: `DELETE /named-queries/{NamedQueryId}` (success 200)
- CLI: `aws athena delete-named-query`
- boto3: `delete_named_query` (client `athena`)
- IAM actions: `athena:DeleteNamedQuery`
- Idempotent

Request (`DeleteNamedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NamedQueryId` | string | uri | yes | length 1..128; pattern `^\S+$` | The unique ID of the query to delete. |

Response (`DeleteNamedQueryOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteNotebook`

- Deletes the specified notebook.
- HTTP: `DELETE /notebooks/{NotebookId}` (success 200)
- CLI: `aws athena delete-notebook`
- boto3: `delete_notebook` (client `athena`)
- IAM actions: `athena:DeleteNotebook`
- Idempotent

Request (`DeleteNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NotebookId` | string | uri | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook to delete. |

Response (`DeleteNotebookOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeletePreparedStatement`

- Deletes the prepared statement with the specified name from the specified workgroup.
- HTTP: `DELETE /workgroups/{WorkGroup}/prepared-statements/{StatementName}` (success 200)
- CLI: `aws athena delete-prepared-statement`
- boto3: `delete_prepared_statement` (client `athena`)
- IAM actions: `athena:DeletePreparedStatement`
- Idempotent

Request (`DeletePreparedStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatementName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement to delete. |
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to which the statement to be deleted belongs. |

Response (`DeletePreparedStatementOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSystemTableConfiguration`

- Disables system tables for the current account by deleting the account-level configuration. If the configuration doesn't exist, the operation succeeds without making any changes. The system table and previously published data are left intact.
- HTTP: `DELETE /system-tables/configurations/{TableName}` (success 200)
- CLI: `aws athena delete-system-table-configuration`
- boto3: `delete_system_table_configuration` (client `athena`)
- IAM actions: `athena:DeleteSystemTableConfiguration`
- Idempotent

Request (`DeleteSystemTableConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | uri | yes |  | The system table configuration to delete. The only accepted value is `ALL`. |

Response (`DeleteSystemTableConfigurationOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteWorkGroup`

- Deletes the workgroup with the specified name. The primary workgroup cannot be deleted.
- HTTP: `DELETE /workgroups/{WorkGroup}` (success 200)
- CLI: `aws athena delete-work-group`
- boto3: `delete_work_group` (client `athena`)
- IAM actions: `athena:DeleteWorkGroup`
- Idempotent

Request (`DeleteWorkGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The unique name of the workgroup to delete. |
| `RecursiveDeleteOption` | boolean | query `RecursiveDeleteOption` | no |  | The option to delete the workgroup and its contents even if the workgroup contains any named queries, query executions, or notebooks. |

Response (`DeleteWorkGroupOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ExportNotebook`

- Exports the specified notebook and its metadata.
- HTTP: `GET /notebooks/{NotebookId}/export` (success 200)
- CLI: `aws athena export-notebook`
- boto3: `export_notebook` (client `athena`)
- IAM actions: `athena:ExportNotebook`
- Read-only

Request (`ExportNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NotebookId` | string | uri | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook to export. |

Response (`ExportNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookMetadata` | [NotebookMetadata](shapes-1.md#notebookmetadata) | body |  | The notebook metadata, including notebook ID, notebook name, and workgroup name. |
| `Payload` | string | body | length 1..10485760 | The content of the exported notebook. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetCalculationExecution`

- Describes a previously submitted calculation execution.
- HTTP: `GET /calculations/{CalculationExecutionId}` (success 200)
- CLI: `aws athena get-calculation-execution`
- boto3: `get_calculation_execution` (client `athena`)
- IAM actions: `athena:GetCalculationExecution`
- Read-only

Request (`GetCalculationExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CalculationExecutionId` | string | uri | yes | length 1..36 | The calculation execution UUID. |

Response (`GetCalculationExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CalculationExecutionId` | string | body | length 1..36 | The calculation execution UUID. |
| `SessionId` | string | body | length 1..256 | The session ID that the calculation ran in. |
| `Description` | string | body | length 1..1024 | The description of the calculation execution. |
| `WorkingDirectory` | string | body | length 0..1024; pattern `^(https\|s3\|S3)://([^/]+)/?(.*)$` | The Amazon S3 location in which calculation results are stored. |
| `Status` | [CalculationStatus](shapes-1.md#calculationstatus) | body |  | Contains information about the status of the calculation. |
| `Statistics` | [CalculationStatistics](shapes-1.md#calculationstatistics) | body |  | Contains information about the data processing unit (DPU) execution time and progress. This field is populated only when statistics are available. |
| `Result` | [CalculationResult](shapes-1.md#calculationresult) | body |  | Contains result information. This field is populated only if the calculation is completed. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCalculationExecutionCode`

- Retrieves the unencrypted code that was executed for the calculation.
- HTTP: `GET /calculations/{CalculationExecutionId}/code` (success 200)
- CLI: `aws athena get-calculation-execution-code`
- boto3: `get_calculation_execution_code` (client `athena`)
- IAM actions: `athena:GetCalculationExecutionCode`
- Read-only

Request (`GetCalculationExecutionCodeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CalculationExecutionId` | string | uri | yes | length 1..36 | The calculation execution UUID. |

Response (`GetCalculationExecutionCodeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeBlock` | string | body | length 0..68000 | The unencrypted code that was executed for the calculation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCalculationExecutionStatus`

- Gets the status of a current calculation.
- HTTP: `GET /calculations/{CalculationExecutionId}/status` (success 200)
- CLI: `aws athena get-calculation-execution-status`
- boto3: `get_calculation_execution_status` (client `athena`)
- IAM actions: `athena:GetCalculationExecutionStatus`
- Read-only

Request (`GetCalculationExecutionStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CalculationExecutionId` | string | uri | yes | length 1..36 | The calculation execution UUID. |

Response (`GetCalculationExecutionStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CalculationStatus](shapes-1.md#calculationstatus) | body |  | Contains information about the calculation execution status. |
| `Statistics` | [CalculationStatistics](shapes-1.md#calculationstatistics) | body |  | Contains information about the DPU execution time and progress. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCapacityAssignmentConfiguration`

- Gets the capacity assignment configuration for a capacity reservation, if one exists.
- HTTP: `GET /capacity-reservations/{CapacityReservationName}/assignment-configuration` (success 200)
- CLI: `aws athena get-capacity-assignment-configuration`
- boto3: `get_capacity_assignment_configuration` (client `athena`)
- IAM actions: `athena:GetCapacityAssignmentConfiguration`
- Read-only

Request (`GetCapacityAssignmentConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CapacityReservationName` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation to retrieve the capacity assignment configuration for. |

Response (`GetCapacityAssignmentConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityAssignmentConfiguration` | [CapacityAssignmentConfiguration](shapes-1.md#capacityassignmentconfiguration) | body |  | The requested capacity assignment configuration for the specified capacity reservation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetCapacityReservation`

- Returns information about the capacity reservation with the specified name.
- HTTP: `GET /capacity-reservations/{Name}` (success 200)
- CLI: `aws athena get-capacity-reservation`
- boto3: `get_capacity_reservation` (client `athena`)
- IAM actions: `athena:GetCapacityReservation`
- Read-only

Request (`GetCapacityReservationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..128; pattern `^[a-zA-Z0-9._-]+$` | The name of the capacity reservation. |

Response (`GetCapacityReservationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservation` | [CapacityReservation](shapes-1.md#capacityreservation) | body |  | The requested capacity reservation structure. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetDataCatalog`

- Returns the specified data catalog.
- HTTP: `GET /data-catalogs/{Name}` (success 200)
- CLI: `aws athena get-data-catalog`
- boto3: `get_data_catalog` (client `athena`)
- IAM actions: `athena:GetDataCatalog`
- Read-only

Request (`GetDataCatalogInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog to return. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup. Required if making an IAM Identity Center request. |

Response (`GetDataCatalogOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCatalog` | [DataCatalog](shapes-1.md#datacatalog) | body |  | The data catalog returned. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetDatabase`

- Returns a database object for the specified database and data catalog.
- HTTP: `GET /data-catalogs/{CatalogName}/databases/{DatabaseName}` (success 200)
- CLI: `aws athena get-database`
- boto3: `get_database` (client `athena`)
- IAM actions: `athena:GetDatabase`
- Read-only

Request (`GetDatabaseInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogName` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog that contains the database to return. |
| `DatabaseName` | string | uri | yes | length 1..128 | The name of the database to return. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center enabled Glue Data Catalog. |

Response (`GetDatabaseOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Database` | [Database](shapes-1.md#database) | body |  | The database returned. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MetadataException`](shapes-1.md#metadataexception)

### `GetNamedQuery`

- Returns information about a single query. Requires that you have access to the workgroup in which the query was saved.
- HTTP: `GET /named-queries/{NamedQueryId}` (success 200)
- CLI: `aws athena get-named-query`
- boto3: `get_named_query` (client `athena`)
- IAM actions: `athena:GetNamedQuery`
- Read-only

Request (`GetNamedQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NamedQueryId` | string | uri | yes | length 1..128; pattern `^\S+$` | The unique ID of the query. Use ListNamedQueries to get query IDs. |

Response (`GetNamedQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NamedQuery` | [NamedQuery](shapes-1.md#namedquery) | body |  | Information about the query. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetNotebookMetadata`

- Retrieves notebook metadata for the specified notebook ID.
- HTTP: `GET /notebooks/{NotebookId}/metadata` (success 200)
- CLI: `aws athena get-notebook-metadata`
- boto3: `get_notebook_metadata` (client `athena`)
- IAM actions: `athena:GetNotebookMetadata`
- Read-only

Request (`GetNotebookMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NotebookId` | string | uri | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook whose metadata is to be retrieved. |

Response (`GetNotebookMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookMetadata` | [NotebookMetadata](shapes-1.md#notebookmetadata) | body |  | The metadata that is returned for the specified notebook ID. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetPreparedStatement`

- Retrieves the prepared statement with the specified name from the specified workgroup.
- HTTP: `GET /workgroups/{WorkGroup}/prepared-statements/{StatementName}` (success 200)
- CLI: `aws athena get-prepared-statement`
- boto3: `get_prepared_statement` (client `athena`)
- IAM actions: `athena:GetPreparedStatement`
- Read-only

Request (`GetPreparedStatementInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StatementName` | string | uri | yes | length 1..256; pattern `^[a-zA-Z_][a-zA-Z0-9_@:]{1,256}$` | The name of the prepared statement to retrieve. |
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to which the statement to be retrieved belongs. |

Response (`GetPreparedStatementOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PreparedStatement` | [PreparedStatement](shapes-1.md#preparedstatement) | body |  | The name of the prepared statement that was retrieved. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetQueryExecution`

- Returns information about a single execution of a query if you have access to the workgroup in which the query ran. Each time a query executes, information about the query execution is saved with a unique ID.
- HTTP: `GET /query-executions/{QueryExecutionId}` (success 200)
- CLI: `aws athena get-query-execution`
- boto3: `get_query_execution` (client `athena`)
- IAM actions: `athena:GetQueryExecution`
- Read-only

Request (`GetQueryExecutionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryExecutionId` | string | uri | yes | length 1..128; pattern `^\S+$` | The unique ID of the query execution. |

Response (`GetQueryExecutionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryExecution` | [QueryExecution](shapes-1.md#queryexecution) | body |  | Information about the query execution. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetQueryResults`

- Streams the results of a single query execution specified by `QueryExecutionId` from the Athena query results location in Amazon S3. For more information, see [Working with query results, recent queries, and output files](https://docs.aws.amazon.com/athena/latest/ug/querying.html) in the Amazon Athena User Guide. This request does not execute the query but returns results. Use StartQueryExecution to run a query.<br>To stream query results successfully, the IAM principal with permission to call `GetQueryResults` also must have permissions to the Amazon S3 `GetObject` action for the Athena query results location.<br>Important:<br>IAM principals with permission to the Amazon S3 `GetObject` action for the query results location are able to retrieve query results from Amazon S3 even if permission to the `GetQueryResults` action is denied. To restrict user or role access, ensure that Amazon S3 permissions to the Athena query location are denied.
- HTTP: `GET /query-executions/{QueryExecutionId}/results` (success 200)
- CLI: `aws athena get-query-results`
- boto3: `get_query_results` (client `athena`)
- IAM actions: `athena:GetQueryResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`GetQueryResultsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryExecutionId` | string | uri | yes | length 1..128; pattern `^\S+$` | The unique ID of the query execution. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..1000 | The maximum number of results (rows) to return in this request. |
| `QueryResultType` | [QueryResultType](shapes-1.md#queryresulttype) | query `QueryResultType` | no |  | When you set this to `DATA_ROWS` or empty, `GetQueryResults` returns the query results in rows. If set to `DATA_MANIFEST`, it returns the manifest file in rows. Only the query types `CREATE TABLE AS SELECT`, `UNLOAD`, and `INSERT` can generate a manifest file. If you use `DATA_MANIFEST` for other query types, the query will fail. |

Response (`GetQueryResultsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpdateCount` | long | body |  | The number of rows inserted with a `CREATE TABLE AS SELECT`, `INSERT INTO`, or `UPDATE` statement. |
| `ResultSet` | [ResultSet](shapes-1.md#resultset) | body |  | The results of the query execution. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetQueryRuntimeStatistics`

- Returns query execution runtime statistics related to a single execution of a query if you have access to the workgroup in which the query ran. Statistics from the `Timeline` section of the response object are available as soon as QueryExecutionStatus$State is in a SUCCEEDED or FAILED state. The remaining non-timeline statistics in the response (like stage-level input and output row count and data size) are updated asynchronously and may not be available immediately after a query completes or, in some cases, may not be returned. The non-timeline statistics are also not included when a query has row-level filters defined in Lake Formation.
- HTTP: `GET /query-executions/{QueryExecutionId}/runtime-statistics` (success 200)
- CLI: `aws athena get-query-runtime-statistics`
- boto3: `get_query_runtime_statistics` (client `athena`)
- IAM actions: `athena:GetQueryRuntimeStatistics`
- Read-only

Request (`GetQueryRuntimeStatisticsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryExecutionId` | string | uri | yes | length 1..128; pattern `^\S+$` | The unique ID of the query execution. |

Response (`GetQueryRuntimeStatisticsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryRuntimeStatistics` | [QueryRuntimeStatistics](shapes-1.md#queryruntimestatistics) | body |  | Runtime statistics about the query execution. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetResourceDashboard`

- Gets the Live UI/Persistence UI for a session.
- HTTP: `GET /resource-dashboard/{ResourceARN}` (success 200)
- CLI: `aws athena get-resource-dashboard`
- boto3: `get_resource_dashboard` (client `athena`)
- IAM actions: `athena:GetResourceDashboard`

Request (`GetResourceDashboardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | uri | yes | length 1..1011 | The The Amazon Resource Name (ARN) for a session. |

Response (`GetResourceDashboardResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | body |  | The Live UI/Persistence UI url for a session. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSession`

- Gets the full details of a previously created session, including the session status and configuration.
- HTTP: `GET /sessions/{SessionId}` (success 200)
- CLI: `aws athena get-session`
- boto3: `get_session` (client `athena`)
- IAM actions: `athena:GetSession`
- Read-only

Request (`GetSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |

Response (`GetSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | body | length 1..256 | The session ID. |
| `Description` | string | body | length 1..1024 | The session description. |
| `WorkGroup` | string | body | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to which the session belongs. |
| `EngineVersion` | string | body | length 1..128 | The engine version used by the session (for example, `PySpark engine version 3`). You can get a list of engine versions by calling ListEngineVersions. |
| `EngineConfiguration` | [EngineConfiguration](shapes-1.md#engineconfiguration) | body |  | Contains engine configuration information like DPU usage. |
| `NotebookVersion` | string | body | length 1..128 | The notebook version. |
| `MonitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | body |  |  |
| `SessionConfiguration` | [SessionConfiguration](shapes-1.md#sessionconfiguration) | body |  | Contains the workgroup configuration information used by the session. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Contains information about the status of the session. |
| `Statistics` | [SessionStatistics](shapes-1.md#sessionstatistics) | body |  | Contains the DPU execution time. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSessionEndpoint`

- Gets a connection endpoint and authentication token for a given session Id.
- HTTP: `GET /sessions/{SessionId}/endpoint` (success 200)
- CLI: `aws athena get-session-endpoint`
- boto3: `get_session_endpoint` (client `athena`)
- IAM actions: `athena:GetSessionEndpoint`
- Read-only

Request (`GetSessionEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |

Response (`GetSessionEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EndpointUrl` | string | body |  | The endpoint for connecting to the session. |
| `AuthToken` | string | body | sensitive | Authentication token for the connection |
| `AuthTokenExpirationTime` | timestamp | body |  | Expiration time of the auth token. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSessionStatus`

- Gets the current status of a session.
- HTTP: `GET /sessions/{SessionId}/status` (success 200)
- CLI: `aws athena get-session-status`
- boto3: `get_session_status` (client `athena`)
- IAM actions: `athena:GetSessionStatus`
- Read-only

Request (`GetSessionStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |

Response (`GetSessionStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | body | length 1..256 | The session ID. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | body |  | Contains information about the status of the session. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSystemTableConfiguration`

- Returns the account-level system tables configuration. Fails with a `ResourceNotFoundException` if system tables are not enabled for the account.
- HTTP: `GET /system-tables/configurations/{TableName}` (success 200)
- CLI: `aws athena get-system-table-configuration`
- boto3: `get_system_table_configuration` (client `athena`)
- IAM actions: `athena:GetSystemTableConfiguration`
- Read-only

Request (`GetSystemTableConfigurationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | uri | yes |  | The system table configuration to retrieve. The only accepted value is `ALL`. |

Response (`GetSystemTableConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TableName` | [SystemTableName](shapes-1.md#systemtablename) | body |  | The system table configuration. Always `ALL`. |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]+:\d{12}:(key/(mrk-)?[0-9a-f\-]+\|alias/[a-zA-Z0-9/_\-]+)$` | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used for encrypting the system table data. |
| `CreatedAt` | timestamp | body |  | The date and time the system table configuration was created. |
| `LastModifiedAt` | timestamp | body |  | The date and time the system table configuration was last modified. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTableMetadata`

- Returns table metadata for the specified catalog, database, and table.
- HTTP: `GET /data-catalogs/{CatalogName}/databases/{DatabaseName}/tables/{TableName}` (success 200)
- CLI: `aws athena get-table-metadata`
- boto3: `get_table_metadata` (client `athena`)
- IAM actions: `athena:GetTableMetadata`
- Read-only

Request (`GetTableMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogName` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog that contains the database and table metadata to return. |
| `DatabaseName` | string | uri | yes | length 1..128 | The name of the database that contains the table metadata to return. |
| `TableName` | string | uri | yes | length 1..128 | The name of the table for which metadata is returned. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center enabled Glue Data Catalog. |

Response (`GetTableMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TableMetadata` | [TableMetadata](shapes-1.md#tablemetadata) | body |  | An object that contains table metadata. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MetadataException`](shapes-1.md#metadataexception)

### `GetWorkGroup`

- Returns information about the workgroup with the specified name.
- HTTP: `GET /workgroups/{WorkGroup}` (success 200)
- CLI: `aws athena get-work-group`
- boto3: `get_work_group` (client `athena`)
- IAM actions: `athena:GetWorkGroup`
- Read-only

Request (`GetWorkGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup. |

Response (`GetWorkGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkGroup` | [WorkGroup](shapes-1.md#workgroup) | body |  | Information about the workgroup. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ImportNotebook`

- Imports a single `ipynb` file to a Spark enabled workgroup. To import the notebook, the request must specify a value for either `Payload` or `NoteBookS3LocationUri`. If neither is specified or both are specified, an `InvalidRequestException` occurs. The maximum file size that can be imported is 10 megabytes. If an `ipynb` file with the same name already exists in the workgroup, throws an error.
- HTTP: `POST /workgroups/{WorkGroup}/notebooks/import` (success 200)
- CLI: `aws athena import-notebook`
- boto3: `import_notebook` (client `athena`)
- IAM actions: `athena:ImportNotebook`

Request (`ImportNotebookInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the Spark enabled workgroup to import the notebook to. |
| `Name` | string | body | yes | length 1..255; pattern `^(?!.*[/:\\])[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]+$` | The name of the notebook to import. |
| `Payload` | string | body | no | length 1..10485760 | The notebook content to be imported. The payload must be in `ipynb` format. |
| `Type` | [NotebookType](shapes-1.md#notebooktype) | body | yes |  | The notebook content type. Currently, the only valid type is `IPYNB`. |
| `NotebookS3LocationUri` | string | body | no | length 0..1024; pattern `^(https\|s3\|S3)://([^/]+)/?(.*)$` | A URI that specifies the Amazon S3 location of a notebook file in `ipynb` format. |
| `ClientRequestToken` | string | body | no | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique case-sensitive string used to ensure the request to import the notebook is idempotent (executes only once).<br>Important:<br>This token is listed as not required because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for you. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token or the action will fail. |

Response (`ImportNotebookOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookId` | string | body | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID assigned to the imported notebook. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListApplicationDPUSizes`

- Returns the supported DPU sizes for the supported application runtimes (for example, `Athena notebook version 1`).
- HTTP: `GET /application-dpu-sizes` (success 200)
- CLI: `aws athena list-application-dpu-sizes`
- boto3: `list_application_dpu_sizes` (client `athena`)
- IAM actions: `athena:ListApplicationDPUSizes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListApplicationDPUSizesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | Specifies the maximum number of results to return. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. |

Response (`ListApplicationDPUSizesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationDPUSizes` | list<[ApplicationDPUSizes](shapes-1.md#applicationdpusizes)> | body |  | A list of the supported DPU sizes that the application runtime supports. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListCalculationExecutions`

- Lists the calculations that have been submitted to a session in descending order. Newer calculations are listed first; older calculations are listed later.
- HTTP: `GET /sessions/{SessionId}/calculations` (success 200)
- CLI: `aws athena list-calculation-executions`
- boto3: `list_calculation_executions` (client `athena`)
- IAM actions: `athena:ListCalculationExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListCalculationExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |
| `StateFilter` | [CalculationExecutionState](shapes-1.md#calculationexecutionstate) | query `StateFilter` | no |  | A filter for a specific calculation execution state. A description of each state follows.<br>`CREATING` - The calculation is in the process of being created.<br>`CREATED` - The calculation has been created and is ready to run.<br>`QUEUED` - The calculation has been queued for processing.<br>`RUNNING` - The calculation is running.<br>`CANCELING` - A request to cancel the calculation has been received and the system is working to stop it.<br>`CANCELED` - The calculation is no longer running as the result of a cancel request.<br>`COMPLETED` - The calculation has completed without error.<br>`FAILED` - The calculation failed and is no longer running. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of calculation executions to return. |
| `NextToken` | string | query `NextToken` | no | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Response (`ListCalculationExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `Calculations` | list<[CalculationSummary](shapes-1.md#calculationsummary)> | body | length 0..100 | A list of CalculationSummary objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCapacityReservations`

- Lists the capacity reservations for the current account.
- HTTP: `GET /capacity-reservations` (success 200)
- CLI: `aws athena list-capacity-reservations`
- boto3: `list_capacity_reservations` (client `athena`)
- IAM actions: `athena:ListCapacityReservations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListCapacityReservationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | Specifies the maximum number of results to return. |

Response (`ListCapacityReservationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |
| `CapacityReservations` | list<[CapacityReservation](shapes-1.md#capacityreservation)> | body |  | The capacity reservations for the current account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListDataCatalogs`

- Lists the data catalogs in the current Amazon Web Services account.<br>Note:<br>In the Athena console, data catalogs are listed as "data sources" on the Data sources page under the Data source name column.
- HTTP: `GET /data-catalogs` (success 200)
- CLI: `aws athena list-data-catalogs`
- boto3: `list_data_catalogs` (client `athena`)
- IAM actions: `athena:ListDataCatalogs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataCatalogsSummary`, pageSize `MaxResults`
- Read-only

Request (`ListDataCatalogsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 2..50 | Specifies the maximum number of data catalogs to return. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup. Required if making an IAM Identity Center request. |

Response (`ListDataCatalogsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataCatalogsSummary` | list<[DataCatalogSummary](shapes-1.md#datacatalogsummary)> | body |  | A summary list of data catalogs. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListDatabases`

- Lists the databases in the specified data catalog.
- HTTP: `GET /data-catalogs/{CatalogName}/databases` (success 200)
- CLI: `aws athena list-databases`
- boto3: `list_databases` (client `athena`)
- IAM actions: `athena:ListDatabases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DatabaseList`, pageSize `MaxResults`
- Read-only

Request (`ListDatabasesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogName` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog that contains the databases to return. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | Specifies the maximum number of results to return. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center enabled Glue Data Catalog. |
| `AttributesToGet` | list<[DatabaseAttributes](shapes-1.md#databaseattributes)> | query `AttributesToGet` | no | length 0..1 | Specifies the database properties returned by the `ListDatabases` call. The only valid value is `NAME`, which returns only the name of each database and omits the remaining properties. If you omit this parameter or specify an empty list, all database properties are returned.<br>Requesting only names can reduce response time for catalogs that contain many databases, especially resource links to databases shared from other accounts.<br>This parameter applies only to the Glue Data Catalog. For other data catalog types, it is ignored. |

Response (`ListDatabasesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DatabaseList` | list<[Database](shapes-1.md#database)> | body |  | A list of databases from a data catalog. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MetadataException`](shapes-1.md#metadataexception)

### `ListEngineVersions`

- Returns a list of engine versions that are available to choose from, including the Auto option.
- HTTP: `GET /engine-versions` (success 200)
- CLI: `aws athena list-engine-versions`
- boto3: `list_engine_versions` (client `athena`)
- IAM actions: `athena:ListEngineVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListEngineVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..10 | The maximum number of engine versions to return in this request. |

Response (`ListEngineVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EngineVersions` | list<[EngineVersion](shapes-1.md#engineversion)> | body | length 0..10 | A list of engine versions that are available to choose from. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListExecutors`

- Lists, in descending order, the executors that joined a session. Newer executors are listed first; older executors are listed later. The result can be optionally filtered by state.
- HTTP: `GET /sessions/{SessionId}/executors` (success 200)
- CLI: `aws athena list-executors`
- boto3: `list_executors` (client `athena`)
- IAM actions: `athena:ListExecutors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListExecutorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SessionId` | string | uri | yes | length 1..256 | The session ID. |
| `ExecutorStateFilter` | [ExecutorState](shapes-1.md#executorstate) | query `ExecutorStateFilter` | no |  | A filter for a specific executor state. A description of each state follows.<br>`CREATING` - The executor is being started, including acquiring resources.<br>`CREATED` - The executor has been started.<br>`REGISTERED` - The executor has been registered.<br>`TERMINATING` - The executor is in the process of shutting down.<br>`TERMINATED` - The executor is no longer running.<br>`FAILED` - Due to a failure, the executor is no longer running. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of executors to return. |
| `NextToken` | string | query `NextToken` | no | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Response (`ListExecutorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | body | length 1..256 | The session ID. |
| `NextToken` | string | body | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `ExecutorsSummary` | list<[ExecutorsSummary](shapes-1.md#executorssummary)> | body |  | Contains summary information about the executor. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListNamedQueries`

- Provides a list of available query IDs only for queries saved in the specified workgroup. Requires that you have access to the specified workgroup. If a workgroup is not specified, lists the saved queries for the primary workgroup.
- HTTP: `GET /named-queries` (success 200)
- CLI: `aws athena list-named-queries`
- boto3: `list_named_queries` (client `athena`)
- IAM actions: `athena:ListNamedQueries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListNamedQueriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 0..50 | The maximum number of queries to return in this request. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup from which the named queries are being returned. If a workgroup is not specified, the saved queries for the primary workgroup are returned. |

Response (`ListNamedQueriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NamedQueryIds` | list<string> | body | length 1..50 | The list of unique query IDs. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListNotebookMetadata`

- Displays the notebook files for the specified workgroup in paginated format.
- HTTP: `POST /workgroups/{WorkGroup}/notebooks/list` (success 200)
- CLI: `aws athena list-notebook-metadata`
- boto3: `list_notebook_metadata` (client `athena`)
- IAM actions: `athena:ListNotebookMetadata`

Request (`ListNotebookMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [FilterDefinition](shapes-1.md#filterdefinition) | body | no |  | Search filter string. |
| `NextToken` | string | body | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. |
| `MaxResults` | integer | body | no | range 1..50 | Specifies the maximum number of results to return. |
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the Spark enabled workgroup to retrieve notebook metadata for. |

Response (`ListNotebookMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `NotebookMetadataList` | list<[NotebookMetadata](shapes-1.md#notebookmetadata)> | body |  | The list of notebook metadata for the specified workgroup. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListNotebookSessions`

- Lists, in descending order, the sessions that have been created in a notebook that are in an active state like `CREATING`, `CREATED`, `IDLE` or `BUSY`. Newer sessions are listed first; older sessions are listed later.
- HTTP: `GET /notebooks/{NotebookId}/sessions` (success 200)
- CLI: `aws athena list-notebook-sessions`
- boto3: `list_notebook_sessions` (client `athena`)
- IAM actions: `athena:ListNotebookSessions`
- Read-only

Request (`ListNotebookSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NotebookId` | string | uri | yes | length 1..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the notebook to list sessions for. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of notebook sessions to return. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Response (`ListNotebookSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NotebookSessionsList` | list<[NotebookSessionSummary](shapes-1.md#notebooksessionsummary)> | body | length 0..10 | A list of the sessions belonging to the notebook. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPreparedStatements`

- Lists the prepared statements in the specified workgroup.
- HTTP: `GET /workgroups/{WorkGroup}/prepared-statements` (success 200)
- CLI: `aws athena list-prepared-statements`
- boto3: `list_prepared_statements` (client `athena`)
- IAM actions: `athena:ListPreparedStatements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListPreparedStatementsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to list the prepared statements for. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of results to return in this request. |

Response (`ListPreparedStatementsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PreparedStatements` | list<[PreparedStatementSummary](shapes-1.md#preparedstatementsummary)> | body | length 0..50 | The list of prepared statements for the workgroup. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListQueryExecutions`

- Provides a list of available query execution IDs for the queries in the specified workgroup. Athena keeps a query history for 45 days. If a workgroup is not specified, returns a list of query execution IDs for the primary workgroup. Requires you to have access to the workgroup in which the queries ran.
- HTTP: `GET /query-executions` (success 200)
- CLI: `aws athena list-query-executions`
- boto3: `list_query_executions` (client `athena`)
- IAM actions: `athena:ListQueryExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListQueryExecutionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 0..50 | The maximum number of query executions to return in this request. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup from which queries are being returned. If a workgroup is not specified, a list of available query execution IDs for the queries in the primary workgroup is returned. |

Response (`ListQueryExecutionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryExecutionIds` | list<string> | body | length 1..50 | The unique IDs of each query execution as an array of strings. |
| `NextToken` | string | body | length 1..1024 | A token to be used by the next request if this request is truncated. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListSessions`

- Lists the sessions in a workgroup that are in an active state like `CREATING`, `CREATED`, `IDLE`, or `BUSY`. Newer sessions are listed first; older sessions are listed later.
- HTTP: `GET /workgroups/{WorkGroup}/sessions` (success 200)
- CLI: `aws athena list-sessions`
- boto3: `list_sessions` (client `athena`)
- IAM actions: `athena:ListSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WorkGroup` | string | uri | yes | pattern `^[a-zA-Z0-9._-]{1,128}$` | The workgroup to which the session belongs. |
| `StateFilter` | [SessionState](shapes-1.md#sessionstate) | query `StateFilter` | no |  | A filter for a specific session state. A description of each state follows.<br>`CREATING` - The session is being started, including acquiring resources.<br>`CREATED` - The session has been started.<br>`IDLE` - The session is able to accept a calculation.<br>`BUSY` - The session is processing another task and is unable to accept a calculation.<br>`TERMINATING` - The session is in the process of shutting down.<br>`TERMINATED` - The session and its resources are no longer running.<br>`DEGRADED` - The session has no healthy coordinators.<br>`FAILED` - Due to a failure, the session and its resources are no longer running. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of sessions to return. |
| `NextToken` | string | query `NextToken` | no | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Response (`ListSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..2048 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `Sessions` | list<[SessionSummary](shapes-1.md#sessionsummary)> | body | length 0..100 | A list of sessions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSystemTableStatuses`

- Lists the system tables that the account-level configuration activates, along with whether each is currently enabled. Because system tables are enabled at the account level, every entry reflects the same account-wide state.
- HTTP: `GET /system-tables/statuses` (success 200)
- CLI: `aws athena list-system-table-statuses`
- boto3: `list_system_table_statuses` (client `athena`)
- IAM actions: `athena:ListSystemTableStatuses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListSystemTableStatusesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | Specifies the maximum number of results to return. |

Response (`ListSystemTableStatusesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[SystemTableStatus](shapes-1.md#systemtablestatus)> | body | length 0..50 | The list of system tables and their enablement status for the current account. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTableMetadata`

- Lists the metadata for the tables in the specified data catalog database.
- HTTP: `GET /data-catalogs/{CatalogName}/databases/{DatabaseName}/tables` (success 200)
- CLI: `aws athena list-table-metadata`
- boto3: `list_table_metadata` (client `athena`)
- IAM actions: `athena:ListTableMetadata`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TableMetadataList`, pageSize `MaxResults`
- Read-only

Request (`ListTableMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CatalogName` | string | uri | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the data catalog for which table metadata should be returned. |
| `DatabaseName` | string | uri | yes | length 1..128 | The name of the database for which table metadata should be returned. |
| `Expression` | string | query `Expression` | no | length 0..256 | A regex filter that pattern-matches table names. If no expression is supplied, metadata for all tables are listed. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | Specifies the maximum number of results to return. |
| `WorkGroup` | string | query `WorkGroup` | no | pattern `^[a-zA-Z0-9._-]{1,128}$` | The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center enabled Glue Data Catalog. |
| `AttributesToGet` | list<[TableAttributes](shapes-1.md#tableattributes)> | query `AttributesToGet` | no | length 1..2 | Specifies the table properties returned by the `ListTableMetadata` call. This parameter doesn't accept an empty list, and the request must include `NAME`. The valid combinations of values are `NAME`, which returns the name of each table, and `NAME` and `TABLE_TYPE`, which return the name and table type of each table. The remaining properties are omitted. If you omit this parameter, all table properties are returned.<br>Requesting only the properties you need can reduce response time for databases that contain many tables.<br>This parameter applies only to the Glue Data Catalog. For other data catalog types, it is ignored. |

Response (`ListTableMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TableMetadataList` | list<[TableMetadata](shapes-1.md#tablemetadata)> | body |  | A list of table metadata. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the NextToken from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MetadataException`](shapes-1.md#metadataexception)

### `ListTagsForResource`

- Lists the tags associated with an Athena resource.
- HTTP: `GET /tags/{ResourceARN}` (success 200)
- CLI: `aws athena list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `athena`)
- IAM actions: `athena:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxResults`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceARN` | string | uri | yes | length 1..1011 | Lists the tags for the resource with the specified ARN. |
| `NextToken` | string | query `NextToken` | no | length 1..1024 | The token for the next set of results, or null if there are no additional results for this request, where the request lists the tags for the resource with the specified ARN. |
| `MaxResults` | integer | query `MaxResults` | no | range 75.. | The maximum number of results to be returned per request that lists the tags for the resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | The list of tags associated with the specified resource. |
| `NextToken` | string | body | length 1..1024 | A token to be used by the next request if this request is truncated. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListWorkGroups`

- Lists available workgroups for the account.
- HTTP: `GET /workgroups` (success 200)
- CLI: `aws athena list-work-groups`
- boto3: `list_work_groups` (client `athena`)
- IAM actions: `athena:ListWorkGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`
- Read-only

Request (`ListWorkGroupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of workgroups to return in this request. |

Response (`ListWorkGroupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WorkGroups` | list<[WorkGroupSummary](shapes-1.md#workgroupsummary)> | body | length 0..50 | A list of WorkGroupSummary objects that include the names, descriptions, creation times, and states for each workgroup. |
| `NextToken` | string | body | length 1..1024 | A token generated by the Athena service that specifies where to continue pagination if a previous request was truncated. To obtain the next set of pages, pass in the `NextToken` from the response object of the previous page call. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/athena/service/2017-05-18/athena-2017-05-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/athena/2017-05-18/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/athena/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
