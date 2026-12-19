---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue operations (glue) (part 4/6)

## Signature / Usage

Operations of `glue` (sdkId `Glue`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetSchema`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSGlue.GetSchema
```

## Options / Props

### `GetSchema`

- Describes the specified schema in detail.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSchema`
- CLI: `aws glue get-schema`
- boto3: `get_schema` (client `glue`)
- IAM actions: `glue:GetSchema`

Request (`GetSchemaInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided. |

Response (`GetSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegistryName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the registry. |
| `RegistryArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the registry. |
| `SchemaName` | string | length 1..255; pattern `^[a-zA-Z0-9-_$#.]+$` | The name of the schema. |
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of schema if specified when created |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `Compatibility` | [Compatibility](shapes-1.md#compatibility) |  | The compatibility mode of the schema. |
| `SchemaCheckpoint` | long | range 1..100000 | The version number of the checkpoint (the last time the compatibility mode was changed). |
| `LatestSchemaVersion` | long | range 1..100000 | The latest version of the schema associated with the returned schema definition. |
| `NextSchemaVersion` | long | range 1..100000 | The next version of the schema associated with the returned schema definition. |
| `SchemaStatus` | [SchemaStatus](shapes-5.md#schemastatus) |  | The status of the schema. |
| `CreatedTime` | string |  | The date and time the schema was created. |
| `UpdatedTime` | string |  | The date and time the schema was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetSchemaByDefinition`

- Retrieves a schema by the `SchemaDefinition`. The schema definition is sent to the Schema Registry, canonicalized, and hashed. If the hash is matched within the scope of the `SchemaName` or ARN (or the default registry, if none is supplied), that schema’s metadata is returned. Otherwise, a 404 or NotFound error is returned. Schema versions in `Deleted` statuses will not be included in the results.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSchemaByDefinition`
- CLI: `aws glue get-schema-by-definition`
- boto3: `get_schema_by_definition` (client `glue`)
- IAM actions: `glue:GetSchemaByDefinition`

Request (`GetSchemaByDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. One of `SchemaArn` or `SchemaName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. One of `SchemaArn` or `SchemaName` has to be provided. |
| `SchemaDefinition` | string | yes | length 1..170000; pattern `\S` | The definition of the schema for which schema details are required. |

Response (`GetSchemaByDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The schema ID of the schema version. |
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `Status` | [SchemaVersionStatus](shapes-5.md#schemaversionstatus) |  | The status of the schema version. |
| `CreatedTime` | string |  | The date and time the schema was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetSchemaVersion`

- Get the specified schema by its unique ID assigned when a version of the schema is created or registered. Schema versions in Deleted status will not be included in the results.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSchemaVersion`
- CLI: `aws glue get-schema-version`
- boto3: `get_schema_version` (client `glue`)
- IAM actions: `glue:GetSchemaVersion`

Request (`GetSchemaVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | no |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. Either `SchemaArn` or `SchemaName` and `RegistryName` has to be provided. |
| `SchemaVersionId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The `SchemaVersionId` of the schema version. This field is required for fetching by schema ID. Either this or the `SchemaId` wrapper has to be provided. |
| `SchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | no |  | The version number of the schema. |

Response (`GetSchemaVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaVersionId` | string | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The `SchemaVersionId` of the schema version. |
| `SchemaDefinition` | string | length 1..170000; pattern `\S` | The schema definition for the schema ID. |
| `DataFormat` | [DataFormat](shapes-1.md#dataformat) |  | The data format of the schema definition. Currently `AVRO`, `JSON` and `PROTOBUF` are supported. |
| `SchemaArn` | string | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the schema. |
| `VersionNumber` | long | range 1..100000 | The version number of the schema. |
| `Status` | [SchemaVersionStatus](shapes-5.md#schemaversionstatus) |  | The status of the schema version. |
| `CreatedTime` | string |  | The date and time the schema version was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetSchemaVersionsDiff`

- Fetches the schema version difference in the specified difference type between two stored schema versions in the Schema Registry.<br>This API allows you to compare two schema versions between two schema definitions under the same schema.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSchemaVersionsDiff`
- CLI: `aws glue get-schema-versions-diff`
- boto3: `get_schema_versions_diff` (client `glue`)
- IAM actions: `glue:GetSchemaVersionsDiff`

Request (`GetSchemaVersionsDiffInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SchemaId` | [SchemaId](shapes-5.md#schemaid) | yes |  | This is a wrapper structure to contain schema identity fields. The structure contains:<br>- SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. One of `SchemaArn` or `SchemaName` has to be provided.<br>- SchemaId$SchemaName: The name of the schema. One of `SchemaArn` or `SchemaName` has to be provided. |
| `FirstSchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | yes |  | The first of the two schema versions to be compared. |
| `SecondSchemaVersionNumber` | [SchemaVersionNumber](shapes-5.md#schemaversionnumber) | yes |  | The second of the two schema versions to be compared. |
| `SchemaDiffType` | [SchemaDiffType](shapes-5.md#schemadifftype) | yes |  | Refers to `SYNTAX_DIFF`, which is the currently supported diff type. |

Response (`GetSchemaVersionsDiffResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Diff` | string | length 1..340000; pattern `\S` | The difference between schemas as a string in JsonPatch format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetSecurityConfiguration`

- Retrieves a specified security configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSecurityConfiguration`
- CLI: `aws glue get-security-configuration`
- boto3: `get_security_configuration` (client `glue`)
- IAM actions: `glue:GetSecurityConfiguration`

Request (`GetSecurityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the security configuration to retrieve. |

Response (`GetSecurityConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityConfiguration` | [SecurityConfiguration](shapes-5.md#securityconfiguration) |  | The requested security configuration. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetSecurityConfigurations`

- Retrieves a list of all security configurations.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSecurityConfigurations`
- CLI: `aws glue get-security-configurations`
- boto3: `get_security_configurations` (client `glue`)
- IAM actions: `glue:GetSecurityConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityConfigurations`, pageSize `MaxResults`

Request (`GetSecurityConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`GetSecurityConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityConfigurations` | list<[SecurityConfiguration](shapes-5.md#securityconfiguration)> |  | A list of security configurations. |
| `NextToken` | string |  | A continuation token, if there are more security configurations to return. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetSession`

- Retrieves the session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSession`
- CLI: `aws glue get-session`
- boto3: `get_session` (client `glue`)
- IAM actions: `glue:GetSession`

Request (`GetSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`GetSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Session` | [Session](shapes-7.md#session) |  | The session object is returned in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetSessionEndpoint`

- Returns the Spark Connect endpoint URL and authentication token for an interactive session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSessionEndpoint`
- CLI: `aws glue get-session-endpoint`
- boto3: `get_session_endpoint` (client `glue`)
- IAM actions: `glue:GetSessionEndpoint`
- Read-only

Request (`GetSessionEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique identifier of the interactive session. |

Response (`GetSessionEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SparkConnect` | [SessionEndpoint](shapes-5.md#sessionendpoint) |  | The Spark Connect endpoint details for the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetStatement`

- Retrieves the statement.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetStatement`
- CLI: `aws glue get-statement`
- boto3: `get_statement` (client `glue`)
- IAM actions: `glue:GetStatement`

Request (`GetStatementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Session ID of the statement. |
| `Id` | integer | yes | model default `0` | The Id of the statement. |
| `RequestOrigin` | string | no | length 1..128; pattern `^[\.\-_A-Za-z0-9]+$` | The origin of the request. |

Response (`GetStatementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statement` | [Statement](shapes-5.md#statement) |  | Returns the statement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`IllegalSessionStateException`](shapes-3.md#illegalsessionstateexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetSystemLogsForJobRun`

- Retrieves the system logs for a job run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSystemLogsForJobRun`
- CLI: `aws glue get-system-logs-for-job-run`
- boto3: `get_system_logs_for_job_run` (client `glue`)
- IAM actions: `glue:GetDatabases`, `glue:GetSystemLogsForJobRun`, `glue:SearchTables`
- Read-only

Request (`GetSystemLogsForJobRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the job run. |

Response (`GetSystemLogsForJobRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SystemLogsUrl` | string | length 0..40000 | The URL to download the system logs for the job run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetSystemLogsForSession`

- Retrieves the system logs for an interactive session.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSystemLogsForSession`
- CLI: `aws glue get-system-logs-for-session`
- boto3: `get_system_logs_for_session` (client `glue`)
- IAM actions: `glue:GetDatabases`, `glue:GetSystemLogsForSession`, `glue:SearchTables`
- Read-only

Request (`GetSystemLogsForSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session. |

Response (`GetSystemLogsForSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SystemLogsUrl` | string | length 0..40000 | The URL to download the system logs for the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `GetSystemTable`

- Retrieves the status and configuration of a single Glue system table for the account in the current Region.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetSystemTable`
- CLI: `aws glue get-system-table`
- boto3: `get_system_table` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetSystemTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SystemTableType` | string | yes | length 1..1024 | The type of the system table to retrieve. Valid values are `GLUE_JOB_RUNS` and `GLUE_SESSIONS`. |

Response (`GetSystemTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SystemTableType` | string | length 1..1024 | The type of the system table. |
| `Status` | string |  | The current status of the system table. Valid values are:<br>- `ENABLED` – The table has been enabled, but provisioning has not yet started.<br>- `IN_PROGRESS` – The table is being provisioned.<br>- `ACTIVE` – The table is provisioned and data is being published to it.<br>- `FAILED` – Provisioning failed. See `StatusDetails` for the reason.<br>- `INACTIVE` – The table is no longer receiving data. |
| `TableArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the system table. This field is not returned until the table has been provisioned. |
| `StatusDetails` | string |  | Additional details about the status of the system table, such as the reason for a `FAILED` status. |
| `EncryptionConfiguration` | [SystemTableEncryptionConfiguration](shapes-5.md#systemtableencryptionconfiguration) |  | The encryption configuration of the system table. |
| `AdditionalConfiguration` | map<string, string> | length 0..100 | A map of additional configuration properties for the system table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTable`

- Retrieves the `Table` definition in a Data Catalog for a specified table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTable`
- CLI: `aws glue get-table`
- boto3: `get_table` (client `glue`)
- IAM actions: `glue:GetTable`, `athena:GetTable`

Request (`GetTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the table resides. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table for which to retrieve the definition. For Hive compatibility, this name is entirely lowercase. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to read the table contents. |
| `QueryAsOfTime` | timestamp | no |  | The time as of when to read the table contents. If not set, the most recent transaction commit time will be used. Cannot be specified along with `TransactionId`. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  | A structure containing the Lake Formation [audit context](https://docs.aws.amazon.com/glue/latest/webapi/API_AuditContext.html). |
| `IncludeStatusDetails` | boolean | no |  | Specifies whether to include status details related to a request to create or update an Glue Data Catalog view. |
| `AttributesToGet` | list<[TableAttributes](shapes-5.md#tableattributes)> | no |  | Specifies the table fields returned by the `GetTable` call. This parameter doesn't accept an empty list.<br>The following are the valid combinations of values:<br>- `DEFAULT` - Returns the Hive-style table definition only.<br>- `LATEST_ICEBERG_METADATA` - Returns only the latest Apache Iceberg table metadata.<br>- `DEFAULT`, `LATEST_ICEBERG_METADATA` - Returns both the Hive-style table definition and the latest Apache Iceberg table metadata. |

Response (`GetTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [Table](shapes-6.md#table) |  | The `Table` object that defines the specified table. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ResourceNotReadyException`](shapes-4.md#resourcenotreadyexception)

### `GetTableOptimizer`

- Returns the configuration of all optimizers associated with a specified table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTableOptimizer`
- CLI: `aws glue get-table-optimizer`
- boto3: `get_table_optimizer` (client `glue`)
- IAM actions: `glue:GetTableOptimizer`

Request (`GetTableOptimizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `Type` | [TableOptimizerType](shapes-5.md#tableoptimizertype) | yes |  | The type of table optimizer. |

Response (`GetTableOptimizerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CatalogId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Catalog ID of the table. |
| `DatabaseName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the database in the catalog in which the table resides. |
| `TableName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. |
| `TableOptimizer` | [TableOptimizer](shapes-5.md#tableoptimizer) |  | The optimizer associated with the specified table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `GetTableVersion`

- Retrieves a specified version of a table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTableVersion`
- CLI: `aws glue get-table-version`
- boto3: `get_table_version` (client `glue`)
- IAM actions: `glue:GetTableVersion`

Request (`GetTableVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the tables reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in the catalog in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. For Hive compatibility, this name is entirely lowercase. |
| `VersionId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID value of the table version to be retrieved. A `VersionID` is a string representation of an integer. Each version is incremented by 1. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  |  |

Response (`GetTableVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableVersion` | [TableVersion](shapes-6.md#tableversion) |  | The requested table version. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTableVersions`

- Retrieves a list of strings that identify available versions of a specified table.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTableVersions`
- CLI: `aws glue get-table-versions`
- boto3: `get_table_versions` (client `glue`)
- IAM actions: `glue:GetTableVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetTableVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the tables reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in the catalog in which the table resides. For Hive compatibility, this name is entirely lowercase. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table. For Hive compatibility, this name is entirely lowercase. |
| `NextToken` | string | no |  | A continuation token, if this is not the first call. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of table versions to return in one response. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  |  |

Response (`GetTableVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableVersions` | list<[TableVersion](shapes-6.md#tableversion)> |  | A list of strings identifying available versions of the specified table. |
| `NextToken` | string |  | A continuation token, if the list of available versions does not include the last one. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTables`

- Retrieves the definitions of some or all of the tables in a given `Database`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTables`
- CLI: `aws glue get-tables`
- boto3: `get_tables` (client `glue`)
- IAM actions: `glue:GetTables`, `athena:GetTables`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the tables reside. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The database in the catalog whose tables to list. For Hive compatibility, this name is entirely lowercase. |
| `Expression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A regular expression pattern. If present, only those tables whose names match the pattern are returned. |
| `NextToken` | string | no |  | A continuation token, included if this is a continuation call. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of tables to return in a single response. |
| `TransactionId` | string | no | length 1..255; pattern `^[\p{L}\p{N}\p{P}]*$` | The transaction ID at which to read the table contents. |
| `QueryAsOfTime` | timestamp | no |  | The time as of when to read the table contents. If not set, the most recent transaction commit time will be used. Cannot be specified along with `TransactionId`. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  | A structure containing the Lake Formation [audit context](https://docs.aws.amazon.com/glue/latest/webapi/API_AuditContext.html). |
| `ResourceShareType` | [TableResourceShareType](shapes-6.md#tableresourcesharetype) | no |  | Specifies which tables the `GetTables` call returns. The allowable values are `FEDERATED` or `ALL`.<br>- If set to `FEDERATED`, returns only federated tables, which reference an entity outside the Glue Data Catalog.<br>- If set to `ALL`, returns all tables in the database, both federated and non-federated. |
| `IncludeStatusDetails` | boolean | no |  | Specifies whether to include status details related to a request to create or update an Glue Data Catalog view. |
| `AttributesToGet` | list<[TableAttributes](shapes-5.md#tableattributes)> | no |  | Specifies the table fields returned by the `GetTables` call. This parameter doesn’t accept an empty list. The request must include `NAME`.<br>The following are the valid combinations of values:<br>- `NAME` - Names of all tables in the database.<br>- `NAME`, `TABLE_TYPE` - Names of all tables and the table types. |

Response (`GetTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableList` | list<[Table](shapes-6.md#table)> |  | A list of the requested `Table` objects. |
| `NextToken` | string |  | A continuation token, present if the current list segment is not the last. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTags`

- Retrieves a list of tags associated with a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTags`
- CLI: `aws glue get-tags`
- boto3: `get_tags` (client `glue`)
- IAM actions: `glue:GetTags`

Request (`GetTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..10240; pattern `^arn:aws(-(cn\|us-gov\|iso(-[bef])?))?:glue:` | The Amazon Resource Name (ARN) of the resource for which to retrieve tags. |

Response (`GetTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length 0..50 | The requested tags. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTrigger`

- Retrieves the definition of a trigger.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTrigger`
- CLI: `aws glue get-trigger`
- boto3: `get_trigger` (client `glue`)
- IAM actions: `glue:GetTrigger`

Request (`GetTriggerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger to retrieve. |

Response (`GetTriggerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Trigger` | [Trigger](shapes-6.md#trigger) |  | The requested trigger definition. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetTriggers`

- Gets all the triggers associated with a job.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetTriggers`
- CLI: `aws glue get-triggers`
- boto3: `get_triggers` (client `glue`)
- IAM actions: `glue:GetTriggers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Triggers`, pageSize `MaxResults`

Request (`GetTriggersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `DependentJobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job to retrieve triggers for. The trigger that can start this job is returned, and if there is no such trigger, all triggers are returned. |
| `MaxResults` | integer | no | range 1..200 | The maximum size of the response. |

Response (`GetTriggersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Triggers` | list<[Trigger](shapes-6.md#trigger)> |  | A list of triggers for the specified job. |
| `NextToken` | string |  | A continuation token, if not all the requested triggers have yet been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetUnfilteredPartitionMetadata`

- Retrieves partition metadata from the Data Catalog that contains unfiltered metadata.<br>For IAM authorization, the public IAM action associated with this API is `glue:GetPartition`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUnfilteredPartitionMetadata`
- CLI: `aws glue get-unfiltered-partition-metadata`
- boto3: `get_unfiltered_partition_metadata` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `glue:GetPartition`

Request (`GetUnfilteredPartitionMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..1024 | Specified only if the base tables belong to a different Amazon Web Services Region. |
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the partition resides. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | (Required) Specifies the name of a database that contains the partition. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | (Required) Specifies the name of a table that contains the partition. |
| `PartitionValues` | list<string> | yes |  | (Required) A list of partition key values. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  | A structure containing Lake Formation audit context information. |
| `SupportedPermissionTypes` | list<[PermissionType](shapes-4.md#permissiontype)> | yes | length 1..255 | (Required) A list of supported permission types. |
| `QuerySessionContext` | [QuerySessionContext](shapes-4.md#querysessioncontext) | no |  | A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context. |

Response (`GetUnfilteredPartitionMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Partition` | [Partition](shapes-5.md#partition) |  | A Partition object containing the partition metadata. |
| `AuthorizedColumns` | list<string> |  | A list of column names that the user has been granted access to. |
| `IsRegisteredWithLakeFormation` | boolean | model default `false` | A Boolean value that indicates whether the partition location is registered with Lake Formation. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`PermissionTypeMismatchException`](shapes-4.md#permissiontypemismatchexception)

### `GetUnfilteredPartitionsMetadata`

- Retrieves partition metadata from the Data Catalog that contains unfiltered metadata.<br>For IAM authorization, the public IAM action associated with this API is `glue:GetPartitions`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUnfilteredPartitionsMetadata`
- CLI: `aws glue get-unfiltered-partitions-metadata`
- boto3: `get_unfiltered_partitions_metadata` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `glue:GetPartitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetUnfilteredPartitionsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..1024 | Specified only if the base tables belong to a different Amazon Web Services Region. |
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the partitions in question reside. If none is provided, the AWS account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the partitions reside. |
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the table that contains the partition. |
| `Expression` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An expression that filters the partitions to be returned.<br>The expression uses SQL syntax similar to the SQL `WHERE` filter clause. The SQL statement parser [JSQLParser](http://jsqlparser.sourceforge.net/home.php) parses the expression.<br>Operators: The following are the operators that you can use in the `Expression` API call:<br>=<br>Checks whether the values of the two operands are equal; if yes, then the condition becomes true.<br>Example: Assume 'variable a' holds 10 and 'variable b' holds 20.<br>(a = b) is not true.<br>\< ><br>Checks whether the values of two operands are equal; if the values are not equal, then the condition becomes true.<br>Example: (a \< > b) is true.<br>><br>Checks whether the value of the left operand is greater than the value of the right operand; if yes, then the condition becomes true.<br>Example: (a > b) is not true.<br>\<<br>Checks whether the value of the left operand is less than the value of the right operand; if yes, then the condition becomes true.<br>Example: (a \< b) is true.<br>>=<br>Checks whether the value of the left operand is greater than or equal to the value of the right operand; if yes, then the condition becomes true.<br>Example: (a >= b) is not true.<br>\<=<br>Checks whether the value of the left operand is less than or equal to the value of the right operand; if yes, then the condition becomes true.<br>Example: (a \<= b) is true.<br>AND, OR, IN, BETWEEN, LIKE, NOT, IS NULL<br>Logical operators.<br>Supported Partition Key Types: The following are the supported partition keys.<br>- `string`<br>- `date`<br>- `timestamp`<br>- `int`<br>- `bigint`<br>- `long`<br>- `tinyint`<br>- `smallint`<br>- `decimal`<br>If an type is encountered that is not valid, an exception is thrown. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  | A structure containing Lake Formation audit context information. |
| `SupportedPermissionTypes` | list<[PermissionType](shapes-4.md#permissiontype)> | yes | length 1..255 | A list of supported permission types. |
| `NextToken` | string | no |  | A continuation token, if this is not the first call to retrieve these partitions. |
| `Segment` | [Segment](shapes-5.md#segment) | no |  | The segment of the table's partitions to scan in this request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of partitions to return in a single response. |
| `QuerySessionContext` | [QuerySessionContext](shapes-4.md#querysessioncontext) | no |  | A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context. |

Response (`GetUnfilteredPartitionsMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UnfilteredPartitions` | list<[UnfilteredPartition](shapes-6.md#unfilteredpartition)> |  | A list of requested partitions. |
| `NextToken` | string |  | A continuation token, if the returned list of partitions does not include the last one. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`PermissionTypeMismatchException`](shapes-4.md#permissiontypemismatchexception)

### `GetUnfilteredTableMetadata`

- Allows a third-party analytical engine to retrieve unfiltered table metadata from the Data Catalog.<br>For IAM authorization, the public IAM action associated with this API is `glue:GetTable`.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUnfilteredTableMetadata`
- CLI: `aws glue get-unfiltered-table-metadata`
- boto3: `get_unfiltered_table_metadata` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `glue:GetTable`

Request (`GetUnfilteredTableMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..1024 | Specified only if the base tables belong to a different Amazon Web Services Region. |
| `CatalogId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID where the table resides. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | (Required) Specifies the name of a database that contains the table. |
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | (Required) Specifies the name of a table for which you are requesting metadata. |
| `AuditContext` | [AuditContext](shapes-1.md#auditcontext) | no |  | A structure containing Lake Formation audit context information. |
| `SupportedPermissionTypes` | list<[PermissionType](shapes-4.md#permissiontype)> | yes | length 1..255 | Indicates the level of filtering a third-party analytical engine is capable of enforcing when calling the `GetUnfilteredTableMetadata` API operation. Accepted values are:<br>- `COLUMN_PERMISSION` - Column permissions ensure that users can access only specific columns in the table. If there are particular columns contain sensitive data, data lake administrators can define column filters that exclude access to specific columns.<br>- `CELL_FILTER_PERMISSION` - Cell-level filtering combines column filtering (include or exclude columns) and row filter expressions to restrict access to individual elements in the table.<br>- `NESTED_PERMISSION` - Nested permissions combines cell-level filtering and nested column filtering to restrict access to columns and/or nested columns in specific rows based on row filter expressions.<br>- `NESTED_CELL_PERMISSION` - Nested cell permissions combines nested permission with nested cell-level filtering. This allows different subsets of nested columns to be restricted based on an array of row filter expressions.<br>Note: Each of these permission types follows a hierarchical order where each subsequent permission type includes all permission of the previous type.<br>Important: If you provide a supported permission type that doesn't match the user's level of permissions on the table, then Lake Formation raises an exception. For example, if the third-party engine calling the `GetUnfilteredTableMetadata` operation can enforce only column-level filtering, and the user has nested cell filtering applied on the table, Lake Formation throws an exception, and will not return unfiltered table metadata and data access credentials. |
| `ParentResourceArn` | string | no | length 20..2048 | The resource ARN of the view. |
| `RootResourceArn` | string | no | length 20..2048 | The resource ARN of the root view in a chain of nested views. |
| `SupportedDialect` | [SupportedDialect](shapes-6.md#supporteddialect) | no |  | A structure specifying the dialect and dialect version used by the query engine. |
| `Permissions` | list<[Permission](shapes-4.md#permission)> | no |  | The Lake Formation data permissions of the caller on the table. Used to authorize the call when no view context is found. |
| `QuerySessionContext` | [QuerySessionContext](shapes-4.md#querysessioncontext) | no |  | A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context. |

Response (`GetUnfilteredTableMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [Table](shapes-6.md#table) |  | A Table object containing the table metadata. |
| `AuthorizedColumns` | list<string> |  | A list of column names that the user has been granted access to. |
| `IsRegisteredWithLakeFormation` | boolean | model default `false` | A Boolean value that indicates whether the partition location is registered with Lake Formation. |
| `CellFilters` | list<[ColumnRowFilter](shapes-1.md#columnrowfilter)> |  | A list of column row filters. |
| `QueryAuthorizationId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A cryptographically generated query identifier generated by Glue or Lake Formation. |
| `IsMultiDialectView` | boolean | model default `false` | Specifies whether the view supports the SQL dialects of one or more different query engines and can therefore be read by those engines. |
| `IsMaterializedView` | boolean | model default `false` | Indicates if a table is a materialized view. |
| `ResourceArn` | string | length 20..2048 | The resource ARN of the parent resource extracted from the request. |
| `IsProtected` | boolean | model default `false` | A flag that instructs the engine not to push user-provided operations into the logical plan of the view during query planning. However, if set this flag does not guarantee that the engine will comply. Refer to the engine's documentation to understand the guarantees provided, if any. |
| `Permissions` | list<[Permission](shapes-4.md#permission)> |  | The Lake Formation data permissions of the caller on the table. Used to authorize the call when no view context is found. |
| `RowFilter` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The filter that applies to the table. For example when applying the filter in SQL, it would go in the `WHERE` clause and can be evaluated by using an `AND` operator with any other predicates applied by the user querying the table. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`FederationSourceRetryableException`](shapes-2.md#federationsourceretryableexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`PermissionTypeMismatchException`](shapes-4.md#permissiontypemismatchexception)

### `GetUsageProfile`

- Retrieves information about the specified Glue usage profile.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUsageProfile`
- CLI: `aws glue get-usage-profile`
- boto3: `get_usage_profile` (client `glue`)
- IAM actions: `glue:GetUsageProfile`

Request (`GetUsageProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile to retrieve. |

Response (`GetUsageProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the usage profile. |
| `Description` | string | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the usage profile. |
| `Configuration` | [ProfileConfiguration](shapes-4.md#profileconfiguration) |  | A `ProfileConfiguration` object specifying the job and session values for the profile. |
| `CreatedOn` | timestamp |  | The date and time when the usage profile was created. |
| `LastModifiedOn` | timestamp |  | The date and time when the usage profile was last modified. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationNotSupportedException`](shapes-4.md#operationnotsupportedexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetUserDefinedFunction`

- Retrieves a specified function definition from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUserDefinedFunction`
- CLI: `aws glue get-user-defined-function`
- boto3: `get_user_defined_function` (client `glue`)
- IAM actions: `glue:GetUserDefinedFunction`

Request (`GetUserDefinedFunctionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the function to be retrieved is located. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the function is located. |
| `FunctionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the function. |

Response (`GetUserDefinedFunctionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserDefinedFunction` | [UserDefinedFunction](shapes-6.md#userdefinedfunction) |  | The requested function definition. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetUserDefinedFunctions`

- Retrieves multiple function definitions from the Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetUserDefinedFunctions`
- CLI: `aws glue get-user-defined-functions`
- boto3: `get_user_defined_functions` (client `glue`)
- IAM actions: `glue:GetUserDefinedFunctions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetUserDefinedFunctionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the Data Catalog where the functions to be retrieved are located. If none is provided, the Amazon Web Services account ID is used by default. |
| `DatabaseName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the catalog database where the functions are located. If none is provided, functions from all the databases across the catalog will be returned. |
| `Pattern` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | An optional function-name pattern string that filters the function definitions returned. |
| `FunctionType` | [FunctionType](shapes-2.md#functiontype) | no |  | An optional function-type pattern string that filters the function definitions returned from Amazon Redshift Federated Permissions Catalog.<br>Specify a value of `REGULAR_FUNCTION` or `STORED_PROCEDURE`. The `STORED_PROCEDURE` function type is only compatible with Amazon Redshift Federated Permissions Catalog. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of functions to return in one response. |

Response (`GetUserDefinedFunctionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserDefinedFunctions` | list<[UserDefinedFunction](shapes-6.md#userdefinedfunction)> |  | A list of requested function definitions. |
| `NextToken` | string |  | A continuation token, if the list of functions returned does not include the last requested function. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetWorkflow`

- Retrieves resource metadata for a workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetWorkflow`
- CLI: `aws glue get-workflow`
- boto3: `get_workflow` (client `glue`)
- IAM actions: `glue:GetWorkflow`

Request (`GetWorkflowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow to retrieve. |
| `IncludeGraph` | boolean | no |  | Specifies whether to include a graph when returning the workflow resource metadata. |

Response (`GetWorkflowResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workflow` | [Workflow](shapes-7.md#workflow) |  | The resource metadata for the workflow. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetWorkflowRun`

- Retrieves the metadata for a given workflow run. Job run history is accessible for 90 days for your workflow and job run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetWorkflowRun`
- CLI: `aws glue get-workflow-run`
- boto3: `get_workflow_run` (client `glue`)
- IAM actions: `glue:GetWorkflowRun`

Request (`GetWorkflowRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow being run. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the workflow run. |
| `IncludeGraph` | boolean | no |  | Specifies whether to include the workflow graph in response or not. |

Response (`GetWorkflowRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Run` | [WorkflowRun](shapes-7.md#workflowrun) |  | The requested workflow run metadata. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetWorkflowRunProperties`

- Retrieves the workflow run properties which were set during the run.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetWorkflowRunProperties`
- CLI: `aws glue get-workflow-run-properties`
- boto3: `get_workflow_run_properties` (client `glue`)
- IAM actions: `glue:GetWorkflowRunProperties`

Request (`GetWorkflowRunPropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow which was run. |
| `RunId` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the workflow run whose run properties should be returned. |

Response (`GetWorkflowRunPropertiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RunProperties` | map<string, string> |  | The workflow run properties which were set during the specified run. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `GetWorkflowRuns`

- Retrieves metadata for all runs of a given workflow.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.GetWorkflowRuns`
- CLI: `aws glue get-workflow-runs`
- boto3: `get_workflow_runs` (client `glue`)
- IAM actions: `glue:GetWorkflowRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Runs`, pageSize `MaxResults`

Request (`GetWorkflowRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow whose metadata of runs should be returned. |
| `IncludeGraph` | boolean | no |  | Specifies whether to include the workflow graph in response or not. |
| `NextToken` | string | no |  | The maximum size of the response. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of workflow runs to be included in the response. |

Response (`GetWorkflowRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Runs` | list<[WorkflowRun](shapes-7.md#workflowrun)> | length 1..1000 | A list of workflow run metadata objects. |
| `NextToken` | string |  | A continuation token, if not all requested workflow runs have been returned. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ImportCatalogToGlue`

- Imports an existing Amazon Athena Data Catalog to Glue.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ImportCatalogToGlue`
- CLI: `aws glue import-catalog-to-glue`
- boto3: `import_catalog_to_glue` (client `glue`)
- IAM actions: `glue:ImportCatalogToGlue`

Request (`ImportCatalogToGlueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the catalog to import. Currently, this should be the Amazon Web Services account ID. |

Response (`ImportCatalogToGlueResponse`):

(no members)

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListAssetTypes`

- Lists the asset types defined in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListAssetTypes`
- CLI: `aws glue list-asset-types`
- boto3: `list_asset_types` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListAssetTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListAssetTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[AssetTypeItem](shapes-1.md#assettypeitem)> |  | The list of asset type items. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `ListBlueprints`

- Lists all the blueprint names in an account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListBlueprints`
- CLI: `aws glue list-blueprints`
- boto3: `list_blueprints` (client `glue`)
- IAM actions: `glue:ListBlueprints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Blueprints`, pageSize `MaxResults`

Request (`ListBlueprintsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..25 | The maximum size of a list to return. |
| `Tags` | map<string, string> | no | length 0..50 | Filters the list by an Amazon Web Services resource tag. |

Response (`ListBlueprintsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Blueprints` | list<string> |  | List of names of blueprints in the account. |
| `NextToken` | string |  | A continuation token, if not all blueprint names have been returned. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListColumnStatisticsTaskRuns`

- List all task runs for a particular account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListColumnStatisticsTaskRuns`
- CLI: `aws glue list-column-statistics-task-runs`
- boto3: `list_column_statistics_task_runs` (client `glue`)
- IAM actions: `glue:ListColumnStatisticsTaskRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListColumnStatisticsTaskRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum size of the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListColumnStatisticsTaskRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ColumnStatisticsTaskRunIds` | list<string> | length 0..100 | A list of column statistics task run IDs. |
| `NextToken` | string |  | A continuation token, if not all task run IDs have yet been returned. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListConnectionTypes`

- The `ListConnectionTypes` API provides a discovery mechanism to learn available connection types in Glue. The response contains a list of connection types with high-level details of what is supported for each connection type, including both built-in connection types and custom connection types registered via `RegisterConnectionType`. The connection types listed are the set of supported options for the `ConnectionType` value in the `CreateConnection` API.<br>See also: `DescribeConnectionType`, `RegisterConnectionType`, `DeleteConnectionType`
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListConnectionTypes`
- CLI: `aws glue list-connection-types`
- boto3: `list_connection_types` (client `glue`)
- IAM actions: `glue:ListConnectionTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConnectionTypes`, pageSize `MaxResults`

Request (`ListConnectionTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `NextToken` | string | no | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, if this is a continuation call. |

Response (`ListConnectionTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionTypes` | list<[ConnectionTypeBrief](shapes-1.md#connectiontypebrief)> |  | A list of `ConnectionTypeBrief` objects containing brief information about the supported connection types. |
| `NextToken` | string | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, if the current list segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception)

### `ListCrawlers`

- Retrieves the names of all crawler resources in this Amazon Web Services account, or the resources with the specified tag. This operation allows you to see which resources are available in your account, and their names.<br>This operation takes the optional `Tags` field, which you can use as a filter on the response so that tagged resources can be retrieved as a group. If you choose to use tags filtering, only resources with the tag are retrieved.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListCrawlers`
- CLI: `aws glue list-crawlers`
- boto3: `list_crawlers` (client `glue`)
- IAM actions: `glue:ListCrawlers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCrawlersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `Tags` | map<string, string> | no | length 0..50 | Specifies to return only these tagged resources. |

Response (`ListCrawlersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CrawlerNames` | list<string> | length 0..100 | The names of all crawlers in the account, or the crawlers with the specified tags. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListCrawls`

- Returns all the crawls of a specified crawler. Returns only the crawls that have occurred since the launch date of the crawler history feature, and only retains up to 12 months of crawls. Older crawls will not be returned.<br>You may use this API to:<br>- Retrive all the crawls of a specified crawler.<br>- Retrieve all the crawls of a specified crawler within a limited count.<br>- Retrieve all the crawls of a specified crawler in a specific time range.<br>- Retrieve all the crawls of a specified crawler with a particular state, crawl ID, or DPU hour value.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListCrawls`
- CLI: `aws glue list-crawls`
- boto3: `list_crawls` (client `glue`)
- IAM actions: `glue:ListCrawls`

Request (`ListCrawlsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlerName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the crawler whose runs you want to retrieve. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. The default is 20, and maximum is 100. |
| `Filters` | list<[CrawlsFilter](shapes-2.md#crawlsfilter)> | no |  | Filters the crawls by the criteria you specify in a list of `CrawlsFilter` objects. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListCrawlsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Crawls` | list<[CrawlerHistory](shapes-1.md#crawlerhistory)> |  | A list of `CrawlerHistory` objects representing the crawl runs that meet your criteria. |
| `NextToken` | string |  | A continuation token for paginating the returned list of tokens, returned if the current segment of the list is not the last. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListCustomEntityTypes`

- Lists all the custom patterns that have been created.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListCustomEntityTypes`
- CLI: `aws glue list-custom-entity-types`
- boto3: `list_custom_entity_types` (client `glue`)
- IAM actions: `glue:ListCustomEntityTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCustomEntityTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `Tags` | map<string, string> | no | length 0..50 | A list of key-value pair tags. |

Response (`ListCustomEntityTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomEntityTypes` | list<[CustomEntityType](shapes-1.md#customentitytype)> |  | A list of `CustomEntityType` objects representing custom patterns. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityEvaluationConfigs`

- Lists the data quality evaluation configurations in your account, optionally filtered by level.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityEvaluationConfigs`
- CLI: `aws glue list-data-quality-evaluation-configs`
- boto3: `list_data_quality_evaluation_configs` (client `glue`)
- IAM actions: `glue:ListDataQualityEvaluationConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DataQualityEvaluationConfigs`, pageSize `MaxResults`

Request (`ListDataQualityEvaluationConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Level` | [DataQualityEvaluationConfigLevel](shapes-1.md#dataqualityevaluationconfiglevel) | no |  | Lists only the configurations that apply to this level. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of results to return. |
| `NextToken` | string | no |  | A paginated token to offset the results. If you don't specify a token, the operation returns results starting from the beginning of the list. |

Response (`ListDataQualityEvaluationConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataQualityEvaluationConfigs` | list<[DataQualityEvaluationConfigListDetails](shapes-2.md#dataqualityevaluationconfiglistdetails)> |  | A list of `DataQualityEvaluationConfigListDetails` objects. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityResults`

- Returns all data quality execution results for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityResults`
- CLI: `aws glue list-data-quality-results`
- boto3: `list_data_quality_results` (client `glue`)
- IAM actions: `glue:ListDataQualityResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataQualityResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DataQualityResultFilterCriteria](shapes-2.md#dataqualityresultfiltercriteria) | no |  | The filter criteria. |
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |

Response (`ListDataQualityResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[DataQualityResultDescription](shapes-2.md#dataqualityresultdescription)> |  | A list of `DataQualityResultDescription` objects. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityResultsV2`

- Returns a paginated list of data quality execution results for your account, filtered by the specified criteria. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityResultsV2`
- CLI: `aws glue list-data-quality-results-v2`
- boto3: `list_data_quality_results_v2` (client `glue`)
- IAM actions: `glue:ListDataQualityResults`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `MaxResults`

Request (`ListDataQualityResultsV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DataQualityResultsV2FilterCriteria](shapes-2.md#dataqualityresultsv2filtercriteria) | no |  | The filter criteria. |
| `NextToken` | string | no |  | A pagination token to retrieve the next page of results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. If you don't specify a value, the operation uses the default number of results. |

Response (`ListDataQualityResultsV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[DataQualityResultsV2Description](shapes-2.md#dataqualityresultsv2description)> | length 0..1000 | A list of `DataQualityResultsV2Description` objects. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityRuleRecommendationRuns`

- Lists the recommendation runs meeting the filter criteria.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityRuleRecommendationRuns`
- CLI: `aws glue list-data-quality-rule-recommendation-runs`
- boto3: `list_data_quality_rule_recommendation_runs` (client `glue`)
- IAM actions: `glue:ListDataQualityRuleRecommendationRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataQualityRuleRecommendationRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DataQualityRuleRecommendationRunFilter](shapes-2.md#dataqualityrulerecommendationrunfilter) | no |  | The filter criteria. |
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `Tags` | map<string, string> | no | length 0..50 | A list of key-value pair tags to filter recommendation runs. |

Response (`ListDataQualityRuleRecommendationRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Runs` | list<[DataQualityRuleRecommendationRunDescription](shapes-6.md#dataqualityrulerecommendationrundescription)> |  | A list of `DataQualityRuleRecommendationRunDescription` objects. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityRulesetEvaluationRuns`

- Lists all the runs meeting the filter criteria, where a ruleset is evaluated against a data source.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityRulesetEvaluationRuns`
- CLI: `aws glue list-data-quality-ruleset-evaluation-runs`
- boto3: `list_data_quality_ruleset_evaluation_runs` (client `glue`)
- IAM actions: `glue:ListDataQualityRulesetEvaluationRuns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataQualityRulesetEvaluationRunsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DataQualityRulesetEvaluationRunFilter](shapes-2.md#dataqualityrulesetevaluationrunfilter) | no |  | The filter criteria. |
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |

Response (`ListDataQualityRulesetEvaluationRunsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Runs` | list<[DataQualityRulesetEvaluationRunDescription](shapes-6.md#dataqualityrulesetevaluationrundescription)> |  | A list of `DataQualityRulesetEvaluationRunDescription` objects representing data quality ruleset runs. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityRulesets`

- Returns a paginated list of rulesets for the specified list of Glue tables.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityRulesets`
- CLI: `aws glue list-data-quality-rulesets`
- boto3: `list_data_quality_rulesets` (client `glue`)
- IAM actions: `glue:ListDataQualityRulesets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataQualityRulesetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A paginated token to offset the results. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return. |
| `Filter` | [DataQualityRulesetFilterCriteria](shapes-2.md#dataqualityrulesetfiltercriteria) | no |  | The filter criteria. |
| `Tags` | map<string, string> | no | length 0..50 | A list of key-value pair tags. |

Response (`ListDataQualityRulesetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rulesets` | list<[DataQualityRulesetListDetails](shapes-2.md#dataqualityrulesetlistdetails)> |  | A paginated list of rulesets for the specified list of Glue tables. |
| `NextToken` | string |  | A pagination token, if more results are available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListDataQualityStatisticAnnotations`

- Retrieve annotations for a data quality statistic.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityStatisticAnnotations`
- CLI: `aws glue list-data-quality-statistic-annotations`
- boto3: `list_data_quality_statistic_annotations` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`ListDataQualityStatisticAnnotationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |
| `TimestampFilter` | [TimestampFilter](shapes-6.md#timestampfilter) | no |  | A timestamp filter. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in this request. |
| `NextToken` | string | no |  | A pagination token to retrieve the next set of results. |

Response (`ListDataQualityStatisticAnnotationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Annotations` | list<[StatisticAnnotation](shapes-6.md#statisticannotation)> |  | A list of `StatisticAnnotation` applied to the Statistic |
| `NextToken` | string |  | A pagination token to retrieve the next set of results. |

Errors: [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ListDataQualityStatistics`

- Retrieves a list of data quality statistics.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDataQualityStatistics`
- CLI: `aws glue list-data-quality-statistics`
- boto3: `list_data_quality_statistics` (client `glue`)
- IAM actions: `glue:GetDataQualityResult`

Request (`ListDataQualityStatisticsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Statistic ID. |
| `ProfileId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The Profile ID. |
| `TimestampFilter` | [TimestampFilter](shapes-6.md#timestampfilter) | no |  | A timestamp filter. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in this request. |
| `NextToken` | string | no |  | A pagination token to request the next page of results. |

Response (`ListDataQualityStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Statistics` | list<[StatisticSummary](shapes-6.md#statisticsummary)> |  | A `StatisticSummaryList`. |
| `NextToken` | string |  | A pagination token to request the next page of results. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception)

### `ListDevEndpoints`

- Retrieves the names of all `DevEndpoint` resources in this Amazon Web Services account, or the resources with the specified tag. This operation allows you to see which resources are available in your account, and their names.<br>This operation takes the optional `Tags` field, which you can use as a filter on the response so that tagged resources can be retrieved as a group. If you choose to use tags filtering, only resources with the tag are retrieved.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListDevEndpoints`
- CLI: `aws glue list-dev-endpoints`
- boto3: `list_dev_endpoints` (client `glue`)
- IAM actions: `glue:ListDevEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDevEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |
| `Tags` | map<string, string> | no | length 0..50 | Specifies to return only these tagged resources. |

Response (`ListDevEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DevEndpointNames` | list<string> |  | The names of all the `DevEndpoint`s in the account, or the `DevEndpoint`s with the specified tags. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

### `ListEntities`

- Returns the available entities supported by the connection type.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListEntities`
- CLI: `aws glue list-entities`
- boto3: `list_entities` (client `glue`)
- IAM actions: `glue:ListEntities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Entities`

Request (`ListEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A name for the connection that has required credentials to query any connection type. |
| `CatalogId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The catalog ID of the catalog that contains the connection. This can be null, By default, the Amazon Web Services Account ID is the catalog ID. |
| `ParentEntityName` | string | no |  | Name of the parent entity for which you want to list the children. This parameter takes a fully-qualified path of the entity in order to list the child entities. |
| `NextToken` | string | no | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, included if this is a continuation call. |
| `DataStoreApiVersion` | string | no | length 1..256; pattern `^[a-zA-Z0-9.-]*$` | The API version of the SaaS connector. |

Response (`ListEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[Entity](shapes-2.md#entity)> |  | A list of `Entity` objects. |
| `NextToken` | string | length 1..2048; pattern `^[-a-zA-Z0-9+=/:_]*$` | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`FederationSourceException`](shapes-2.md#federationsourceexception), [`GlueEncryptionException`](shapes-2.md#glueencryptionexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception), [`ValidationException`](shapes-6.md#validationexception)

### `ListFormTypes`

- Lists the form types defined in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListFormTypes`
- CLI: `aws glue list-form-types`
- boto3: `list_form_types` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListFormTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListFormTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[FormTypeItem](shapes-2.md#formtypeitem)> |  | The list of form type items. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `ListGlossaries`

- Lists business glossaries in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListGlossaries`
- CLI: `aws glue list-glossaries`
- boto3: `list_glossaries` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListGlossariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListGlossariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[GlossaryItem](shapes-2.md#glossaryitem)> |  | The list of glossary items. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `ListGlossaryTerms`

- Lists glossary terms within a business glossary in Glue Data Catalog.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListGlossaryTerms`
- CLI: `aws glue list-glossary-terms`
- boto3: `list_glossary_terms` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListGlossaryTermsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlossaryIdentifier` | string | yes | length 1..36; pattern `^[a-z0-9]+$` | The unique identifier of the glossary whose terms to list. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListGlossaryTermsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[GlossaryTermItem](shapes-2.md#glossarytermitem)> |  | The list of glossary term items. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `ListIntegrationResourceProperties`

- List integration resource properties for a single customer. It supports the filters, maxRecords and markers.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListIntegrationResourceProperties`
- CLI: `aws glue list-integration-resource-properties`
- boto3: `list_integration_resource_properties` (client `glue`)
- IAM actions: `glue:ListIntegrationResourceProperties`

Request (`ListIntegrationResourcePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..4096 | This is the pagination token for next page, initial value is `null`. |
| `Filters` | list<[IntegrationResourcePropertyFilter](shapes-3.md#integrationresourcepropertyfilter)> | no |  | A list of filters, supported filter Key is `SourceArn` and `TargetArn`. |
| `MaxRecords` | integer | no |  | This is total number of items to be evaluated. |

Response (`ListIntegrationResourcePropertiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IntegrationResourcePropertyList` | list<[IntegrationResourceProperty](shapes-6.md#integrationresourceproperty)> |  | A list of integration resource property meeting the filter criteria. |
| `Marker` | string | length 1..4096 | This is the pagination token for the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `ListIntegrationTableProperties`

- Lists the integration table properties in your account. This operation supports filtering and pagination.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListIntegrationTableProperties`
- CLI: `aws glue list-integration-table-properties`
- boto3: `list_integration_table_properties` (client `glue`)
- IAM actions: `glue:ListIntegrationTableProperties`

Request (`ListIntegrationTablePropertiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no | length 1..4096 | The pagination token for the next page of results. The initial value is `null`. |
| `Filters` | list<[IntegrationTablePropertiesFilter](shapes-3.md#integrationtablepropertiesfilter)> | no |  | A list of filters. Supported filter keys are `SourceArn`, `TargetArn`, `SourceTableName`, and `TargetTableName`. |
| `MaxRecords` | integer | no |  | The maximum number of records to return in the response. |

Response (`ListIntegrationTablePropertiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IntegrationTablePropertiesList` | list<[IntegrationTableProperties](shapes-6.md#integrationtableproperties)> |  | A list of integration table properties meeting the filter criteria. |
| `Marker` | string | length 1..4096 | The pagination token for the next page. Returns `null` if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServerException`](shapes-3.md#internalserverexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ResourceNotFoundException`](shapes-4.md#resourcenotfoundexception), [`ValidationException`](shapes-6.md#validationexception)

### `ListIterableForms`

- Lists the items in an iterable form on an asset in Glue Data Catalog. For example, lists the columns of a table asset.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListIterableForms`
- CLI: `aws glue list-iterable-forms`
- boto3: `list_iterable_forms` (client `glue`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListIterableFormsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetIdentifier` | string | yes | length 1..1087; pattern `^[a-zA-Z0-9\-\:\/\.\_\*]+$` | The unique identifier of the asset. |
| `IterableFormName` | string | yes | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9_]*(::[a-zA-Z][a-zA-Z0-9_]*)?$` | The name of the iterable form to list items from. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in the response. |
| `NextToken` | string | no |  | A continuation token, if this is a continuation call. |

Response (`ListIterableFormsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<[IterableFormListItem](shapes-3.md#iterableformlistitem)> |  | The list of iterable form items. |
| `NextToken` | string |  | A continuation token, present if the current segment is not the last. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`ThrottlingException`](shapes-6.md#throttlingexception)

### `ListJobs`

- Retrieves the names of all job resources in this Amazon Web Services account, or the resources with the specified tag. This operation allows you to see which resources are available in your account, and their names.<br>This operation takes the optional `Tags` field, which you can use as a filter on the response so that tagged resources can be retrieved as a group. If you choose to use tags filtering, only resources with the tag are retrieved.
- HTTP: `POST /` with `X-Amz-Target: AWSGlue.ListJobs`
- CLI: `aws glue list-jobs`
- boto3: `list_jobs` (client `glue`)
- IAM actions: `glue:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobNames`, pageSize `MaxResults`

Request (`ListJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | A continuation token, if this is a continuation request. |
| `MaxResults` | integer | no | range 1..1000 | The maximum size of a list to return. |
| `Tags` | map<string, string> | no | length 0..50 | Specifies to return only these tagged resources. |

Response (`ListJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobNames` | list<string> |  | The names of all jobs in the account, or the jobs with the specified tags. |
| `NextToken` | string |  | A continuation token, if the returned list does not contain the last metric available. |

Errors: [`EntityNotFoundException`](shapes-2.md#entitynotfoundexception), [`InternalServiceException`](shapes-3.md#internalserviceexception), [`InvalidInputException`](shapes-3.md#invalidinputexception), [`OperationTimeoutException`](shapes-4.md#operationtimeoutexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_glue.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/glue/2017-03-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 39 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/glue/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
