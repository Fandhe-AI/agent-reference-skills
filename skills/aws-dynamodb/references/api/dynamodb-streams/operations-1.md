---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json
---

# Amazon DynamoDB Streams operations (dynamodb-streams)

## Signature / Usage

Operations of `dynamodb-streams` (sdkId `DynamoDB Streams`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeStream`

- Returns information about a stream, including the current status of the stream, its Amazon Resource Name (ARN), the composition of its shards, and its corresponding DynamoDB table.<br>Note:<br>You can call `DescribeStream` at a maximum rate of 10 times per second.<br>Each shard in the stream has a `SequenceNumberRange` associated with it. If the `SequenceNumberRange` has a `StartingSequenceNumber` but no `EndingSequenceNumber`, then the shard is still open (able to receive more stream records). If both `StartingSequenceNumber` and `EndingSequenceNumber` are present, then that shard is closed and can no longer receive more data.
- HTTP: `POST /` with `X-Amz-Target: DynamoDBStreams_20120810.DescribeStream`
- CLI: `aws dynamodbstreams describe-stream`
- boto3: `describe_stream` (client `dynamodbstreams`)
- IAM actions: `dynamodb:DescribeStream`, `dynamodb:ReadDataForReplication`

Request (`DescribeStreamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) for the stream. |
| `Limit` | integer | no | range 1.. | The maximum number of shard objects to return. The upper limit is 100. |
| `ExclusiveStartShardId` | string | no | length 28..65 | The shard ID of the first item that this operation will evaluate. Use the value that was returned for `LastEvaluatedShardId` in the previous operation. |
| `ShardFilter` | [ShardFilter](shapes-1.md#shardfilter) | no |  | This optional field contains the filter definition for the `DescribeStream` API. |

Response (`DescribeStreamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StreamDescription` | [StreamDescription](shapes-1.md#streamdescription) |  | A complete description of the stream, including its creation date and time, the DynamoDB table associated with the stream, the shard IDs within the stream, and the beginning and ending sequence numbers of stream records within the shards. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetRecords`

- Retrieves the stream records from a given shard.<br>Specify a shard iterator using the `ShardIterator` parameter. The shard iterator specifies the position in the shard from which you want to start reading stream records sequentially. If there are no stream records available in the portion of the shard that the iterator points to, `GetRecords` returns an empty list. Note that it might take multiple calls to get to a portion of the shard that contains stream records.<br>Note:<br>`GetRecords` can retrieve a maximum of 1 MB of data or 1000 stream records, whichever comes first.
- HTTP: `POST /` with `X-Amz-Target: DynamoDBStreams_20120810.GetRecords`
- CLI: `aws dynamodbstreams get-records`
- boto3: `get_records` (client `dynamodbstreams`)
- IAM actions: `dynamodb:GetRecords`, `dynamodb:ReadDataForReplication`

Request (`GetRecordsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShardIterator` | string | yes | length 1..2048 | A shard iterator that was retrieved from a previous GetShardIterator operation. This iterator can be used to access the stream records in this shard. |
| `Limit` | integer | no | range 1.. | The maximum number of records to return from the shard. The upper limit is 1000. |

Response (`GetRecordsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Records` | list<[Record](shapes-1.md#record)> |  | The stream records from the shard, which were retrieved using the shard iterator. |
| `NextShardIterator` | string | length 1..2048 | The next position in the shard from which to start sequentially reading stream records. If set to `null`, the shard has been closed and the requested iterator will not return any more data. |

Errors: [`ExpiredIteratorException`](shapes-1.md#expirediteratorexception), [`InternalServerError`](shapes-1.md#internalservererror), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TrimmedDataAccessException`](shapes-1.md#trimmeddataaccessexception)

### `GetShardIterator`

- Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from within a shard. Use the shard iterator in a subsequent `GetRecords` request to read the stream records from the shard.<br>Note:<br>A shard iterator expires 15 minutes after it is returned to the requester.
- HTTP: `POST /` with `X-Amz-Target: DynamoDBStreams_20120810.GetShardIterator`
- CLI: `aws dynamodbstreams get-shard-iterator`
- boto3: `get_shard_iterator` (client `dynamodbstreams`)
- IAM actions: `dynamodb:GetShardIterator`, `dynamodb:ReadDataForReplication`

Request (`GetShardIteratorInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) for the stream. |
| `ShardId` | string | yes | length 28..65 | The identifier of the shard. The iterator will be returned for this shard ID. |
| `ShardIteratorType` | [ShardIteratorType](shapes-1.md#sharditeratortype) | yes |  | Determines how the shard iterator is used to start reading stream records from the shard:<br>- `AT_SEQUENCE_NUMBER` - Start reading exactly from the position denoted by a specific sequence number.<br>- `AFTER_SEQUENCE_NUMBER` - Start reading right after the position denoted by a specific sequence number.<br>- `TRIM_HORIZON` - Start reading at the last (untrimmed) stream record, which is the oldest record in the shard. In DynamoDB Streams, there is a 24 hour limit on data retention. Stream records whose age exceeds this limit are subject to removal (trimming) from the stream.<br>- `LATEST` - Start reading just after the most recent stream record in the shard, so that you always read the most recent data in the shard.<br>- `AT_TIMESTAMP` - Start reading from the position denoted by a specific timestamp, provided in the parameter `Timestamp`. |
| `SequenceNumber` | string | no | length 21..40 | The sequence number of a stream record in the shard from which to start reading. |
| `Timestamp` | timestamp | no |  | The timestamp of the stream record from which to start reading. Used with shard iterator type `AT_TIMESTAMP`. A timestamp is the Unix epoch date with precision in milliseconds. For example, `1791316726.480`. The iterator points to the first stream record whose `ApproximateCreationDateTime` is at or after the specified timestamp. If no record with that exact timestamp exists, the iterator points to the next (later) record. If the timestamp is older than the current trim horizon, the iterator points to the oldest untrimmed stream record (`TRIM_HORIZON`). If the timestamp is in the future, the request returns a `ValidationException`. |

Response (`GetShardIteratorOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ShardIterator` | string | length 1..2048 | The position in the shard from which to start reading stream records sequentially. A shard iterator specifies this position using the sequence number of a stream record in a shard. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TrimmedDataAccessException`](shapes-1.md#trimmeddataaccessexception)

Example from the model (`smithy.api#examples` of `GetShardIterator`, lines 10032-10043 of the model file, verbatim): To obtain a shard iterator for the provided stream ARN and shard ID

```json
          {
            "title": "To obtain a shard iterator for the provided stream ARN and shard ID",
            "documentation": "The following example returns a shard iterator for the provided stream ARN and shard ID.",
            "input": {
              "StreamArn": "arn:aws:dynamodb:us-west-2:111122223333:table/Forum/stream/2015-05-20T20:51:10.252",
              "ShardId": "00000001414576573621-f55eea83",
              "ShardIteratorType": "TRIM_HORIZON"
            },
            "output": {
              "ShardIterator": "arn:aws:dynamodb:us-west-2:111122223333:table/Forum/stream/2015-05-20T20:51:10.252|1|AAAAAAAAAAEvJp6D+zaQ...  <remaining characters omitted> ..."
            }
          }
```

### `ListStreams`

- Returns an array of stream ARNs associated with the current account and endpoint. If the `TableName` parameter is present, then `ListStreams` will return only the streams ARNs for that table.<br>Note:<br>You can call `ListStreams` at a maximum rate of 5 times per second.
- HTTP: `POST /` with `X-Amz-Target: DynamoDBStreams_20120810.ListStreams`
- CLI: `aws dynamodbstreams list-streams`
- boto3: `list_streams` (client `dynamodbstreams`)
- IAM actions: `dynamodb:ListStreams`

Request (`ListStreamsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | If this parameter is provided, then only the streams associated with this table name are returned. |
| `Limit` | integer | no | range 1.. | The maximum number of streams to return. The upper limit is 100. |
| `ExclusiveStartStreamArn` | string | no | length 37..1024 | The ARN (Amazon Resource Name) of the first item that this operation will evaluate. Use the value that was returned for `LastEvaluatedStreamArn` in the previous operation. |

Response (`ListStreamsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Streams` | list<[Stream](shapes-1.md#stream)> |  | A list of stream descriptors associated with the current account and endpoint. |
| `LastEvaluatedStreamArn` | string | length 37..1024 | The stream ARN of the item where the operation stopped, inclusive of the previous result set. Use this value to start a new operation, excluding this value in the new request.<br>If `LastEvaluatedStreamArn` is empty, then the "last page" of results has been processed and there is no more data to be retrieved.<br>If `LastEvaluatedStreamArn` is not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you have reached the end of the result set is when `LastEvaluatedStreamArn` is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListStreams`, lines 10241-10263 of the model file, verbatim): To list all of the stream ARNs 

```json
          {
            "title": "To list all of the stream ARNs ",
            "documentation": "The following example lists all of the stream ARNs.",
            "output": {
              "Streams": [
                {
                  "StreamArn": "arn:aws:dynamodb:us-wesst-2:111122223333:table/Forum/stream/2015-05-20T20:51:10.252",
                  "TableName": "Forum",
                  "StreamLabel": "2015-05-20T20:51:10.252"
                },
                {
                  "StreamArn": "arn:aws:dynamodb:us-west-2:111122223333:table/Forum/stream/2015-05-20T20:50:02.714",
                  "TableName": "Forum",
                  "StreamLabel": "2015-05-20T20:50:02.714"
                },
                {
                  "StreamArn": "arn:aws:dynamodb:us-west-2:111122223333:table/Forum/stream/2015-05-19T23:03:50.641",
                  "TableName": "Forum",
                  "StreamLabel": "2015-05-19T23:03:50.641"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dynamodbstreams/2012-08-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodbstreams/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
