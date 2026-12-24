---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-data/service/2019-12-20/redshift-data-2019-12-20.json
---

# Redshift Data API Service data types (redshift-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `redshift-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-data/service/2019-12-20/redshift-data-2019-12-20.json#L4-L16 (shape `ActiveSessionsExceededException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.redshiftdata#ActiveSessionsExceededException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.redshiftdata#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The Amazon Redshift Data API operation failed because the maximum number of active sessions exceeded.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ActiveSessionsExceededException

- Kind: structure (error, client, HTTP 400)
- The Amazon Redshift Data API operation failed because the maximum number of active sessions exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ActiveStatementsExceededException

- Kind: structure (error, client, HTTP 400)
- The number of active statements exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ActiveWaitingRequestsExceededException

- Kind: structure (error, client, HTTP 400)
- The number of active requests with `WaitTimeSeconds` for the same SQL statement exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BatchExecuteStatementException

- Kind: structure (error, server, HTTP 500)
- An SQL statement encountered an environmental error while running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `StatementId` | string | yes |  | Statement identifier of the exception. |

### ColumnMetadata

- Kind: structure
- The properties (metadata) of a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isCaseSensitive` | boolean | no | model default `false` | A value that indicates whether the column is case-sensitive. |
| `isCurrency` | boolean | no | model default `false` | A value that indicates whether the column contains currency values. |
| `isSigned` | boolean | no | model default `false` | A value that indicates whether an integer column is signed. |
| `label` | string | no |  | The label for the column. |
| `name` | string | no |  | The name of the column. |
| `nullable` | integer | no | model default `0` | A value that indicates whether the column is nullable. |
| `precision` | integer | no | model default `0` | The precision value of a decimal number column, or the column length for a non-numeric column. |
| `scale` | integer | no | model default `0` | The scale value of a decimal number column. |
| `schemaName` | string | no |  | The name of the schema that contains the table that includes the column. |
| `tableName` | string | no |  | The name of the table that includes the column. |
| `typeName` | string | no |  | The database-specific data type of the column. |
| `length` | integer | no | model default `0` | The length of the column. |
| `columnDefault` | string | no |  | The default value of the column. |

### DatabaseConnectionException

- Kind: structure (error, server, HTTP 500)
- Connection to a database failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ExecuteStatementException

- Kind: structure (error, server, HTTP 500)
- The SQL statement encountered an environmental error while running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The exception message. |
| `StatementId` | string | yes |  | Statement identifier of the exception. |

### Field

- Kind: union
- A data value in a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isNull` | boolean | no |  | A value that indicates whether the data is NULL. |
| `booleanValue` | boolean | no |  | A value of the Boolean data type. |
| `longValue` | long | no |  | A value of the long data type. |
| `doubleValue` | double | no |  | A value of the double data type. |
| `stringValue` | string | no |  | A value of the string data type. |
| `blobValue` | blob | no |  | A value of the BLOB data type. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The Amazon Redshift Data API operation failed due to invalid input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The exception message. |

### QueryRecords

- Kind: union
- The results of the SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CSVRecords` | string | no |  | The results of the SQL statement in CSV format. |

### QueryTimeoutException

- Kind: structure (error, client, HTTP 400)
- The Amazon Redshift Data API operation failed due to timeout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The Amazon Redshift Data API operation failed due to a missing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The exception message. |
| `ResourceId` | string | yes |  | Resource identifier associated with the exception. |

### SessionData

- Kind: structure
- Contains the metadata for a session returned by `ListSessions`, including its status, compute target, database connection, and lifecycle timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. |
| `Status` | string | yes |  | The status of the session. Status values are defined as follows:<br>- AVAILABLE – The session is open and ready to run a SQL statement.<br>- BUSY – The session is currently running a SQL statement.<br>- CLOSED – The session is closed and can no longer run SQL statements. |
| `CreatedAt` | timestamp | yes |  | The date and time (UTC) when the session was created. |
| `UpdatedAt` | timestamp | no |  | The date and time (UTC) that the session metadata was last updated. An example is the time the status last changed. |
| `Database` | string | no |  | The name of the database that the session is connected to. |
| `DbUser` | string | no |  | The database user name. |
| `ClusterIdentifier` | string | no |  | The cluster identifier. This element is not returned when connecting to a serverless workgroup. |
| `WorkgroupName` | string | no | length 3..128; pattern `^([a-z0-9-]{3,63}\|arn:(aws(-[a-z]+)*):redshift-serverless:([a-z]{2}(-gov\|(-iso[a-z]?))?\|eusc-[a-z]+)-[a-z]+-\d{1}:\d{12}:workgroup/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|[a-z0-9-]{1,63}/[a-z0-9-]{1,63}))$` | The serverless workgroup name or Amazon Resource Name (ARN). This element is not returned when connecting to a provisioned cluster. |
| `SessionAliveSeconds` | integer | no | range 0..86400 | The number of seconds that the session is kept alive after a query finishes. |
| `SessionTtl` | timestamp | no |  | The date and time (UTC) when the session is set to expire and be closed. |
| `CurrentStatementId` | string | no | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement currently running in the session. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. This element is returned only when the session status is `BUSY`. |

### SqlParameter

- Kind: structure
- A parameter used in a SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[0-9a-zA-Z_]+$` | The name of the parameter. |
| `value` | string | yes | length 1.. | The value of the parameter. Amazon Redshift implicitly converts to the proper data type. For more information, see [Data types](https://docs.aws.amazon.com/redshift/latest/dg/c_Supported_data_types.html) in the Amazon Redshift Database Developer Guide. |

### StatementData

- Kind: structure
- The SQL statement to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The SQL statement identifier. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. |
| `QueryString` | string | no |  | The SQL statement. |
| `QueryStrings` | list<string> | no |  | One or more SQL statements. Each query string in the array corresponds to one of the queries in a batch query request. |
| `SecretArn` | string | no |  | The name or Amazon Resource Name (ARN) of the secret that enables access to the database. |
| `Status` | string | no |  | The status of the SQL statement. An example is the that the SQL statement finished. |
| `StatementName` | string | no | length ..2048 | The name of the SQL statement. |
| `CreatedAt` | timestamp | no |  | The date and time (UTC) the statement was created. |
| `UpdatedAt` | timestamp | no |  | The date and time (UTC) that the statement metadata was last updated. |
| `QueryParameters` | list<[SqlParameter](shapes-1.md#sqlparameter)> | no | length 1.. | The parameters used in a SQL statement. |
| `IsBatchStatement` | boolean | no |  | A value that indicates whether the statement is a batch query request. |
| `ResultFormat` | string | no |  | The data format of the result of the SQL statement. |
| `SessionId` | string | no | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The session identifier of the query. |

### SubStatementData

- Kind: structure
- Information about an SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^[a-z0-9]{8}(-[a-z0-9]{4}){3}-[a-z0-9]{12}(:\d{0,2})?$` | The identifier of the SQL statement. This value is a universally unique identifier (UUID) generated by Amazon Redshift Data API. A suffix indicates the number of the SQL statement. For example, `d9b6c0c9-0747-4bf4-b142-e8883122f766:2` has a suffix of `:2` that indicates the second SQL statement of a batch query. |
| `Duration` | long | no | model default `0` | The amount of time in nanoseconds that the statement ran. |
| `Error` | string | no |  | The error message from the cluster if the SQL statement encountered an error while running. |
| `Status` | string | no |  | The status of the SQL statement. An example is the that the SQL statement finished. |
| `CreatedAt` | timestamp | no |  | The date and time (UTC) the statement was created. |
| `UpdatedAt` | timestamp | no |  | The date and time (UTC) that the statement metadata was last updated. |
| `QueryString` | string | no |  | The SQL statement text. |
| `ResultRows` | long | no | model default `0` | Either the number of rows returned from the SQL statement or the number of rows affected. If result size is greater than zero, the result rows can be the number of rows affected by SQL statements such as INSERT, UPDATE, DELETE, COPY, and others. A `-1` indicates the value is null. |
| `ResultSize` | long | no | model default `0` | The size in bytes of the returned results. A `-1` indicates the value is null. |
| `RedshiftQueryId` | long | no | model default `0` | The identifier of the query generated by Amazon Redshift. These identifiers are also available in the `query_id` column of the `SYS_QUERY_HISTORY` system view. |
| `RedshiftQueryUuid` | string | no |  | The global unique identifier of the query generated by Amazon Redshift. These identifiers are also available in the `query_uuid` column of the `SYS_QUERY_HISTORY` system view. |
| `HasResultSet` | boolean | no |  | A value that indicates whether the statement has a result set. The result set can be empty. The value is true for an empty result set. |

### TableMember

- Kind: structure
- The properties of a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the table. |
| `type` | string | no |  | The type of the table. Possible values include TABLE, VIEW, SYSTEM TABLE, GLOBAL TEMPORARY, LOCAL TEMPORARY, ALIAS, and SYNONYM. |
| `schema` | string | no |  | The schema containing the table. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The Amazon Redshift Data API operation failed due to invalid input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The exception message. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/redshift-data/service/2019-12-20/redshift-data-2019-12-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
