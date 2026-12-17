---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json
---

# Amazon DynamoDB operations (dynamodb) (part 2/2)

## Signature / Usage

Operations of `dynamodb` (sdkId `DynamoDB`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `RestoreTableToPointInTime`

- Restores the specified table to the specified point in time within `EarliestRestorableDateTime` and `LatestRestorableDateTime`. You can restore your table to any point in time in the last 35 days. You can set the recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account.<br>When you restore using point in time recovery, DynamoDB restores your table data to the state based on the selected date and time (day:hour:minute:second) to a new table.<br>Along with data, the following are also included on the new restored table using point in time recovery:<br>- Global secondary indexes (GSIs)<br>- Local secondary indexes (LSIs)<br>- Provisioned read and write capacity<br>- Encryption settings<br>Important:<br>All these settings come from the current settings of the source table at the time of restore.<br>You must manually set up the following on the restored table:<br>- Auto scaling policies<br>- IAM policies<br>- Amazon CloudWatch metrics and alarms<br>- Tags<br>- Stream settings<br>- Time to Live (TTL) settings<br>- Point in time recovery settings
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.RestoreTableToPointInTime`
- CLI: `aws dynamodb restore-table-to-point-in-time`
- boto3: `restore_table_to_point_in_time` (client `dynamodb`)
- IAM actions: `dynamodb:AssociateTableReplica`, `dynamodb:BatchWriteItem`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:Scan`, `dynamodb:UpdateItem`, `dynamodb:RestoreTableToPointInTime`

Request (`RestoreTableToPointInTimeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceTableArn` | string | no | length 1..1024 | The DynamoDB table that will be restored. This value is an Amazon Resource Name (ARN). |
| `SourceTableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the source table that is being restored. |
| `TargetTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the new table to which it must be restored to. |
| `UseLatestRestorableTime` | boolean | no |  | Restore the table to the latest possible time. `LatestRestorableDateTime` is typically 5 minutes before the current time. |
| `RestoreDateTime` | timestamp | no |  | Time in the past to restore the table to. |
| `BillingModeOverride` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode of the restored table. |
| `GlobalSecondaryIndexOverride` | list<[GlobalSecondaryIndex](shapes-1.md#globalsecondaryindex)> | no |  | List of global secondary indexes for the restored table. The indexes provided should match existing secondary indexes. You can choose to exclude some or all of the indexes at the time of restore.<br>The `WarmThroughput` setting is not supported on global secondary indexes when you use `RestoreTableToPointInTime`. Although `WarmThroughput` appears in the shared index definition, including it in a `GlobalSecondaryIndexOverride` entry causes the request to fail with a validation error. |
| `LocalSecondaryIndexOverride` | list<[LocalSecondaryIndex](shapes-1.md#localsecondaryindex)> | no |  | List of local secondary indexes for the restored table. The indexes provided should match existing secondary indexes. You can choose to exclude some or all of the indexes at the time of restore. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Provisioned throughput settings for the restored table. |
| `OnDemandThroughputOverride` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  |  |
| `SSESpecificationOverride` | [SSESpecification](shapes-2.md#ssespecification) | no |  | The new server-side encryption settings for the restored table. |
| `VectorIndexOverride` | list<[VectorIndex](shapes-2.md#vectorindex)> | no |  | The vector indexes for the restored table. If not specified, all vector indexes from the source table are restored. The indexes provided must match existing vector indexes from the source table. You can choose to exclude some or all of the vector indexes at the time of restore. |

Response (`RestoreTableToPointInTimeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableDescription` | [TableDescription](shapes-2.md#tabledescription) |  | Represents the properties of a table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`InvalidRestoreTimeException`](shapes-1.md#invalidrestoretimeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PointInTimeRecoveryUnavailableException`](shapes-2.md#pointintimerecoveryunavailableexception), [`TableAlreadyExistsException`](shapes-2.md#tablealreadyexistsexception), [`TableInUseException`](shapes-2.md#tableinuseexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `Scan`

- The `Scan` operation returns one or more items and item attributes by accessing every item in a table or a secondary index. To have DynamoDB return fewer items, you can provide a `FilterExpression` operation.<br>If the total size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are returned to the user. The `LastEvaluatedKey` value is also returned and the requestor can use the `LastEvaluatedKey` to continue the scan in a subsequent operation. Each scan response also includes number of items that were scanned (ScannedCount) as part of the request. If using a `FilterExpression`, a scan result can result in no items meeting the criteria and the `Count` will result in zero. If you did not use a `FilterExpression` in the scan request, then `Count` is the same as `ScannedCount`.<br>Note:<br>`Count` and `ScannedCount` only return the count of items specific to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in the table.<br>A single `Scan` operation first reads up to the maximum number of items set (if using the `Limit` parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a `FilterExpression` is provided. If `LastEvaluatedKey` is present in the response, pagination is required to complete the full table scan. For more information, see [Paginating the Results](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Scan.html#Scan.Pagination) in the Amazon DynamoDB Developer Guide.<br>`Scan` operations proceed sequentially; however, for faster performance on a large table or secondary index, applications can request a parallel `Scan` operation by providing the `Segment` and `TotalSegments` parameters. For more information, see [Parallel Scan](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Scan.html#Scan.ParallelScan) in the Amazon DynamoDB Developer Guide.<br>By default, a `Scan` uses eventually consistent reads when accessing the items in a table. Therefore, the results from an eventually consistent `Scan` may not include the latest item changes at the time the scan iterates through each item in the table. If you require a strongly consistent read of each item as the scan iterates through the items in the table, you can set the `ConsistentRead` parameter to true. Strong consistency only relates to the consistency of the read at the item level.<br>Note:<br>DynamoDB does not provide snapshot isolation for a scan operation when the `ConsistentRead` parameter is set to true. Thus, a DynamoDB scan operation does not guarantee that all reads in a scan see a consistent snapshot of the table when the scan operation was requested.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.Scan`
- CLI: `aws dynamodb scan`
- boto3: `scan` (client `dynamodb`)
- IAM actions: `dynamodb:ReadDataForReplication`, `dynamodb:Scan`
- Paginated: inputToken `ExclusiveStartKey`, outputToken `LastEvaluatedKey`, items `Items`, pageSize `Limit`

Request (`ScanInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table containing the requested items or if you provide `IndexName`, the name of the table to which that index belongs.<br>You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of a secondary index to scan. This index can be any local secondary index or global secondary index. Note that if you use the `IndexName` parameter, you must also provide `TableName`. |
| `AttributesToGet` | list<string> | no | length 1.. | This is a legacy parameter. Use `ProjectionExpression` instead. For more information, see [AttributesToGet](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.AttributesToGet.html) in the Amazon DynamoDB Developer Guide. |
| `Limit` | integer | no | range 1.. | The maximum number of items to evaluate (not necessarily the number of matching items). If DynamoDB processes the number of items up to the limit while processing the results, it stops the operation and returns the matching values up to that point, and a key in `LastEvaluatedKey` to apply in a subsequent operation, so that you can pick up where you left off. Also, if the processed dataset size exceeds 1 MB before DynamoDB reaches this limit, it stops the operation and returns the matching values up to the limit, and a key in `LastEvaluatedKey` to apply in a subsequent operation to continue the operation. For more information, see [Working with Queries](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/QueryAndScan.html) in the Amazon DynamoDB Developer Guide. |
| `Select` | [Select](shapes-2.md#select) | no |  | The attributes to be returned in the result. You can retrieve all item attributes, specific item attributes, the count of matching items, or in the case of an index, some or all of the attributes projected into the index.<br>- `ALL_ATTRIBUTES` - Returns all of the item attributes from the specified table or index. If you query a local secondary index, then for each matching item in the index, DynamoDB fetches the entire item from the parent table. If the index is configured to project all item attributes, then all of the data can be obtained from the local secondary index, and no fetching is required.<br>- `ALL_PROJECTED_ATTRIBUTES` - Allowed only when querying an index. Retrieves all attributes that have been projected into the index. If the index is configured to project all attributes, this return value is equivalent to specifying `ALL_ATTRIBUTES`.<br>- `COUNT` - Returns the number of matching items, rather than the matching items themselves. Note that this uses the same quantity of read capacity units as getting the items, and is subject to the same item size calculations.<br>- `SPECIFIC_ATTRIBUTES` - Returns only the attributes listed in `ProjectionExpression`. This return value is equivalent to specifying `ProjectionExpression` without specifying any value for `Select`.<br>If you query or scan a local secondary index and request only attributes that are projected into that index, the operation reads only the index and not the table. If any of the requested attributes are not projected into the local secondary index, DynamoDB fetches each of these attributes from the parent table. This extra fetching incurs additional throughput cost and latency.<br>If you query or scan a global secondary index, you can only request attributes that are projected into the index. Global secondary index queries cannot fetch attributes from the parent table.<br>If neither `Select` nor `ProjectionExpression` are specified, DynamoDB defaults to `ALL_ATTRIBUTES` when accessing a table, and `ALL_PROJECTED_ATTRIBUTES` when accessing an index. You cannot use both `Select` and `ProjectionExpression` together in a single request, unless the value for `Select` is `SPECIFIC_ATTRIBUTES`. (This usage is equivalent to specifying `ProjectionExpression` without any value for `Select`.)<br>Note:<br>If you use the `ProjectionExpression` parameter, then the value for `Select` can only be `SPECIFIC_ATTRIBUTES`. Any other value for `Select` will return an error. |
| `ScanFilter` | map<string, [Condition](shapes-1.md#condition)> | no |  | This is a legacy parameter. Use `FilterExpression` instead. For more information, see [ScanFilter](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ScanFilter.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionalOperator` | [ConditionalOperator](shapes-1.md#conditionaloperator) | no |  | This is a legacy parameter. Use `FilterExpression` instead. For more information, see [ConditionalOperator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ConditionalOperator.html) in the Amazon DynamoDB Developer Guide. |
| `ExclusiveStartKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The primary key of the first item that this operation will evaluate. Use the value that was returned for `LastEvaluatedKey` in the previous operation.<br>The data type for `ExclusiveStartKey` must be String, Number or Binary. No set data types are allowed.<br>In a parallel scan, a `Scan` request that includes `ExclusiveStartKey` must specify the same segment whose previous `Scan` returned the corresponding value of `LastEvaluatedKey`. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `TotalSegments` | integer | no | range 1..1000000 | For a parallel `Scan` request, `TotalSegments` represents the total number of segments into which the `Scan` operation will be divided. The value of `TotalSegments` corresponds to the number of application workers that will perform the parallel scan. For example, if you want to use four application threads to scan a table or an index, specify a `TotalSegments` value of 4.<br>The value for `TotalSegments` must be greater than or equal to 1, and less than or equal to 1000000. If you specify a `TotalSegments` value of 1, the `Scan` operation will be sequential rather than parallel.<br>If you specify `TotalSegments`, you must also specify `Segment`. |
| `Segment` | integer | no | range 0..999999 | For a parallel `Scan` request, `Segment` identifies an individual segment to be scanned by an application worker.<br>Segment IDs are zero-based, so the first segment is always 0. For example, if you want to use four application threads to scan a table or an index, then the first thread specifies a `Segment` value of 0, the second thread specifies 1, and so on.<br>The value of `LastEvaluatedKey` returned from a parallel `Scan` request must be used as `ExclusiveStartKey` with the same segment ID in a subsequent `Scan` operation.<br>The value for `Segment` must be greater than or equal to 0, and less than the value provided for `TotalSegments`.<br>If you provide `Segment`, you must also provide `TotalSegments`. |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes to retrieve from the specified table or index. These attributes can include scalars, sets, or elements of a JSON document. The attributes in the expression must be separated by commas.<br>If no attribute names are specified, then all attributes will be returned. If any of the requested attributes are not found, they will not appear in the result.<br>For more information, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `FilterExpression` | string | no |  | A string that contains conditions that DynamoDB applies after the `Scan` operation, but before the data is returned to you. Items that do not satisfy the `FilterExpression` criteria are not returned.<br>Note:<br>A `FilterExpression` is applied after the items have already been read; the process of filtering does not consume any additional read capacity units.<br>For more information, see [Filter Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Scan.html#Scan.FilterExpression) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression.<br>Use the : (colon) character in an expression to dereference an attribute value. For example, suppose that you wanted to check whether the value of the `ProductStatus` attribute was one of the following:<br>`Available \| Backordered \| Discontinued`<br>You would first need to specify `ExpressionAttributeValues` as follows:<br>`{ ":avail":{"S":"Available"}, ":back":{"S":"Backordered"}, ":disc":{"S":"Discontinued"} }`<br>You could then use these values in an expression, such as this:<br>`ProductStatus IN (:avail, :back, :disc)`<br>For more information on expression attribute values, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ConsistentRead` | boolean | no |  | A Boolean value that determines the read consistency model during the scan:<br>- If `ConsistentRead` is `false`, then the data returned from `Scan` might not contain the results from other recently completed write operations (`PutItem`, `UpdateItem`, or `DeleteItem`).<br>- If `ConsistentRead` is `true`, then all of the write operations that completed before the `Scan` began are guaranteed to be contained in the `Scan` response.<br>The default setting for `ConsistentRead` is `false`.<br>The `ConsistentRead` parameter is not supported on global secondary indexes. If you scan a global secondary index with `ConsistentRead` set to true, you will receive a `ValidationException`. |

Response (`ScanOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<map<string, [AttributeValue](shapes-1.md#attributevalue)>> |  | An array of item attributes that match the scan criteria. Each element in this array consists of an attribute name and the value for that attribute. |
| `Count` | integer | model default `0` | The number of items in the response.<br>If you set `ScanFilter` in the request, then `Count` is the number of items returned after the filter was applied, and `ScannedCount` is the number of matching items before the filter was applied.<br>If you did not use a filter in the request, then `Count` is the same as `ScannedCount`. |
| `ScannedCount` | integer | model default `0` | The number of items evaluated, before any `ScanFilter` is applied. A high `ScannedCount` value with few, or no, `Count` results indicates an inefficient `Scan` operation. For more information, see [Count and ScannedCount](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/QueryAndScan.html#Count) in the Amazon DynamoDB Developer Guide.<br>If you did not use a filter in the request, then `ScannedCount` is the same as `Count`. |
| `LastEvaluatedKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | The primary key of the item where the operation stopped, inclusive of the previous result set. Use this value to start a new operation, excluding this value in the new request.<br>If `LastEvaluatedKey` is empty, then the "last page" of results has been processed and there is no more data to be retrieved.<br>If `LastEvaluatedKey` is not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you have reached the end of the result set is when `LastEvaluatedKey` is empty. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `Scan` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Capacity unit consumption for read operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html#read-operation-consumption) in the Amazon DynamoDB Developer Guide. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `Scan`, lines 24601-24641 of the model file, verbatim): To scan a table

```json
          {
            "title": "To scan a table",
            "documentation": "This example scans the entire Music table, and then narrows the results to songs by the artist \"No One You Know\". For each item, only the album title and song title are returned.",
            "input": {
              "TableName": "Music",
              "FilterExpression": "Artist = :a",
              "ProjectionExpression": "#ST, #AT",
              "ExpressionAttributeNames": {
                "#ST": "SongTitle",
                "#AT": "AlbumTitle"
              },
              "ExpressionAttributeValues": {
                ":a": {
                  "S": "No One You Know"
                }
              }
            },
            "output": {
              "Count": 2,
              "Items": [
                {
                  "SongTitle": {
                    "S": "Call Me Today"
                  },
                  "AlbumTitle": {
                    "S": "Somewhat Famous"
                  }
                },
                {
                  "SongTitle": {
                    "S": "Scared of My Shadow"
                  },
                  "AlbumTitle": {
                    "S": "Blue Sky Blues"
                  }
                }
              ],
              "ScannedCount": 3,
              "ConsumedCapacity": {}
            }
          }
```

### `SearchVectors`

- Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns the most similar items sorted by similarity score based on the distance function configured for the index.<br>Score interpretation depends on the distance function:<br>- `COSINE` - Returns the items with the k smallest scores. Scores range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity.<br>- `EUCLIDEAN` - Returns the items with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate higher similarity.<br>- `DOT_PRODUCT` - Returns the items with the k highest scores. Higher scores indicate higher similarity.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.SearchVectors`
- CLI: `aws dynamodb search-vectors`
- boto3: `search_vectors` (client `dynamodb`)
- IAM actions: `dynamodb:SearchVectors`

Request (`SearchVectorsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name or Amazon Resource Name (ARN) of the table containing the vector index. |
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index to search. The index must be in the `ACTIVE` state. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. Use the `#` character in an expression to dereference an attribute name. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. Use the `:` character in an expression to dereference an attribute value. |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes to retrieve from the index. Separate attribute names with commas. If not specified, the operation returns all attributes projected into the vector index.<br>Only attributes projected into the vector index can be retrieved. |
| `SearchVector` | list<[AttributeValue](shapes-1.md#attributevalue)> | yes | length 1..4096 | The search vector to compare against the indexed vectors. Each element is a 32-bit IEEE-754 floating point number, provided in DynamoDB list format.<br>The number of dimensions must match the number of dimensions configured for the vector index. |
| `SearchConditionExpression` | string | no |  | A condition expression used to filter the vector search results. The expression can reference attributes defined in the vector index search schema, including `HASH` and `INLINE_FILTER` key elements.<br>The `HASH` and `INLINE_FILTER` attributes support only the equality operator (`=`). You can reference only top-level attributes from the search schema. |
| `TopK` | integer | yes | range 1.. | The number of most similar results to return. |

Response (`SearchVectorsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConsumedCapacity` | [VectorCapacity](shapes-2.md#vectorcapacity) |  | The capacity units consumed by the `SearchVectors` operation. Contains `VectorSearchRequestBytes`, which represents the vector search capacity consumed. |
| `SearchResults` | list<[SearchResultItem](shapes-2.md#searchresultitem)> |  | A list of items returned by the vector similarity search, sorted by similarity with the most similar item first. Each item contains the projected attributes and a similarity score. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `SearchVectors`, lines 24939-25009 of the model file, verbatim): To search for similar vectors

```json
          {
            "title": "To search for similar vectors",
            "documentation": "This example searches the Products table for the top 3 items most similar to a provided vector, using the 'cosine-product-idx' vector index. The SearchConditionExpression filters results to the 'Electronics' category. The operation returns only the ProductName and Price attributes.",
            "input": {
              "TableName": "Products",
              "IndexName": "cosine-product-idx",
              "SearchVector": [
                {
                  "N": "0.12"
                },
                {
                  "N": "0.85"
                },
                {
                  "N": "0.44"
                },
                {
                  "N": "0.67"
                }
              ],
              "TopK": 3,
              "SearchConditionExpression": "Category = :cat",
              "ProjectionExpression": "ProductName, Price",
              "ExpressionAttributeValues": {
                ":cat": {
                  "S": "Electronics"
                }
              },
              "ReturnConsumedCapacity": "INDEXES"
            },
            "output": {
              "SearchResults": [
                {
                  "Item": {
                    "ProductName": {
                      "S": "Wireless Headphones"
                    },
                    "Price": {
                      "N": "79.99"
                    }
                  },
                  "Score": 0.95
                },
                {
                  "Item": {
                    "ProductName": {
                      "S": "Bluetooth Speaker"
                    },
                    "Price": {
                      "N": "49.99"
                    }
                  },
                  "Score": 0.87
                },
                {
                  "Item": {
                    "ProductName": {
                      "S": "USB-C Hub"
                    },
                    "Price": {
                      "N": "34.99"
                    }
                  },
                  "Score": 0.82
                }
              ],
              "ConsumedCapacity": {
                "VectorSearchRequestBytes": 1024
              }
            }
          }
```

### `StartBulkPutItems`

- Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB table, so you can efficiently load or migrate large datasets.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.StartBulkPutItems`
- CLI: `aws dynamodb start-bulk-put-items`
- boto3: `start_bulk_put_items` (client `dynamodb`)
- IAM actions: `dynamodb:BulkPutItems`, `dynamodb:StartBulkOperation`

Request (`StartBulkPutItemsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | pattern `^[^\$]+$` | A unique, case-sensitive identifier that ensures the bulk operation starts no more than one time. During the 8 hours after the initial request, repeated requests that use the same token and parameters return the same bulk operation. If a request reuses the token with different parameters, DynamoDB returns an `IdempotentParameterMismatchException`. If you omit the token, an Amazon Web Services SDK automatically generates one. |
| `InputS3Configuration` | [InputS3Configuration](shapes-1.md#inputs3configuration) | yes |  | The Amazon S3 location, data format, and compression settings for the input objects. |
| `OutputS3Configuration` | [OutputS3Configuration](shapes-2.md#outputs3configuration) | yes |  | The Amazon S3 location, encryption settings, and output types for the bulk operation. |
| `TableName` | string | yes | length 1..1024 | The name or ARN of the existing DynamoDB table that receives the items. |
| `MaxWriteRequestUnits` | long | no | range 1024.. | The maximum rate, in write request units per second, at which the bulk operation attempts to write. The value must be at least 1,024. With this setting, you limit only the bulk operation; the table's provisioned or on-demand capacity settings don't change. The actual write rate can be lower. |
| `PerformanceTier` | [BulkOperationPerformanceTier](shapes-1.md#bulkoperationperformancetier) | no |  | The performance tier for the bulk operation. Valid values are `STANDARD` and `ACCELERATED`. If you don't specify a value, the operation uses `STANDARD`. |

Response (`StartBulkPutItemsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BulkOperationDescription` | [BulkOperationDescription](shapes-1.md#bulkoperationdescription) |  | Contains detailed information about a bulk operation. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `TagResource`

- Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so that they appear on the Billing and Cost Management console for cost allocation tracking. You can call TagResource up to five times per second, per account.<br>- `TagResource` is an asynchronous operation. If you issue a ListTagsOfResource request immediately after a `TagResource` request, DynamoDB might return your previous tag set, if there was one, or an empty tag set. This is because `ListTagsOfResource` uses an eventually consistent query, and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then try the `ListTagsOfResource` request again.<br>- The application or removal of tags using `TagResource` and `UntagResource` APIs is eventually consistent. `ListTagsOfResource` API will only reflect the changes after a few seconds.<br>For an overview on tagging DynamoDB resources, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the Amazon DynamoDB Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.TagResource`
- CLI: `aws dynamodb tag-resource`
- boto3: `tag_resource` (client `dynamodb`)
- IAM actions: `dynamodb:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | Identifies the Amazon DynamoDB resource to which tags should be added. This value is an Amazon Resource Name (ARN). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | The tags to be assigned to the Amazon DynamoDB resource. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `TransactGetItems`

- `TransactGetItems` is a synchronous operation that atomically retrieves multiple items from one or more tables (but not from indexes) in a single account and Region. A `TransactGetItems` call can contain up to 100 `TransactGetItem` objects, each of which contains a `Get` structure that specifies an item to retrieve from a table in the account and Region. A call to `TransactGetItems` cannot retrieve items from tables in more than one Amazon Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB.<br>DynamoDB rejects the entire `TransactGetItems` request if any of the following is true:<br>- A conflicting operation is in the process of updating an item to be read.<br>- There is insufficient provisioned capacity for the transaction to be completed.<br>- There is a user error, such as an invalid data format.<br>- The aggregate size of the items in the transaction exceeded 4 MB.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.TransactGetItems`
- CLI: `aws dynamodb transact-get-items`
- boto3: `transact_get_items` (client `dynamodb`)
- IAM actions: `dynamodb:GetItem`

Request (`TransactGetItemsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransactItems` | list<[TransactGetItem](shapes-2.md#transactgetitem)> | yes | length 1..100 | An ordered array of up to 100 `TransactGetItem` objects, each of which contains a `Get` structure. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  | A value of `TOTAL` causes consumed capacity information to be returned, and a value of `NONE` prevents that information from being returned. No other value is valid. |

Response (`TransactGetItemsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | If the ReturnConsumedCapacity value was `TOTAL`, this is an array of `ConsumedCapacity` objects, one for each table addressed by `TransactGetItem` objects in the TransactItems parameter. These `ConsumedCapacity` objects report the read-capacity units consumed by the `TransactGetItems` call in that table. |
| `Responses` | list<[ItemResponse](shapes-1.md#itemresponse)> | length 1..100 | An ordered array of up to 100 `ItemResponse` objects, each of which corresponds to the `TransactGetItem` object in the same position in the TransactItems array. Each `ItemResponse` object contains a Map of the name-value pairs that are the projected attributes of the requested item.<br>If a requested item could not be retrieved, the corresponding `ItemResponse` object is Null, or if the requested item has no projected attributes, the corresponding `ItemResponse` object is an empty Map. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionCanceledException`](shapes-2.md#transactioncanceledexception)

### `TransactWriteItems`

- `TransactWriteItems` is a synchronous write operation that groups up to 100 action requests. These actions can target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two actions can target the same item. For example, you cannot both `ConditionCheck` and `Update` the same item. The aggregate size of the items in the transaction cannot exceed 4 MB.<br>The actions are completed atomically so that either all of them succeed, or all of them fail. They are defined by the following objects:<br>- `Put` — Initiates a `PutItem` operation to write a new item. This structure specifies the primary key of the item to be written, the name of the table to write it in, an optional condition expression that must be satisfied for the write to succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if the condition is not met.<br>- `Update` — Initiates an `UpdateItem` operation to update an existing item. This structure specifies the primary key of the item to be updated, the name of the table where it resides, an optional condition expression that must be satisfied for the update to succeed, an expression that defines one or more attributes to be updated, and a field indicating whether to retrieve the item's attributes if the condition is not met.<br>- `Delete` — Initiates a `DeleteItem` operation to delete an existing item. This structure specifies the primary key of the item to be deleted, the name of the table where it resides, an optional condition expression that must be satisfied for the deletion to succeed, and a field indicating whether to retrieve the item's attributes if the condition is not met.<br>- `ConditionCheck` — Applies a condition to an item that is not being modified by the transaction. This structure specifies the primary key of the item to be checked, the name of the table where it resides, a condition expression that must be satisfied for the transaction to succeed, and a field indicating whether to retrieve the item's attributes if the condition is not met.<br>DynamoDB rejects the entire `TransactWriteItems` request if any of the following is true:<br>- A condition in one of the condition expressions is not met.<br>- An ongoing operation is in the process of updating the same item.<br>- There is insufficient provisioned capacity for the transaction to be completed.<br>- An item size becomes too large (bigger than 400 KB), a local secondary index (LSI) becomes too large, or a similar validation error occurs because of changes made by the transaction.<br>- The aggregate size of the items in the transaction exceeds 4 MB.<br>- There is a user error, such as an invalid data format.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.TransactWriteItems`
- CLI: `aws dynamodb transact-write-items`
- boto3: `transact_write_items` (client `dynamodb`)
- IAM actions: `dynamodb:ConditionCheckItem`, `dynamodb:DeleteItem`, `dynamodb:PutItem`, `dynamodb:UpdateItem`

Request (`TransactWriteItemsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransactItems` | list<[TransactWriteItem](shapes-2.md#transactwriteitem)> | yes | length 1..100 | An ordered array of up to 100 `TransactWriteItem` objects, each of which contains a `ConditionCheck`, `Put`, `Update`, or `Delete` object. These can operate on items in different tables, but the tables must reside in the same Amazon Web Services account and Region, and no two of them can operate on the same item. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ReturnItemCollectionMetrics` | [ReturnItemCollectionMetrics](shapes-2.md#returnitemcollectionmetrics) | no |  | Determines whether item collection metrics are returned. If set to `SIZE`, the response includes statistics about item collections (if any), that were modified during the operation and are returned in the response. If set to `NONE` (the default), no statistics are returned. |
| `ClientRequestToken` | string | no | length 1..36 | Providing a `ClientRequestToken` makes the call to `TransactWriteItems` idempotent, meaning that multiple identical calls have the same effect as one single call.<br>Although multiple identical calls using the same client request token produce the same result on the server (no side effects), the responses to the calls might not be the same. If the `ReturnConsumedCapacity` parameter is set, then the initial `TransactWriteItems` call returns the amount of write capacity units consumed in making the changes. Subsequent `TransactWriteItems` calls with the same client token return the number of read capacity units consumed in reading the item.<br>A client request token is valid for 10 minutes after the first request that uses it is completed. After 10 minutes, any request with the same client token is treated as a new request. Do not resubmit the same request with the same client token for more than 10 minutes, or the result might not be idempotent.<br>If you submit a request with the same client token but a change in other parameters within the 10-minute idempotency window, DynamoDB returns an `IdempotentParameterMismatch` exception. |

Response (`TransactWriteItemsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | The capacity units consumed by the entire `TransactWriteItems` operation. The values of the list are ordered according to the ordering of the `TransactItems` request parameter.<br>If the table has vector indexes, each element also includes a `VectorIndexes` field with `VectorWriteRequestBytes` consumed for each affected vector index. |
| `ItemCollectionMetrics` | map<string, list<[ItemCollectionMetrics](shapes-1.md#itemcollectionmetrics)>> |  | A list of tables that were processed by `TransactWriteItems` and, for each table, information about any item collections that were affected by individual `UpdateItem`, `PutItem`, or `DeleteItem` operations. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionCanceledException`](shapes-2.md#transactioncanceledexception), [`TransactionInProgressException`](shapes-2.md#transactioninprogressexception)

### `UntagResource`

- Removes the association of tags from an Amazon DynamoDB resource. You can call `UntagResource` up to five times per second, per account.<br>- `UntagResource` is an asynchronous operation. If you issue a ListTagsOfResource request immediately after an `UntagResource` request, DynamoDB might return your previous tag set, if there was one, or an empty tag set. This is because `ListTagsOfResource` uses an eventually consistent query, and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then try the `ListTagsOfResource` request again.<br>- The application or removal of tags using `TagResource` and `UntagResource` APIs is eventually consistent. `ListTagsOfResource` API will only reflect the changes after a few seconds.<br>For an overview on tagging DynamoDB resources, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the Amazon DynamoDB Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UntagResource`
- CLI: `aws dynamodb untag-resource`
- boto3: `untag_resource` (client `dynamodb`)
- IAM actions: `dynamodb:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | The DynamoDB resource that the tags will be removed from. This value is an Amazon Resource Name (ARN). |
| `TagKeys` | list<string> | yes |  | A list of tag keys. Existing tags of the resource whose keys are members of this list will be removed from the DynamoDB resource. |

Response: none

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `UpdateContinuousBackups`

- `UpdateContinuousBackups` enables or disables point in time recovery for the specified table. A successful `UpdateContinuousBackups` call returns the current `ContinuousBackupsDescription`. Continuous backups are `ENABLED` on all tables at table creation. If point in time recovery is enabled, `PointInTimeRecoveryStatus` will be set to ENABLED.<br>Once continuous backups and point in time recovery are enabled, you can restore to any point in time within `EarliestRestorableDateTime` and `LatestRestorableDateTime`.<br>`LatestRestorableDateTime` is typically 5 minutes before the current time. You can restore your table to any point in time in the last 35 days. You can set the `RecoveryPeriodInDays` to any value between 1 and 35 days.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateContinuousBackups`
- CLI: `aws dynamodb update-continuous-backups`
- boto3: `update_continuous_backups` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateContinuousBackups`

Request (`UpdateContinuousBackupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `PointInTimeRecoverySpecification` | [PointInTimeRecoverySpecification](shapes-2.md#pointintimerecoveryspecification) | yes |  | Represents the settings used to enable point in time recovery. |

Response (`UpdateContinuousBackupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContinuousBackupsDescription` | [ContinuousBackupsDescription](shapes-1.md#continuousbackupsdescription) |  | Represents the continuous backups and point in time recovery settings on the table. |

Errors: [`ContinuousBackupsUnavailableException`](shapes-1.md#continuousbackupsunavailableexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `UpdateContributorInsights`

- Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateContributorInsights`
- CLI: `aws dynamodb update-contributor-insights`
- boto3: `update_contributor_insights` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateContributorInsights`

Request (`UpdateContributorInsightsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The global secondary index name, if applicable. |
| `ContributorInsightsAction` | [ContributorInsightsAction](shapes-1.md#contributorinsightsaction) | yes |  | Represents the contributor insights action. |
| `ContributorInsightsMode` | [ContributorInsightsMode](shapes-1.md#contributorinsightsmode) | no |  | Specifies whether to track all access and throttled events or throttled events only for the DynamoDB table or index. |

Response (`UpdateContributorInsightsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table. |
| `IndexName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index, if applicable. |
| `ContributorInsightsStatus` | [ContributorInsightsStatus](shapes-1.md#contributorinsightsstatus) |  | The status of contributor insights |
| `ContributorInsightsMode` | [ContributorInsightsMode](shapes-1.md#contributorinsightsmode) |  | The updated mode of CloudWatch Contributor Insights that determines whether to monitor all access and throttled events or to track throttled events exclusively. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `UpdateGlobalTable`

- Adds or removes replicas in the specified global table. The global table must already exist to be able to use this operation. Any replica to be added must be empty, have the same name as the global table, have the same key schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).<br>Note:<br>If you are using global tables [Version 2019.11.21](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) (Current) you can use [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html) instead.<br>Although you can use `UpdateGlobalTable` to add replicas and remove replicas in a single request, for simplicity we recommend that you issue separate requests for adding or removing replicas.<br>If global secondary indexes are specified, then the following conditions must also be met:<br>- The global secondary indexes must have the same name.<br>- The global secondary indexes must have the same hash key and sort key (if present).<br>- The global secondary indexes must have the same provisioned and maximum write capacity units.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateGlobalTable`
- CLI: `aws dynamodb update-global-table`
- boto3: `update_global_table` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateGlobalTable`

Request (`UpdateGlobalTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The global table name. |
| `ReplicaUpdates` | list<[ReplicaUpdate](shapes-2.md#replicaupdate)> | yes |  | A list of Regions that should be added or removed from the global table. |

Response (`UpdateGlobalTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTableDescription` | [GlobalTableDescription](shapes-1.md#globaltabledescription) |  | Contains the details of the global table. |

Errors: [`GlobalTableNotFoundException`](shapes-1.md#globaltablenotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ReplicaAlreadyExistsException`](shapes-2.md#replicaalreadyexistsexception), [`ReplicaNotFoundException`](shapes-2.md#replicanotfoundexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `UpdateGlobalTableSettings`

- Updates settings for a global table.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateGlobalTableSettings`
- CLI: `aws dynamodb update-global-table-settings`
- boto3: `update_global_table_settings` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateGlobalTableSettings`

Request (`UpdateGlobalTableSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global table |
| `GlobalTableBillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode of the global table. If `GlobalTableBillingMode` is not specified, the global table defaults to `PROVISIONED` capacity billing mode.<br>- `PROVISIONED` - We recommend using `PROVISIONED` for predictable workloads. `PROVISIONED` sets the billing mode to [Provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).<br>- `PAY_PER_REQUEST` - We recommend using `PAY_PER_REQUEST` for unpredictable workloads. `PAY_PER_REQUEST` sets the billing mode to [On-demand capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html). |
| `GlobalTableProvisionedWriteCapacityUnits` | long | no | range 1.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException.` |
| `GlobalTableProvisionedWriteCapacityAutoScalingSettingsUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  | Auto scaling settings for managing provisioned write capacity for the global table. |
| `GlobalTableGlobalSecondaryIndexSettingsUpdate` | list<[GlobalTableGlobalSecondaryIndexSettingsUpdate](shapes-1.md#globaltableglobalsecondaryindexsettingsupdate)> | no | length 1..20 | Represents the settings of a global secondary index for a global table that will be modified. |
| `ReplicaSettingsUpdate` | list<[ReplicaSettingsUpdate](shapes-2.md#replicasettingsupdate)> | no | length 1..50 | Represents the settings for a global table in a Region that will be modified. |

Response (`UpdateGlobalTableSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global table. |
| `ReplicaSettings` | list<[ReplicaSettingsDescription](shapes-2.md#replicasettingsdescription)> |  | The Region-specific settings for the global table. |

Errors: [`GlobalTableNotFoundException`](shapes-1.md#globaltablenotfoundexception), [`IndexNotFoundException`](shapes-1.md#indexnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ReplicaNotFoundException`](shapes-2.md#replicanotfoundexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `UpdateItem`

- Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain expected attribute values).<br>You can also return the item's attribute values in the same `UpdateItem` operation using the `ReturnValues` parameter.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateItem`
- CLI: `aws dynamodb update-item`
- boto3: `update_item` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateItem`

Request (`UpdateItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table containing the item to update. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | The primary key of the item to be updated. Each element consists of an attribute name and a value for that attribute.<br>For the primary key, you must provide all of the attributes. For example, with a simple primary key, you only need to provide a value for the partition key. For a composite primary key, you must provide values for both the partition key and the sort key. |
| `AttributeUpdates` | map<string, [AttributeValueUpdate](shapes-1.md#attributevalueupdate)> | no |  | This is a legacy parameter. Use `UpdateExpression` instead. For more information, see [AttributeUpdates](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.AttributeUpdates.html) in the Amazon DynamoDB Developer Guide. |
| `Expected` | map<string, [ExpectedAttributeValue](shapes-1.md#expectedattributevalue)> | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [Expected](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.Expected.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionalOperator` | [ConditionalOperator](shapes-1.md#conditionaloperator) | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [ConditionalOperator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ConditionalOperator.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValues` | [ReturnValue](shapes-2.md#returnvalue) | no |  | Use `ReturnValues` if you want to get the item attributes as they appear before or after they are successfully updated. For `UpdateItem`, the valid values are:<br>- `NONE` - If `ReturnValues` is not specified, or if its value is `NONE`, then nothing is returned. (This setting is the default for `ReturnValues`.)<br>- `ALL_OLD` - Returns all of the attributes of the item, as they appeared before the UpdateItem operation.<br>- `UPDATED_OLD` - Returns only the updated attributes, as they appeared before the UpdateItem operation.<br>- `ALL_NEW` - Returns all of the attributes of the item, as they appear after the UpdateItem operation.<br>- `UPDATED_NEW` - Returns only the updated attributes, as they appear after the UpdateItem operation.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed.<br>The values returned are strongly consistent. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ReturnItemCollectionMetrics` | [ReturnItemCollectionMetrics](shapes-2.md#returnitemcollectionmetrics) | no |  | Determines whether item collection metrics are returned. If set to `SIZE`, the response includes statistics about item collections, if any, that were modified during the operation are returned in the response. If set to `NONE` (the default), no statistics are returned. |
| `UpdateExpression` | string | no |  | An expression that defines one or more attributes to be updated, the action to be performed on them, and new values for them.<br>The following action values are available for `UpdateExpression`.<br>- `SET` - Adds one or more attributes and values to an item. If any of these attributes already exist, they are replaced by the new values. You can also use `SET` to add or subtract from an attribute that is of type Number. For example: `SET myNum = myNum + :val`<br>`SET` supports the following functions:<br>- `if_not_exists (path, operand)` - if the item does not contain an attribute at the specified path, then `if_not_exists` evaluates to operand; otherwise, it evaluates to path. You can use this function to avoid overwriting an attribute that may already be present in the item.<br>- `list_append (operand, operand)` - evaluates to a list with a new element added to it. You can append the new element to the start or the end of the list by reversing the order of the operands.<br>These function names are case-sensitive.<br>- `REMOVE` - Removes one or more attributes from an item.<br>- `ADD` - Adds the specified value to the item, if the attribute does not already exist. If the attribute does exist, then the behavior of `ADD` depends on the data type of the attribute:<br>- If the existing attribute is a number, and if `Value` is also a number, then `Value` is mathematically added to the existing attribute. If `Value` is a negative number, then it is subtracted from the existing attribute.<br>Note:<br>If you use `ADD` to increment or decrement a number value for an item that doesn't exist before the update, DynamoDB uses `0` as the initial value.<br>Similarly, if you use `ADD` for an existing item to increment or decrement an attribute value that doesn't exist before the update, DynamoDB uses `0` as the initial value. For example, suppose that the item you want to update doesn't have an attribute named `itemcount`, but you decide to `ADD` the number `3` to this attribute anyway. DynamoDB will create the `itemcount` attribute, set its initial value to `0`, and finally add `3` to it. The result will be a new `itemcount` attribute in the item, with a value of `3`.<br>- If the existing data type is a set and if `Value` is also a set, then `Value` is added to the existing set. For example, if the attribute value is the set `[1,2]`, and the `ADD` action specified `[3]`, then the final attribute value is `[1,2,3]`. An error occurs if an `ADD` action is specified for a set attribute and the attribute type specified does not match the existing set type.<br>Both sets must have the same primitive data type. For example, if the existing data type is a set of strings, the `Value` must also be a set of strings.<br>Important:<br>The `ADD` action only supports Number and set data types.<br>- `DELETE` - Deletes an element from a set.<br>If a set of values is specified, then those values are subtracted from the old set. For example, if the attribute value was the set `[a,b,c]` and the `DELETE` action specifies `[a,c]`, then the final attribute value is `[b]`. Specifying an empty set is an error.<br>Important:<br>The `DELETE` action only supports set data types.<br>You can have many actions in a single expression, such as the following: `SET a=:value1, b=:value2 DELETE :value3, :value4, :value5`<br>For more information on update expressions, see [Modifying Items and Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.Modifying.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional update to succeed.<br>An expression can contain any of the following:<br>- Functions: `attribute_exists \| attribute_not_exists \| attribute_type \| contains \| begins_with \| size`<br>These function names are case-sensitive.<br>- Comparison operators: `= \| <> \| < \| > \| <= \| >= \| BETWEEN \| IN`<br>- Logical operators: `AND \| OR \| NOT`<br>For more information about condition expressions, see [Specifying Conditions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide.) To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information about expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression.<br>Use the : (colon) character in an expression to dereference an attribute value. For example, suppose that you wanted to check whether the value of the `ProductStatus` attribute was one of the following:<br>`Available \| Backordered \| Discontinued`<br>You would first need to specify `ExpressionAttributeValues` as follows:<br>`{ ":avail":{"S":"Available"}, ":back":{"S":"Backordered"}, ":disc":{"S":"Discontinued"} }`<br>You could then use these values in an expression, such as this:<br>`ProductStatus IN (:avail, :back, :disc)`<br>For more information on expression attribute values, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for an `UpdateItem` operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

Response (`UpdateItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | A map of attribute values as they appear before or after the `UpdateItem` operation, as determined by the `ReturnValues` parameter.<br>The `Attributes` map is only present if the update was successful and `ReturnValues` was specified as something other than `NONE` in the request. Each element represents one attribute. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `UpdateItem` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Capacity unity consumption for write operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html#write-operation-consumption) in the Amazon DynamoDB Developer Guide.<br>If the table has vector indexes, the response includes a `VectorIndexes` field with `VectorWriteRequestBytes` consumed for each affected vector index. |
| `ItemCollectionMetrics` | [ItemCollectionMetrics](shapes-1.md#itemcollectionmetrics) |  | Information about item collections, if any, that were affected by the `UpdateItem` operation. `ItemCollectionMetrics` is only returned if the `ReturnItemCollectionMetrics` parameter was specified. If the table does not have any local secondary indexes, this information is not returned in the response.<br>Each `ItemCollectionMetrics` element consists of:<br>- `ItemCollectionKey` - The partition key value of the item collection. This is the same as the partition key value of the item itself.<br>- `SizeEstimateRangeGB` - An estimate of item collection size, in gigabytes. This value is a two-element array containing a lower bound and an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all attributes projected into all of the local secondary indexes on that table. Use this estimate to measure whether a local secondary index is approaching its size limit.<br>The estimate is subject to change over time; therefore, do not rely on the precision or accuracy of the estimate. |

Errors: [`ConditionalCheckFailedException`](shapes-1.md#conditionalcheckfailedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ItemCollectionSizeLimitExceededException`](shapes-1.md#itemcollectionsizelimitexceededexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`ReplicatedWriteConflictException`](shapes-2.md#replicatedwriteconflictexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionConflictException`](shapes-2.md#transactionconflictexception)

Example from the model (`smithy.api#examples` of `UpdateItem`, lines 26982-27026 of the model file, verbatim): To update an item in a table

```json
          {
            "title": "To update an item in a table",
            "documentation": "This example updates an item in the Music table. It adds a new attribute (Year) and modifies the AlbumTitle attribute.  All of the attributes in the item, as they appear after the update, are returned in the response.",
            "input": {
              "TableName": "Music",
              "Key": {
                "Artist": {
                  "S": "Acme Band"
                },
                "SongTitle": {
                  "S": "Happy Day"
                }
              },
              "UpdateExpression": "SET #Y = :y, #AT = :t",
              "ExpressionAttributeNames": {
                "#Y": "Year",
                "#AT": "AlbumTitle"
              },
              "ExpressionAttributeValues": {
                ":y": {
                  "N": "2015"
                },
                ":t": {
                  "S": "Louder Than Ever"
                }
              },
              "ReturnValues": "ALL_NEW"
            },
            "output": {
              "Attributes": {
                "AlbumTitle": {
                  "S": "Louder Than Ever"
                },
                "Artist": {
                  "S": "Acme Band"
                },
                "Year": {
                  "N": "2015"
                },
                "SongTitle": {
                  "S": "Happy Day"
                }
              }
            }
          }
```

### `UpdateKinesisStreamingDestination`

- The command to update the Kinesis stream destination.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateKinesisStreamingDestination`
- CLI: `aws dynamodb update-kinesis-streaming-destination`
- boto3: `update_kinesis_streaming_destination` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateKinesisStreamingDestination`

Request (`UpdateKinesisStreamingDestinationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The table name for the Kinesis streaming destination input. You can also provide the ARN of the table in this parameter. |
| `StreamArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) for the Kinesis stream input. |
| `UpdateKinesisStreamingConfiguration` | [UpdateKinesisStreamingConfiguration](shapes-2.md#updatekinesisstreamingconfiguration) | no |  | The command to update the Kinesis stream configuration. |

Response (`UpdateKinesisStreamingDestinationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The table name for the Kinesis streaming destination output. |
| `StreamArn` | string | length 37..1024 | The ARN for the Kinesis stream input. |
| `DestinationStatus` | [DestinationStatus](shapes-1.md#destinationstatus) |  | The status of the attempt to update the Kinesis streaming destination output. |
| `UpdateKinesisStreamingConfiguration` | [UpdateKinesisStreamingConfiguration](shapes-2.md#updatekinesisstreamingconfiguration) |  | The command to update the Kinesis streaming destination configuration. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `UpdateTable`

- Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global table replica settings for a given table.<br>You can only perform one of the following operations at once:<br>- Modify the provisioned throughput settings of the table.<br>- Remove a global secondary index from the table.<br>- Create a new global secondary index on the table. After the index begins backfilling, you can use `UpdateTable` to perform other operations.<br>- Enable or disable disassociation protection for the local global table replica.<br>- Disassociate the local global table replica and keep it as a standalone regional table. The `Disassociate` action must be the only replica update in the request. If the request includes any other update, `UpdateTable` fails with a `ValidationException` and the disassociation does not start.<br>`UpdateTable` is an asynchronous operation; while it's executing, the table status changes from `ACTIVE` to `UPDATING`. While it's `UPDATING`, you can't issue another `UpdateTable` request. Use `DescribeTable` to monitor the table's status.<br>To use this operation to disassociate a local replica, you must have the `dynamodb:UpdateTable` and `dynamodb:DisassociateTableReplica` IAM permissions on the local replica. Send disassociation and disassociation protection requests to the replica's Region using credentials for the account that owns the replica. For prerequisites and the procedure, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html) in the Amazon DynamoDB Developer Guide.<br>To confirm successful disassociation, call `DescribeTable` in the replica's Region and verify that `TableStatus` is `ACTIVE` and `Replicas` is absent or empty. If `TableStatus` returns to `ACTIVE` but the response still includes a `Replicas` list, the disassociation did not complete. Check `ReplicaStatus` for a replication-permission or encryption-access problem, resolve it, and retry.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateTable`
- CLI: `aws dynamodb update-table`
- boto3: `update_table` (client `dynamodb`)
- IAM actions: `dynamodb:BatchWriteItem`, `dynamodb:CreateGlobalTableWitness`, `dynamodb:CreateTable`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteGlobalTableWitness`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:ReplicateSettings`, `dynamodb:Scan`, `dynamodb:TagResource`, `dynamodb:UpdateItem`, `dynamodb:UpdateTable`, `dynamodb:WriteDataForReplication`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `dynamodb:DisassociateTableReplica`

Request (`UpdateTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeDefinitions` | list<[AttributeDefinition](shapes-1.md#attributedefinition)> | no |  | An array of attributes that describe the key schema for the table and indexes. If you are adding a new global secondary index to the table, `AttributeDefinitions` must include the key element(s) of the new index. |
| `TableName` | string | yes | length 1..1024 | The name of the table to be updated. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | Controls how you are charged for read and write throughput and how you manage capacity. When switching from pay-per-request to provisioned capacity, initial provisioned capacity values must be set. The initial provisioned capacity values are estimated based on the consumed read and write capacity of your table and global secondary indexes over the past 30 minutes.<br>- `PAY_PER_REQUEST` - We recommend using `PAY_PER_REQUEST` for most DynamoDB workloads. `PAY_PER_REQUEST` sets the billing mode to [On-demand capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html).<br>- `PROVISIONED` - We recommend using `PROVISIONED` for steady workloads with predictable growth where capacity requirements can be reliably forecasted. `PROVISIONED` sets the billing mode to [Provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html). |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | The new provisioned throughput settings for the specified table or index. |
| `GlobalSecondaryIndexUpdates` | list<[GlobalSecondaryIndexUpdate](shapes-1.md#globalsecondaryindexupdate)> | no |  | An array of one or more global secondary indexes for the table. For each index in the array, you can request one action:<br>- `Create` - add a new global secondary index to the table.<br>- `Update` - modify the provisioned throughput settings of an existing global secondary index.<br>- `Delete` - remove a global secondary index from the table.<br>You can create or delete only one global secondary index per `UpdateTable` operation.<br>For more information, see [Managing Global Secondary Indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.OnlineOps.html) in the Amazon DynamoDB Developer Guide. |
| `StreamSpecification` | [StreamSpecification](shapes-2.md#streamspecification) | no |  | Represents the DynamoDB Streams configuration for the table.<br>Note:<br>You receive a `ValidationException` if you try to enable a stream on a table that already has a stream, or if you try to disable a stream on a table that doesn't have a stream. |
| `SSESpecification` | [SSESpecification](shapes-2.md#ssespecification) | no |  | The new server-side encryption settings for the specified table. |
| `ReplicaUpdates` | list<[ReplicationGroupUpdate](shapes-2.md#replicationgroupupdate)> | no | length 1.. | A list of replica update actions (create, delete, update, or disassociate) for the table. |
| `TableClass` | [TableClass](shapes-2.md#tableclass) | no |  | The table class of the table to be updated. Valid values are `STANDARD` and `STANDARD_INFREQUENT_ACCESS`. |
| `DeletionProtectionEnabled` | boolean | no |  | Indicates whether deletion protection is to be enabled (true) or disabled (false) on the table. |
| `MultiRegionConsistency` | [MultiRegionConsistency](shapes-1.md#multiregionconsistency) | no |  | Specifies the consistency mode for a new global table. This parameter is only valid when you create a global table by specifying one or more [Create](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ReplicationGroupUpdate.html#DDB-Type-ReplicationGroupUpdate-Create) actions in the [ReplicaUpdates](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html#DDB-UpdateTable-request-ReplicaUpdates) action list.<br>You can specify one of the following consistency modes:<br>- `EVENTUAL`: Configures a new global table for multi-Region eventual consistency (MREC). This is the default consistency mode for global tables.<br>- `STRONG`: Configures a new global table for multi-Region strong consistency (MRSC).<br>If you don't specify this field, the global table consistency mode defaults to `EVENTUAL`. For more information about global tables consistency modes, see [Consistency modes](https://docs.aws.amazon.com/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes) in DynamoDB developer guide. |
| `GlobalTableWitnessUpdates` | list<[GlobalTableWitnessGroupUpdate](shapes-1.md#globaltablewitnessgroupupdate)> | no | length 1..1 | A list of witness updates for a MRSC global table. A witness provides a cost-effective alternative to a full replica in a MRSC global table by maintaining replicated change data written to global table replicas. You cannot perform read or write operations on a witness. For each witness, you can request one action:<br>- `Create` - add a new witness to the global table.<br>- `Delete` - remove a witness from the global table.<br>You can create or delete only one witness per `UpdateTable` operation.<br>For more information, see [Multi-Region strong consistency (MRSC)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes) in the Amazon DynamoDB Developer Guide |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | Updates the maximum number of read and write units for the specified table in on-demand capacity mode. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. |
| `WarmThroughput` | [WarmThroughput](shapes-2.md#warmthroughput) | no |  | Represents the warm throughput (in read units per second and write units per second) for updating a table. |
| `GlobalTableSettingsReplicationMode` | [GlobalTableSettingsReplicationMode](shapes-1.md#globaltablesettingsreplicationmode) | no |  | Controls the settings replication mode for a global table replica. This attribute can be defined using UpdateTable operation only on a regional table with values:<br>- `ENABLED`: Defines settings replication on a regional table to be used as a source table for creating Multi-Account Global Table.<br>- `DISABLED`: Remove settings replication on a regional table. Settings replication needs to be defined to ENABLED again in order to create a Multi-Account Global Table using this table. |
| `DisassociationProtectionEnabled` | boolean | no |  | Specifies whether disassociation protection is enabled (`true`) or disabled (`false`) for the local replica of a multi-Region eventual consistency (MREC) global table using Version 2019.11.21.<br>Disassociation protection is enabled by default. If you omit this parameter, the existing setting is unchanged. This setting is independent of `DeletionProtectionEnabled`.<br>You can't combine this change with any other change in the same `UpdateTable` request. |
| `VectorIndexUpdates` | list<[VectorIndexUpdate](shapes-2.md#vectorindexupdate)> | no |  | A list of vector indexes to be added to or removed from the table. You can add or remove one vector index for each `UpdateTable` operation.<br>To add a vector index, specify `IndexName`, `VectorAttribute`, `Dimensions`, `DistanceFunction`, and `Projection`. To remove a vector index, specify only the `IndexName`. |

Response (`UpdateTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableDescription` | [TableDescription](shapes-2.md#tabledescription) |  | Represents the properties of the table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateTable`, lines 27331-27376 of the model file, verbatim): To modify a table's provisioned throughput

```json
          {
            "title": "To modify a table's provisioned throughput",
            "documentation": "This example increases the provisioned read and write capacity on the Music table.",
            "input": {
              "ProvisionedThroughput": {
                "ReadCapacityUnits": 10,
                "WriteCapacityUnits": 10
              },
              "TableName": "MusicCollection"
            },
            "output": {
              "TableDescription": {
                "AttributeDefinitions": [
                  {
                    "AttributeName": "Artist",
                    "AttributeType": "S"
                  },
                  {
                    "AttributeName": "SongTitle",
                    "AttributeType": "S"
                  }
                ],
                "ProvisionedThroughput": {
                  "NumberOfDecreasesToday": 1,
                  "WriteCapacityUnits": 1,
                  "LastIncreaseDateTime": 1421874759.194,
                  "ReadCapacityUnits": 1
                },
                "TableSizeBytes": 0,
                "TableName": "MusicCollection",
                "TableStatus": "UPDATING",
                "KeySchema": [
                  {
                    "KeyType": "HASH",
                    "AttributeName": "Artist"
                  },
                  {
                    "KeyType": "RANGE",
                    "AttributeName": "SongTitle"
                  }
                ],
                "ItemCount": 0,
                "CreationDateTime": 1421866952.062
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateTable`, lines 27377-27399 of the model file, verbatim): To disable disassociation protection on a local replica

```json
          {
            "title": "To disable disassociation protection on a local replica",
            "documentation": "This example disables disassociation protection on the MusicCollection replica in us-west-2. You must send the request to us-west-2 using credentials for the account that owns the replica. Your table must be a global table that uses Version 2019.11.21 and multi-Region eventual consistency (MREC). You cannot combine this change with any other change in the same UpdateTable request. Before requesting disassociation, use DescribeTable to confirm that DisassociationProtectionEnabled is false and TableStatus is ACTIVE.",
            "input": {
              "TableName": "MusicCollection",
              "DisassociationProtectionEnabled": false
            },
            "output": {
              "TableDescription": {
                "TableName": "MusicCollection",
                "TableArn": "arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection",
                "TableStatus": "ACTIVE",
                "GlobalTableVersion": "2019.11.21",
                "DisassociationProtectionEnabled": false,
                "Replicas": [
                  {
                    "RegionName": "us-east-1",
                    "ReplicaStatus": "ACTIVE"
                  }
                ]
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateTable`, lines 27400-27429 of the model file, verbatim): To disassociate a local global table replica

```json
          {
            "title": "To disassociate a local global table replica",
            "documentation": "This example disassociates the MusicCollection replica in us-west-2. You must first disable protection in a separate UpdateTable request. You must send the request to us-west-2 using credentials for account 123456789012, the account that owns the replica. This request works for global tables that use Version 2019.11.21 and multi-Region eventual consistency (MREC). Replicas can belong to one account or multiple accounts. You must specify WAIT_FOR_REPLICATION. The response shows that DynamoDB accepted the asynchronous request. To confirm completion, use DescribeTable in us-west-2. Verify that TableStatus is ACTIVE and Replicas is absent or empty. ACTIVE alone does not confirm successful disassociation.",
            "input": {
              "TableName": "arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection",
              "ReplicaUpdates": [
                {
                  "Disassociate": {
                    "RegionName": "us-west-2",
                    "DisassociationMode": "WAIT_FOR_REPLICATION"
                  }
                }
              ]
            },
            "output": {
              "TableDescription": {
                "TableName": "MusicCollection",
                "TableArn": "arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection",
                "TableStatus": "UPDATING",
                "GlobalTableVersion": "2019.11.21",
                "DisassociationProtectionEnabled": false,
                "Replicas": [
                  {
                    "RegionName": "us-east-1",
                    "ReplicaStatus": "ACTIVE"
                  }
                ]
              }
            }
          }
```

### `UpdateTableReplicaAutoScaling`

- Updates auto scaling settings on your global tables at once.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateTableReplicaAutoScaling`
- CLI: `aws dynamodb update-table-replica-auto-scaling`
- boto3: `update_table_replica_auto_scaling` (client `dynamodb`)
- IAM actions: `dynamodb:UpdateTableReplicaAutoScaling`

Request (`UpdateTableReplicaAutoScalingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalSecondaryIndexUpdates` | list<[GlobalSecondaryIndexAutoScalingUpdate](shapes-1.md#globalsecondaryindexautoscalingupdate)> | no | length 1.. | Represents the auto scaling settings of the global secondary indexes of the replica to be updated. |
| `TableName` | string | yes | length 1..1024 | The name of the global table to be updated. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ProvisionedWriteCapacityAutoScalingUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  |  |
| `ReplicaUpdates` | list<[ReplicaAutoScalingUpdate](shapes-2.md#replicaautoscalingupdate)> | no | length 1.. | Represents the auto scaling settings of replicas of the table that will be modified. |

Response (`UpdateTableReplicaAutoScalingOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableAutoScalingDescription` | [TableAutoScalingDescription](shapes-2.md#tableautoscalingdescription) |  | Returns information about the auto scaling settings of a table with replicas. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `UpdateTimeToLive`

- The `UpdateTimeToLive` method enables or disables Time to Live (TTL) for the specified table. A successful `UpdateTimeToLive` call returns the current `TimeToLiveSpecification`. It can take up to one hour for the change to fully process. Any additional `UpdateTimeToLive` calls for the same table during this one hour duration result in a `ValidationException`.<br>TTL compares the current time in epoch time format to the time stored in the TTL attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is marked as expired and subsequently deleted.<br>Note:<br>The epoch time format is the number of seconds elapsed since 12:00:00 AM January 1, 1970 UTC.<br>DynamoDB deletes expired items on a best-effort basis to ensure availability of throughput for other data operations.<br>Important:<br>DynamoDB typically deletes expired items within two days of expiration. The exact duration within which an item gets deleted after expiration is specific to the nature of the workload. Items that have expired and not been deleted will still show up in reads, queries, and scans.<br>As items are deleted, they are removed from any local secondary index and global secondary index immediately in the same eventually consistent way as a standard delete operation.<br>For more information, see [Time To Live](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html) in the Amazon DynamoDB Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.UpdateTimeToLive`
- CLI: `aws dynamodb update-time-to-live`
- boto3: `update_time_to_live` (client `dynamodb`)
- IAM actions: `dynamodb:ReplicateSettings`, `dynamodb:UpdateTimeToLive`, `dynamodb:WriteDataForReplication`

Request (`UpdateTimeToLiveInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to be configured. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `TimeToLiveSpecification` | [TimeToLiveSpecification](shapes-2.md#timetolivespecification) | yes |  | Represents the settings used to enable or disable Time to Live for the specified table. |

Response (`UpdateTimeToLiveOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TimeToLiveSpecification` | [TimeToLiveSpecification](shapes-2.md#timetolivespecification) |  | Represents the output of an `UpdateTimeToLive` operation. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `RestoreTableToPointInTime`: `dynamodb:RestoreTableToPointInTime` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableToPointInTime.html) | `SearchVectors`: `dynamodb:SearchVectors` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_SearchVectors.html).
- Not added from the actions table of the Service Authorization Reference: the actions table links these actions to the operation's API Reference page, but they are not permissions for this API. `Scan`: `dax:Scan` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html) | `UpdateItem`: `dax:UpdateItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html). The Amazon DynamoDB Developer Guide (DAX access control) (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html, retrieved 2026-12-17) states "However, DAX and DynamoDB have separate access control mechanisms."; the `dax:` actions authorize requests to a DAX cluster made through the DAX client, not calls to the DynamoDB endpoint, and are listed with the DAX operations (`references/api/dax/` and `references/iam-actions/dax.md`).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dynamodb/2012-08-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
