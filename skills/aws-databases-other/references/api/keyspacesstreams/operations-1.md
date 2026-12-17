---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json
---

# Amazon Keyspaces Streams operations (keyspacesstreams)

## Signature / Usage

Operations of `keyspacesstreams` (sdkId `KeyspacesStreams`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetRecords`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: KeyspacesStreams.GetRecords
```

## Options / Props

### `GetRecords`

- Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a collection of data records from the shard, including the primary key columns and information about modifications made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table and includes metadata about when the change occurred.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesStreams.GetRecords`
- CLI: `aws keyspacesstreams get-records`
- boto3: `get_records` (client `keyspacesstreams`)
- IAM actions: `cassandra:GetRecords`

Request (`GetRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shardIterator` | string | yes | length 1..4096 | The unique identifier of the shard iterator. A shard iterator specifies the position in the shard from which you want to start reading data records sequentially. You obtain this value by calling the `GetShardIterator` operation. Each shard iterator is valid for 15 minutes after creation. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of records to return in a single `GetRecords` request. The default value is 100. You can specify a limit between 1 and 1000, but the actual number returned might be less than the specified maximum if the size of the data for the returned records exceeds the internal size limit. |

Response (`GetRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `changeRecords` | list<[Record](shapes-1.md#record)> |  | An array of change data records retrieved from the specified shard. Each record represents a single data modification (insert, update, or delete) to a row in the Amazon Keyspaces table. Records include the primary key columns and information about what data was modified. |
| `nextShardIterator` | string | length 1..4096 | The next position in the shard from which to start sequentially reading data records. If null, the shard has been closed and the requested iterator will not return any more data. |
| `iteratorDescription` | [IteratorDescription](shapes-1.md#iteratordescription) |  | Provides information about the current iterator at the time GetRecords request was processed by Keyspaces. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetShardIterator`

- Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a particular sequence number within the shard.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesStreams.GetShardIterator`
- CLI: `aws keyspacesstreams get-shard-iterator`
- boto3: `get_shard_iterator` (client `keyspacesstreams`)
- IAM actions: `cassandra:GetShardIterator`

Request (`GetShardIteratorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) of the stream for which to get the shard iterator. The ARN uniquely identifies the stream within Amazon Keyspaces. |
| `shardId` | string | yes | length 28..65 | The identifier of the shard within the stream. The shard ID uniquely identifies a subset of the stream's data records that you want to access. |
| `shardIteratorType` | [ShardIteratorType](shapes-1.md#sharditeratortype) | yes |  | Determines how the shard iterator is positioned. Must be one of the following:<br>- `TRIM_HORIZON` - Start reading at the last untrimmed record in the shard, which is the oldest data record in the shard.<br>- `AT_SEQUENCE_NUMBER` - Start reading exactly from the specified sequence number.<br>- `AFTER_SEQUENCE_NUMBER` - Start reading right after the specified sequence number.<br>- `LATEST` - Start reading just after the most recent record in the shard, so that you always read the most recent data. |
| `sequenceNumber` | string | no | length 21..48 | The sequence number of the data record in the shard from which to start reading. Required if `ShardIteratorType` is `AT_SEQUENCE_NUMBER` or `AFTER_SEQUENCE_NUMBER`. This parameter is ignored for other iterator types. |

Response (`GetShardIteratorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `shardIterator` | string | length 1..4096 | The unique identifier for the shard iterator. This value is used in the `GetRecords` operation to retrieve data records from the specified shard. Each shard iterator expires 15 minutes after it is returned to the requester. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetStream`

- Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period, shard composition, and associated table details. This operation helps you monitor and manage the configuration of your Amazon Keyspaces data streams.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesStreams.GetStream`
- CLI: `aws keyspacesstreams get-stream`
- boto3: `get_stream` (client `keyspacesstreams`)
- IAM actions: `cassandra:GetStream`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `shards`

Request (`GetStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) of the stream for which detailed information is requested. This uniquely identifies the specific stream you want to get information about. |
| `maxResults` | integer | no | range 1..100 | The maximum number of shard objects to return in a single `GetStream` request. The default value is 100. The minimum value is 1 and the maximum value is 100. |
| `shardFilter` | [ShardFilter](shapes-1.md#shardfilter) | no |  | Optional filter criteria to apply when retrieving shards. You can filter shards based on their parent `shardID` to get a list of children shards to narrow down the results returned by the `GetStream` operation. |
| `nextToken` | string | no | length 80..3000 | An optional pagination token provided by a previous `GetStream` operation. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `MaxResults`. |

Response (`GetStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `streamArn` | string | length 37..1024 | The Amazon Resource Name (ARN) that uniquely identifies the stream within Amazon Keyspaces. This ARN can be used in other API operations to reference this specific stream. |
| `streamLabel` | string |  | A timestamp that serves as a unique identifier for this stream, used for debugging and monitoring purposes. The stream label represents the point in time when the stream was created. |
| `streamStatus` | [StreamStatus](shapes-1.md#streamstatus) |  | The current status of the stream. Values can be `ENABLING`, `ENABLED`, `DISABLING`, or `DISABLED`. Operations on the stream depend on its current status. |
| `streamViewType` | [StreamViewType](shapes-1.md#streamviewtype) |  | The format of the data records in this stream. Currently, this can be one of the following options:<br>- `NEW_AND_OLD_IMAGES` - both versions of the row, before and after the change. This is the default.<br>- `NEW_IMAGE` - the version of the row after the change.<br>- `OLD_IMAGE` - the version of the row before the change.<br>- `KEYS_ONLY` - the partition and clustering keys of the row that was changed. |
| `creationRequestDateTime` | timestamp |  | The date and time when the request to create this stream was issued. The value is represented in ISO 8601 format. |
| `keyspaceName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace containing the table associated with this stream. The keyspace name is part of the table's hierarchical identifier in Amazon Keyspaces. |
| `tableName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table associated with this stream. The stream captures changes to rows in this Amazon Keyspaces table. |
| `shards` | list<[Shard](shapes-1.md#shard)> |  | An array of shard objects associated with this stream. Each shard contains a subset of the stream's data records and has its own unique identifier. The collection of shards represents the complete stream data. |
| `nextToken` | string | length 80..3000 | A pagination token that can be used in a subsequent `GetStream` request. This token is returned if the response contains more shards than can be returned in a single response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListStreams`

- Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific keyspace or table. The response includes information such as stream ARNs, table associations, creation timestamps, and current status. This operation helps you discover and manage all active data streams in your Amazon Keyspaces environment.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesStreams.ListStreams`
- CLI: `aws keyspacesstreams list-streams`
- boto3: `list_streams` (client `keyspacesstreams`)
- IAM actions: `cassandra:ListStreams`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `streams`

Request (`ListStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | no | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace for which to list streams. If specified, only streams associated with tables in this keyspace are returned. If omitted, streams from all keyspaces are included in the results. |
| `tableName` | string | no | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table for which to list streams. Must be used together with `keyspaceName`. If specified, only streams associated with this specific table are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of streams to return in a single `ListStreams` request. The default value is 100. The minimum value is 1 and the maximum value is 100. |
| `nextToken` | string | no | length 80..3000 | An optional pagination token provided by a previous `ListStreams` operation. If this parameter is specified, the response includes only records beyond the token, up to the value specified by `maxResults`. |

Response (`ListStreamsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `streams` | list<[Stream](shapes-1.md#stream)> |  | An array of stream objects, each containing summary information about a stream including its ARN, status, and associated table information. This list includes all streams that match the request criteria. |
| `nextToken` | string | length 80..3000 | A pagination token that can be used in a subsequent `ListStreams` request. This token is returned if the response contains more streams than can be returned in a single response based on the `maxResults` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/keyspacesstreams/2024-09-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/keyspacesstreams/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
