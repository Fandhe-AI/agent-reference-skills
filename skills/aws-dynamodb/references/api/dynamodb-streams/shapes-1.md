---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json
---

# Amazon DynamoDB Streams data types (dynamodb-streams)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dynamodb-streams`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json#L10527-L10537 (shape `ShardFilterType`, lines 10527-10537 of the model file, verbatim):

```json
    "com.amazonaws.dynamodbstreams#ShardFilterType": {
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

### AttributeValue

- Kind: union
- Represents the data for an attribute.<br>Each attribute value is described as a name-value pair. The name is the data type, and the value is the data itself.<br>For more information, see [Data Types](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html#HowItWorks.DataTypes) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S` | string | no |  | An attribute of type String. For example:<br>`"S": "Hello"` |
| `N` | string | no |  | An attribute of type Number. For example:<br>`"N": "123.45"`<br>Numbers are sent across the network to DynamoDB as strings, to maximize compatibility across languages and libraries. However, DynamoDB treats them as number type attributes for mathematical operations. |
| `B` | blob | no |  | An attribute of type Binary. For example:<br>`"B": "dGhpcyB0ZXh0IGlzIGJhc2U2NC1lbmNvZGVk"` |
| `SS` | list<string> | no |  | An attribute of type String Set. For example:<br>`"SS": ["Giraffe", "Hippo" ,"Zebra"]` |
| `NS` | list<string> | no |  | An attribute of type Number Set. For example:<br>`"NS": ["42.2", "-19", "7.5", "3.14"]`<br>Numbers are sent across the network to DynamoDB as strings, to maximize compatibility across languages and libraries. However, DynamoDB treats them as number type attributes for mathematical operations. |
| `BS` | list<blob> | no |  | An attribute of type Binary Set. For example:<br>`"BS": ["U3Vubnk=", "UmFpbnk=", "U25vd3k="]` |
| `M` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | An attribute of type Map. For example:<br>`"M": {"Name": {"S": "Joe"}, "Age": {"N": "35"}}` |
| `L` | list<[AttributeValue](shapes-1.md#attributevalue)> | no |  | An attribute of type List. For example:<br>`"L": [ {"S": "Cookies"} , {"S": "Coffee"}, {"N": "3.14159"}]` |
| `NULL` | boolean | no |  | An attribute of type Null. For example:<br>`"NULL": true` |
| `BOOL` | boolean | no |  | An attribute of type Boolean. For example:<br>`"BOOL": true` |

### ExpiredIteratorException

- Kind: structure (error, client)
- The shard iterator has expired and can no longer be used to retrieve stream records. A shard iterator expires 15 minutes after it is retrieved using the `GetShardIterator` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The provided iterator exceeds the maximum age allowed. |

### Identity

- Kind: structure
- Contains details about the type of identity that made the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalId` | string | no |  | A unique identifier for the entity that made the call. For Time To Live, the principalId is "dynamodb.amazonaws.com". |
| `Type` | string | no |  | The type of the identity. For Time To Live, the type is "Service". |

### InternalServerError

- Kind: structure (error, server)
- An error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The server encountered an internal error trying to fulfill the request. |

### KeySchemaElement

- Kind: structure
- Represents a single element of a key schema. A key schema specifies the attributes that make up the primary key of a table, or the key attributes of an index.<br>A `KeySchemaElement` represents exactly one attribute of the primary key. For example, a simple primary key would be represented by one `KeySchemaElement` (for the partition key). A composite primary key would require one `KeySchemaElement` for the partition key, and another `KeySchemaElement` for the sort key.<br>A `KeySchemaElement` must be a scalar, top-level attribute (not a nested attribute). The data type must be one of String, Number, or Binary. The attribute cannot be nested within a List or a Map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..255 | The name of a key attribute. |
| `KeyType` | [KeyType](shapes-1.md#keytype) | yes |  | The role that this key attribute will assume:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |

### KeyType

- Kind: enum

| Value | Description |
|---|---|
| `HASH` |  |
| `RANGE` |  |

### LimitExceededException

- Kind: structure (error, client)
- There is no limit to the number of daily on-demand backups that can be taken.<br>For most purposes, up to 500 simultaneous table operations are allowed per account. These operations include `CreateTable`, `UpdateTable`, `DeleteTable`,`UpdateTimeToLive`, `RestoreTableFromBackup`, and `RestoreTableToPointInTime`.<br>When you are creating a table with one or more secondary indexes, you can have up to 250 such requests running at a time. However, if the table or index specifications are complex, then DynamoDB might temporarily reduce the number of concurrent operations.<br>When importing into DynamoDB, up to 50 simultaneous import table operations are allowed per account.<br>There is a soft account quota of 2,500 tables.<br>GetRecords was called with a value of more than 1000 for the limit request parameter.<br>More than 2 processes are reading from the same streams shard at the same time. Exceeding this limit may result in request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Too many operations for a given subscriber. |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `INSERT` |  |
| `MODIFY` |  |
| `REMOVE` |  |

### Record

- Kind: structure
- A description of a unique event within a stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventID` | string | no |  | A globally unique identifier for the event that was recorded in this stream record. |
| `eventName` | [OperationType](shapes-1.md#operationtype) | no |  | The type of data modification that was performed on the DynamoDB table:<br>- `INSERT` - a new item was added to the table.<br>- `MODIFY` - one or more of an existing item's attributes were modified.<br>- `REMOVE` - the item was deleted from the table |
| `eventVersion` | string | no |  | The version number of the stream record format. This number is updated whenever the structure of `Record` is modified.<br>Client applications must not assume that `eventVersion` will remain at a particular value, as this number is subject to change at any time. In general, `eventVersion` will only increase as the low-level DynamoDB Streams API evolves. |
| `eventSource` | string | no |  | The Amazon Web Services service from which the stream record originated. For DynamoDB Streams, this is `aws:dynamodb`. |
| `awsRegion` | string | no |  | The region in which the `GetRecords` request was received. |
| `dynamodb` | [StreamRecord](shapes-1.md#streamrecord) | no |  | The main body of the stream record, containing all of the DynamoDB-specific fields. |
| `userIdentity` | [Identity](shapes-1.md#identity) | no |  | Items that are deleted by the Time to Live process after expiration have the following fields:<br>- Records[].userIdentity.type<br>"Service"<br>- Records[].userIdentity.principalId<br>"dynamodb.amazonaws.com" |

### ResourceNotFoundException

- Kind: structure (error, client)
- The operation tried to access a nonexistent table or index. The resource might not be specified correctly, or its status might not be `ACTIVE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The resource which is being requested does not exist. |

### SequenceNumberRange

- Kind: structure
- The beginning and ending sequence numbers for the stream records contained within a shard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartingSequenceNumber` | string | no | length 21..40 | The first sequence number for the stream records contained within a shard. String contains numeric characters only. |
| `EndingSequenceNumber` | string | no | length 21..40 | The last sequence number for the stream records contained within a shard. String contains numeric characters only. |

### Shard

- Kind: structure
- A uniquely identified group of stream records within a stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardId` | string | no | length 28..65 | The system-generated identifier for this shard. |
| `SequenceNumberRange` | [SequenceNumberRange](shapes-1.md#sequencenumberrange) | no |  | The range of possible sequence numbers for the shard. |
| `ParentShardId` | string | no | length 28..65 | The shard ID of the current shard's parent. |

### ShardFilter

- Kind: structure
- This optional field contains the filter definition for the `DescribeStream` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ShardFilterType](shapes-1.md#shardfiltertype) | no |  | Contains the type of filter to be applied on the `DescribeStream` API. Currently, the only value this parameter accepts is `CHILD_SHARDS`. |
| `ShardId` | string | no | length 28..65 | Contains the `shardId` of the parent shard for which you are requesting child shards.<br>Sample request: |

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
| `AT_TIMESTAMP` |  |

### Stream

- Kind: structure
- Represents all of the data describing a particular stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) for the stream. |
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The DynamoDB table with which the stream is associated. |
| `StreamLabel` | string | no |  | A timestamp, in ISO 8601 format, for this stream.<br>Note that `LatestStreamLabel` is not a unique identifier for the stream, because it is possible that a stream from another table might have the same timestamp. However, the combination of the following three elements is guaranteed to be unique:<br>- the Amazon Web Services customer ID.<br>- the table name<br>- the `StreamLabel` |

### StreamDescription

- Kind: structure
- Represents all of the data describing a particular stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) for the stream. |
| `StreamLabel` | string | no |  | A timestamp, in ISO 8601 format, for this stream.<br>Note that `LatestStreamLabel` is not a unique identifier for the stream, because it is possible that a stream from another table might have the same timestamp. However, the combination of the following three elements is guaranteed to be unique:<br>- the Amazon Web Services customer ID.<br>- the table name<br>- the `StreamLabel` |
| `StreamStatus` | [StreamStatus](shapes-1.md#streamstatus) | no |  | Indicates the current status of the stream:<br>- `ENABLING` - Streams is currently being enabled on the DynamoDB table.<br>- `ENABLED` - the stream is enabled.<br>- `DISABLING` - Streams is currently being disabled on the DynamoDB table.<br>- `DISABLED` - the stream is disabled. |
| `StreamViewType` | [StreamViewType](shapes-1.md#streamviewtype) | no |  | Indicates the format of the records within this stream:<br>- `KEYS_ONLY` - only the key attributes of items that were modified in the DynamoDB table.<br>- `NEW_IMAGE` - entire items from the table, as they appeared after they were modified.<br>- `OLD_IMAGE` - entire items from the table, as they appeared before they were modified.<br>- `NEW_AND_OLD_IMAGES` - both the new and the old images of the items from the table. |
| `CreationRequestDateTime` | timestamp | no |  | The date and time when the request to create this stream was issued. |
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The DynamoDB table with which the stream is associated. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The key attribute(s) of the stream's DynamoDB table. |
| `Shards` | list<[Shard](shapes-1.md#shard)> | no |  | The shards that comprise the stream. |
| `LastEvaluatedShardId` | string | no | length 28..65 | The shard ID of the item where the operation stopped, inclusive of the previous result set. Use this value to start a new operation, excluding this value in the new request.<br>If `LastEvaluatedShardId` is empty, then the "last page" of results has been processed and there is currently no more data to be retrieved.<br>If `LastEvaluatedShardId` is not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you have reached the end of the result set is when `LastEvaluatedShardId` is empty. |

### StreamRecord

- Kind: structure
- A description of a single data modification that was performed on an item in a DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApproximateCreationDateTime` | timestamp | no |  | The approximate date and time when the stream record was created, in [UNIX epoch time](http://www.epochconverter.com/) format and rounded down to the closest second. Some tools and SDKs may convert this value to a different format, such as [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). |
| `Keys` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The primary key attribute(s) for the DynamoDB item that was modified. |
| `NewImage` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The item in the DynamoDB table as it appeared after it was modified. |
| `OldImage` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The item in the DynamoDB table as it appeared before it was modified. |
| `SequenceNumber` | string | no | length 21..40 | The sequence number of the stream record. |
| `SizeBytes` | long | no | range 1.. | The size of the stream record, in bytes. |
| `StreamViewType` | [StreamViewType](shapes-1.md#streamviewtype) | no |  | The type of data from the modified DynamoDB item that was captured in this stream record:<br>- `KEYS_ONLY` - only the key attributes of the modified item.<br>- `NEW_IMAGE` - the entire item, as it appeared after it was modified.<br>- `OLD_IMAGE` - the entire item, as it appeared before it was modified.<br>- `NEW_AND_OLD_IMAGES` - both the new and the old item images of the item. |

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

### TrimmedDataAccessException

- Kind: structure (error, client)
- The operation attempted to read past the oldest stream record in a shard.<br>In DynamoDB Streams, there is a 24 hour limit on data retention. Stream records whose age exceeds this limit are subject to removal (trimming) from the stream. You might receive a TrimmedDataAccessException if:<br>- You request a shard iterator with a sequence number older than the trim point (24 hours).<br>- You obtain a shard iterator, but before you use the iterator in a `GetRecords` request, a stream record in the shard exceeds the 24 hour period and is trimmed. This causes the iterator to access a record that no longer exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | "The data you are trying to access has been trimmed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
