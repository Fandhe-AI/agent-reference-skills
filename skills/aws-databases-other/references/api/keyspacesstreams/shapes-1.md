---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json
---

# Amazon Keyspaces Streams data types (keyspacesstreams)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `keyspacesstreams`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json#L1352-L1362 (shape `ShardFilterType`, lines 1352-1362 of the model file, verbatim):

```json
    "com.amazonaws.keyspacesstreams#ShardFilterType": {
      "type": "enum",
      "members": {
        "CHILD_SHARDS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CHILD_SHARDS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access permissions to perform this operation.<br>This exception occurs when your IAM user or role lacks the required permissions to access the Amazon Keyspaces resource or perform the requested action. Check your IAM policies and ensure they grant the necessary permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | You don't have sufficient permissions to perform this action. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The Amazon Keyspaces service encountered an unexpected error while processing the request.<br>This internal server error is not related to your request parameters. Retry your request after a brief delay. If the issue persists, contact Amazon Web Services Support with details of your request to help identify and resolve the problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The service encountered an internal error. Try your request again. |

### IteratorDescription

- Kind: structure
- Provides information about the current iterator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iteratorPosition` | [IteratorPosition](shapes-1.md#iteratorposition) | no |  | Indicates the current iterator's position within the shard. The possible values are:<br>- `AT_TIP` - No more records are currently available.<br>- `BEHIND_TIP` - Additional records may be available.<br>Stream progresses in absence of customer records. `BEHIND_TIP` with an empty `changeRecords` list indicates the stream is progressing but no customer records are available at this position. Continue polling normally. |

### IteratorPosition

- Kind: enum

| Value | Description |
|---|---|
| `AT_TIP` |  |
| `BEHIND_TIP` |  |

### KeyspacesCell

- Kind: structure
- Represents a cell in an Amazon Keyspaces table, containing both the value and metadata about the cell.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [KeyspacesCellValue](shapes-1.md#keyspacescellvalue) | no |  | The value stored in this cell, which can be of various data types supported by Amazon Keyspaces. |
| `metadata` | [KeyspacesMetadata](shapes-1.md#keyspacesmetadata) | no |  | Metadata associated with this cell, such as time-to-live (TTL) expiration time and write timestamp. |

### KeyspacesCellMapDefinition

- Kind: structure
- Represents a key-value pair within a map data type in Amazon Keyspaces, including the associated metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [KeyspacesCellValue](shapes-1.md#keyspacescellvalue) | no |  | The key of this map entry in the Amazon Keyspaces cell. |
| `value` | [KeyspacesCellValue](shapes-1.md#keyspacescellvalue) | no |  | The value associated with the key in this map entry. |
| `metadata` | [KeyspacesMetadata](shapes-1.md#keyspacesmetadata) | no |  | Metadata for this specific key-value pair within the map, such as timestamps and TTL information. |

### KeyspacesCellValue

- Kind: union
- Represents the value of a cell in an Amazon Keyspaces table, supporting various data types with type-specific fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `asciiT` | string | no |  | A value of ASCII text type, containing US-ASCII characters. |
| `bigintT` | string | no |  | A 64-bit signed integer value. |
| `blobT` | blob | no |  | A binary large object (BLOB) value stored as a Base64-encoded string. |
| `boolT` | boolean | no |  | A Boolean value, either `true` or `false`. |
| `counterT` | string | no |  | A distributed counter value that can be incremented and decremented. |
| `dateT` | string | no |  | A date value without a time component, represented as days since epoch (January 1, 1970). |
| `decimalT` | string | no |  | A variable-precision decimal number value. |
| `doubleT` | string | no |  | A 64-bit double-precision floating point value. |
| `durationT` | string | no |  | A duration value with nanosecond precision, representing a period of time encoded as 32-bit months, 32-bit days, and 64-bit nanoseconds. |
| `floatT` | string | no |  | A 32-bit single-precision floating point value. |
| `inetT` | string | no |  | An IP address value, either IPv4 or IPv6 format. |
| `intT` | string | no |  | A 32-bit signed integer value. |
| `listT` | list<[KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | An ordered collection of elements that can contain duplicate values. |
| `mapT` | list<[KeyspacesCellMapDefinition](shapes-1.md#keyspacescellmapdefinition)> | no |  | A collection of key-value pairs where each key is unique. |
| `setT` | list<[KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | An unordered collection of unique elements. |
| `smallintT` | string | no |  | A 16-bit signed integer value. |
| `textT` | string | no |  | A UTF-8 encoded string value. |
| `timeT` | string | no |  | A time value without a date component, with nanosecond precision. |
| `timestampT` | string | no |  | A timestamp value representing date and time with millisecond precision. |
| `timeuuidT` | string | no |  | A universally unique identifier (UUID) that includes a timestamp component, ensuring both uniqueness and time ordering. |
| `tinyintT` | string | no |  | An 8-bit signed integer value. |
| `tupleT` | list<[KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | A fixed-length ordered list of elements, where each element can be of a different data type. |
| `uuidT` | string | no |  | A universally unique identifier (UUID) value. |
| `varcharT` | string | no |  | A UTF-8 encoded string value, functionally equivalent to text type. |
| `varintT` | string | no |  | An integer value within the +/-10^38 range. |
| `udtT` | map<string, [KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | A user-defined type (UDT) value consisting of named fields, each with its own data type. |

### KeyspacesMetadata

- Kind: structure
- Contains metadata information associated with Amazon Keyspaces cells and rows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expirationTime` | string | no |  | The time at which the associated data will expire, based on the time-to-live (TTL) setting. |
| `writeTime` | string | no |  | The timestamp at which the associated data was written to the database. |

### KeyspacesRow

- Kind: structure
- Represents a row in an Amazon Keyspaces table, containing regular column values, static column values, and row-level metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `valueCells` | map<string, [KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | A map of regular (non-static) column cells in the row, where keys are column names and values are the corresponding cells. |
| `staticCells` | map<string, [KeyspacesCell](shapes-1.md#keyspacescell)> | no |  | A map of static column cells shared by all rows with the same partition key, where keys are column names and values are the corresponding cells. |
| `rowMetadata` | [KeyspacesMetadata](shapes-1.md#keyspacesmetadata) | no |  | Metadata that applies to the entire row, such as timestamps and TTL information. |

### OriginType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `REPLICATION` |  |
| `TTL` |  |

### Record

- Kind: structure
- Represents a change data capture record for a row in an Amazon Keyspaces table, containing both the new and old states of the row.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventVersion` | string | no |  | The version of the record format, used to track the evolution of the record structure over time. |
| `createdAt` | timestamp | no |  | The timestamp indicating when this change data capture record was created. |
| `origin` | [OriginType](shapes-1.md#origintype) | no |  | The origin or source of this change data capture record. |
| `partitionKeys` | map<string, [KeyspacesCellValue](shapes-1.md#keyspacescellvalue)> | no |  | The partition key columns and their values for the affected row. |
| `clusteringKeys` | map<string, [KeyspacesCellValue](shapes-1.md#keyspacescellvalue)> | no |  | The clustering key columns and their values for the affected row, which determine the order of rows within a partition. |
| `newImage` | [KeyspacesRow](shapes-1.md#keyspacesrow) | no |  | The state of the row after the change operation that generated this record. |
| `oldImage` | [KeyspacesRow](shapes-1.md#keyspacesrow) | no |  | The state of the row before the change operation that generated this record. |
| `sequenceNumber` | string | no | length 21..48 | A unique identifier assigned to this record within the shard, used for ordering and tracking purposes. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource doesn't exist or could not be found.<br>This exception occurs when you attempt to access a keyspace, table, stream, or other Amazon Keyspaces resource that doesn't exist or that has been deleted. Verify that the resource identifier is correct and that the resource exists in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The requested resource wasn't found. Verify that the resource exists and try again. |

### SequenceNumberRange

- Kind: structure
- Defines a range of sequence numbers within a change data capture stream's shard for Amazon Keyspaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startingSequenceNumber` | string | no | length 21..48 | The starting sequence number of the range. |
| `endingSequenceNumber` | string | no | length 21..48 | The ending sequence number of the range, which may be null for open-ended ranges. |

### Shard

- Kind: structure
- Represents a uniquely identified group of change records within a change data capture stream for Amazon Keyspaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shardId` | string | no | length 28..65 | A unique identifier for this shard within the stream. |
| `sequenceNumberRange` | [SequenceNumberRange](shapes-1.md#sequencenumberrange) | no |  | The range of sequence numbers contained within this shard. |
| `parentShardIds` | list<string> | no |  | The identifiers of parent shards that this shard evolved from, if this shard was created through resharding. |

### ShardFilter

- Kind: structure
- A filter used to limit the shards returned by a `GetStream` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ShardFilterType](shapes-1.md#shardfiltertype) | no |  | The type of shard filter to use, which determines how the shardId parameter is interpreted. |
| `shardId` | string | no | length 28..65 | The identifier of a specific shard used to filter results based on the specified filter type. |

### ShardFilterType

- Kind: enum

| Value | Description |
|---|---|
| `CHILD_SHARDS` |  |

### ShardIteratorType

- Kind: enum

| Value | Description |
|---|---|
| `TRIM_HORIZON` |  |
| `LATEST` |  |
| `AT_SEQUENCE_NUMBER` |  |
| `AFTER_SEQUENCE_NUMBER` |  |

### Stream

- Kind: structure
- Represents a change data capture stream for an Amazon Keyspaces table, which enables tracking and processing of data changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) that uniquely identifies this stream. |
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace containing the table associated with this stream. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table associated with this stream. |
| `streamLabel` | string | yes |  | A unique identifier for this stream that can be used in stream operations. |

### StreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |

### StreamViewType

- Kind: enum

| Value | Description |
|---|---|
| `NEW_IMAGE` |  |
| `OLD_IMAGE` |  |
| `NEW_AND_OLD_IMAGES` |  |
| `KEYS_ONLY` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request rate is too high and exceeds the service's throughput limits.<br>This exception occurs when you send too many requests in a short period of time. Implement exponential backoff in your retry strategy to handle this exception. Reducing your request frequency or distributing requests more evenly can help avoid throughput exceptions.<br>This exception can also occur when more than two processes are reading from the same stream shard at the same time. Ensure that only one process reads from a stream shard at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The request was denied due to request throttling. Reduce the frequency of requests and try again. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request validation failed because one or more input parameters failed validation.<br>This exception occurs when there are syntax errors in the request, field constraints are violated, or required parameters are missing. To help you fix the issue, the exception message provides details about which parameter failed and why.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The input fails to satisfy the constraints specified by the service. Check the error details and modify your request. |
| `errorCode` | [ValidationExceptionType](shapes-1.md#validationexceptiontype) | no |  | An error occurred validating your request. See the error message for details. |

### ValidationExceptionType

- Kind: enum

| Value | Description |
|---|---|
| `InvalidFormat` |  |
| `TrimmedDataAccess` |  |
| `ExpiredIterator` |  |
| `ExpiredNextToken` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
