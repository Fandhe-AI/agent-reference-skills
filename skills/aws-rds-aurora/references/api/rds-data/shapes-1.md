---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds-data/service/2018-08-01/rds-data-2018-08-01.json
---

# AWS RDS DataService data types (rds-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rds-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds-data/service/2018-08-01/rds-data-2018-08-01.json#L620-L628 (shape `DatabaseUnavailableException`, lines 620-628 of the model file, verbatim):

```json
    "com.amazonaws.rdsdata#DatabaseUnavailableException": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The writer instance in the DB cluster isn't available.</p>",
        "smithy.api#error": "server",
        "smithy.api#httpError": 504
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ArrayValue

- Kind: union
- Contains an array.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `booleanValues` | list<boolean> | no |  | An array of Boolean values. Can contain null values. |
| `longValues` | list<long> | no |  | An array of integers. Can contain null values. |
| `doubleValues` | list<double> | no |  | An array of floating-point numbers. Can contain null values. |
| `stringValues` | list<string> | no |  | An array of strings. Can contain null values. |
| `arrayValues` | list<[ArrayValue](shapes-1.md#arrayvalue)> | no |  | An array of arrays. Can contain null values. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- There is an error in the call or in a SQL statement. This exception is deprecated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message returned by this `BadRequestException` error. |

### ColumnMetadata

- Kind: structure
- Contains the metadata for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the column. |
| `type` | integer | no | model default `0` | The type of the column. |
| `typeName` | string | no |  | The database-specific data type of the column. |
| `label` | string | no |  | The label for the column. |
| `schemaName` | string | no |  | The name of the schema that owns the table that includes the column. |
| `tableName` | string | no |  | The name of the table that includes the column. |
| `isAutoIncrement` | boolean | no | model default `false` | A value that indicates whether the column increments automatically. |
| `isSigned` | boolean | no | model default `false` | A value that indicates whether an integer column is signed. |
| `isCurrency` | boolean | no | model default `false` | A value that indicates whether the column contains currency values. |
| `isCaseSensitive` | boolean | no | model default `false` | A value that indicates whether the column is case-sensitive. |
| `nullable` | integer | no | model default `0` | A value that indicates whether the column is nullable. |
| `precision` | integer | no | model default `0` | The precision value of a decimal number column. |
| `scale` | integer | no | model default `0` | The scale value of a decimal number column. |
| `arrayBaseColumnType` | integer | no | model default `0` | The type of the column. |

### DatabaseErrorException

- Kind: structure (error, client, HTTP 400)
- There was an error in processing the SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DatabaseNotFoundException

- Kind: structure (error, client, HTTP 404)
- The DB cluster doesn't have a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DatabaseResumingException

- Kind: structure (error, client, HTTP 400)
- A request was cancelled because the Aurora Serverless DB instance was paused. The Data API request automatically resumes the DB instance. Wait a few seconds and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DatabaseUnavailableException

- Kind: structure (error, server, HTTP 504)
- The writer instance in the DB cluster isn't available.

(no members)

### DecimalReturnType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `DOUBLE_OR_LONG` |  |

### Field

- Kind: union
- Contains a value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isNull` | boolean | no |  | A NULL value. |
| `booleanValue` | boolean | no |  | A value of Boolean data type. |
| `longValue` | long | no |  | A value of long data type. |
| `doubleValue` | double | no |  | A value of double data type. |
| `stringValue` | string | no |  | A value of string data type. |
| `blobValue` | blob | no |  | A value of BLOB data type. |
| `arrayValue` | [ArrayValue](shapes-1.md#arrayvalue) | no |  | An array of values. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- There are insufficient privileges to make the call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message returned by this `ForbiddenException` error. |

### HttpEndpointNotEnabledException

- Kind: structure (error, client, HTTP 400)
- The HTTP endpoint for using RDS Data API isn't enabled for the DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred.

(no members)

### InvalidResourceStateException

- Kind: structure (error, client, HTTP 400)
- The resource is in an invalid state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSecretException

- Kind: structure (error, client, HTTP 400)
- The Secrets Manager secret used with the request isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LongReturnType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `LONG` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The `resourceArn`, `secretArn`, or `transactionId` value can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message returned by this `NotFoundException` error. |

### Record

- Kind: structure
- A record returned by a call.<br>Note:<br>This data structure is only used with the deprecated `ExecuteSql` operation. Use the `BatchExecuteStatement` or `ExecuteStatement` operation instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `values` | list<[Value](shapes-1.md#value)> | no |  | The values returned in the record. |

### RecordsFormatType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `JSON` |  |

### ResultFrame

- Kind: structure
- The result set returned by a SQL statement.<br>Note:<br>This data structure is only used with the deprecated `ExecuteSql` operation. Use the `BatchExecuteStatement` or `ExecuteStatement` operation instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultSetMetadata` | [ResultSetMetadata](shapes-1.md#resultsetmetadata) | no |  | The result-set metadata in the result set. |
| `records` | list<[Record](shapes-1.md#record)> | no |  | The records in the result set. |

### ResultSetMetadata

- Kind: structure
- The metadata of the result set returned by a SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnCount` | long | no | model default `0` | The number of columns in the result set. |
| `columnMetadata` | list<[ColumnMetadata](shapes-1.md#columnmetadata)> | no |  | The metadata of the columns in the result set. |

### ResultSetOptions

- Kind: structure
- Options that control how the result set is returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `decimalReturnType` | [DecimalReturnType](shapes-1.md#decimalreturntype) | no |  | A value that indicates how a field of `DECIMAL` type is represented in the response. The value of `STRING`, the default, specifies that it is converted to a String value. The value of `DOUBLE_OR_LONG` specifies that it is converted to a Long value if its scale is 0, or to a Double value otherwise.<br>Note:<br>Conversion to Double or Long can result in roundoff errors due to precision loss. We recommend converting to String, especially when working with currency values. |
| `longReturnType` | [LongReturnType](shapes-1.md#longreturntype) | no |  | A value that indicates how a field of `LONG` type is represented. Allowed values are `LONG` and `STRING`. The default is `LONG`. Specify `STRING` if the length or precision of numeric values might cause truncation or rounding errors. |

### SecretsErrorException

- Kind: structure (error, client, HTTP 400)
- There was a problem with the Secrets Manager secret used with the request, caused by one of the following conditions:<br>- RDS Data API timed out retrieving the secret.<br>- The secret provided wasn't found.<br>- The secret couldn't be decrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUnavailableError

- Kind: structure (error, server, HTTP 503)
- The service specified by the `resourceArn` parameter isn't available.

(no members)

### SqlParameter

- Kind: structure
- A parameter used in a SQL statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the parameter. |
| `value` | [Field](shapes-1.md#field) | no |  | The value of the parameter. |
| `typeHint` | [TypeHint](shapes-1.md#typehint) | no |  | A hint that specifies the correct object type for data type mapping. Possible values are as follows:<br>- `DATE` - The corresponding `String` parameter value is sent as an object of `DATE` type to the database. The accepted format is `YYYY-MM-DD`.<br>- `DECIMAL` - The corresponding `String` parameter value is sent as an object of `DECIMAL` type to the database.<br>- `JSON` - The corresponding `String` parameter value is sent as an object of `JSON` type to the database.<br>- `TIME` - The corresponding `String` parameter value is sent as an object of `TIME` type to the database. The accepted format is `HH:MM:SS[.FFF]`.<br>- `TIMESTAMP` - The corresponding `String` parameter value is sent as an object of `TIMESTAMP` type to the database. The accepted format is `YYYY-MM-DD HH:MM:SS[.FFF]`.<br>- `UUID` - The corresponding `String` parameter value is sent as an object of `UUID` type to the database. |

### SqlStatementResult

- Kind: structure
- The result of a SQL statement.<br>Note:<br>This data structure is only used with the deprecated `ExecuteSql` operation. Use the `BatchExecuteStatement` or `ExecuteStatement` operation instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resultFrame` | [ResultFrame](shapes-1.md#resultframe) | no |  | The result set of the SQL statement. |
| `numberOfRecordsUpdated` | long | no | model default `0` | The number of records updated by a SQL statement. |

### StatementTimeoutException

- Kind: structure (error, client, HTTP 400)
- The execution of the SQL statement timed out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The error message returned by this `StatementTimeoutException` error. |
| `dbConnectionId` | long | no | model default `0` | The database connection ID that executed the SQL statement. |

### StructValue

- Kind: structure
- A structure value returned by a call.<br>Note:<br>This data structure is only used with the deprecated `ExecuteSql` operation. Use the `BatchExecuteStatement` or `ExecuteStatement` operation instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | list<[Value](shapes-1.md#value)> | no |  | The attributes returned in the record. |

### TransactionNotFoundException

- Kind: structure (error, client, HTTP 404)
- The transaction ID wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TypeHint

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `UUID` |  |
| `TIMESTAMP` |  |
| `DATE` |  |
| `TIME` |  |
| `DECIMAL` |  |

### UnsupportedResultException

- Kind: structure (error, client, HTTP 400)
- There was a problem with the result because of one of the following conditions:<br>- It contained an unsupported data type.<br>- It contained a multidimensional array.<br>- The size was too large.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateResult

- Kind: structure
- The response elements represent the results of an update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generatedFields` | list<[Field](shapes-1.md#field)> | no |  | Values for fields generated during the request. |

### Value

- Kind: union
- Contains the value of a column.<br>Note:<br>This data structure is only used with the deprecated `ExecuteSql` operation. Use the `BatchExecuteStatement` or `ExecuteStatement` operation instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isNull` | boolean | no |  | A NULL value. |
| `bitValue` | boolean | no |  | A value for a column of BIT data type. |
| `bigIntValue` | long | no |  | A value for a column of big integer data type. |
| `intValue` | integer | no |  | A value for a column of integer data type. |
| `doubleValue` | double | no |  | A value for a column of double data type. |
| `realValue` | float | no |  | A value for a column of real data type. |
| `stringValue` | string | no |  | A value for a column of string data type. |
| `blobValue` | blob | no |  | A value for a column of BLOB data type. |
| `arrayValues` | list<[Value](shapes-1.md#value)> | no |  | An array of column values. |
| `structValue` | [StructValue](shapes-1.md#structvalue) | no |  | A value for a column of STRUCT data type. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rds-data/service/2018-08-01/rds-data-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: the model description of the data type `BadRequestException` says "There is an error in the call or in a SQL statement. This exception is deprecated." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `Record` says "This data structure is only used with the deprecated ExecuteSql operation. Use the BatchExecuteStatement or ExecuteStatement operation instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `ResultFrame` says "This data structure is only used with the deprecated ExecuteSql operation. Use the BatchExecuteStatement or ExecuteStatement operation instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `SqlStatementResult` says "This data structure is only used with the deprecated ExecuteSql operation. Use the BatchExecuteStatement or ExecuteStatement operation instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `StructValue` says "This data structure is only used with the deprecated ExecuteSql operation. Use the BatchExecuteStatement or ExecuteStatement operation instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `Value` says "This data structure is only used with the deprecated ExecuteSql operation. Use the BatchExecuteStatement or ExecuteStatement operation instead." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
