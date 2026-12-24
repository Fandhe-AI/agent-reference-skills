---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-data/service/2019-12-20/redshift-data-2019-12-20.json
---

# Redshift Data API Service operations (redshift-data)

## Signature / Usage

Operations of `redshift-data` (sdkId `Redshift Data`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchExecuteStatement`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: RedshiftData.BatchExecuteStatement
```

## Options / Props

### `BatchExecuteStatement`

- Runs one or more SQL statements, which can be data manipulation language (DML) or data definition language (DDL). Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to run SQL on Amazon Redshift Serverless with express configuration, omit `ClusterIdentifier` and `WorkgroupName`, or set `WorkgroupName` to `express-default`. The Data API signs in with your IAM identity. Also, permission to call the `redshift-serverless:GetCredentials` operation is required. `SecretArn` isn't supported. Omit `Database` to use `dev`, or specify `dev` or an external database in the format `database@catalog`.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.BatchExecuteStatement`
- CLI: `aws redshift-data batch-execute-statement`
- boto3: `batch_execute_statement` (client `redshift-data`)
- IAM actions: `redshift-data:BatchExecuteStatement`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`

Request (`BatchExecuteStatementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sqls` | list<string> | yes | length 1..40 | One or more SQL statements to run. The SQL statements run serially in the order of the array. Subsequent SQL statements don't start until the previous statement in the array completes. By default, the SQL statements are run as a single transaction. If any SQL statement fails, all work is rolled back. To change this behavior, see the `ExecutionMode` parameter. |
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `Database` | string | no |  | The name of the database. This parameter is required when authenticating using either Secrets Manager or temporary credentials. When connecting to Amazon Redshift Serverless with express configuration, this parameter is optional and defaults to `dev`; you can also specify `dev` or an external database in the format `database@catalog`. |
| `WithEvent` | boolean | no |  | A value that indicates whether to send an event to the Amazon EventBridge event bus after the SQL statements run. |
| `StatementName` | string | no | length ..2048 | The name of the SQL statements. You can name the SQL statements when you create them to identify the query. |
| `Parameters` | list<[SqlParameter](shapes-1.md#sqlparameter)> | no | length 1.. | The parameters for the SQL statements. The parameters are available to all SQL statements in the batch. Each statement can reference any subset of the provided parameters. Each provided parameter must be referenced by at least one SQL statement in the batch. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |
| `ClientToken` | string | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `ResultFormat` | string | no |  | The data format of the result of the SQL statement. If no format is specified, the default is JSON. |
| `SessionKeepAliveSeconds` | integer | no | range 0..86400 | The number of seconds to keep the session alive after the query finishes. The maximum time a session can keep alive is 24 hours. After 24 hours, the session is forced closed and the query is terminated. |
| `SessionId` | string | no | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier of the query. |
| `ExecutionMode` | string | no |  | Determines how the SQL statements in the batch are run. If set to `TRANSACTION` (the default), all SQL statements are run as a single transaction and they are committed or rolled back together. If set to `AUTO_COMMIT`, each SQL statement is committed individually, and a failure of one statement does not affect the others. |
| `WaitTimeSeconds` | integer | no | range 1..30 | The number of seconds to wait for all SQL statements in the batch to complete execution before returning the response. If the SQL statements do not complete within the specified time, the response returns the current status. The maximum value is 30 seconds. |

Response (`BatchExecuteStatementOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement whose results are to be fetched. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. This identifier is returned by `BatchExecuteStatment`. |
| `CreatedAt` | timestamp |  | The date and time (UTC) the statement was created. |
| `ClusterIdentifier` | string | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This element is not returned when connecting to a serverless workgroup. |
| `DbUser` | string |  | The database user name. |
| `DbGroups` | list<string> |  | A list of colon (:) separated names of database groups. |
| `Database` | string |  | The name of the database. |
| `SecretArn` | string |  | The name or ARN of the secret that enables access to the database. |
| `WorkgroupName` | string | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This element is not returned when connecting to a provisioned cluster. |
| `SessionId` | string | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier of the query. |
| `Status` | string |  | The status of the SQL statement. Status values are defined as follows:<br>- ABORTED - The query run was stopped by the user.<br>- FAILED - The query run failed.<br>- FINISHED - The query has finished running.<br>- PICKED - The query has been chosen to be run.<br>- STARTED - The query run has started.<br>- SUBMITTED - The query was submitted, but not yet processed. |
| `RedshiftPid` | long |  | The process identifier from Amazon Redshift. |
| `HasResultSet` | boolean |  | A value that indicates whether the statement has a result set. The result set can be empty. The value is true for an empty result set. The value is true if any substatement returns a result set. |

Errors: [`ActiveSessionsExceededException`](shapes-1.md#activesessionsexceededexception), [`ActiveStatementsExceededException`](shapes-1.md#activestatementsexceededexception), [`BatchExecuteStatementException`](shapes-1.md#batchexecutestatementexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelStatement`

- Cancels a running query. To be canceled, a query must be running.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.CancelStatement`
- CLI: `aws redshift-data cancel-statement`
- boto3: `cancel_statement` (client `redshift-data`)
- IAM actions: `redshift-data:CancelStatement`

Request (`CancelStatementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement to cancel. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. This identifier is returned by `BatchExecuteStatment`, `ExecuteStatment`, and `ListStatements`. |

Response (`CancelStatementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | boolean |  | A value that indicates whether the cancel statement succeeded (true). |

Errors: [`DatabaseConnectionException`](shapes-1.md#databaseconnectionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`QueryTimeoutException`](shapes-1.md#querytimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeStatement`

- Describes the details about a specific instance when a query was run by the Amazon Redshift Data API. The information includes when the query started, when it finished, the query status, the number of rows returned, and the SQL statement.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.DescribeStatement`
- CLI: `aws redshift-data describe-statement`
- boto3: `describe_statement` (client `redshift-data`)
- IAM actions: `redshift-data:DescribeStatement`
- Read-only

Request (`DescribeStatementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement to describe. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. A suffix indicates the number of the SQL statement. For example, `d9b6c0c9-0747-4bf4-b142-e8883122f766:2` has a suffix of `:2` that indicates the second SQL statement of a batch query. This identifier is returned by `BatchExecuteStatment`, `ExecuteStatement`, and `ListStatements`. |
| `WaitTimeSeconds` | integer | no | range 1..30 | The number of seconds to wait for the SQL statement to complete execution before returning the description. The maximum value is 30 seconds. |

Response (`DescribeStatementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement described. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. |
| `SecretArn` | string |  | The name or Amazon Resource Name (ARN) of the secret that enables access to the database. |
| `DbUser` | string |  | The database user name. |
| `Database` | string |  | The name of the database. |
| `ClusterIdentifier` | string |  | The cluster identifier. |
| `Duration` | long | model default `0` | The amount of time in nanoseconds that the statement ran. |
| `Error` | string |  | The error message from the cluster if the SQL statement encountered an error while running. |
| `Status` | string |  | The status of the SQL statement being described. Status values are defined as follows:<br>- ABORTED - The query run was stopped by the user.<br>- ALL - A status value that includes all query statuses. This value can be used to filter results.<br>- FAILED - The query run failed.<br>- FINISHED - The query has finished running.<br>- PICKED - The query has been chosen to be run.<br>- STARTED - The query run has started.<br>- SUBMITTED - The query was submitted, but not yet processed. |
| `CreatedAt` | timestamp |  | The date and time (UTC) when the SQL statement was submitted to run. |
| `UpdatedAt` | timestamp |  | The date and time (UTC) that the metadata for the SQL statement was last updated. An example is the time the status last changed. |
| `RedshiftPid` | long | model default `0` | The process identifier from Amazon Redshift. |
| `HasResultSet` | boolean |  | A value that indicates whether the statement has a result set. The result set can be empty. The value is true for an empty result set. The value is true if any substatement returns a result set. |
| `QueryString` | string |  | The SQL statement text. |
| `ResultRows` | long | model default `0` | Either the number of rows returned from the SQL statement or the number of rows affected. If result size is greater than zero, the result rows can be the number of rows affected by SQL statements such as INSERT, UPDATE, DELETE, COPY, and others. A `-1` indicates the value is null. |
| `ResultSize` | long | model default `0` | The size in bytes of the returned results. A `-1` indicates the value is null. |
| `RedshiftQueryId` | long | model default `0` | The identifier of the query generated by Amazon Redshift. These identifiers are also available in the `query_id` column of the `SYS_QUERY_HISTORY` system view. |
| `RedshiftQueryUuid` | string |  | The global unique identifier of the query generated by Amazon Redshift. These identifiers are also available in the `query_uuid` column of the `SYS_QUERY_HISTORY` system view. |
| `QueryParameters` | list<[SqlParameter](shapes-1.md#sqlparameter)> | length 1.. | The parameters for the SQL statement. |
| `SubStatements` | list<[SubStatementData](shapes-1.md#substatementdata)> |  | The SQL statements from a multiple statement run. |
| `WorkgroupName` | string | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). |
| `ResultFormat` | string |  | The data format of the result of the SQL statement. |
| `SessionId` | string |  | The session identifier of the query. |
| `ExecutionMode` | string |  | The execution mode of the batch request. `TRANSACTION` indicates all SQL statements are run as a single transaction. `AUTO_COMMIT` indicates each SQL statement is committed individually. |

Errors: [`ActiveWaitingRequestsExceededException`](shapes-1.md#activewaitingrequestsexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeTable`

- Describes the detailed information about a table from metadata in the cluster. The information includes its columns. A token is returned to page through the column list. Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to look up schemas, tables, or columns in Amazon Redshift Serverless with express configuration, set `Database` to the database that contains them, and omit `ClusterIdentifier` and `WorkgroupName` or set `WorkgroupName` to `express-default`. Access uses your IAM identity. Also, permission to call the `redshift-serverless:GetCredentials` operation is required. `SecretArn` and `ConnectedDatabase` aren't supported.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.DescribeTable`
- CLI: `aws redshift-data describe-table`
- boto3: `describe_table` (client `redshift-data`)
- IAM actions: `redshift-data:DescribeTable`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ColumnList`
- Read-only

Request (`DescribeTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `Database` | string | yes |  | The name of the database that contains the tables to be described. If `ConnectedDatabase` is not specified, this is also the database to connect to with your authentication credentials. |
| `ConnectedDatabase` | string | no |  | A database name. The connected database is specified when you connect with your authentication credentials. This parameter isn't supported when connecting to Amazon Redshift Serverless with express configuration. |
| `Schema` | string | no |  | The schema that contains the table. If no schema is specified, then matching tables for all schemas are returned. |
| `Table` | string | no |  | The table name. If no table is specified, then all tables for all matching schemas are returned. If no table and no schema is specified, then all tables for all schemas in the database are returned |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..1000; model default `0` | The maximum number of tables to return in the response. If more tables exist than fit in one response, then `NextToken` is returned to page through the results. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |

Response (`DescribeTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string |  | The table name. |
| `ColumnList` | list<[ColumnMetadata](shapes-1.md#columnmetadata)> |  | A list of columns in the table. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`DatabaseConnectionException`](shapes-1.md#databaseconnectionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`QueryTimeoutException`](shapes-1.md#querytimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExecuteStatement`

- Runs an SQL statement, which can be data manipulation language (DML) or data definition language (DDL). This statement must be a single SQL statement. Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to run SQL on Amazon Redshift Serverless with express configuration, omit `ClusterIdentifier` and `WorkgroupName`, or set `WorkgroupName` to `express-default`. The Data API signs in with your IAM identity. Also, permission to call the `redshift-serverless:GetCredentials` operation is required. `SecretArn` isn't supported. Omit `Database` to use `dev`, or specify `dev` or an external database in the format `database@catalog`.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ExecuteStatement`
- CLI: `aws redshift-data execute-statement`
- boto3: `execute_statement` (client `redshift-data`)
- IAM actions: `redshift-data:ExecuteStatement`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`

Request (`ExecuteStatementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sql` | string | yes |  | The SQL statement text to run. |
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `Database` | string | no |  | The name of the database. This parameter is required when authenticating using either Secrets Manager or temporary credentials. When connecting to Amazon Redshift Serverless with express configuration, this parameter is optional and defaults to `dev`; you can also specify `dev` or an external database in the format `database@catalog`. |
| `WithEvent` | boolean | no |  | A value that indicates whether to send an event to the Amazon EventBridge event bus after the SQL statement runs. |
| `StatementName` | string | no | length ..2048 | The name of the SQL statement. You can name the SQL statement when you create it to identify the query. |
| `Parameters` | list<[SqlParameter](shapes-1.md#sqlparameter)> | no | length 1.. | The parameters for the SQL statement. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |
| `ClientToken` | string | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `ResultFormat` | string | no |  | The data format of the result of the SQL statement. If no format is specified, the default is JSON. |
| `SessionKeepAliveSeconds` | integer | no | range 0..86400 | The number of seconds to keep the session alive after the query finishes. The maximum time a session can keep alive is 24 hours. After 24 hours, the session is forced closed and the query is terminated. |
| `SessionId` | string | no | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier of the query. |
| `WaitTimeSeconds` | integer | no | range 1..30 | The number of seconds to wait for the SQL statement to complete execution before returning the response. If the SQL statement does not complete within the specified time, the response returns the current status. The maximum value is 30 seconds. |

Response (`ExecuteStatementOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Id` | string | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement whose results are to be fetched. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. |
| `CreatedAt` | timestamp |  | The date and time (UTC) the statement was created. |
| `ClusterIdentifier` | string | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This element is not returned when connecting to a serverless workgroup. |
| `DbUser` | string |  | The database user name. |
| `DbGroups` | list<string> |  | A list of colon (:) separated names of database groups. |
| `Database` | string |  | The name of the database. |
| `SecretArn` | string |  | The name or ARN of the secret that enables access to the database. |
| `WorkgroupName` | string | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This element is not returned when connecting to a provisioned cluster. |
| `SessionId` | string | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier of the query. |
| `Status` | string |  | The status of the SQL statement. Status values are defined as follows:<br>- ABORTED - The query run was stopped by the user.<br>- FAILED - The query run failed.<br>- FINISHED - The query has finished running.<br>- PICKED - The query has been chosen to be run.<br>- STARTED - The query run has started.<br>- SUBMITTED - The query was submitted, but not yet processed. |
| `RedshiftPid` | long |  | The process identifier from Amazon Redshift. |
| `HasResultSet` | boolean |  | A value that indicates whether the statement has a result set. The result set can be empty. The value is true for an empty result set. |

Errors: [`ActiveSessionsExceededException`](shapes-1.md#activesessionsexceededexception), [`ActiveStatementsExceededException`](shapes-1.md#activestatementsexceededexception), [`ExecuteStatementException`](shapes-1.md#executestatementexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetStatementResult`

- Fetches the temporarily cached result of an SQL statement in JSON format. The `ExecuteStatement` or `BatchExecuteStatement` operation that ran the SQL statement must have specified `ResultFormat` as `JSON` , or let the format default to JSON. A token is returned to page through the statement results.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.GetStatementResult`
- CLI: `aws redshift-data get-statement-result`
- boto3: `get_statement_result` (client `redshift-data`)
- IAM actions: `redshift-data:GetStatementResult`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Records`
- Read-only

Request (`GetStatementResultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement whose results are to be fetched. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. A suffix indicates then number of the SQL statement. For example, `d9b6c0c9-0747-4bf4-b142-e8883122f766:2` has a suffix of `:2` that indicates the second SQL statement of a batch query. This identifier is returned by `BatchExecuteStatment`, `ExecuteStatment`, and `ListStatements`. |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `WaitTimeSeconds` | integer | no | range 1..30 | The number of seconds to wait for the SQL statement to complete execution before returning the result. The maximum value is 30 seconds. |

Response (`GetStatementResultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Records` | list<list<[Field](shapes-1.md#field)>> |  | The results of the SQL statement in JSON format. |
| `ColumnMetadata` | list<[ColumnMetadata](shapes-1.md#columnmetadata)> |  | The properties (metadata) of a column. |
| `TotalNumRows` | long | model default `0` | The total number of rows in the result set returned from a query. You can use this number to estimate the number of calls to the `GetStatementResult` operation needed to page through the results. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`ActiveWaitingRequestsExceededException`](shapes-1.md#activewaitingrequestsexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetStatementResultV2`

- Fetches the temporarily cached result of an SQL statement in CSV format. The `ExecuteStatement` or `BatchExecuteStatement` operation that ran the SQL statement must have specified `ResultFormat` as `CSV`. A token is returned to page through the statement results.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.GetStatementResultV2`
- CLI: `aws redshift-data get-statement-result-v2`
- boto3: `get_statement_result_v2` (client `redshift-data`)
- IAM actions: `redshift-data:GetStatementResult`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Records`
- Read-only

Request (`GetStatementResultV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement whose results are to be fetched. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. A suffix indicates then number of the SQL statement. For example, `d9b6c0c9-0747-4bf4-b142-e8883122f766:2` has a suffix of `:2` that indicates the second SQL statement of a batch query. This identifier is returned by `BatchExecuteStatment`, `ExecuteStatment`, and `ListStatements`. |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `WaitTimeSeconds` | integer | no | range 1..30 | The number of seconds to wait for the SQL statement to complete execution before returning the result. The maximum value is 30 seconds. |

Response (`GetStatementResultV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Records` | list<[QueryRecords](shapes-1.md#queryrecords)> |  | The results of the SQL statement in CSV format. |
| `ColumnMetadata` | list<[ColumnMetadata](shapes-1.md#columnmetadata)> |  | The properties (metadata) of a column. |
| `TotalNumRows` | long | model default `0` | The total number of rows in the result set returned from a query. You can use this number to estimate the number of calls to the `GetStatementResultV2` operation needed to page through the results. |
| `ResultFormat` | string |  | The data format of the result of the SQL statement. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`ActiveWaitingRequestsExceededException`](shapes-1.md#activewaitingrequestsexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatabases`

- List the databases in a cluster. A token is returned to page through the database list. Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to list the databases in Amazon Redshift Serverless with express configuration, omit `ClusterIdentifier`, `WorkgroupName`, and `Database`, or set only `WorkgroupName` to `express-default`. The Data API uses your IAM identity, and `SecretArn` isn't supported. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ListDatabases`
- CLI: `aws redshift-data list-databases`
- boto3: `list_databases` (client `redshift-data`)
- IAM actions: `redshift-data:ListDatabases`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Databases`
- Read-only

Request (`ListDatabasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `Database` | string | no |  | The name of the database. This parameter is required when authenticating using either Secrets Manager or temporary credentials. This parameter isn't supported when connecting to Amazon Redshift Serverless with express configuration. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..1000; model default `0` | The maximum number of databases to return in the response. If more databases exist than fit in one response, then `NextToken` is returned to page through the results. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |

Response (`ListDatabasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Databases` | list<string> |  | The names of databases. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`DatabaseConnectionException`](shapes-1.md#databaseconnectionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`QueryTimeoutException`](shapes-1.md#querytimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSchemas`

- Lists the schemas in a database. A token is returned to page through the schema list. Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to look up schemas, tables, or columns in Amazon Redshift Serverless with express configuration, set `Database` to the database that contains them, and omit `ClusterIdentifier` and `WorkgroupName` or set `WorkgroupName` to `express-default`. Access uses your IAM identity. Also, permission to call the `redshift-serverless:GetCredentials` operation is required. `SecretArn` and `ConnectedDatabase` aren't supported.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ListSchemas`
- CLI: `aws redshift-data list-schemas`
- boto3: `list_schemas` (client `redshift-data`)
- IAM actions: `redshift-data:ListSchemas`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Schemas`
- Read-only

Request (`ListSchemasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `Database` | string | yes |  | The name of the database that contains the schemas to list. If `ConnectedDatabase` is not specified, this is also the database to connect to with your authentication credentials. |
| `ConnectedDatabase` | string | no |  | A database name. The connected database is specified when you connect with your authentication credentials. This parameter isn't supported when connecting to Amazon Redshift Serverless with express configuration. |
| `SchemaPattern` | string | no |  | A pattern to filter results by schema name. Within a schema pattern, "%" means match any substring of 0 or more characters and "\_" means match any one character. Only schema name entries matching the search pattern are returned. |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..1000; model default `0` | The maximum number of schemas to return in the response. If more schemas exist than fit in one response, then `NextToken` is returned to page through the results. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |

Response (`ListSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Schemas` | list<string> |  | The schemas that match the request pattern. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`DatabaseConnectionException`](shapes-1.md#databaseconnectionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`QueryTimeoutException`](shapes-1.md#querytimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSessions`

- Lists the sessions that the caller created in the last 24 hours. By default, only sessions with a status of `AVAILABLE` or `BUSY` are returned. You can filter the results by session status, compute target (cluster or serverless workgroup), or database. To retrieve the metadata for a single session, provide the `SessionId` parameter. Use `NextToken` to page through the session list.<br>Returns only the sessions that the caller created. When identity-enhanced role sessions are used, you must provide either the `ClusterIdentifier` or `WorkgroupName` parameter to ensure that the IAM Identity Center user can only access the Amazon Redshift IAM Identity Center applications they are assigned. For more information, see [Trusted identity propagation overview](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html).
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ListSessions`
- CLI: `aws redshift-data list-sessions`
- boto3: `list_sessions` (client `redshift-data`)
- IAM actions: `redshift-data:ListSessions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Sessions`
- Read-only

Request (`ListSessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of sessions to return in the response. If more sessions exist than fit in one response, the operation returns `NextToken` to paginate the results. |
| `SessionId` | string | no | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of a specific session to return metadata for. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. When you provide `SessionId`, you can't specify `Status`, `ClusterIdentifier`, `WorkgroupName`, or `Database`. |
| `Status` | string | no |  | The status of the sessions to list. If no status is specified, sessions with a status of `AVAILABLE` or `BUSY` are returned. Status values are defined as follows:<br>- AVAILABLE – The session is open and ready to run a SQL statement.<br>- BUSY – The session is currently running a SQL statement.<br>- CLOSED – The session is closed and can no longer run SQL statements. |
| `RoleLevel` | boolean | no |  | Specifies whether to return all sessions created by the caller's IAM role, including sessions from previous IAM sessions. If false, only sessions created in the current IAM session are returned. The default is true. |
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. Only sessions on this cluster are returned. When providing `ClusterIdentifier`, then `WorkgroupName` can't be specified. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). Only sessions on this workgroup are returned. When providing `WorkgroupName`, then `ClusterIdentifier` can't be specified. |
| `Database` | string | no |  | The name of the database. Only sessions connected to this database are returned. |

Response (`ListSessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sessions` | list<[SessionData](shapes-1.md#sessiondata)> |  | The sessions that match the request. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListStatements`

- List of SQL statements. By default, only finished statements are shown. A token is returned to page through the statement list.<br>When you use identity-enhanced role sessions to list statements, you must provide either the `cluster-identifier` or `workgroup-name` parameter. This ensures that the IdC user can only access the Amazon Redshift IdC applications they are assigned. For more information, see [Trusted identity propagation overview](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html).<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ListStatements`
- CLI: `aws redshift-data list-statements`
- boto3: `list_statements` (client `redshift-data`)
- IAM actions: `redshift-data:ListStatements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Statements`
- Read-only

Request (`ListStatementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of SQL statements to return in the response. If more SQL statements exist than fit in one response, then `NextToken` is returned to page through the results. |
| `StatementName` | string | no | length ..2048 | The name of the SQL statement specified as input to `BatchExecuteStatement` or `ExecuteStatement` to identify the query. You can list multiple statements by providing a prefix that matches the beginning of the statement name. For example, to list myStatement1, myStatement2, myStatement3, and so on, then provide the a value of `myStatement`. Data API does a case-sensitive match of SQL statement names to the prefix value you provide. |
| `Status` | string | no |  | The status of the SQL statement to list. Status values are defined as follows:<br>- ABORTED - The query run was stopped by the user.<br>- ALL - A status value that includes all query statuses. This value can be used to filter results.<br>- FAILED - The query run failed.<br>- FINISHED - The query has finished running.<br>- PICKED - The query has been chosen to be run.<br>- STARTED - The query run has started.<br>- SUBMITTED - The query was submitted, but not yet processed. |
| `RoleLevel` | boolean | no |  | A value that filters which statements to return in the response. If true, all statements run by the caller's IAM role are returned. If false, only statements run by the caller's IAM role in the current IAM session are returned. The default is true. |
| `Database` | string | no |  | The name of the database when listing statements run against a `ClusterIdentifier` or `WorkgroupName`. When listing statements run against the `express-default` workgroup, omit this parameter to list statements for all databases, or specify `dev` or an external database in the format `database@catalog`. |
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. Only statements that ran on this cluster are returned. When providing `ClusterIdentifier`, then `WorkgroupName` can't be specified. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). Only statements that ran on this workgroup are returned. When providing `WorkgroupName`, then `ClusterIdentifier` can't be specified. |

Response (`ListStatementsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statements` | list<[StatementData](shapes-1.md#statementdata)> |  | The SQL statements. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTables`

- List the tables in a database. If neither `SchemaPattern` nor `TablePattern` are specified, then all tables in the database are returned. A token is returned to page through the table list. Depending on the authorization method, use one of the following combinations of request parameters:<br>- Secrets Manager - when connecting to a cluster, provide the `secret-arn` of a secret stored in Secrets Manager which has `username` and `password`. The specified secret contains credentials to connect to the `database` you specify. When you are connecting to a cluster, you also supply the database name, If you provide a cluster identifier (`dbClusterIdentifier`), it must match the cluster identifier stored in the secret. When you are connecting to a serverless workgroup, you also supply the database name.<br>- Temporary credentials - when connecting to your data warehouse, choose one of the following options:<br>- When connecting to a serverless workgroup, specify the workgroup name and database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift-serverless:GetCredentials` operation is required.<br>- When connecting to a cluster as an IAM identity, specify the cluster identifier and the database name. The database user name is derived from the IAM identity. For example, `arn:iam::123456789012:user:foo` has the database user name `IAM:foo`. Also, permission to call the `redshift:GetClusterCredentialsWithIAM` operation is required.<br>- When connecting to a cluster as a database user, specify the cluster identifier, the database name, and the database user name. Also, permission to call the `redshift:GetClusterCredentials` operation is required.<br>- Express configuration - to look up schemas, tables, or columns in Amazon Redshift Serverless with express configuration, set `Database` to the database that contains them, and omit `ClusterIdentifier` and `WorkgroupName` or set `WorkgroupName` to `express-default`. Access uses your IAM identity. Also, permission to call the `redshift-serverless:GetCredentials` operation is required. `SecretArn` and `ConnectedDatabase` aren't supported.<br>For more information about the Amazon Redshift Data API and CLI usage examples, see [Using the Amazon Redshift Data API](https://docs.aws.amazon.com/redshift/latest/mgmt/data-api.html) in the Amazon Redshift Management Guide.
- HTTP: `POST /` with `X-Amz-Target: RedshiftData.ListTables`
- CLI: `aws redshift-data list-tables`
- boto3: `list_tables` (client `redshift-data`)
- IAM actions: `redshift-data:ListTables`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `redshift-serverless:GetCredentials`, `redshift:GetClusterCredentialsWithIAM`, `redshift:GetClusterCredentials`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Tables`
- Read-only

Request (`ListTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 1..63; pattern `^[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The cluster identifier. This parameter is required when connecting to a cluster and authenticating using either Secrets Manager or temporary credentials. |
| `SecretArn` | string | no |  | The name or ARN of the secret that enables access to the database. This parameter is required when authenticating using Secrets Manager. |
| `DbUser` | string | no |  | The database user name. This parameter is required when connecting to a cluster as a database user and authenticating using temporary credentials. |
| `Database` | string | yes |  | The name of the database that contains the tables to list. If `ConnectedDatabase` is not specified, this is also the database to connect to with your authentication credentials. |
| `ConnectedDatabase` | string | no |  | A database name. The connected database is specified when you connect with your authentication credentials. This parameter isn't supported when connecting to Amazon Redshift Serverless with express configuration. |
| `SchemaPattern` | string | no |  | A pattern to filter results by schema name. Within a schema pattern, "%" means match any substring of 0 or more characters and "\_" means match any one character. Only schema name entries matching the search pattern are returned. If `SchemaPattern` is not specified, then all tables that match `TablePattern` are returned. If neither `SchemaPattern` or `TablePattern` are specified, then all tables are returned. |
| `TablePattern` | string | no |  | A pattern to filter results by table name. Within a table pattern, "%" means match any substring of 0 or more characters and "\_" means match any one character. Only table name entries matching the search pattern are returned. If `TablePattern` is not specified, then all tables that match `SchemaPattern`are returned. If neither `SchemaPattern` or `TablePattern` are specified, then all tables are returned. |
| `NextToken` | string | no |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |
| `MaxResults` | integer | no | range 0..1000; model default `0` | The maximum number of tables to return in the response. If more tables exist than fit in one response, then `NextToken` is returned to page through the results. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This parameter is required when connecting to a serverless workgroup and authenticating using either Secrets Manager or temporary credentials. |

Response (`ListTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tables` | list<[TableMember](shapes-1.md#tablemember)> |  | The tables that match the request pattern. |
| `NextToken` | string |  | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. |

Errors: [`DatabaseConnectionException`](shapes-1.md#databaseconnectionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`QueryTimeoutException`](shapes-1.md#querytimeoutexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-data/service/2019-12-20/redshift-data-2019-12-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-data.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/redshift-data/2019-12-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift-data/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
