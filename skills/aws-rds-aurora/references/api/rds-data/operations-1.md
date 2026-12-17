---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds-data/service/2018-08-01/rds-data-2018-08-01.json
---

# AWS RDS DataService operations (rds-data)

## Signature / Usage

Operations of `rds-data` (sdkId `RDS Data`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchExecuteStatement`, built from the `smithy.api#http` trait; no values or body.

```http
POST /BatchExecute HTTP/1.1
```

## Options / Props

### `BatchExecuteStatement`

- Runs a batch SQL statement over an array of data.<br>You can run bulk update and insert operations for multiple records using a DML statement with different parameter sets. Bulk operations can provide a significant performance improvement over individual insert and update operations.<br>Note:<br>If a call isn't part of a transaction because it doesn't include the `transactionID` parameter, changes that result from the call are committed automatically.<br>There isn't a fixed upper limit on the number of parameter sets. However, the maximum size of the HTTP request submitted through the Data API is 4 MiB. If the request exceeds this limit, the Data API returns an error and doesn't process the request. This 4-MiB limit includes the size of the HTTP headers and the JSON notation in the request. Thus, the number of parameter sets that you can include depends on a combination of factors, such as the size of the SQL statement and the size of each parameter set.<br>The response size limit is 1 MiB. If the call returns more than 1 MiB of response data, the call is terminated.
- HTTP: `POST /BatchExecute` (success 200)
- CLI: `aws rds-data batch-execute-statement`
- boto3: `batch_execute_statement` (client `rds-data`)
- IAM actions: `rds-data:BatchExecuteStatement`

Request (`BatchExecuteStatementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster. |
| `secretArn` | string | body | yes | length 11..570 | The ARN of the secret that enables access to the DB cluster. Enter the database user name and password for the credentials in the secret.<br>For information about creating the secret, see [Create a database secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_database_secret.html). |
| `sql` | string | body | yes | length ..65536 | The SQL statement to run. Don't include a semicolon (;) at the end of the SQL statement. |
| `database` | string | body | no | length ..64 | The name of the database. |
| `schema` | string | body | no | length ..64 | The name of the database schema.<br>Note:<br>Currently, the `schema` parameter isn't supported. |
| `parameterSets` | list<list<[SqlParameter](shapes-1.md#sqlparameter)>> | body | no |  | The parameter set for the batch operation.<br>The SQL statement is executed as many times as the number of parameter sets provided. To execute a SQL statement with no parameters, use one of the following options:<br>- Specify one or more empty parameter sets.<br>- Use the `ExecuteStatement` operation instead of the `BatchExecuteStatement` operation.<br>Note:<br>Array parameters are not supported. |
| `transactionId` | string | body | no | length ..192 | The identifier of a transaction that was started by using the `BeginTransaction` operation. Specify the transaction ID of the transaction that you want to include the SQL statement in.<br>If the SQL statement is not part of a transaction, don't set this parameter. |

Response (`BatchExecuteStatementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `updateResults` | list<[UpdateResult](shapes-1.md#updateresult)> | body |  | The execution results of each batch entry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`DatabaseErrorException`](shapes-1.md#databaseerrorexception), [`DatabaseNotFoundException`](shapes-1.md#databasenotfoundexception), [`DatabaseResumingException`](shapes-1.md#databaseresumingexception), [`DatabaseUnavailableException`](shapes-1.md#databaseunavailableexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`HttpEndpointNotEnabledException`](shapes-1.md#httpendpointnotenabledexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`InvalidSecretException`](shapes-1.md#invalidsecretexception), [`SecretsErrorException`](shapes-1.md#secretserrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror), [`StatementTimeoutException`](shapes-1.md#statementtimeoutexception), [`TransactionNotFoundException`](shapes-1.md#transactionnotfoundexception)

### `BeginTransaction`

- Starts a SQL transaction.<br>Note:<br>A transaction can run for a maximum of 24 hours. A transaction is terminated and rolled back automatically after 24 hours.<br>A transaction times out if no calls use its transaction ID in three minutes. If a transaction times out before it's committed, it's rolled back automatically.<br>For Aurora MySQL, DDL statements inside a transaction cause an implicit commit. We recommend that you run each MySQL DDL statement in a separate `ExecuteStatement` call with `continueAfterTimeout` enabled.
- HTTP: `POST /BeginTransaction` (success 200)
- CLI: `aws rds-data begin-transaction`
- boto3: `begin_transaction` (client `rds-data`)
- IAM actions: `rds-data:BeginTransaction`

Request (`BeginTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster. |
| `secretArn` | string | body | yes | length 11..570 | The name or ARN of the secret that enables access to the DB cluster. |
| `database` | string | body | no | length ..64 | The name of the database. |
| `schema` | string | body | no | length ..64 | The name of the database schema. |

Response (`BeginTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `transactionId` | string | body | length ..192 | The transaction ID of the transaction started by the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`DatabaseErrorException`](shapes-1.md#databaseerrorexception), [`DatabaseNotFoundException`](shapes-1.md#databasenotfoundexception), [`DatabaseResumingException`](shapes-1.md#databaseresumingexception), [`DatabaseUnavailableException`](shapes-1.md#databaseunavailableexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`HttpEndpointNotEnabledException`](shapes-1.md#httpendpointnotenabledexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`InvalidSecretException`](shapes-1.md#invalidsecretexception), [`SecretsErrorException`](shapes-1.md#secretserrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror), [`StatementTimeoutException`](shapes-1.md#statementtimeoutexception), [`TransactionNotFoundException`](shapes-1.md#transactionnotfoundexception)

### `CommitTransaction`

- Ends a SQL transaction started with the `BeginTransaction` operation and commits the changes.
- HTTP: `POST /CommitTransaction` (success 200)
- CLI: `aws rds-data commit-transaction`
- boto3: `commit_transaction` (client `rds-data`)
- IAM actions: `rds-data:CommitTransaction`

Request (`CommitTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster. |
| `secretArn` | string | body | yes | length 11..570 | The name or ARN of the secret that enables access to the DB cluster. |
| `transactionId` | string | body | yes | length ..192 | The identifier of the transaction to end and commit. |

Response (`CommitTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `transactionStatus` | string | body | length ..128 | The status of the commit operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`DatabaseErrorException`](shapes-1.md#databaseerrorexception), [`DatabaseNotFoundException`](shapes-1.md#databasenotfoundexception), [`DatabaseUnavailableException`](shapes-1.md#databaseunavailableexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`HttpEndpointNotEnabledException`](shapes-1.md#httpendpointnotenabledexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`InvalidSecretException`](shapes-1.md#invalidsecretexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`SecretsErrorException`](shapes-1.md#secretserrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror), [`StatementTimeoutException`](shapes-1.md#statementtimeoutexception), [`TransactionNotFoundException`](shapes-1.md#transactionnotfoundexception)

### `ExecuteSql`

- Deprecated: The ExecuteSql API is deprecated, please use the ExecuteStatement API.
- Runs one or more SQL statements.<br>Note:<br>This operation is deprecated. Please use the `BatchExecuteStatement` or `ExecuteStatement` operation.
- HTTP: `POST /ExecuteSql` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `execute_sql` (client `rds-data`)
- IAM actions: `rds-data:ExecuteSql`

Request (`ExecuteSqlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `dbClusterOrInstanceArn` | string | body | yes | length 11..570 | The ARN of the Aurora Serverless DB cluster. |
| `awsSecretStoreArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the secret that enables access to the DB cluster. Enter the database user name and password for the credentials in the secret.<br>For information about creating the secret, see [Create a database secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_database_secret.html). |
| `sqlStatements` | string | body | yes | length ..65536 | One or more SQL statements to run on the DB cluster.<br>You can separate SQL statements from each other with a semicolon (;). Any valid SQL statement is permitted, including data definition, data manipulation, and commit statements. |
| `database` | string | body | no | length ..64 | The name of the database. |
| `schema` | string | body | no | length ..64 | The name of the database schema. |

Response (`ExecuteSqlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sqlStatementResults` | list<[SqlStatementResult](shapes-1.md#sqlstatementresult)> | body |  | The results of the SQL statement or statements. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror)

### `ExecuteStatement`

- Runs a SQL statement against a database.<br>Note:<br>If a call isn't part of a transaction because it doesn't include the `transactionID` parameter, changes that result from the call are committed automatically.<br>If the binary response data from the database is more than 1 MB, the call is terminated.
- HTTP: `POST /Execute` (success 200)
- CLI: `aws rds-data execute-statement`
- boto3: `execute_statement` (client `rds-data`)
- IAM actions: `rds-data:ExecuteStatement`

Request (`ExecuteStatementRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster. |
| `secretArn` | string | body | yes | length 11..570 | The ARN of the secret that enables access to the DB cluster. Enter the database user name and password for the credentials in the secret.<br>For information about creating the secret, see [Create a database secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create_database_secret.html).<br>Note:<br>When you use the CLI on Linux to reference a secret created in the RDS console, the ARN might include special characters like `rds!cluster`. If you enclose the ARN in double quotes, the `!` character might trigger a shell expansion error, such as `-bash: !cluster: event not found`. To avoid this, escape the exclamation mark (\!) in the ARN or enclose the entire ARN in single quotes (') instead of double quotes.<br>Alternatively, disable shell history expansion by running `set +H` before you execute the command. |
| `sql` | string | body | yes | length ..65536 | The SQL statement to run. |
| `database` | string | body | no | length ..64 | The name of the database. |
| `schema` | string | body | no | length ..64 | The name of the database schema.<br>Note:<br>Currently, the `schema` parameter isn't supported. |
| `parameters` | list<[SqlParameter](shapes-1.md#sqlparameter)> | body | no |  | The parameters for the SQL statement.<br>Note:<br>Array parameters are not supported. |
| `transactionId` | string | body | no | length ..192 | The identifier of a transaction that was started by using the `BeginTransaction` operation. Specify the transaction ID of the transaction that you want to include the SQL statement in.<br>If the SQL statement is not part of a transaction, don't set this parameter. |
| `includeResultMetadata` | boolean | body | no | model default `false` | A value that indicates whether to include metadata in the results. |
| `continueAfterTimeout` | boolean | body | no | model default `false` | A value that indicates whether to continue running the statement after the call times out. By default, the statement stops running when the call times out.<br>Note:<br>For DDL statements, we recommend continuing to run the statement after the call times out. When a DDL statement terminates before it is finished running, it can result in errors and possibly corrupted data structures. |
| `resultSetOptions` | [ResultSetOptions](shapes-1.md#resultsetoptions) | body | no |  | Options that control how the result set is returned. |
| `formatRecordsAs` | [RecordsFormatType](shapes-1.md#recordsformattype) | body | no |  | A value that indicates whether to format the result set as a single JSON string. This parameter only applies to `SELECT` statements and is ignored for other types of statements. Allowed values are `NONE` and `JSON`. The default value is `NONE`. The result is returned in the `formattedRecords` field.<br>For usage information about the JSON format for result sets, see [Using the Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.html) in the Amazon Aurora User Guide. |

Response (`ExecuteStatementResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `records` | list<list<[Field](shapes-1.md#field)>> | body |  | The records returned by the SQL statement. This field is blank if the `formatRecordsAs` parameter is set to `JSON`. |
| `columnMetadata` | list<[ColumnMetadata](shapes-1.md#columnmetadata)> | body |  | Metadata for the columns included in the results. This field is blank if the `formatRecordsAs` parameter is set to `JSON`. |
| `numberOfRecordsUpdated` | long | body | model default `0` | The number of records updated by the request. |
| `generatedFields` | list<[Field](shapes-1.md#field)> | body |  | Values for fields generated during a DML request.<br>Note:<br>The `generatedFields` data isn't supported by Aurora PostgreSQL. To get the values of generated fields, use the `RETURNING` clause. For more information, see [Returning Data From Modified Rows](https://www.postgresql.org/docs/10/dml-returning.html) in the PostgreSQL documentation. |
| `formattedRecords` | string | body |  | A string value that represents the result set of a `SELECT` statement in JSON format. This value is only present when the `formatRecordsAs` parameter is set to `JSON`.<br>The size limit for this field is currently 10 MB. If the JSON-formatted string representing the result set requires more than 10 MB, the call returns an error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`DatabaseErrorException`](shapes-1.md#databaseerrorexception), [`DatabaseNotFoundException`](shapes-1.md#databasenotfoundexception), [`DatabaseResumingException`](shapes-1.md#databaseresumingexception), [`DatabaseUnavailableException`](shapes-1.md#databaseunavailableexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`HttpEndpointNotEnabledException`](shapes-1.md#httpendpointnotenabledexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`InvalidSecretException`](shapes-1.md#invalidsecretexception), [`SecretsErrorException`](shapes-1.md#secretserrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror), [`StatementTimeoutException`](shapes-1.md#statementtimeoutexception), [`TransactionNotFoundException`](shapes-1.md#transactionnotfoundexception), [`UnsupportedResultException`](shapes-1.md#unsupportedresultexception)

### `RollbackTransaction`

- Performs a rollback of a transaction. Rolling back a transaction cancels its changes.
- HTTP: `POST /RollbackTransaction` (success 200)
- CLI: `aws rds-data rollback-transaction`
- boto3: `rollback_transaction` (client `rds-data`)
- IAM actions: `rds-data:RollbackTransaction`

Request (`RollbackTransactionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 11..570 | The Amazon Resource Name (ARN) of the Aurora Serverless DB cluster. |
| `secretArn` | string | body | yes | length 11..570 | The name or ARN of the secret that enables access to the DB cluster. |
| `transactionId` | string | body | yes | length ..192 | The identifier of the transaction to roll back. |

Response (`RollbackTransactionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `transactionStatus` | string | body | length ..128 | The status of the rollback operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`DatabaseErrorException`](shapes-1.md#databaseerrorexception), [`DatabaseNotFoundException`](shapes-1.md#databasenotfoundexception), [`DatabaseUnavailableException`](shapes-1.md#databaseunavailableexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`HttpEndpointNotEnabledException`](shapes-1.md#httpendpointnotenabledexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`InvalidSecretException`](shapes-1.md#invalidsecretexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`SecretsErrorException`](shapes-1.md#secretserrorexception), [`ServiceUnavailableError`](shapes-1.md#serviceunavailableerror), [`StatementTimeoutException`](shapes-1.md#statementtimeoutexception), [`TransactionNotFoundException`](shapes-1.md#transactionnotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds-data/service/2018-08-01/rds-data-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `ExecuteSql` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "The ExecuteSql API is deprecated, please use the ExecuteStatement API.", since "2019-03-21").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rds-data/2018-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds-data/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
