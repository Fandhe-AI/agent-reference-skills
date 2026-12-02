# Amazon DynamoDB API (dynamodb)

| Name | Description | Path |
|---|---|---|
| `BatchExecuteStatement` | This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. | [operations-1.md](operations-1.md#batchexecutestatement) |
| `BatchGetItem` | The `BatchGetItem` operation returns the attributes of one or more items from one or more tables. | [operations-1.md](operations-1.md#batchgetitem) |
| `BatchWriteItem` | The `BatchWriteItem` operation puts or deletes multiple items in one or more tables. | [operations-1.md](operations-1.md#batchwriteitem) |
| `CancelBulkOperation` | Cancels an in-progress bulk operation asynchronously. | [operations-1.md](operations-1.md#cancelbulkoperation) |
| `CreateBackup` | Creates a backup for an existing table. | [operations-1.md](operations-1.md#createbackup) |
| `CreateGlobalTable` | Creates a global table from an existing table. | [operations-1.md](operations-1.md#createglobaltable) |
| `CreateTable` | The `CreateTable` operation adds a new table to your account. | [operations-1.md](operations-1.md#createtable) |
| `DeleteBackup` | Deletes an existing backup of a table. | [operations-1.md](operations-1.md#deletebackup) |
| `DeleteItem` | Deletes a single item in a table by primary key. | [operations-1.md](operations-1.md#deleteitem) |
| `DeleteResourcePolicy` | Deletes the resource-based policy attached to the resource, which can be a table or stream. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteTable` | The `DeleteTable` operation deletes a table and all of its items. | [operations-1.md](operations-1.md#deletetable) |
| `DescribeBackup` | Describes an existing backup of a table. | [operations-1.md](operations-1.md#describebackup) |
| `DescribeBulkOperation` | Describes the specified bulk operation. | [operations-1.md](operations-1.md#describebulkoperation) |
| `DescribeContinuousBackups` | Checks the status of continuous backups and point in time recovery on the specified table. | [operations-1.md](operations-1.md#describecontinuousbackups) |
| `DescribeContributorInsights` | Returns information about contributor insights for a given table or global secondary index. | [operations-1.md](operations-1.md#describecontributorinsights) |
| `DescribeEndpoints` | Returns the regional endpoint information. | [operations-1.md](operations-1.md#describeendpoints) |
| `DescribeExport` | Describes an existing table export. | [operations-1.md](operations-1.md#describeexport) |
| `DescribeGlobalTable` | Returns information about the specified global table. | [operations-1.md](operations-1.md#describeglobaltable) |
| `DescribeGlobalTableSettings` | Describes Region-specific settings for a global table. | [operations-1.md](operations-1.md#describeglobaltablesettings) |
| `DescribeImport` | Represents the properties of the import. | [operations-1.md](operations-1.md#describeimport) |
| `DescribeKinesisStreamingDestination` | Returns information about the status of Kinesis streaming. | [operations-1.md](operations-1.md#describekinesisstreamingdestination) |
| `DescribeLimits` | Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for the Region ... | [operations-1.md](operations-1.md#describelimits) |
| `DescribeTable` | Returns information about the table, including the current status of the table, when it was created, the primary key ... | [operations-1.md](operations-1.md#describetable) |
| `DescribeTableReplicaAutoScaling` | Describes auto scaling settings across replicas of the global table at once. | [operations-1.md](operations-1.md#describetablereplicaautoscaling) |
| `DescribeTimeToLive` | Gives a description of the Time to Live (TTL) status on the specified table. | [operations-1.md](operations-1.md#describetimetolive) |
| `DisableKinesisStreamingDestination` | Stops replication from the DynamoDB table to the Kinesis data stream. | [operations-1.md](operations-1.md#disablekinesisstreamingdestination) |
| `EnableKinesisStreamingDestination` | Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable workflow. | [operations-1.md](operations-1.md#enablekinesisstreamingdestination) |
| `ExecuteStatement` | This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL. | [operations-1.md](operations-1.md#executestatement) |
| `ExecuteTransaction` | This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL. | [operations-1.md](operations-1.md#executetransaction) |
| `ExportTableToPointInTime` | Exports table data to an S3 bucket. | [operations-1.md](operations-1.md#exporttabletopointintime) |
| `GetItem` | The `GetItem` operation returns a set of attributes for the item with the given primary key. | [operations-1.md](operations-1.md#getitem) |
| `GetResourcePolicy` | Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON format. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ImportTable` | Imports table data from an S3 bucket. | [operations-1.md](operations-1.md#importtable) |
| `ListBackups` | List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon Web Services ... | [operations-1.md](operations-1.md#listbackups) |
| `ListBulkOperations` | Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and Amazon Web ... | [operations-1.md](operations-1.md#listbulkoperations) |
| `ListContributorInsights` | Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes. | [operations-1.md](operations-1.md#listcontributorinsights) |
| `ListExports` | Lists completed exports within the past 90 days, in reverse alphanumeric order of `ExportArn`. | [operations-1.md](operations-1.md#listexports) |
| `ListGlobalTables` | Lists all global tables that have a replica in the specified Region. | [operations-1.md](operations-1.md#listglobaltables) |
| `ListImports` | Lists completed imports within the past 90 days. | [operations-1.md](operations-1.md#listimports) |
| `ListTables` | Returns an array of table names associated with the current account and endpoint. | [operations-1.md](operations-1.md#listtables) |
| `ListTagsOfResource` | List all tags on an Amazon DynamoDB resource. | [operations-1.md](operations-1.md#listtagsofresource) |
| `PutItem` | Creates a new item, or replaces an old item with a new item. | [operations-1.md](operations-1.md#putitem) |
| `PutResourcePolicy` | Attaches a resource-based policy document to the resource, which can be a table or stream. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `Query` | You must provide the name of the partition key attribute and a single value for that attribute. | [operations-1.md](operations-1.md#query) |
| `RestoreTableFromBackup` | Creates a new table from an existing backup. | [operations-1.md](operations-1.md#restoretablefrombackup) |
| `RestoreTableToPointInTime` | Restores the specified table to the specified point in time within `EarliestRestorableDateTime` and ... | [operations-2.md](operations-2.md#restoretabletopointintime) |
| `Scan` | The `Scan` operation returns one or more items and item attributes by accessing every item in a table or a secondary ... | [operations-2.md](operations-2.md#scan) |
| `SearchVectors` | Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns the most ... | [operations-2.md](operations-2.md#searchvectors) |
| `StartBulkPutItems` | Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB table, so ... | [operations-2.md](operations-2.md#startbulkputitems) |
| `TagResource` | Associate a set of tags with an Amazon DynamoDB resource. | [operations-2.md](operations-2.md#tagresource) |
| `TransactGetItems` | `TransactGetItems` is a synchronous operation that atomically retrieves multiple items from one or more tables (but not ... | [operations-2.md](operations-2.md#transactgetitems) |
| `TransactWriteItems` | `TransactWriteItems` is a synchronous write operation that groups up to 100 action requests. | [operations-2.md](operations-2.md#transactwriteitems) |
| `UntagResource` | Removes the association of tags from an Amazon DynamoDB resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateContinuousBackups` | `UpdateContinuousBackups` enables or disables point in time recovery for the specified table. | [operations-2.md](operations-2.md#updatecontinuousbackups) |
| `UpdateContributorInsights` | Updates the status for contributor insights for a specific table or index. | [operations-2.md](operations-2.md#updatecontributorinsights) |
| `UpdateGlobalTable` | Adds or removes replicas in the specified global table. | [operations-2.md](operations-2.md#updateglobaltable) |
| `UpdateGlobalTableSettings` | Updates settings for a global table. | [operations-2.md](operations-2.md#updateglobaltablesettings) |
| `UpdateItem` | Edits an existing item's attributes, or adds a new item to the table if it does not already exist. | [operations-2.md](operations-2.md#updateitem) |
| `UpdateKinesisStreamingDestination` | The command to update the Kinesis stream destination. | [operations-2.md](operations-2.md#updatekinesisstreamingdestination) |
| `UpdateTable` | Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global table ... | [operations-2.md](operations-2.md#updatetable) |
| `UpdateTableReplicaAutoScaling` | Updates auto scaling settings on your global tables at once. | [operations-2.md](operations-2.md#updatetablereplicaautoscaling) |
| `UpdateTimeToLive` | The `UpdateTimeToLive` method enables or disables Time to Live (TTL) for the specified table. | [operations-2.md](operations-2.md#updatetimetolive) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `dynamodb`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `dynamodb`. | [shapes-2.md](shapes-2.md) |
