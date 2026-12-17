---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json
---

# Amazon DynamoDB operations (dynamodb) (part 1/2)

## Signature / Usage

Operations of `dynamodb` (sdkId `DynamoDB`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchExecuteStatement`

- This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each read statement in a `BatchExecuteStatement` must specify an equality condition on all key attributes. This enforces that each `SELECT` statement in a batch returns at most a single item. For more information, see [Running batch operations with PartiQL for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html).<br>Note:<br>The entire batch must consist of either read statements or write statements, you cannot mix both in one batch.<br>Important:<br>A HTTP 200 response does not mean that all statements in the BatchExecuteStatement succeeded. Error details for individual statements can be found under the [Error](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchStatementResponse.html#DDB-Type-BatchStatementResponse-Error) field of the `BatchStatementResponse` for each statement.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.BatchExecuteStatement`
- CLI: `aws dynamodb batch-execute-statement`
- boto3: `batch_execute_statement` (client `dynamodb`)
- IAM actions: `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate`

Request (`BatchExecuteStatementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statements` | list<[BatchStatementRequest](shapes-1.md#batchstatementrequest)> | yes | length 1..25 | The list of PartiQL statements representing the batch to run. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |

Response (`BatchExecuteStatementOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Responses` | list<[BatchStatementResponse](shapes-1.md#batchstatementresponse)> |  | The response to each PartiQL statement in the batch. The values of the list are ordered according to the ordering of the request statements. |
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering of the statements. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `BatchGetItem`

- The `BatchGetItem` operation returns the attributes of one or more items from one or more tables. You identify requested items by primary key.<br>A single operation can retrieve up to 16 MB of data, which can contain as many as 100 items. `BatchGetItem` returns a partial result if the response size limit is exceeded, the table's provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure occurs. If a partial result is returned, the operation returns a value for `UnprocessedKeys`. You can use this value to retry the operation starting with the next item to get.<br>Important:<br>If you request more than 100 items, `BatchGetItem` returns a `ValidationException` with the message "Too many items requested for the BatchGetItem call."<br>For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate `UnprocessedKeys` value so you can get the next page of results. If desired, your application can include its own logic to assemble the pages of results into one dataset.<br>If none of the items can be processed due to insufficient provisioned throughput on all of the tables in the request, then `BatchGetItem` returns a `ProvisionedThroughputExceededException`. If at least one of the items is successfully processed, then `BatchGetItem` completes successfully, while returning the keys of the unread items in `UnprocessedKeys`.<br>Important:<br>If DynamoDB returns any unprocessed items, you should retry the batch operation on those items. However, we strongly recommend that you use an exponential backoff algorithm. If you retry the batch operation immediately, the underlying read or write requests can still fail due to throttling on the individual tables. If you delay the batch operation using exponential backoff, the individual requests in the batch are much more likely to succeed.<br>For more information, see [Batch Operations and Error Handling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ErrorHandling.html#BatchOperations) in the Amazon DynamoDB Developer Guide.<br>By default, `BatchGetItem` performs eventually consistent reads on every table in the request. If you want strongly consistent reads instead, you can set `ConsistentRead` to `true` for any or all tables.<br>In order to minimize response latency, `BatchGetItem` may retrieve items in parallel.<br>When designing your application, keep in mind that DynamoDB does not return items in any particular order. To help parse the response by item, include the primary key values for the items in your request in the `ProjectionExpression` parameter.<br>If a requested item does not exist, it is not returned in the result. Requests for nonexistent items consume the minimum read capacity units according to the type of read. For more information, see [Working with Tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#CapacityUnitCalculations) in the Amazon DynamoDB Developer Guide.<br>Note:<br>`BatchGetItem` will result in a `ValidationException` if the same key is specified multiple times.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.BatchGetItem`
- CLI: `aws dynamodb batch-get-item`
- boto3: `batch_get_item` (client `dynamodb`)
- IAM actions: `dynamodb:BatchGetItem`

Request (`BatchGetItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestItems` | map<string, [KeysAndAttributes](shapes-1.md#keysandattributes)> | yes | length 1..100 | A map of one or more table names or table ARNs and, for each table, a map that describes one or more items to retrieve from that table. Each table name or ARN can be used only once per `BatchGetItem` request.<br>Each element in the map of items to retrieve consists of the following:<br>- `ConsistentRead` - If `true`, a strongly consistent read is used; if `false` (the default), an eventually consistent read is used.<br>- `ExpressionAttributeNames` - One or more substitution tokens for attribute names in the `ProjectionExpression` parameter. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information about expression attribute names, see [Accessing Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide.<br>- `Keys` - An array of primary key attribute values that define specific items in the table. For each primary key, you must provide all of the key attributes. For example, with a simple primary key, you only need to provide the partition key value. For a composite key, you must provide both the partition key value and the sort key value.<br>- `ProjectionExpression` - A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars, sets, or elements of a JSON document. The attributes in the expression must be separated by commas.<br>If no attribute names are specified, then all attributes are returned. If any of the requested attributes are not found, they do not appear in the result.<br>For more information, see [Accessing Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide.<br>- `AttributesToGet` - This is a legacy parameter. Use `ProjectionExpression` instead. For more information, see [AttributesToGet](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.AttributesToGet.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |

Response (`BatchGetItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Responses` | map<string, list<map<string, [AttributeValue](shapes-1.md#attributevalue)>>> |  | A map of table name or table ARN to a list of items. Each object in `Responses` consists of a table name or ARN, along with a map of attribute data consisting of the data type and attribute value. |
| `UnprocessedKeys` | map<string, [KeysAndAttributes](shapes-1.md#keysandattributes)> | length 1..100 | A map of tables and their respective keys that were not processed with the current response. The `UnprocessedKeys` value is in the same form as `RequestItems`, so the value can be provided directly to a subsequent `BatchGetItem` operation. For more information, see `RequestItems` in the Request Parameters section.<br>Each element consists of:<br>- `Keys` - An array of primary key attribute values that define specific items in the table.<br>- `ProjectionExpression` - One or more attributes to be retrieved from the table or index. By default, all attributes are returned. If a requested attribute is not found, it does not appear in the result.<br>- `ConsistentRead` - The consistency of a read operation. If set to `true`, then a strongly consistent read is used; otherwise, an eventually consistent read is used.<br>If there are no unprocessed keys remaining, the response contains an empty `UnprocessedKeys` map. |
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | The read capacity units consumed by the entire `BatchGetItem` operation.<br>Each element consists of:<br>- `TableName` - The table that consumed the provisioned throughput.<br>- `CapacityUnits` - The total number of capacity units consumed. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `BatchGetItem`, lines 872-929 of the model file, verbatim): To retrieve multiple items from a table

```json
          {
            "title": "To retrieve multiple items from a table",
            "documentation": "This example reads multiple items from the Music table using a batch of three GetItem requests.  Only the AlbumTitle attribute is returned.",
            "input": {
              "RequestItems": {
                "Music": {
                  "Keys": [
                    {
                      "Artist": {
                        "S": "No One You Know"
                      },
                      "SongTitle": {
                        "S": "Call Me Today"
                      }
                    },
                    {
                      "Artist": {
                        "S": "Acme Band"
                      },
                      "SongTitle": {
                        "S": "Happy Day"
                      }
                    },
                    {
                      "Artist": {
                        "S": "No One You Know"
                      },
                      "SongTitle": {
                        "S": "Scared of My Shadow"
                      }
                    }
                  ],
                  "ProjectionExpression": "AlbumTitle"
                }
              }
            },
            "output": {
              "Responses": {
                "Music": [
                  {
                    "AlbumTitle": {
                      "S": "Somewhat Famous"
                    }
                  },
                  {
                    "AlbumTitle": {
                      "S": "Blue Sky Blues"
                    }
                  },
                  {
                    "AlbumTitle": {
                      "S": "Louder Than Ever"
                    }
                  }
                ]
              }
            }
          }
```

### `BatchWriteItem`

- The `BatchWriteItem` operation puts or deletes multiple items in one or more tables. A single call to `BatchWriteItem` can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete operations. While individual items can be up to 400 KB once stored, it's important to note that an item's representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more details on this distinction, see [Naming Rules and Data Types](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html).<br>Note:<br>`BatchWriteItem` cannot update items. If you perform a `BatchWriteItem` operation on an existing item, that item's values will be overwritten by the operation and it will appear like it was updated. To update items, we recommend you use the `UpdateItem` action.<br>The individual `PutItem` and `DeleteItem` operations specified in `BatchWriteItem` are atomic; however `BatchWriteItem` as a whole is not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal processing failure occurs, the failed operations are returned in the `UnprocessedItems` response parameter. You can investigate and optionally resend the requests. Typically, you would call `BatchWriteItem` in a loop. Each iteration would check for unprocessed items and submit a new `BatchWriteItem` request with those unprocessed items until all items have been processed.<br>If `BatchWriteItem` cannot process any items due to throttling (for example, insufficient provisioned throughput on the tables in the request, or partition-level or account-level limits), it returns a `ProvisionedThroughputExceededException` or a `ThrottlingException`. Both indicate that the request was throttled; check the `ThrottlingReason` field in the returned exception for details.<br>Important:<br>If DynamoDB returns any unprocessed items, you should retry the batch operation on those items. However, we strongly recommend that you use an exponential backoff algorithm. If you retry the batch operation immediately, the underlying read or write requests can still fail due to throttling on the individual tables. If you delay the batch operation using exponential backoff, the individual requests in the batch are much more likely to succeed.<br>For more information, see [Batch Operations and Error Handling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ErrorHandling.html#Programming.Errors.BatchOperations) in the Amazon DynamoDB Developer Guide.<br>With `BatchWriteItem`, you can efficiently write or delete large amounts of data, such as from Amazon EMR, or copy data from another database into DynamoDB. In order to improve performance with these large-scale operations, `BatchWriteItem` does not behave in the same way as individual `PutItem` and `DeleteItem` calls would. For example, you cannot specify conditions on individual put and delete requests, and `BatchWriteItem` does not return deleted items in the response.<br>If you use a programming language that supports concurrency, you can use threads to write items in parallel. Your application must include the necessary logic to manage the threads. With languages that don't support threading, you must update or delete the specified items one at a time. In both situations, `BatchWriteItem` performs the specified put and delete operations in parallel, giving you the power of the thread pool approach without having to introduce complexity into your application.<br>Parallel processing reduces latency, but each specified put and delete request consumes the same number of write capacity units whether it is processed in parallel or not. Delete operations on nonexistent items consume one write capacity unit.<br>If one or more of the following is true, DynamoDB rejects the entire batch write operation:<br>- One or more tables specified in the `BatchWriteItem` request does not exist.<br>- Primary key attributes specified on an item in the request do not match those in the corresponding table's primary key schema.<br>- You try to perform multiple operations on the same item in the same `BatchWriteItem` request. For example, you cannot put and delete the same item in the same `BatchWriteItem` request.<br>- Your request contains at least two items with identical hash and range keys (which essentially is two put operations).<br>- There are more than 25 requests in the batch.<br>- Any individual item in a batch exceeds 400 KB.<br>- The total request size exceeds 16 MB.<br>- Any individual items with keys exceeding the key length limits. For a partition key, the limit is 2048 bytes and for a sort key, the limit is 1024 bytes.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.BatchWriteItem`
- CLI: `aws dynamodb batch-write-item`
- boto3: `batch_write_item` (client `dynamodb`)
- IAM actions: `dynamodb:BatchWriteItem`

Request (`BatchWriteItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestItems` | map<string, list<[WriteRequest](shapes-2.md#writerequest)>> | yes | length 1..25 | A map of one or more table names or table ARNs and, for each table, a list of operations to be performed (`DeleteRequest` or `PutRequest`). Each element in the map consists of the following:<br>- `DeleteRequest` - Perform a `DeleteItem` operation on the specified item. The item to be deleted is identified by a `Key` subelement:<br>- `Key` - A map of primary key attribute values that uniquely identify the item. Each entry in this map consists of an attribute name and an attribute value. For each primary key, you must provide all of the key attributes. For example, with a simple primary key, you only need to provide a value for the partition key. For a composite primary key, you must provide values for both the partition key and the sort key.<br>- `PutRequest` - Perform a `PutItem` operation on the specified item. The item to be put is identified by an `Item` subelement:<br>- `Item` - A map of attributes and their values. Each entry in this map consists of an attribute name and an attribute value. Attribute values must not be null; string and binary type attributes must have lengths greater than zero; and set type attributes must not be empty. Requests that contain empty values are rejected with a `ValidationException` exception.<br>If you specify any attributes that are part of an index key, then the data types for those attributes must match those of the schema in the table's attribute definition. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ReturnItemCollectionMetrics` | [ReturnItemCollectionMetrics](shapes-2.md#returnitemcollectionmetrics) | no |  | Determines whether item collection metrics are returned. If set to `SIZE`, the response includes statistics about item collections, if any, that were modified during the operation are returned in the response. If set to `NONE` (the default), no statistics are returned. |

Response (`BatchWriteItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UnprocessedItems` | map<string, list<[WriteRequest](shapes-2.md#writerequest)>> | length 1..25 | A map of tables and requests against those tables that were not processed. The `UnprocessedItems` value is in the same form as `RequestItems`, so you can provide this value directly to a subsequent `BatchWriteItem` operation. For more information, see `RequestItems` in the Request Parameters section.<br>Each `UnprocessedItems` entry consists of a table name or table ARN and, for that table, a list of operations to perform (`DeleteRequest` or `PutRequest`).<br>- `DeleteRequest` - Perform a `DeleteItem` operation on the specified item. The item to be deleted is identified by a `Key` subelement:<br>- `Key` - A map of primary key attribute values that uniquely identify the item. Each entry in this map consists of an attribute name and an attribute value.<br>- `PutRequest` - Perform a `PutItem` operation on the specified item. The item to be put is identified by an `Item` subelement:<br>- `Item` - A map of attributes and their values. Each entry in this map consists of an attribute name and an attribute value. Attribute values must not be null; string and binary type attributes must have lengths greater than zero; and set type attributes must not be empty. Requests that contain empty values will be rejected with a `ValidationException` exception.<br>If you specify any attributes that are part of an index key, then the data types for those attributes must match those of the schema in the table's attribute definition.<br>If there are no unprocessed items remaining, the response contains an empty `UnprocessedItems` map. |
| `ItemCollectionMetrics` | map<string, list<[ItemCollectionMetrics](shapes-1.md#itemcollectionmetrics)>> |  | A list of tables that were processed by `BatchWriteItem` and, for each table, information about any item collections that were affected by individual `DeleteItem` or `PutItem` operations.<br>Each entry consists of the following subelements:<br>- `ItemCollectionKey` - The partition key value of the item collection. This is the same as the partition key value of the item.<br>- `SizeEstimateRangeGB` - An estimate of item collection size, expressed in GB. This is a two-element array containing a lower bound and an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all attributes projected into all of the local secondary indexes on the table. Use this estimate to measure whether a local secondary index is approaching its size limit.<br>The estimate is subject to change over time; therefore, do not rely on the precision or accuracy of the estimate. |
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | The capacity units consumed by the entire `BatchWriteItem` operation.<br>Each element consists of:<br>- `TableName` - The table that consumed the provisioned throughput.<br>- `CapacityUnits` - The total number of capacity units consumed.<br>If the table has vector indexes, each element also includes a `VectorIndexes` field with `VectorWriteRequestBytes` consumed for each affected vector index. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ItemCollectionSizeLimitExceededException`](shapes-1.md#itemcollectionsizelimitexceededexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`ReplicatedWriteConflictException`](shapes-2.md#replicatedwriteconflictexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `BatchWriteItem`, lines 1204-1259 of the model file, verbatim): To add multiple items to a table

```json
          {
            "title": "To add multiple items to a table",
            "documentation": "This example adds three new items to the Music table using a batch of three PutItem requests.",
            "input": {
              "RequestItems": {
                "Music": [
                  {
                    "PutRequest": {
                      "Item": {
                        "AlbumTitle": {
                          "S": "Somewhat Famous"
                        },
                        "SongTitle": {
                          "S": "Call Me Today"
                        },
                        "Artist": {
                          "S": "No One You Know"
                        }
                      }
                    }
                  },
                  {
                    "PutRequest": {
                      "Item": {
                        "AlbumTitle": {
                          "S": "Songs About Life"
                        },
                        "SongTitle": {
                          "S": "Happy Day"
                        },
                        "Artist": {
                          "S": "Acme Band"
                        }
                      }
                    }
                  },
                  {
                    "PutRequest": {
                      "Item": {
                        "AlbumTitle": {
                          "S": "Blue Sky Blues"
                        },
                        "SongTitle": {
                          "S": "Scared of My Shadow"
                        },
                        "Artist": {
                          "S": "No One You Know"
                        }
                      }
                    }
                  }
                ]
              }
            },
            "output": {}
          }
```

### `CancelBulkOperation`

- Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation has already written. Use `DescribeBulkOperation` to monitor the operation until it reaches a terminal status.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.CancelBulkOperation`
- CLI: `aws dynamodb cancel-bulk-operation`
- boto3: `cancel_bulk_operation` (client `dynamodb`)
- IAM actions: `dynamodb:CancelBulkOperation`

Request (`CancelBulkOperationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkOperationArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) of the bulk operation to cancel. |

Response (`CancelBulkOperationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BulkOperationArn` | string | length 37..1024 | The Amazon Resource Name (ARN) of the bulk operation for which DynamoDB accepted the cancellation request. |
| `BulkOperationStatus` | [BulkOperationStatus](shapes-1.md#bulkoperationstatus) |  | The status returned after DynamoDB accepts the cancellation request. This value is `CANCELLING`. Use `DescribeBulkOperation` to determine when the operation reaches `CANCELLED`. |

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `CreateBackup`

- Creates a backup for an existing table.<br>Each time you create an on-demand backup, the entire table data is backed up. There is no limit to the number of on-demand backups that can be taken.<br>When you create an on-demand backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all changes until the time of the request to the last full table snapshot. Backup requests are processed instantaneously and become available for restore within minutes.<br>You can call `CreateBackup` at a maximum rate of 50 times per second.<br>All backups in DynamoDB work without consuming any provisioned throughput on the table.<br>If you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency.<br>Along with data, the following are also included on the backups:<br>- Global secondary indexes (GSIs)<br>- Local secondary indexes (LSIs)<br>- Streams<br>- Provisioned read and write capacity
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.CreateBackup`
- CLI: `aws dynamodb create-backup`
- boto3: `create_backup` (client `dynamodb`)
- IAM actions: `dynamodb:CreateBackup`

Request (`CreateBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `BackupName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Specified name for the backup. |

Response (`CreateBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackupDetails` | [BackupDetails](shapes-1.md#backupdetails) |  | Contains the details of the backup created for the table. |

Errors: [`BackupInUseException`](shapes-1.md#backupinuseexception), [`ContinuousBackupsUnavailableException`](shapes-1.md#continuousbackupsunavailableexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TableInUseException`](shapes-2.md#tableinuseexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `CreateGlobalTable`

- Creates a global table from an existing table. A global table creates a replication relationship between two or more DynamoDB tables with the same table name in the provided Regions.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).<br>If you want to add a new replica table to a global table, each of the following conditions must be true:<br>- The table must have the same primary key as all of the other replicas.<br>- The table must have the same name as all of the other replicas.<br>- The table must have DynamoDB Streams enabled, with the stream containing both the new and the old images of the item.<br>- None of the replica tables in the global table can contain any data.<br>If global secondary indexes are specified, then the following conditions must also be met:<br>- The global secondary indexes must have the same name.<br>- The global secondary indexes must have the same hash key and sort key (if present).<br>If local secondary indexes are specified, then the following conditions must also be met:<br>- The local secondary indexes must have the same name.<br>- The local secondary indexes must have the same hash key and sort key (if present).<br>Important:<br>Write capacity settings should be set consistently across your replica tables and secondary indexes. DynamoDB strongly recommends enabling auto scaling to manage the write capacity settings for all of your global tables replicas and indexes.<br>If you prefer to manage write capacity settings manually, you should provision equal replicated write capacity units to your replica tables. You should also provision equal replicated write capacity units to matching secondary indexes across your global table.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.CreateGlobalTable`
- CLI: `aws dynamodb create-global-table`
- boto3: `create_global_table` (client `dynamodb`)
- IAM actions: `dynamodb:CreateGlobalTable`

Request (`CreateGlobalTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The global table name. |
| `ReplicationGroup` | list<[Replica](shapes-2.md#replica)> | yes |  | The Regions where the global table needs to be created. |

Response (`CreateGlobalTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTableDescription` | [GlobalTableDescription](shapes-1.md#globaltabledescription) |  | Contains the details of the global table. |

Errors: [`GlobalTableAlreadyExistsException`](shapes-1.md#globaltablealreadyexistsexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `CreateTable`

- The `CreateTable` operation adds a new table to your account. In an Amazon Web Services account, table names must be unique within each Region. That is, you can have two tables with same name if you create the tables in different Regions.<br>`CreateTable` is an asynchronous operation. Upon receiving a `CreateTable` request, DynamoDB immediately returns a response with a `TableStatus` of `CREATING`. After the table is created, DynamoDB sets the `TableStatus` to `ACTIVE`. You can perform read and write operations only on an `ACTIVE` table.<br>You can optionally define secondary indexes on the new table, as part of the `CreateTable` operation. If you want to create multiple tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary indexes can be in the `CREATING` state at any given time.<br>You can use the `DescribeTable` action to check the table status.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.CreateTable`
- CLI: `aws dynamodb create-table`
- boto3: `create_table` (client `dynamodb`)
- IAM actions: `dynamodb:AssociateTableReplica`, `dynamodb:BatchWriteItem`, `dynamodb:CreateTable`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:PutResourcePolicy`, `dynamodb:Query`, `dynamodb:Scan`, `dynamodb:TagResource`, `dynamodb:UpdateItem`

Request (`CreateTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeDefinitions` | list<[AttributeDefinition](shapes-1.md#attributedefinition)> | no |  | An array of attributes that describe the key schema for the table and indexes. |
| `TableName` | string | yes | length 1..1024 | The name of the table to create. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | Specifies the attributes that make up the primary key for a table or an index. The attributes in `KeySchema` must also be defined in the `AttributeDefinitions` array. For more information, see [Data Model](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DataModel.html) in the Amazon DynamoDB Developer Guide.<br>Each `KeySchemaElement` in the array is composed of:<br>- `AttributeName` - The name of this key attribute.<br>- `KeyType` - The role that the key attribute will assume:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from the DynamoDB usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value.<br>For a simple primary key (partition key), you must provide exactly one element with a `KeyType` of `HASH`.<br>For a composite primary key (partition key and sort key), you must provide exactly two elements, in this order: The first element must have a `KeyType` of `HASH`, and the second element must have a `KeyType` of `RANGE`.<br>For more information, see [Working with Tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#WorkingWithTables.primary.key) in the Amazon DynamoDB Developer Guide. |
| `LocalSecondaryIndexes` | list<[LocalSecondaryIndex](shapes-1.md#localsecondaryindex)> | no |  | One or more local secondary indexes (the maximum is 5) to be created on the table. Each index is scoped to a given partition key value. There is a 10 GB size limit per partition key value; otherwise, the size of a local secondary index is unconstrained.<br>Each local secondary index in the array includes the following:<br>- `IndexName` - The name of the local secondary index. Must be unique only for this table.<br>- `KeySchema` - Specifies the key schema for the local secondary index. The key schema must begin with the same partition key as the table.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. Each attribute specification is composed of:<br>- `ProjectionType` - One of the following:<br>- `KEYS_ONLY` - Only the index and primary keys are projected into the index.<br>- `INCLUDE` - Only the specified table attributes are projected into the index. The list of projected attributes is in `NonKeyAttributes`.<br>- `ALL` - All of the table attributes are projected into the index.<br>- `NonKeyAttributes` - A list of one or more non-key attribute names that are projected into the secondary index. The total count of attributes provided in `NonKeyAttributes`, summed across all of the secondary indexes, must not exceed 100. If you project the same attribute into two different indexes, this counts as two distinct attributes when determining the total. This limit only applies when you specify the ProjectionType of `INCLUDE`. You still can specify the ProjectionType of `ALL` to project all attributes from the source table, even if the table has more than 100 attributes. |
| `GlobalSecondaryIndexes` | list<[GlobalSecondaryIndex](shapes-1.md#globalsecondaryindex)> | no |  | One or more global secondary indexes (the maximum is 20) to be created on the table. Each global secondary index in the array includes the following:<br>- `IndexName` - The name of the global secondary index. Must be unique only for this table.<br>- `KeySchema` - Specifies the key schema for the global secondary index. Each global secondary index supports up to 4 partition keys and up to 4 sort keys.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. Each attribute specification is composed of:<br>- `ProjectionType` - One of the following:<br>- `KEYS_ONLY` - Only the index and primary keys are projected into the index.<br>- `INCLUDE` - Only the specified table attributes are projected into the index. The list of projected attributes is in `NonKeyAttributes`.<br>- `ALL` - All of the table attributes are projected into the index.<br>- `NonKeyAttributes` - A list of one or more non-key attribute names that are projected into the secondary index. The total count of attributes provided in `NonKeyAttributes`, summed across all of the secondary indexes, must not exceed 100. If you project the same attribute into two different indexes, this counts as two distinct attributes when determining the total. This limit only applies when you specify the ProjectionType of `INCLUDE`. You still can specify the ProjectionType of `ALL` to project all attributes from the source table, even if the table has more than 100 attributes.<br>- `ProvisionedThroughput` - The provisioned throughput settings for the global secondary index, consisting of read and write capacity units. |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | Controls how you are charged for read and write throughput and how you manage capacity. This setting can be changed later.<br>- `PAY_PER_REQUEST` - We recommend using `PAY_PER_REQUEST` for most DynamoDB workloads. `PAY_PER_REQUEST` sets the billing mode to [On-demand capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode.html).<br>- `PROVISIONED` - We recommend using `PROVISIONED` for steady workloads with predictable growth where capacity requirements can be reliably forecasted. `PROVISIONED` sets the billing mode to [Provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html). |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Represents the provisioned throughput settings for a specified table or index. The settings can be modified using the `UpdateTable` operation.<br>If you set BillingMode as `PROVISIONED`, you must specify this property. If you set BillingMode as `PAY_PER_REQUEST`, you cannot specify this property.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `StreamSpecification` | [StreamSpecification](shapes-2.md#streamspecification) | no |  | The settings for DynamoDB Streams on the table. These settings consist of:<br>- `StreamEnabled` - Indicates whether DynamoDB Streams is to be enabled (true) or disabled (false).<br>- `StreamViewType` - When an item in the table is modified, `StreamViewType` determines what information is written to the table's stream. Valid values for `StreamViewType` are:<br>- `KEYS_ONLY` - Only the key attributes of the modified item are written to the stream.<br>- `NEW_IMAGE` - The entire item, as it appears after it was modified, is written to the stream.<br>- `OLD_IMAGE` - The entire item, as it appeared before it was modified, is written to the stream.<br>- `NEW_AND_OLD_IMAGES` - Both the new and the old item images of the item are written to the stream. |
| `SSESpecification` | [SSESpecification](shapes-2.md#ssespecification) | no |  | Represents the settings used to enable server-side encryption. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of key-value pairs to label the table. For more information, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html). |
| `TableClass` | [TableClass](shapes-2.md#tableclass) | no |  | The table class of the new table. Valid values are `STANDARD` and `STANDARD_INFREQUENT_ACCESS`. |
| `DeletionProtectionEnabled` | boolean | no |  | Indicates whether deletion protection is to be enabled (true) or disabled (false) on the table. |
| `WarmThroughput` | [WarmThroughput](shapes-2.md#warmthroughput) | no |  | Represents the warm throughput (in read units per second and write units per second) for creating a table. |
| `ResourcePolicy` | string | no |  | An Amazon Web Services resource-based policy document in JSON format that will be attached to the table.<br>When you attach a resource-based policy while creating a table, the policy application is strongly consistent.<br>The maximum size supported for a resource-based policy document is 20 KB. DynamoDB counts whitespaces when calculating the size of a policy against this limit. For a full list of all considerations that apply for resource-based policies, see [Resource-based policy considerations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-considerations.html).<br>Note:<br>You need to specify the `CreateTable` and `PutResourcePolicy` IAM actions for authorizing a user to create a table with a resource-based policy. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | Sets the maximum number of read and write units for the specified table in on-demand capacity mode. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. |
| `GlobalTableSourceArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the source table used for the creation of a multi-account global table. |
| `GlobalTableSettingsReplicationMode` | [GlobalTableSettingsReplicationMode](shapes-1.md#globaltablesettingsreplicationmode) | no |  | Controls the settings synchronization mode for the global table. For multi-account global tables, this parameter is required and the only supported value is ENABLED. For same-account global tables, this parameter is set to ENABLED_WITH_OVERRIDES. |
| `VectorIndexes` | list<[VectorIndex](shapes-2.md#vectorindex)> | no |  | One or more vector indexes to be created on the table. Each vector index enables similarity search on a vector attribute. Each element in the list consists of:<br>- `IndexName` - The name of the vector index. Must be unique within the table.<br>- `VectorAttribute` - The attribute that contains vector embeddings. If multiple vector indexes reference the same attribute, they must all use the same number of dimensions.<br>- `Dimensions` - The number of dimensions in each vector.<br>- `DistanceFunction` - The distance function used to calculate similarity. Valid values: `COSINE`, `EUCLIDEAN`, `DOT_PRODUCT`.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the vector index. The total number of projected non-key attributes is shared across the vector attribute (counts as 1) and `INLINE_FILTER` search schema elements (each counts as 1). `HASH` search schema elements do not count toward this limit.<br>- `SearchSchema` - (Optional) Defines the partition key (`HASH`) and inline filter (`INLINE_FILTER`) attributes for the vector index. |

Response (`CreateTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableDescription` | [TableDescription](shapes-2.md#tabledescription) |  | Represents the properties of the table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `DeleteBackup`

- Deletes an existing backup of a table.<br>You can call `DeleteBackup` at a maximum rate of 10 times per second.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DeleteBackup`
- CLI: `aws dynamodb delete-backup`
- boto3: `delete_backup` (client `dynamodb`)
- IAM actions: `dynamodb:DeleteBackup`

Request (`DeleteBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupArn` | string | yes | length 37..1024 | The ARN associated with the backup. |

Response (`DeleteBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackupDescription` | [BackupDescription](shapes-1.md#backupdescription) |  | Contains the description of the backup created for the table. |

Errors: [`BackupInUseException`](shapes-1.md#backupinuseexception), [`BackupNotFoundException`](shapes-1.md#backupnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteItem`

- Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes the item if it exists, or if it has an expected attribute value.<br>In addition to deleting an item, you can also return the item's attribute values in the same operation, using the `ReturnValues` parameter.<br>Unless you specify conditions, the `DeleteItem` is an idempotent operation; running it multiple times on the same item or attribute does not result in an error response.<br>Conditional deletes are useful for deleting items only if specific conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not deleted.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DeleteItem`
- CLI: `aws dynamodb delete-item`
- boto3: `delete_item` (client `dynamodb`)
- IAM actions: `dynamodb:DeleteItem`, `dynamodb:WriteDataForReplication`

Request (`DeleteItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table from which to delete the item. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute names to `AttributeValue` objects, representing the primary key of the item to delete.<br>For the primary key, you must provide all of the key attributes. For example, with a simple primary key, you only need to provide a value for the partition key. For a composite primary key, you must provide values for both the partition key and the sort key. |
| `Expected` | map<string, [ExpectedAttributeValue](shapes-1.md#expectedattributevalue)> | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [Expected](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.Expected.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionalOperator` | [ConditionalOperator](shapes-1.md#conditionaloperator) | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [ConditionalOperator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ConditionalOperator.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValues` | [ReturnValue](shapes-2.md#returnvalue) | no |  | Use `ReturnValues` if you want to get the item attributes as they appeared before they were deleted. For `DeleteItem`, the valid values are:<br>- `NONE` - If `ReturnValues` is not specified, or if its value is `NONE`, then nothing is returned. (This setting is the default for `ReturnValues`.)<br>- `ALL_OLD` - The content of the old item is returned.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed.<br>Note:<br>The `ReturnValues` parameter is used by several DynamoDB operations; however, `DeleteItem` does not recognize any values other than `NONE` or `ALL_OLD`. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ReturnItemCollectionMetrics` | [ReturnItemCollectionMetrics](shapes-2.md#returnitemcollectionmetrics) | no |  | Determines whether item collection metrics are returned. If set to `SIZE`, the response includes statistics about item collections, if any, that were modified during the operation are returned in the response. If set to `NONE` (the default), no statistics are returned. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional `DeleteItem` to succeed.<br>An expression can contain any of the following:<br>- Functions: `attribute_exists \| attribute_not_exists \| attribute_type \| contains \| begins_with \| size`<br>These function names are case-sensitive.<br>- Comparison operators: `= \| <> \| < \| > \| <= \| >= \| BETWEEN \| IN`<br>- Logical operators: `AND \| OR \| NOT`<br>For more information about condition expressions, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression.<br>Use the : (colon) character in an expression to dereference an attribute value. For example, suppose that you wanted to check whether the value of the ProductStatus attribute was one of the following:<br>`Available \| Backordered \| Discontinued`<br>You would first need to specify `ExpressionAttributeValues` as follows:<br>`{ ":avail":{"S":"Available"}, ":back":{"S":"Backordered"}, ":disc":{"S":"Discontinued"} }`<br>You could then use these values in an expression, such as this:<br>`ProductStatus IN (:avail, :back, :disc)`<br>For more information on expression attribute values, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for a `DeleteItem` operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

Response (`DeleteItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | A map of attribute names to `AttributeValue` objects, representing the item as it appeared before the `DeleteItem` operation. This map appears in the response only if `ReturnValues` was specified as `ALL_OLD` in the request. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `DeleteItem` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) in the Amazon DynamoDB Developer Guide.<br>If the table has vector indexes, the response includes a `VectorIndexes` field with `VectorWriteRequestBytes` consumed for each affected vector index. |
| `ItemCollectionMetrics` | [ItemCollectionMetrics](shapes-1.md#itemcollectionmetrics) |  | Information about item collections, if any, that were affected by the `DeleteItem` operation. `ItemCollectionMetrics` is only returned if the `ReturnItemCollectionMetrics` parameter was specified. If the table does not have any local secondary indexes, this information is not returned in the response.<br>Each `ItemCollectionMetrics` element consists of:<br>- `ItemCollectionKey` - The partition key value of the item collection. This is the same as the partition key value of the item itself.<br>- `SizeEstimateRangeGB` - An estimate of item collection size, in gigabytes. This value is a two-element array containing a lower bound and an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all attributes projected into all of the local secondary indexes on that table. Use this estimate to measure whether a local secondary index is approaching its size limit.<br>The estimate is subject to change over time; therefore, do not rely on the precision or accuracy of the estimate. |

Errors: [`ConditionalCheckFailedException`](shapes-1.md#conditionalcheckfailedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ItemCollectionSizeLimitExceededException`](shapes-1.md#itemcollectionsizelimitexceededexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`ReplicatedWriteConflictException`](shapes-2.md#replicatedwriteconflictexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionConflictException`](shapes-2.md#transactionconflictexception)

Example from the model (`smithy.api#examples` of `DeleteItem`, lines 3083-3103 of the model file, verbatim): To delete an item

```json
          {
            "title": "To delete an item",
            "documentation": "This example deletes an item from the Music table.",
            "input": {
              "TableName": "Music",
              "Key": {
                "Artist": {
                  "S": "No One You Know"
                },
                "SongTitle": {
                  "S": "Scared of My Shadow"
                }
              }
            },
            "output": {
              "ConsumedCapacity": {
                "CapacityUnits": 1,
                "TableName": "Music"
              }
            }
          }
```

### `DeleteResourcePolicy`

- Deletes the resource-based policy attached to the resource, which can be a table or stream.<br>`DeleteResourcePolicy` is an idempotent operation; running it multiple times on the same resource doesn't result in an error response, unless you specify an `ExpectedRevisionId`, which will then return a `PolicyNotFoundException`.<br>Important:<br>To make sure that you don't inadvertently lock yourself out of your own resources, the root principal in your Amazon Web Services account can perform `DeleteResourcePolicy` requests, even if your resource-based policy explicitly denies the root principal's access.<br>Note:<br>`DeleteResourcePolicy` is an asynchronous operation. If you issue a `GetResourcePolicy` request immediately after running the `DeleteResourcePolicy` request, DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been deleted yet. Wait for a few seconds, and then try the `GetResourcePolicy` request again.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DeleteResourcePolicy`
- CLI: `aws dynamodb delete-resource-policy`
- boto3: `delete_resource_policy` (client `dynamodb`)
- IAM actions: `dynamodb:DeleteResourcePolicy`

Request (`DeleteResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | The Amazon Resource Name (ARN) of the DynamoDB resource from which the policy will be removed. The resources you can specify include tables and streams. If you remove the policy of a table, it will also remove the permissions for the table's indexes defined in that policy document. This is because index permissions are defined in the table's policy. |
| `ExpectedRevisionId` | string | no | length 1..255 | A string value that you can use to conditionally delete your policy. When you provide an expected revision ID, if the revision ID of the existing policy on the resource doesn't match or if there's no policy attached to the resource, the request will fail and return a `PolicyNotFoundException`. |

Response (`DeleteResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RevisionId` | string | length 1..255 | A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to always use string comparison logic.<br>This value will be empty if you make a request against a resource without a policy. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PolicyNotFoundException`](shapes-2.md#policynotfoundexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DeleteTable`

- The `DeleteTable` operation deletes a table and all of its items. After a `DeleteTable` request, the specified table is in the `DELETING` state until DynamoDB completes the deletion. If the table is in the `ACTIVE` state, you can delete it. If a table is in `CREATING` or `UPDATING` states, then DynamoDB returns a `ResourceInUseException`. If the specified table does not exist, DynamoDB returns a `ResourceNotFoundException`. If table is already in the `DELETING` state, no error is returned.<br>Note:<br>DynamoDB might continue to accept data read and write operations, such as `GetItem` and `PutItem`, on a table in the `DELETING` state until the table deletion is complete. For the full list of table states, see [TableStatus](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TableDescription.html#DDB-Type-TableDescription-TableStatus).<br>When you delete a table, any indexes on that table are also deleted.<br>If you have DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the `DISABLED` state, and the stream is automatically deleted after 24 hours.<br>Use the `DescribeTable` action to check the status of the table.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DeleteTable`
- CLI: `aws dynamodb delete-table`
- boto3: `delete_table` (client `dynamodb`)
- IAM actions: `dynamodb:DeleteTable`

Request (`DeleteTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to delete. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DeleteTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableDescription` | [TableDescription](shapes-2.md#tabledescription) |  | Represents the properties of a table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteTable`, lines 3360-3379 of the model file, verbatim): To delete a table

```json
          {
            "title": "To delete a table",
            "documentation": "This example deletes the Music table.",
            "input": {
              "TableName": "Music"
            },
            "output": {
              "TableDescription": {
                "TableStatus": "DELETING",
                "TableSizeBytes": 0,
                "ItemCount": 0,
                "TableName": "Music",
                "ProvisionedThroughput": {
                  "NumberOfDecreasesToday": 1,
                  "WriteCapacityUnits": 5,
                  "ReadCapacityUnits": 5
                }
              }
            }
          }
```

### `DescribeBackup`

- Describes an existing backup of a table.<br>You can call `DescribeBackup` at a maximum rate of 10 times per second.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeBackup`
- CLI: `aws dynamodb describe-backup`
- boto3: `describe_backup` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeBackup`

Request (`DescribeBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) associated with the backup. |

Response (`DescribeBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackupDescription` | [BackupDescription](shapes-1.md#backupdescription) |  | Contains the description of the backup created for the table. |

Errors: [`BackupNotFoundException`](shapes-1.md#backupnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `DescribeBulkOperation`

- Describes the specified bulk operation.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeBulkOperation`
- CLI: `aws dynamodb describe-bulk-operation`
- boto3: `describe_bulk_operation` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeBulkOperation`

Request (`DescribeBulkOperationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkOperationArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) of the bulk operation to describe. |

Response (`DescribeBulkOperationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BulkOperationDescription` | [BulkOperationDescription](shapes-1.md#bulkoperationdescription) |  | Contains detailed information about the bulk operation. |

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DescribeContinuousBackups`

- Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups are `ENABLED` on all tables at table creation. If point in time recovery is enabled, `PointInTimeRecoveryStatus` will be set to ENABLED.<br>After continuous backups and point in time recovery are enabled, you can restore to any point in time within `EarliestRestorableDateTime` and `LatestRestorableDateTime`.<br>`LatestRestorableDateTime` is typically 5 minutes before the current time. You can restore your table to any point in time in the last 35 days. You can set the recovery period to any value between 1 and 35 days.<br>You can call `DescribeContinuousBackups` at a maximum rate of 10 times per second.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeContinuousBackups`
- CLI: `aws dynamodb describe-continuous-backups`
- boto3: `describe_continuous_backups` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeContinuousBackups`

Request (`DescribeContinuousBackupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | Name of the table for which the customer wants to check the continuous backups and point in time recovery settings.<br>You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DescribeContinuousBackupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContinuousBackupsDescription` | [ContinuousBackupsDescription](shapes-1.md#continuousbackupsdescription) |  | Represents the continuous backups and point in time recovery settings on the table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `DescribeContributorInsights`

- Returns information about contributor insights for a given table or global secondary index.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeContributorInsights`
- CLI: `aws dynamodb describe-contributor-insights`
- boto3: `describe_contributor_insights` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeContributorInsights`

Request (`DescribeContributorInsightsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index to describe, if applicable. |

Response (`DescribeContributorInsightsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table being described. |
| `IndexName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index being described. |
| `ContributorInsightsRuleList` | list<string> |  | List of names of the associated contributor insights rules. |
| `ContributorInsightsStatus` | [ContributorInsightsStatus](shapes-1.md#contributorinsightsstatus) |  | Current status of contributor insights. |
| `LastUpdateDateTime` | timestamp |  | Timestamp of the last time the status was changed. |
| `FailureException` | [FailureException](shapes-1.md#failureexception) |  | Returns information about the last failure that was encountered.<br>The most common exceptions for a FAILED status are:<br>- LimitExceededException - Per-account Amazon CloudWatch Contributor Insights rule limit reached. Please disable Contributor Insights for other tables/indexes OR disable Contributor Insights rules before retrying.<br>- AccessDeniedException - Amazon CloudWatch Contributor Insights rules cannot be modified due to insufficient permissions.<br>- AccessDeniedException - Failed to create service-linked role for Contributor Insights due to insufficient permissions.<br>- InternalServerError - Failed to create Amazon CloudWatch Contributor Insights rules. Please retry request. |
| `ContributorInsightsMode` | [ContributorInsightsMode](shapes-1.md#contributorinsightsmode) |  | The mode of CloudWatch Contributor Insights for DynamoDB that determines which events are emitted. Can be set to track all access and throttled events or throttled events only. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DescribeEndpoints`

- Returns the regional endpoint information. For more information on policy permissions, please see [Internetwork traffic privacy](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/inter-network-traffic-privacy.html#inter-network-traffic-DescribeEndpoints).
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeEndpoints`
- CLI: `aws dynamodb describe-endpoints`
- boto3: `describe_endpoints` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeEndpoints`

Request (`DescribeEndpointsRequest`):

(no members)

Response (`DescribeEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | List of endpoints. |

### `DescribeExport`

- Describes an existing table export.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeExport`
- CLI: `aws dynamodb describe-export`
- boto3: `describe_export` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeExport`

Request (`DescribeExportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) associated with the export. |

Response (`DescribeExportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportDescription` | [ExportDescription](shapes-1.md#exportdescription) |  | Represents the properties of the export. |

Errors: [`ExportNotFoundException`](shapes-1.md#exportnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DescribeGlobalTable`

- Returns information about the specified global table.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeGlobalTable`
- CLI: `aws dynamodb describe-global-table`
- boto3: `describe_global_table` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeGlobalTable`

Request (`DescribeGlobalTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global table. |

Response (`DescribeGlobalTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTableDescription` | [GlobalTableDescription](shapes-1.md#globaltabledescription) |  | Contains the details of the global table. |

Errors: [`GlobalTableNotFoundException`](shapes-1.md#globaltablenotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `DescribeGlobalTableSettings`

- Describes Region-specific settings for a global table.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeGlobalTableSettings`
- CLI: `aws dynamodb describe-global-table-settings`
- boto3: `describe_global_table_settings` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeGlobalTableSettings`

Request (`DescribeGlobalTableSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global table to describe. |

Response (`DescribeGlobalTableSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global table. |
| `ReplicaSettings` | list<[ReplicaSettingsDescription](shapes-2.md#replicasettingsdescription)> |  | The Region-specific settings for the global table. |

Errors: [`GlobalTableNotFoundException`](shapes-1.md#globaltablenotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `DescribeImport`

- Represents the properties of the import.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeImport`
- CLI: `aws dynamodb describe-import`
- boto3: `describe_import` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeImport`

Request (`DescribeImportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) associated with the table you're importing to. |

Response (`DescribeImportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportTableDescription` | [ImportTableDescription](shapes-1.md#importtabledescription) |  | Represents the properties of the table created for the import, and parameters of the import. The import parameters include import status, how many items were processed, and how many errors were encountered. |

Errors: [`ImportNotFoundException`](shapes-1.md#importnotfoundexception)

### `DescribeKinesisStreamingDestination`

- Returns information about the status of Kinesis streaming.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeKinesisStreamingDestination`
- CLI: `aws dynamodb describe-kinesis-streaming-destination`
- boto3: `describe_kinesis_streaming_destination` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeKinesisStreamingDestination`

Request (`DescribeKinesisStreamingDestinationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table being described. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DescribeKinesisStreamingDestinationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table being described. |
| `KinesisDataStreamDestinations` | list<[KinesisDataStreamDestination](shapes-1.md#kinesisdatastreamdestination)> |  | The list of replica structures for the table being described. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DescribeLimits`

- Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for the Region as a whole and for any one DynamoDB table that you create there.<br>When you establish an Amazon Web Services account, the account has initial quotas on the maximum read capacity units and write capacity units that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas that apply when you create a table there. For more information, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) page in the Amazon DynamoDB Developer Guide.<br>Although you can increase these quotas by filing a case at [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home#/), obtaining the increase is not instantaneous. The `DescribeLimits` action lets you write code to compare the capacity you are currently using to those quotas imposed by your account so that you have enough time to apply for an increase before you hit a quota.<br>For example, you could use one of the Amazon Web Services SDKs to do the following:<br>- Call `DescribeLimits` for a particular Region to obtain your current account quotas on provisioned capacity there.<br>- Create a variable to hold the aggregate read capacity units provisioned for all your tables in that Region, and one to hold the aggregate write capacity units. Zero them both.<br>- Call `ListTables` to obtain a list of all your DynamoDB tables.<br>- For each table name listed by `ListTables`, do the following:<br>- Call `DescribeTable` with the table name.<br>- Use the data returned by `DescribeTable` to add the read capacity units and write capacity units provisioned for the table itself to your variables.<br>- If the table has one or more global secondary indexes (GSIs), loop over these GSIs and add their provisioned capacity values to your variables as well.<br>- Report the account quotas for that Region returned by `DescribeLimits`, along with the total current provisioned capacity levels you have calculated.<br>This will let you see whether you are getting close to your account-level quotas.<br>The per-table quotas apply only when you are creating a new table. They restrict the sum of the provisioned capacity of the new table itself and all its global secondary indexes.<br>For existing tables and their GSIs, DynamoDB doesn't let you increase provisioned capacity extremely rapidly, but the only quota that applies is that the aggregate provisioned capacity over all your tables and GSIs cannot exceed either of the per-account quotas.<br>Note:<br>`DescribeLimits` should only be called periodically. You can expect throttling errors if you call it more than once in a minute.<br>The `DescribeLimits` Request element has no content.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeLimits`
- CLI: `aws dynamodb describe-limits`
- boto3: `describe_limits` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeLimits`

Request (`DescribeLimitsInput`):

(no members)

Response (`DescribeLimitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountMaxReadCapacityUnits` | long | range 1.. | The maximum total read capacity units that your account allows you to provision across all of your tables in this Region. |
| `AccountMaxWriteCapacityUnits` | long | range 1.. | The maximum total write capacity units that your account allows you to provision across all of your tables in this Region. |
| `TableMaxReadCapacityUnits` | long | range 1.. | The maximum read capacity units that your account allows you to provision for a new table that you are creating in this Region, including the read capacity units provisioned for its global secondary indexes (GSIs). |
| `TableMaxWriteCapacityUnits` | long | range 1.. | The maximum write capacity units that your account allows you to provision for a new table that you are creating in this Region, including the write capacity units provisioned for its global secondary indexes (GSIs). |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

Example from the model (`smithy.api#examples` of `DescribeLimits`, lines 4214-4223 of the model file, verbatim): To determine capacity limits per table and account, in the current AWS region

```json
          {
            "title": "To determine capacity limits per table and account, in the current AWS region",
            "documentation": "The following example returns the maximum read and write capacity units per table, and for the AWS account, in the current AWS region.",
            "output": {
              "TableMaxWriteCapacityUnits": 10000,
              "TableMaxReadCapacityUnits": 10000,
              "AccountMaxReadCapacityUnits": 20000,
              "AccountMaxWriteCapacityUnits": 20000
            }
          }
```

### `DescribeTable`

- Returns information about the table, including the current status of the table, when it was created, the primary key schema, and any indexes on the table.<br>Note:<br>If you issue a `DescribeTable` request immediately after a `CreateTable` request, DynamoDB might return a `ResourceNotFoundException`. This is because `DescribeTable` uses an eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a few seconds, and then try the `DescribeTable` request again.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeTable`
- CLI: `aws dynamodb describe-table`
- boto3: `describe_table` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeTable`, `dynamodb:ReadDataForReplication`, `dynamodb:ReplicateSettings`

Request (`DescribeTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to describe. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DescribeTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Table` | [TableDescription](shapes-2.md#tabledescription) |  | The properties of the table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DescribeTableReplicaAutoScaling`

- Describes auto scaling settings across replicas of the global table at once.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeTableReplicaAutoScaling`
- CLI: `aws dynamodb describe-table-replica-auto-scaling`
- boto3: `describe_table_replica_auto_scaling` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeTableReplicaAutoScaling`

Request (`DescribeTableReplicaAutoScalingInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DescribeTableReplicaAutoScalingOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableAutoScalingDescription` | [TableAutoScalingDescription](shapes-2.md#tableautoscalingdescription) |  | Represents the auto scaling properties of the table. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DescribeTimeToLive`

- Gives a description of the Time to Live (TTL) status on the specified table.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DescribeTimeToLive`
- CLI: `aws dynamodb describe-time-to-live`
- boto3: `describe_time_to_live` (client `dynamodb`)
- IAM actions: `dynamodb:DescribeTimeToLive`, `dynamodb:ReadDataForReplication`

Request (`DescribeTimeToLiveInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to be described. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |

Response (`DescribeTimeToLiveOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TimeToLiveDescription` | [TimeToLiveDescription](shapes-2.md#timetolivedescription) |  |  |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DisableKinesisStreamingDestination`

- Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of the resources.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.DisableKinesisStreamingDestination`
- CLI: `aws dynamodb disable-kinesis-streaming-destination`
- boto3: `disable_kinesis_streaming_destination` (client `dynamodb`)
- IAM actions: `dynamodb:DisableKinesisStreamingDestination`

Request (`KinesisStreamingDestinationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the DynamoDB table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `StreamArn` | string | yes | length 37..1024 | The ARN for a Kinesis data stream. |
| `EnableKinesisStreamingConfiguration` | [EnableKinesisStreamingConfiguration](shapes-1.md#enablekinesisstreamingconfiguration) | no |  | The source for the Kinesis streaming information that is being enabled. |

Response (`KinesisStreamingDestinationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table being modified. |
| `StreamArn` | string | length 37..1024 | The ARN for the specific Kinesis data stream. |
| `DestinationStatus` | [DestinationStatus](shapes-1.md#destinationstatus) |  | The current status of the replication. |
| `EnableKinesisStreamingConfiguration` | [EnableKinesisStreamingConfiguration](shapes-1.md#enablekinesisstreamingconfiguration) |  | The destination for the Kinesis streaming information that is being enabled. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `EnableKinesisStreamingDestination`

- Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check if streaming to the Kinesis data stream is ACTIVE.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.EnableKinesisStreamingDestination`
- CLI: `aws dynamodb enable-kinesis-streaming-destination`
- boto3: `enable_kinesis_streaming_destination` (client `dynamodb`)
- IAM actions: `dynamodb:EnableKinesisStreamingDestination`

Request (`KinesisStreamingDestinationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the DynamoDB table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `StreamArn` | string | yes | length 37..1024 | The ARN for a Kinesis data stream. |
| `EnableKinesisStreamingConfiguration` | [EnableKinesisStreamingConfiguration](shapes-1.md#enablekinesisstreamingconfiguration) | no |  | The source for the Kinesis streaming information that is being enabled. |

Response (`KinesisStreamingDestinationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table being modified. |
| `StreamArn` | string | length 37..1024 | The ARN for the specific Kinesis data stream. |
| `DestinationStatus` | [DestinationStatus](shapes-1.md#destinationstatus) |  | The current status of the replication. |
| `EnableKinesisStreamingConfiguration` | [EnableKinesisStreamingConfiguration](shapes-1.md#enablekinesisstreamingconfiguration) |  | The destination for the Kinesis streaming information that is being enabled. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ExecuteStatement`

- This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL.<br>For PartiQL reads (`SELECT` statement), if the total number of processed items exceeds the maximum dataset size limit of 1 MB, the read stops and results are returned to the user as a `LastEvaluatedKey` value to continue the read in a subsequent operation. If the filter criteria in `WHERE` clause does not match any data, the read will return an empty result set.<br>A single `SELECT` statement response can return up to the maximum number of items (if using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using `WHERE` clause). If `LastEvaluatedKey` is present in the response, you need to paginate the result set. If `NextToken` is present, you need to paginate the result set and include `NextToken`.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ExecuteStatement`
- CLI: `aws dynamodb execute-statement`
- boto3: `execute_statement` (client `dynamodb`)
- IAM actions: `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate`

Request (`ExecuteStatementInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statement` | string | yes | length 1..8192 | The PartiQL statement representing the operation to run. |
| `Parameters` | list<[AttributeValue](shapes-1.md#attributevalue)> | no | length 1.. | The parameters for the PartiQL statement, if any. |
| `ConsistentRead` | boolean | no |  | The consistency of a read operation. If set to `true`, then a strongly consistent read is used; otherwise, an eventually consistent read is used. |
| `NextToken` | string | no | length 1..32768 | Set this value to get remaining results, if `NextToken` was returned in the statement response. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `Limit` | integer | no | range 1.. | The maximum number of items to evaluate (not necessarily the number of matching items). If DynamoDB processes the number of items up to the limit while processing the results, it stops the operation and returns the matching values up to that point, along with a key in `LastEvaluatedKey` to apply in a subsequent operation so you can pick up where you left off. Also, if the processed dataset size exceeds 1 MB before DynamoDB reaches this limit, it stops the operation and returns the matching values up to the limit, and a key in `LastEvaluatedKey` to apply in a subsequent operation to continue the operation. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for an `ExecuteStatement` operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

Response (`ExecuteStatementOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<map<string, [AttributeValue](shapes-1.md#attributevalue)>> |  | If a read operation was used, this property will contain the result of the read operation; a map of attribute names and their values. For the write operations this value will be empty. |
| `NextToken` | string | length 1..32768 | If the response of a read request exceeds the response payload limit DynamoDB will set this value in the response. If set, you can use that this value in the subsequent request to get the remaining results. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  |  |
| `LastEvaluatedKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | The primary key of the item where the operation stopped, inclusive of the previous result set. Use this value to start a new operation, excluding this value in the new request. If `LastEvaluatedKey` is empty, then the "last page" of results has been processed and there is no more data to be retrieved. If `LastEvaluatedKey` is not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you have reached the end of the result set is when `LastEvaluatedKey` is empty. |

Errors: [`ConditionalCheckFailedException`](shapes-1.md#conditionalcheckfailedexception), [`DuplicateItemException`](shapes-1.md#duplicateitemexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ItemCollectionSizeLimitExceededException`](shapes-1.md#itemcollectionsizelimitexceededexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionConflictException`](shapes-2.md#transactionconflictexception)

### `ExecuteTransaction`

- This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL.<br>Note:<br>The entire transaction must consist of either read statements or write statements, you cannot mix both in one transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes of the item in a similar manner to `ConditionCheck` in the [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html#transaction-apis-txwriteitems) API.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ExecuteTransaction`
- CLI: `aws dynamodb execute-transaction`
- boto3: `execute_transaction` (client `dynamodb`)
- IAM actions: `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate`

Request (`ExecuteTransactionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransactStatements` | list<[ParameterizedStatement](shapes-2.md#parameterizedstatement)> | yes | length 1..100 | The list of PartiQL statements representing the transaction to run. |
| `ClientRequestToken` | string | no | length 1..36 | Set this value to get remaining results, if `NextToken` was returned in the statement response. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  | Determines the level of detail about either provisioned or on-demand throughput consumption that is returned in the response. For more information, see [TransactGetItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactGetItems.html) and [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html). |

Response (`ExecuteTransactionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Responses` | list<[ItemResponse](shapes-1.md#itemresponse)> | length 1..100 | The response to a PartiQL transaction. |
| `ConsumedCapacity` | list<[ConsumedCapacity](shapes-1.md#consumedcapacity)> |  | The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering of the statements. |

Errors: [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionCanceledException`](shapes-2.md#transactioncanceledexception), [`TransactionInProgressException`](shapes-2.md#transactioninprogressexception)

### `ExportTableToPointInTime`

- Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export data from any time within the point in time recovery window.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ExportTableToPointInTime`
- CLI: `aws dynamodb export-table-to-point-in-time`
- boto3: `export_table_to_point_in_time` (client `dynamodb`)
- IAM actions: `dynamodb:ExportTableToPointInTime`

Request (`ExportTableToPointInTimeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableArn` | string | yes | length 1..1024 | The Amazon Resource Name (ARN) associated with the table to export. |
| `ExportTime` | timestamp | no |  | Time in the past from which to export table data, counted in seconds from the start of the Unix epoch. The table export will be a snapshot of the table's state at this point in time. |
| `ClientToken` | string | no | pattern `^[^\$]+$` | Providing a `ClientToken` makes the call to `ExportTableToPointInTimeInput` idempotent, meaning that multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it is completed. After 8 hours, any request with the same client token is treated as a new request. Do not resubmit the same request with the same client token for more than 8 hours, or the result might not be idempotent.<br>If you submit a request with the same client token but a change in other parameters within the 8-hour idempotency window, DynamoDB returns an `ExportConflictException`. |
| `S3Bucket` | string | yes | length 0..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the Amazon S3 bucket to export the snapshot to. |
| `S3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the bucket the export will be stored in.<br>Note:<br>S3BucketOwner is a required parameter when exporting to a S3 bucket in another account. |
| `S3Prefix` | string | no | length 0..1024 | The Amazon S3 bucket prefix to use as the file name and path of the exported snapshot. |
| `S3SseAlgorithm` | [S3SseAlgorithm](shapes-2.md#s3ssealgorithm) | no |  | Type of encryption used on the bucket where export data will be stored. Valid values for `S3SseAlgorithm` are:<br>- `AES256` - server-side encryption with Amazon S3 managed keys<br>- `KMS` - server-side encryption with KMS managed keys |
| `S3SseKmsKeyId` | string | no | length 1..2048 | The ID of the KMS managed key used to encrypt the S3 bucket where export data will be stored (if applicable). |
| `ExportFormat` | [ExportFormat](shapes-1.md#exportformat) | no |  | The format for the exported data. Valid values for `ExportFormat` are `DYNAMODB_JSON` or `ION`. |
| `ExportType` | [ExportType](shapes-1.md#exporttype) | no |  | Choice of whether to execute as a full export or incremental export. Valid values are FULL_EXPORT or INCREMENTAL_EXPORT. The default value is FULL_EXPORT. If INCREMENTAL_EXPORT is provided, the IncrementalExportSpecification must also be used. |
| `IncrementalExportSpecification` | [IncrementalExportSpecification](shapes-1.md#incrementalexportspecification) | no |  | Optional object containing the parameters specific to an incremental export. |
| `FilterSpecification` | [FilterSpecification](shapes-1.md#filterspecification) | no |  | The criteria used to filter which items are included in the point-in-time export. When you specify this parameter, only items that match the key conditions and filter expressions are exported. |

Response (`ExportTableToPointInTimeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportDescription` | [ExportDescription](shapes-1.md#exportdescription) |  | Contains a description of the table export. |

Errors: [`ExportConflictException`](shapes-1.md#exportconflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidExportTimeException`](shapes-1.md#invalidexporttimeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PointInTimeRecoveryUnavailableException`](shapes-2.md#pointintimerecoveryunavailableexception), [`TableNotFoundException`](shapes-2.md#tablenotfoundexception)

### `GetItem`

- The `GetItem` operation returns a set of attributes for the item with the given primary key. If there is no matching item, `GetItem` does not return any data and there will be no `Item` element in the response.<br>`GetItem` provides an eventually consistent read by default. If your application requires a strongly consistent read, set `ConsistentRead` to `true`. Although a strongly consistent read might take more time than an eventually consistent read, it always returns the last updated value.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.GetItem`
- CLI: `aws dynamodb get-item`
- boto3: `get_item` (client `dynamodb`)
- IAM actions: `dynamodb:GetItem`, `dynamodb:ReadDataForReplication`

Request (`GetItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table containing the requested item. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute names to `AttributeValue` objects, representing the primary key of the item to retrieve.<br>For the primary key, you must provide all of the attributes. For example, with a simple primary key, you only need to provide a value for the partition key. For a composite primary key, you must provide values for both the partition key and the sort key. |
| `AttributesToGet` | list<string> | no | length 1.. | This is a legacy parameter. Use `ProjectionExpression` instead. For more information, see [AttributesToGet](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.AttributesToGet.html) in the Amazon DynamoDB Developer Guide. |
| `ConsistentRead` | boolean | no |  | Determines the read consistency model: If set to `true`, then the operation uses strongly consistent reads; otherwise, the operation uses eventually consistent reads. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars, sets, or elements of a JSON document. The attributes in the expression must be separated by commas.<br>If no attribute names are specified, then all attributes are returned. If any of the requested attributes are not found, they do not appear in the result.<br>For more information, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |

Response (`GetItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | A map of attribute names to `AttributeValue` objects, as specified by `ProjectionExpression`. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `GetItem` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Capacity unit consumption for read operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html#read-operation-consumption) in the Amazon DynamoDB Developer Guide. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `GetItem`, lines 19656-19683 of the model file, verbatim): To read an item from a table

```json
          {
            "title": "To read an item from a table",
            "documentation": "This example retrieves an item from the Music table. The table has a partition key and a sort key (Artist and SongTitle), so you must specify both of these attributes.",
            "input": {
              "TableName": "Music",
              "Key": {
                "Artist": {
                  "S": "Acme Band"
                },
                "SongTitle": {
                  "S": "Happy Day"
                }
              }
            },
            "output": {
              "Item": {
                "AlbumTitle": {
                  "S": "Songs About Life"
                },
                "SongTitle": {
                  "S": "Happy Day"
                },
                "Artist": {
                  "S": "Acme Band"
                }
              }
            }
          }
```

### `GetResourcePolicy`

- Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON format.<br>`GetResourcePolicy` follows an [eventually consistent](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html) model. The following list describes the outcomes when you issue the `GetResourcePolicy` request immediately after issuing another request:<br>- If you issue a `GetResourcePolicy` request immediately after a `PutResourcePolicy` request, DynamoDB might return a `PolicyNotFoundException`.<br>- If you issue a `GetResourcePolicy`request immediately after a `DeleteResourcePolicy` request, DynamoDB might return the policy that was present before the deletion request.<br>- If you issue a `GetResourcePolicy` request immediately after a `CreateTable` request, which includes a resource-based policy, DynamoDB might return a `ResourceNotFoundException` or a `PolicyNotFoundException`.<br>Because `GetResourcePolicy` uses an eventually consistent query, the metadata for your policy or table might not be available at that moment. Wait for a few seconds, and then retry the `GetResourcePolicy` request.<br>After a `GetResourcePolicy` request returns a policy created using the `PutResourcePolicy` request, the policy will be applied in the authorization of requests to the resource. Because this process is eventually consistent, it will take some time to apply the policy to all requests to a resource. Policies that you attach while creating a table using the `CreateTable` request will always be applied to all requests for that table.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.GetResourcePolicy`
- CLI: `aws dynamodb get-resource-policy`
- boto3: `get_resource_policy` (client `dynamodb`)
- IAM actions: `dynamodb:GetResourcePolicy`

Request (`GetResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | The Amazon Resource Name (ARN) of the DynamoDB resource to which the policy is attached. The resources you can specify include tables and streams. |

Response (`GetResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string |  | The resource-based policy document attached to the resource, which can be a table or stream, in JSON format. |
| `RevisionId` | string | length 1..255 | A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to always use string comparison logic. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`PolicyNotFoundException`](shapes-2.md#policynotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ImportTable`

- Imports table data from an S3 bucket.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ImportTable`
- CLI: `aws dynamodb import-table`
- boto3: `import_table` (client `dynamodb`)
- IAM actions: `dynamodb:ImportTable`

Request (`ImportTableInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | pattern `^[^\$]+$` | Providing a `ClientToken` makes the call to `ImportTableInput` idempotent, meaning that multiple identical calls have the same effect as one single call.<br>A client token is valid for 8 hours after the first request that uses it is completed. After 8 hours, any request with the same client token is treated as a new request. Do not resubmit the same request with the same client token for more than 8 hours, or the result might not be idempotent.<br>If you submit a request with the same client token but a change in other parameters within the 8-hour idempotency window, DynamoDB returns an `IdempotentParameterMismatch` exception. |
| `S3BucketSource` | [S3BucketSource](shapes-2.md#s3bucketsource) | yes |  | The S3 bucket that provides the source for the import. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | yes |  | The format of the source data. Valid values for `ImportFormat` are `CSV`, `DYNAMODB_JSON` or `ION`. |
| `InputFormatOptions` | [InputFormatOptions](shapes-1.md#inputformatoptions) | no |  | Additional properties that specify how the input is formatted, |
| `InputCompressionType` | [InputCompressionType](shapes-1.md#inputcompressiontype) | no |  | Type of compression to be used on the input coming from the imported table. |
| `TableCreationParameters` | [TableCreationParameters](shapes-2.md#tablecreationparameters) | yes |  | Parameters for the table to import the data into. |

Response (`ImportTableOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportTableDescription` | [ImportTableDescription](shapes-1.md#importtabledescription) |  | Represents the properties of the table created for the import, and parameters of the import. The import parameters include import status, how many items were processed, and how many errors were encountered. |

Errors: [`ImportConflictException`](shapes-1.md#importconflictexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception)

### `ListBackups`

- List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon Web Services Backup. To list these backups for a given table, specify `TableName`. `ListBackups` returns a paginated list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to be returned in a page.<br>In the request, start time is inclusive, but end time is exclusive. Note that these boundaries are for the time at which the original backup was requested.<br>You can call `ListBackups` a maximum of five times per second.<br>If you want to retrieve the complete list of backups made with Amazon Web Services Backup, use the [Amazon Web Services Backup list API.](https://docs.aws.amazon.com/aws-backup/latest/devguide/API_ListBackupJobs.html)
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListBackups`
- CLI: `aws dynamodb list-backups`
- boto3: `list_backups` (client `dynamodb`)
- IAM actions: `dynamodb:ListBackups`

Request (`ListBackupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..1024 | Lists the backups from the table specified in `TableName`. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `Limit` | integer | no | range 1..100 | Maximum number of backups to return at once. |
| `TimeRangeLowerBound` | timestamp | no |  | Only backups created after this time are listed. `TimeRangeLowerBound` is inclusive. |
| `TimeRangeUpperBound` | timestamp | no |  | Only backups created before this time are listed. `TimeRangeUpperBound` is exclusive. |
| `ExclusiveStartBackupArn` | string | no | length 37..1024 | `LastEvaluatedBackupArn` is the Amazon Resource Name (ARN) of the backup last evaluated when the current page of results was returned, inclusive of the current page of results. This value may be specified as the `ExclusiveStartBackupArn` of a new `ListBackups` operation in order to fetch the next page of results. |
| `BackupType` | [BackupTypeFilter](shapes-1.md#backuptypefilter) | no |  | The backups from the table specified by `BackupType` are listed.<br>Where `BackupType` can be:<br>- `USER` - On-demand backup created by you. (The default setting if no other backup types are specified.)<br>- `SYSTEM` - On-demand backup automatically created by DynamoDB.<br>- `ALL` - All types of on-demand backups (USER and SYSTEM). |

Response (`ListBackupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BackupSummaries` | list<[BackupSummary](shapes-1.md#backupsummary)> |  | List of `BackupSummary` objects. |
| `LastEvaluatedBackupArn` | string | length 37..1024 | The ARN of the backup last evaluated when the current page of results was returned, inclusive of the current page of results. This value may be specified as the `ExclusiveStartBackupArn` of a new `ListBackups` operation in order to fetch the next page of results.<br>If `LastEvaluatedBackupArn` is empty, then the last page of results has been processed and there are no more results to be retrieved.<br>If `LastEvaluatedBackupArn` is not empty, this may or may not indicate that there is more data to be returned. All results are guaranteed to have been returned if and only if no value for `LastEvaluatedBackupArn` is returned. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `ListBulkOperations`

- Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListBulkOperations`
- CLI: `aws dynamodb list-bulk-operations`
- boto3: `list_bulk_operations` (client `dynamodb`)
- IAM actions: `dynamodb:ListBulkOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BulkOperationsSummaryList`, pageSize `MaxResults`

Request (`ListBulkOperationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..25 | The maximum number of bulk operation summaries to return in one page. If you don't specify a value, DynamoDB uses 10. |
| `NextToken` | string | no | length 1..1024; pattern `^([0-9a-f]{16})+$` | An optional string that, if supplied, must be copied from the output of a previous call to `ListBulkOperations`. When provided in this manner, the API fetches the next page of results. |

Response (`ListBulkOperationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BulkOperationsSummaryList` | list<[BulkOperationSummary](shapes-1.md#bulkoperationsummary)> |  | A list of bulk operation summaries for the current Amazon Web Services account and Amazon Web Services Region. |
| `NextToken` | string | length 1..1024; pattern `^([0-9a-f]{16})+$` | If this value is returned, there are additional results to be displayed. To retrieve them, call `ListBulkOperations` again, with `NextToken` set to this value. |

Errors: [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `ListContributorInsights`

- Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListContributorInsights`
- CLI: `aws dynamodb list-contributor-insights`
- boto3: `list_contributor_insights` (client `dynamodb`)
- IAM actions: `dynamodb:ListContributorInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListContributorInsightsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..1024 | The name of the table. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `NextToken` | string | no |  | A token to for the desired page, if there is one. |
| `MaxResults` | integer | no | range ..100; model default `0` | Maximum number of results to return per page. |

Response (`ListContributorInsightsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContributorInsightsSummaries` | list<[ContributorInsightsSummary](shapes-1.md#contributorinsightssummary)> |  | A list of ContributorInsightsSummary. |
| `NextToken` | string |  | A token to go to the next page if there is one. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `ListExports`

- Lists completed exports within the past 90 days, in reverse alphanumeric order of `ExportArn`.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListExports`
- CLI: `aws dynamodb list-exports`
- boto3: `list_exports` (client `dynamodb`)
- IAM actions: `dynamodb:ListExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListExportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) associated with the exported table. |
| `MaxResults` | integer | no | range 1..25 | Maximum number of results to return per page. |
| `NextToken` | string | no |  | An optional string that, if supplied, must be copied from the output of a previous call to `ListExports`. When provided in this manner, the API fetches the next page of results. |

Response (`ListExportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportSummaries` | list<[ExportSummary](shapes-1.md#exportsummary)> |  | A list of `ExportSummary` objects. |
| `NextToken` | string |  | If this value is returned, there are additional results to be displayed. To retrieve them, call `ListExports` again, with `NextToken` set to this value. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListGlobalTables`

- Lists all global tables that have a replica in the specified Region.<br>Important:<br>This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy).<br>To determine which version you're using, see [Determining the global table version you are using](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables.DetermineVersion.html). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [Upgrading global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_upgrade.html).
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListGlobalTables`
- CLI: `aws dynamodb list-global-tables`
- boto3: `list_global_tables` (client `dynamodb`)
- IAM actions: `dynamodb:ListGlobalTables`

Request (`ListGlobalTablesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExclusiveStartGlobalTableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The first global table name that this operation will evaluate. |
| `Limit` | integer | no | range 1.. | The maximum number of table names to return, if the parameter is not specified DynamoDB defaults to 100.<br>If the number of global tables DynamoDB finds reaches this limit, it stops the operation and returns the table names collected up to that point, with a table name in the `LastEvaluatedGlobalTableName` to apply in a subsequent operation to the `ExclusiveStartGlobalTableName` parameter. |
| `RegionName` | string | no |  | Lists the global tables in a specific Region. |

Response (`ListGlobalTablesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GlobalTables` | list<[GlobalTable](shapes-1.md#globaltable)> |  | List of global table names. |
| `LastEvaluatedGlobalTableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Last evaluated global table name. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

### `ListImports`

- Lists completed imports within the past 90 days.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListImports`
- CLI: `aws dynamodb list-imports`
- boto3: `list_imports` (client `dynamodb`)
- IAM actions: `dynamodb:ListImports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`

Request (`ListImportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) associated with the table that was imported to. |
| `PageSize` | integer | no | range 1..25 | The number of `ImportSummary`objects returned in a single page. |
| `NextToken` | string | no | length 112..1024; pattern `^([0-9a-f]{16})+$` | An optional string that, if supplied, must be copied from the output of a previous call to `ListImports`. When provided in this manner, the API fetches the next page of results. |

Response (`ListImportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportSummaryList` | list<[ImportSummary](shapes-1.md#importsummary)> |  | A list of `ImportSummary` objects. |
| `NextToken` | string | length 112..1024; pattern `^([0-9a-f]{16})+$` | If this value is returned, there are additional results to be displayed. To retrieve them, call `ListImports` again, with `NextToken` set to this value. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTables`

- Returns an array of table names associated with the current account and endpoint. The output from `ListTables` is paginated, with each page returning a maximum of 100 table names.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListTables`
- CLI: `aws dynamodb list-tables`
- boto3: `list_tables` (client `dynamodb`)
- IAM actions: `dynamodb:ListTables`
- Paginated: inputToken `ExclusiveStartTableName`, outputToken `LastEvaluatedTableName`, items `TableNames`, pageSize `Limit`

Request (`ListTablesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExclusiveStartTableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The first table name that this operation will evaluate. Use the value that was returned for `LastEvaluatedTableName` in a previous operation, so that you can obtain the next page of results. |
| `Limit` | integer | no | range 1..100 | A maximum number of table names to return. If this parameter is not specified, the limit is 100. |

Response (`ListTablesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableNames` | list<string> |  | The names of the tables associated with the current account at the current endpoint. The maximum size of this array is 100.<br>If `LastEvaluatedTableName` also appears in the output, you can use this value as the `ExclusiveStartTableName` parameter in a subsequent `ListTables` request and obtain the next page of results. |
| `LastEvaluatedTableName` | string | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the last table in the current page of results. Use this value as the `ExclusiveStartTableName` in a new request to obtain the next page of results, until all the table names are returned.<br>If you do not receive a `LastEvaluatedTableName` value in the response, this means that there are no more table names to be retrieved. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception)

Example from the model (`smithy.api#examples` of `ListTables`, lines 21815-21826 of the model file, verbatim): To list tables

```json
          {
            "title": "To list tables",
            "documentation": "This example lists all of the tables associated with the current AWS account and endpoint.",
            "output": {
              "TableNames": [
                "Forum",
                "ProductCatalog",
                "Reply",
                "Thread"
              ]
            }
          }
```

### `ListTagsOfResource`

- List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per account.<br>For an overview on tagging DynamoDB resources, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the Amazon DynamoDB Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.ListTagsOfResource`
- CLI: `aws dynamodb list-tags-of-resource`
- boto3: `list_tags_of_resource` (client `dynamodb`)
- IAM actions: `dynamodb:ListTagsOfResource`

Request (`ListTagsOfResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | The Amazon DynamoDB resource with tags to be listed. This value is an Amazon Resource Name (ARN). |
| `NextToken` | string | no |  | An optional string that, if supplied, must be copied from the output of a previous call to ListTagOfResource. When provided in this manner, this API fetches the next page of results. |

Response (`ListTagsOfResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | The tags currently associated with the Amazon DynamoDB resource. |
| `NextToken` | string |  | If this value is returned, there are additional results to be displayed. To retrieve them, call ListTagsOfResource again, with NextToken set to this value. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `PutItem`

- Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the new item already exists in the specified table, the new item completely replaces the existing item. You can perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or replace an existing item if it has certain attribute values. You can return the item's attribute values in the same operation, using the `ReturnValues` parameter.<br>When you add an item, the primary key attributes are the only required attributes.<br>Empty String and Binary attribute values are allowed. Attribute values of type String and Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index. Set type attributes cannot be empty.<br>Invalid Requests with empty values will be rejected with a `ValidationException` exception.<br>Note:<br>To prevent a new item from replacing an existing item, use a conditional expression that contains the `attribute_not_exists` function with the name of the attribute being used as the partition key for the table. Since every record must contain that attribute, the `attribute_not_exists` function will only succeed if no matching item exists.<br>Note:<br>To determine whether `PutItem` overwrote an existing item, use `ReturnValues` set to `ALL_OLD`. If the response includes the `Attributes` element, an existing item was overwritten.<br>For more information about `PutItem`, see [Working with Items](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html) in the Amazon DynamoDB Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.PutItem`
- CLI: `aws dynamodb put-item`
- boto3: `put_item` (client `dynamodb`)
- IAM actions: `dynamodb:PutItem`, `dynamodb:WriteDataForReplication`

Request (`PutItemInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table to contain the item. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute name/value pairs, one for each attribute. Only the primary key attributes are required; you can optionally provide other attribute name-value pairs for the item.<br>You must provide all of the attributes for the primary key. For example, with a simple primary key, you only need to provide a value for the partition key. For a composite primary key, you must provide both values for both the partition key and the sort key.<br>If you specify any attributes that are part of an index key, then the data types for those attributes must match those of the schema in the table's attribute definition.<br>If the table has vector indexes, the following validations apply to write operations. A violation of any of these constraints results in a `ValidationException`:<br>- The vector attribute must be a list of numbers with dimensions matching the index configuration.<br>- Vector values must fit in 32-bit IEEE-754 floating point format (f32).<br>- Partition key and inline filter attributes defined in the search schema must have data types matching the index schema definition.<br>Empty String and Binary attribute values are allowed. Attribute values of type String and Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index.<br>For more information about primary keys, see [Primary Key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html#HowItWorks.CoreComponents.PrimaryKey) in the Amazon DynamoDB Developer Guide.<br>Each element in the `Item` map is an `AttributeValue` object. |
| `Expected` | map<string, [ExpectedAttributeValue](shapes-1.md#expectedattributevalue)> | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [Expected](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.Expected.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValues` | [ReturnValue](shapes-2.md#returnvalue) | no |  | Use `ReturnValues` if you want to get the item attributes as they appeared before they were updated with the `PutItem` request. For `PutItem`, the valid values are:<br>- `NONE` - If `ReturnValues` is not specified, or if its value is `NONE`, then nothing is returned. (This setting is the default for `ReturnValues`.)<br>- `ALL_OLD` - If `PutItem` overwrote an attribute name-value pair, then the content of the old item is returned.<br>The values returned are strongly consistent.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed.<br>Note:<br>The `ReturnValues` parameter is used by several DynamoDB operations; however, `PutItem` does not recognize any values other than `NONE` or `ALL_OLD`. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ReturnItemCollectionMetrics` | [ReturnItemCollectionMetrics](shapes-2.md#returnitemcollectionmetrics) | no |  | Determines whether item collection metrics are returned. If set to `SIZE`, the response includes statistics about item collections, if any, that were modified during the operation are returned in the response. If set to `NONE` (the default), no statistics are returned. |
| `ConditionalOperator` | [ConditionalOperator](shapes-1.md#conditionaloperator) | no |  | This is a legacy parameter. Use `ConditionExpression` instead. For more information, see [ConditionalOperator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ConditionalOperator.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional `PutItem` operation to succeed.<br>An expression can contain any of the following:<br>- Functions: `attribute_exists \| attribute_not_exists \| attribute_type \| contains \| begins_with \| size`<br>These function names are case-sensitive.<br>- Comparison operators: `= \| <> \| < \| > \| <= \| >= \| BETWEEN \| IN`<br>- Logical operators: `AND \| OR \| NOT`<br>For more information on condition expressions, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression.<br>Use the : (colon) character in an expression to dereference an attribute value. For example, suppose that you wanted to check whether the value of the ProductStatus attribute was one of the following:<br>`Available \| Backordered \| Discontinued`<br>You would first need to specify `ExpressionAttributeValues` as follows:<br>`{ ":avail":{"S":"Available"}, ":back":{"S":"Backordered"}, ":disc":{"S":"Discontinued"} }`<br>You could then use these values in an expression, such as this:<br>`ProductStatus IN (:avail, :back, :disc)`<br>For more information on expression attribute values, see [Condition Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for a `PutItem` operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

Response (`PutItemOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Attributes` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | The attribute values as they appeared before the `PutItem` operation, but only if `ReturnValues` is specified as `ALL_OLD` in the request. Each element consists of an attribute name and an attribute value. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `PutItem` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Capacity unity consumption for write operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html#write-operation-consumption) in the Amazon DynamoDB Developer Guide.<br>If the table has vector indexes, the response includes a `VectorIndexes` field with `VectorWriteRequestBytes` consumed for each affected vector index. |
| `ItemCollectionMetrics` | [ItemCollectionMetrics](shapes-1.md#itemcollectionmetrics) |  | Information about item collections, if any, that were affected by the `PutItem` operation. `ItemCollectionMetrics` is only returned if the `ReturnItemCollectionMetrics` parameter was specified. If the table does not have any local secondary indexes, this information is not returned in the response.<br>Each `ItemCollectionMetrics` element consists of:<br>- `ItemCollectionKey` - The partition key value of the item collection. This is the same as the partition key value of the item itself.<br>- `SizeEstimateRangeGB` - An estimate of item collection size, in gigabytes. This value is a two-element array containing a lower bound and an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all attributes projected into all of the local secondary indexes on that table. Use this estimate to measure whether a local secondary index is approaching its size limit.<br>The estimate is subject to change over time; therefore, do not rely on the precision or accuracy of the estimate. |

Errors: [`ConditionalCheckFailedException`](shapes-1.md#conditionalcheckfailedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ItemCollectionSizeLimitExceededException`](shapes-1.md#itemcollectionsizelimitexceededexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`ReplicatedWriteConflictException`](shapes-2.md#replicatedwriteconflictexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TransactionConflictException`](shapes-2.md#transactionconflictexception)

Example from the model (`smithy.api#examples` of `PutItem`, lines 22725-22749 of the model file, verbatim): To add an item to a table

```json
          {
            "title": "To add an item to a table",
            "documentation": "This example adds a new item to the Music table.",
            "input": {
              "TableName": "Music",
              "Item": {
                "AlbumTitle": {
                  "S": "Somewhat Famous"
                },
                "SongTitle": {
                  "S": "Call Me Today"
                },
                "Artist": {
                  "S": "No One You Know"
                }
              },
              "ReturnConsumedCapacity": "TOTAL"
            },
            "output": {
              "ConsumedCapacity": {
                "CapacityUnits": 1,
                "TableName": "Music"
              }
            }
          }
```

### `PutResourcePolicy`

- Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a resource-based policy using this API, the policy application is [eventually consistent](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html).<br>`PutResourcePolicy` is an idempotent operation; running it multiple times on the same resource using the same policy document will return the same revision ID. If you specify an `ExpectedRevisionId` that doesn't match the current policy's `RevisionId`, the `PolicyNotFoundException` will be returned.<br>Note:<br>`PutResourcePolicy` is an asynchronous operation. If you issue a `GetResourcePolicy` request immediately after a `PutResourcePolicy` request, DynamoDB might return your previous policy, if there was one, or return the `PolicyNotFoundException`. This is because `GetResourcePolicy` uses an eventually consistent query, and the metadata for your policy or table might not be available at that moment. Wait for a few seconds, and then try the `GetResourcePolicy` request again.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.PutResourcePolicy`
- CLI: `aws dynamodb put-resource-policy`
- boto3: `put_resource_policy` (client `dynamodb`)
- IAM actions: `dynamodb:PutResourcePolicy`

Request (`PutResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1283 | The Amazon Resource Name (ARN) of the DynamoDB resource to which the policy will be attached. The resources you can specify include tables and streams.<br>You can control index permissions using the base table's policy. To specify the same permission level for your table and its indexes, you can provide both the table and index Amazon Resource Name (ARN)s in the `Resource` field of a given `Statement` in your policy document. Alternatively, to specify different permissions for your table, indexes, or both, you can define multiple `Statement` fields in your policy document. |
| `Policy` | string | yes |  | An Amazon Web Services resource-based policy document in JSON format.<br>- The maximum size supported for a resource-based policy document is 20 KB. DynamoDB counts whitespaces when calculating the size of a policy against this limit.<br>- Within a resource-based policy, if the action for a DynamoDB service-linked role (SLR) to replicate data for a global table is denied, adding or deleting a replica will fail with an error.<br>For a full list of all considerations that apply while attaching a resource-based policy, see [Resource-based policy considerations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-considerations.html). |
| `ExpectedRevisionId` | string | no | length 1..255 | A string value that you can use to conditionally update your policy. You can provide the revision ID of your existing policy to make mutating requests against that policy.<br>Note:<br>When you provide an expected revision ID, if the revision ID of the existing policy on the resource doesn't match or if there's no policy attached to the resource, your request will be rejected with a `PolicyNotFoundException`.<br>To conditionally attach a policy when no policy exists for the resource, specify `NO_POLICY` for the revision ID. |
| `ConfirmRemoveSelfResourceAccess` | boolean | no | model default `false` | Set this parameter to `true` to confirm that you want to remove your permissions to change the policy of this resource in the future. |

Response (`PutResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RevisionId` | string | length 1..255 | A unique string that represents the revision ID of the policy. If you're comparing revision IDs, make sure to always use string comparison logic. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PolicyNotFoundException`](shapes-2.md#policynotfoundexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `Query`

- You must provide the name of the partition key attribute and a single value for that attribute. `Query` returns all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison operator to refine the search results.<br>Use the `KeyConditionExpression` parameter to provide a specific value for the partition key. The `Query` operation will return all of the items from the table or index with that partition key value. You can optionally narrow the scope of the `Query` operation by specifying a sort key value and a comparison operator in `KeyConditionExpression`. To further refine the `Query` results, you can optionally provide a `FilterExpression`. A `FilterExpression` determines which items within the results should be returned to you. All of the other results are discarded.<br>A `Query` operation always returns a result set. If no matching items are found, the result set will be empty. Queries that do not return results consume the minimum number of read capacity units for that type of read operation.<br>Note:<br>DynamoDB calculates the number of read capacity units consumed based on item size, not on the amount of data that is returned to an application. The number of capacity units consumed will be the same whether you request all of the attributes (the default behavior) or just some of them (using a projection expression). The number will also be the same whether or not you use a `FilterExpression`.<br>`Query` results are always sorted by the sort key value. If the data type of the sort key is Number, the results are returned in numeric order; otherwise, the results are returned in order of UTF-8 bytes. By default, the sort order is ascending. To reverse the order, set the `ScanIndexForward` parameter to false.<br>A single `Query` operation will read up to the maximum number of items set (if using the `Limit` parameter) or a maximum of 1 MB of data and then apply any filtering to the results using `FilterExpression`. If `LastEvaluatedKey` is present in the response, you will need to paginate the result set. For more information, see [Paginating the Results](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.html#Query.Pagination) in the Amazon DynamoDB Developer Guide.<br>`FilterExpression` is applied after a `Query` finishes, but before the results are returned. A `FilterExpression` cannot contain partition key or sort key attributes. You need to specify those attributes in the `KeyConditionExpression`.<br>Note:<br>A `Query` operation can return an empty result set and a `LastEvaluatedKey` if all the items read for the page of results are filtered out.<br>You can query a table, a local secondary index, or a global secondary index. For a query on a table or on a local secondary index, you can set the `ConsistentRead` parameter to `true` and obtain a strongly consistent result. Global secondary indexes support eventually consistent reads only, so do not specify `ConsistentRead` when querying a global secondary index.
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.Query`
- CLI: `aws dynamodb query`
- boto3: `query` (client `dynamodb`)
- IAM actions: `dynamodb:Query`
- Paginated: inputToken `ExclusiveStartKey`, outputToken `LastEvaluatedKey`, items `Items`, pageSize `Limit`

Request (`QueryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..1024 | The name of the table containing the requested items. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of an index to query. This index can be any local secondary index or global secondary index on the table. Note that if you use the `IndexName` parameter, you must also provide `TableName.` |
| `Select` | [Select](shapes-2.md#select) | no |  | The attributes to be returned in the result. You can retrieve all item attributes, specific item attributes, the count of matching items, or in the case of an index, some or all of the attributes projected into the index.<br>- `ALL_ATTRIBUTES` - Returns all of the item attributes from the specified table or index. If you query a local secondary index, then for each matching item in the index, DynamoDB fetches the entire item from the parent table. If the index is configured to project all item attributes, then all of the data can be obtained from the local secondary index, and no fetching is required.<br>- `ALL_PROJECTED_ATTRIBUTES` - Allowed only when querying an index. Retrieves all attributes that have been projected into the index. If the index is configured to project all attributes, this return value is equivalent to specifying `ALL_ATTRIBUTES`.<br>- `COUNT` - Returns the number of matching items, rather than the matching items themselves. Note that this uses the same quantity of read capacity units as getting the items, and is subject to the same item size calculations.<br>- `SPECIFIC_ATTRIBUTES` - Returns only the attributes listed in `ProjectionExpression`. This return value is equivalent to specifying `ProjectionExpression` without specifying any value for `Select`.<br>If you query or scan a local secondary index and request only attributes that are projected into that index, the operation will read only the index and not the table. If any of the requested attributes are not projected into the local secondary index, DynamoDB fetches each of these attributes from the parent table. This extra fetching incurs additional throughput cost and latency.<br>If you query or scan a global secondary index, you can only request attributes that are projected into the index. Global secondary index queries cannot fetch attributes from the parent table.<br>If neither `Select` nor `ProjectionExpression` are specified, DynamoDB defaults to `ALL_ATTRIBUTES` when accessing a table, and `ALL_PROJECTED_ATTRIBUTES` when accessing an index. You cannot use both `Select` and `ProjectionExpression` together in a single request, unless the value for `Select` is `SPECIFIC_ATTRIBUTES`. (This usage is equivalent to specifying `ProjectionExpression` without any value for `Select`.)<br>Note:<br>If you use the `ProjectionExpression` parameter, then the value for `Select` can only be `SPECIFIC_ATTRIBUTES`. Any other value for `Select` will return an error. |
| `AttributesToGet` | list<string> | no | length 1.. | This is a legacy parameter. Use `ProjectionExpression` instead. For more information, see [AttributesToGet](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.AttributesToGet.html) in the Amazon DynamoDB Developer Guide. |
| `Limit` | integer | no | range 1.. | The maximum number of items to evaluate (not necessarily the number of matching items). If DynamoDB processes the number of items up to the limit while processing the results, it stops the operation and returns the matching values up to that point, and a key in `LastEvaluatedKey` to apply in a subsequent operation, so that you can pick up where you left off. Also, if the processed dataset size exceeds 1 MB before DynamoDB reaches this limit, it stops the operation and returns the matching values up to the limit, and a key in `LastEvaluatedKey` to apply in a subsequent operation to continue the operation. For more information, see [Query and Scan](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/QueryAndScan.html) in the Amazon DynamoDB Developer Guide. |
| `ConsistentRead` | boolean | no |  | Determines the read consistency model: If set to `true`, then the operation uses strongly consistent reads; otherwise, the operation uses eventually consistent reads.<br>Strongly consistent reads are not supported on global secondary indexes. If you query a global secondary index with `ConsistentRead` set to `true`, you will receive a `ValidationException`. |
| `KeyConditions` | map<string, [Condition](shapes-1.md#condition)> | no |  | This is a legacy parameter. Use `KeyConditionExpression` instead. For more information, see [KeyConditions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.KeyConditions.html) in the Amazon DynamoDB Developer Guide. |
| `QueryFilter` | map<string, [Condition](shapes-1.md#condition)> | no |  | This is a legacy parameter. Use `FilterExpression` instead. For more information, see [QueryFilter](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.QueryFilter.html) in the Amazon DynamoDB Developer Guide. |
| `ConditionalOperator` | [ConditionalOperator](shapes-1.md#conditionaloperator) | no |  | This is a legacy parameter. Use `FilterExpression` instead. For more information, see [ConditionalOperator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.ConditionalOperator.html) in the Amazon DynamoDB Developer Guide. |
| `ScanIndexForward` | boolean | no |  | Specifies the order for index traversal: If `true` (default), the traversal is performed in ascending order; if `false`, the traversal is performed in descending order.<br>Items with the same partition key value are stored in sorted order by sort key. If the sort key data type is Number, the results are stored in numeric order. For type String, the results are stored in order of UTF-8 bytes. For type Binary, DynamoDB treats each byte of the binary data as unsigned.<br>If `ScanIndexForward` is `true`, DynamoDB returns the results in the order in which they are stored (by sort key value). This is the default behavior. If `ScanIndexForward` is `false`, DynamoDB reads the results in reverse order by sort key value, and then returns the results to the client. |
| `ExclusiveStartKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The primary key of the first item that this operation will evaluate. Use the value that was returned for `LastEvaluatedKey` in the previous operation.<br>The data type for `ExclusiveStartKey` must be String, Number, or Binary. No set data types are allowed. |
| `ReturnConsumedCapacity` | [ReturnConsumedCapacity](shapes-2.md#returnconsumedcapacity) | no |  |  |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars, sets, or elements of a JSON document. The attributes in the expression must be separated by commas.<br>If no attribute names are specified, then all attributes will be returned. If any of the requested attributes are not found, they will not appear in the result.<br>For more information, see [Accessing Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `FilterExpression` | string | no |  | A string that contains conditions that DynamoDB applies after the `Query` operation, but before the data is returned to you. Items that do not satisfy the `FilterExpression` criteria are not returned.<br>A `FilterExpression` does not allow key attributes. You cannot define a filter expression based on a partition key or a sort key.<br>Note:<br>A `FilterExpression` is applied after the items have already been read; the process of filtering does not consume any additional read capacity units.<br>For more information, see [Filter Expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.FilterExpression.html) in the Amazon DynamoDB Developer Guide. |
| `KeyConditionExpression` | string | no |  | The condition that specifies the key values for items to be retrieved by the `Query` action.<br>The condition must perform an equality test on a single partition key value.<br>The condition can optionally perform one of several comparison tests on a single sort key value. This allows `Query` to retrieve one item with a given partition key value and sort key value, or several items that have the same partition key value but different sort key values.<br>The partition key equality test is required, and must be specified in the following format:<br>`partitionKeyName` = `:partitionkeyval`<br>If you also want to provide a condition for the sort key, it must be combined using `AND` with the condition for the sort key. Following is an example, using the = comparison operator for the sort key:<br>`partitionKeyName` `=` `:partitionkeyval` `AND` `sortKeyName` `=` `:sortkeyval`<br>Valid comparisons for the sort key condition are as follows:<br>- `sortKeyName` `=` `:sortkeyval` - true if the sort key value is equal to `:sortkeyval`.<br>- `sortKeyName` `<` `:sortkeyval` - true if the sort key value is less than `:sortkeyval`.<br>- `sortKeyName` `<=` `:sortkeyval` - true if the sort key value is less than or equal to `:sortkeyval`.<br>- `sortKeyName` `>` `:sortkeyval` - true if the sort key value is greater than `:sortkeyval`.<br>- `sortKeyName` `>=` `:sortkeyval` - true if the sort key value is greater than or equal to `:sortkeyval`.<br>- `sortKeyName` `BETWEEN` `:sortkeyval1` `AND` `:sortkeyval2` - true if the sort key value is greater than or equal to `:sortkeyval1`, and less than or equal to `:sortkeyval2`.<br>- `begins_with (` `sortKeyName`, `:sortkeyval` `)` - true if the sort key value begins with a particular operand. (You cannot use this function with a sort key that is of type Number.) Note that the function name `begins_with` is case-sensitive.<br>Use the `ExpressionAttributeValues` parameter to replace tokens such as `:partitionval` and `:sortval` with actual values at runtime.<br>You can optionally use the `ExpressionAttributeNames` parameter to replace the names of the partition key and sort key with placeholder tokens. This option might be necessary if an attribute name conflicts with a DynamoDB reserved word. For example, the following `KeyConditionExpression` parameter causes an error because Size is a reserved word:<br>- `Size = :myval`<br>To work around this, define a placeholder (such a `#S`) to represent the attribute name Size. `KeyConditionExpression` then is as follows:<br>- `#S = :myval`<br>For a list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide.<br>For more information on `ExpressionAttributeNames` and `ExpressionAttributeValues`, see [Using Placeholders for Attribute Names and Values](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExpressionPlaceholders.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Specifying Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression.<br>Use the : (colon) character in an expression to dereference an attribute value. For example, suppose that you wanted to check whether the value of the ProductStatus attribute was one of the following:<br>`Available \| Backordered \| Discontinued`<br>You would first need to specify `ExpressionAttributeValues` as follows:<br>`{ ":avail":{"S":"Available"}, ":back":{"S":"Backordered"}, ":disc":{"S":"Discontinued"} }`<br>You could then use these values in an expression, such as this:<br>`ProductStatus IN (:avail, :back, :disc)`<br>For more information on expression attribute values, see [Specifying Conditions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.SpecifyingConditions.html) in the Amazon DynamoDB Developer Guide. |

Response (`QueryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Items` | list<map<string, [AttributeValue](shapes-1.md#attributevalue)>> |  | An array of item attributes that match the query criteria. Each element in this array consists of an attribute name and the value for that attribute. |
| `Count` | integer | model default `0` | The number of items in the response.<br>If you used a `QueryFilter` in the request, then `Count` is the number of items returned after the filter was applied, and `ScannedCount` is the number of matching items before the filter was applied.<br>If you did not use a filter in the request, then `Count` and `ScannedCount` are the same. |
| `ScannedCount` | integer | model default `0` | The number of items evaluated, before any `QueryFilter` is applied. A high `ScannedCount` value with few, or no, `Count` results indicates an inefficient `Query` operation. For more information, see [Count and ScannedCount](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Scan.html#Scan.Count) in the Amazon DynamoDB Developer Guide.<br>If you did not use a filter in the request, then `ScannedCount` is the same as `Count`. |
| `LastEvaluatedKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> |  | The primary key of the item where the operation stopped, inclusive of the previous result set. Use this value to start a new operation, excluding this value in the new request.<br>If `LastEvaluatedKey` is empty, then the "last page" of results has been processed and there is no more data to be retrieved.<br>If `LastEvaluatedKey` is not empty, it does not necessarily mean that there is more data in the result set. The only way to know when you have reached the end of the result set is when `LastEvaluatedKey` is empty. |
| `ConsumedCapacity` | [ConsumedCapacity](shapes-1.md#consumedcapacity) |  | The capacity units consumed by the `Query` operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the `ReturnConsumedCapacity` parameter was specified. For more information, see [Capacity unit consumption for read operations](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html#read-operation-consumption) in the Amazon DynamoDB Developer Guide. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`ProvisionedThroughputExceededException`](shapes-2.md#provisionedthroughputexceededexception), [`RequestLimitExceeded`](shapes-2.md#requestlimitexceeded), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `Query`, lines 23003-23028 of the model file, verbatim): To query an item

```json
          {
            "title": "To query an item",
            "documentation": "This example queries items in the Music table. The table has a partition key and sort key (Artist and SongTitle), but this query only specifies the partition key value. It returns song titles by the artist named \"No One You Know\".",
            "input": {
              "TableName": "Music",
              "ProjectionExpression": "SongTitle",
              "KeyConditionExpression": "Artist = :v1",
              "ExpressionAttributeValues": {
                ":v1": {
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
                  }
                }
              ],
              "ScannedCount": 2,
              "ConsumedCapacity": {}
            }
          }
```

### `RestoreTableFromBackup`

- Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account.<br>You can call `RestoreTableFromBackup` at a maximum rate of 10 times per second.<br>You must manually set up the following on the restored table:<br>- Auto scaling policies<br>- IAM policies<br>- Amazon CloudWatch metrics and alarms<br>- Tags<br>- Stream settings<br>- Time to Live (TTL) settings
- HTTP: `POST /` with `X-Amz-Target: DynamoDB_20120810.RestoreTableFromBackup`
- CLI: `aws dynamodb restore-table-from-backup`
- boto3: `restore_table_from_backup` (client `dynamodb`)
- IAM actions: `dynamodb:BatchWriteItem`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:RestoreTableFromBackup`, `dynamodb:Scan`, `dynamodb:UpdateItem`

Request (`RestoreTableFromBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetTableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the new table to which the backup must be restored. |
| `BackupArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) associated with the backup. |
| `BillingModeOverride` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode of the restored table. |
| `GlobalSecondaryIndexOverride` | list<[GlobalSecondaryIndex](shapes-1.md#globalsecondaryindex)> | no |  | List of global secondary indexes for the restored table. The indexes provided should match existing secondary indexes. You can choose to exclude some or all of the indexes at the time of restore. |
| `LocalSecondaryIndexOverride` | list<[LocalSecondaryIndex](shapes-1.md#localsecondaryindex)> | no |  | List of local secondary indexes for the restored table. The indexes provided should match existing secondary indexes. You can choose to exclude some or all of the indexes at the time of restore. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Provisioned throughput settings for the restored table. |
| `OnDemandThroughputOverride` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  |  |
| `SSESpecificationOverride` | [SSESpecification](shapes-2.md#ssespecification) | no |  | The new server-side encryption settings for the restored table. |
| `VectorIndexOverride` | list<[VectorIndex](shapes-2.md#vectorindex)> | no |  | The vector indexes for the restored table. If not specified, all vector indexes from the backup are restored. The indexes provided must match existing vector indexes from the backup. You can choose to exclude some or all of the vector indexes at the time of restore. |

Response (`RestoreTableFromBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableDescription` | [TableDescription](shapes-2.md#tabledescription) |  | The description of the table created from an existing backup. |

Errors: [`BackupInUseException`](shapes-1.md#backupinuseexception), [`BackupNotFoundException`](shapes-1.md#backupnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidEndpointException`](shapes-1.md#invalidendpointexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TableAlreadyExistsException`](shapes-2.md#tablealreadyexistsexception), [`TableInUseException`](shapes-2.md#tableinuseexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Not added from the actions table of the Service Authorization Reference: the actions table links these actions to the operation's API Reference page, but they are not permissions for this API. `BatchGetItem`: `dax:BatchGetItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html) | `BatchWriteItem`: `dax:BatchWriteItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchWriteItem.html) | `DeleteItem`: `dax:DeleteItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html) | `GetItem`: `dax:GetItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html) | `PutItem`: `dax:PutItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html) | `Query`: `dax:Query` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html). The Amazon DynamoDB Developer Guide (DAX access control) (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html, retrieved 2026-12-17) states "However, DAX and DynamoDB have separate access control mechanisms."; the `dax:` actions authorize requests to a DAX cluster made through the DAX client, not calls to the DynamoDB endpoint, and are listed with the DAX operations (`references/api/dax/` and `references/iam-actions/dax.md`).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dynamodb/2012-08-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `ImportTableInput.InputFormat` says "Valid values for ImportFormat are"; the Amazon DynamoDB API Reference (ImportTable, `InputFormat`) (https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ImportTable.html, retrieved 2026-12-02) states "Valid Values: `DYNAMODB_JSON | ION | CSV`"; the member and its enum are `InputFormat`; the model has no `ImportFormat`. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dynamodb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
