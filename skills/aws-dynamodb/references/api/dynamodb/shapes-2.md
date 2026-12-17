---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json
---

# Amazon DynamoDB data types (dynamodb) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dynamodb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json#L22415-L22426 (shape `PointInTimeRecoveryUnavailableException`, lines 22415-22426 of the model file, verbatim):

```json
    "com.amazonaws.dynamodb#PointInTimeRecoveryUnavailableException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.dynamodb#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Point in time recovery has not yet been enabled for this source table.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### OutputS3Configuration

- Kind: structure
- Contains the Amazon S3 location, encryption settings, and output types for a bulk operation. The `S3Bucket` and `OutputType` fields are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the output bucket owner. If you omit this value, DynamoDB uses the Amazon Web Services account ID of the requester.<br>Note:<br>`S3BucketOwner` is required when the bucket is owned by another Amazon Web Services account. |
| `S3Bucket` | string | no | length 0..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the Amazon S3 bucket where DynamoDB writes output records. |
| `S3KeyPrefix` | string | no | length 0..1024 | An optional key prefix under which DynamoDB writes the output records. |
| `S3SseAlgorithm` | [S3SseAlgorithm](shapes-2.md#s3ssealgorithm) | no |  | The server-side encryption algorithm for the output objects. Valid values are `AES256` and `KMS`. If you don't specify a value, Amazon S3 applies the destination bucket's default encryption settings. |
| `S3SseKmsKeyId` | string | no | length 1..2048 | The identifier of the KMS key that encrypts the output objects. Specify this value when `S3SseAlgorithm` is `KMS`. Don't specify it when the algorithm is `AES256`. |
| `OutputType` | list<[OutputTypeEnum](shapes-2.md#outputtypeenum)> | yes |  | The following values describe the types of output that DynamoDB writes for individual input items. Include one or both values.<br>ERROR<br>Reports input records or input objects that DynamoDB couldn't process. This includes malformed input and item validation failures, such as a missing or incorrectly typed primary key attribute or an item that exceeds a DynamoDB limit.<br>CONDITION_CHECK_FAILURE<br>Reports the attempted item and, when present, the existing item for a write whose condition expression evaluates to false. |

### OutputTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ERROR` |  |
| `CONDITION_CHECK_FAILURE` |  |

### ParameterizedStatement

- Kind: structure
- Represents a PartiQL statement that uses parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statement` | string | yes | length 1..8192 | A PartiQL statement that uses parameters. |
| `Parameters` | list<[AttributeValue](shapes-1.md#attributevalue)> | no | length 1.. | The parameter values. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for a PartiQL `ParameterizedStatement` operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

### PointInTimeRecoveryDescription

- Kind: structure
- The description of the point in time settings applied to the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PointInTimeRecoveryStatus` | [PointInTimeRecoveryStatus](shapes-2.md#pointintimerecoverystatus) | no |  | The current state of point in time recovery:<br>- `ENABLED` - Point in time recovery is enabled.<br>- `DISABLED` - Point in time recovery is disabled. |
| `RecoveryPeriodInDays` | integer | no | range 1..35 | The number of preceding days for which continuous backups are taken and maintained. Your table data is only recoverable to any point-in-time from within the configured recovery period. This parameter is optional. |
| `EarliestRestorableDateTime` | timestamp | no |  | Specifies the earliest point in time you can restore your table to. You can restore your table to any point in time during the last 35 days. |
| `LatestRestorableDateTime` | timestamp | no |  | `LatestRestorableDateTime` is typically 5 minutes before the current time. |

### PointInTimeRecoverySpecification

- Kind: structure
- Represents the settings used to enable point in time recovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PointInTimeRecoveryEnabled` | boolean | yes |  | Indicates whether point in time recovery is enabled (true) or disabled (false) on the table. |
| `RecoveryPeriodInDays` | integer | no | range 1..35 | The number of preceding days for which continuous backups are taken and maintained. Your table data is only recoverable to any point-in-time from within the configured recovery period. This parameter is optional. If no value is provided, the value will default to 35. |

### PointInTimeRecoveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PointInTimeRecoveryUnavailableException

- Kind: structure (error, client)
- Point in time recovery has not yet been enabled for this source table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PolicyNotFoundException

- Kind: structure (error, client)
- The operation tried to access a nonexistent resource-based policy.<br>If you specified an `ExpectedRevisionId`, it's possible that a policy is present for the resource but its revision ID didn't match the expected value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Projection

- Kind: structure
- Represents attributes that are copied (projected) from the table into an index. These are in addition to the primary key attributes and index key attributes, which are automatically projected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectionType` | [ProjectionType](shapes-2.md#projectiontype) | no |  | The set of attributes that are projected into the index:<br>- `KEYS_ONLY` - Only the index and primary keys are projected into the index.<br>- `INCLUDE` - In addition to the attributes described in `KEYS_ONLY`, the secondary index will include other non-key attributes that you specify.<br>- `ALL` - All of the table attributes are projected into the index.<br>When using the DynamoDB console, `ALL` is selected by default. |
| `NonKeyAttributes` | list<string> | no | length 1..20 | Represents the non-key attribute names which will be projected into the index.<br>For global and local secondary indexes, the total count of `NonKeyAttributes` summed across all of the secondary indexes, must not exceed 100. If you project the same attribute into two different indexes, this counts as two distinct attributes when determining the total. This limit only applies when you specify the ProjectionType of `INCLUDE`. You still can specify the ProjectionType of `ALL` to project all attributes from the source table, even if the table has more than 100 attributes. |

### ProjectionType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `KEYS_ONLY` |  |
| `INCLUDE` |  |

### ProvisionedThroughput

- Kind: structure
- Represents the provisioned throughput settings for the specified global secondary index. You must use `ProvisionedThroughput` or `OnDemandThroughput` based on your table’s capacity mode.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadCapacityUnits` | long | yes | range 1.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. For more information, see [Specifying Read and Write Requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ProvisionedThroughput.html) in the Amazon DynamoDB Developer Guide.<br>If read/write capacity mode is `PAY_PER_REQUEST` the value is set to 0. |
| `WriteCapacityUnits` | long | yes | range 1.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`. For more information, see [Specifying Read and Write Requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ProvisionedThroughput.html) in the Amazon DynamoDB Developer Guide.<br>If read/write capacity mode is `PAY_PER_REQUEST` the value is set to 0. |

### ProvisionedThroughputDescription

- Kind: structure
- Represents the provisioned throughput settings for the table, consisting of read and write capacity units, along with data about increases and decreases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastIncreaseDateTime` | timestamp | no |  | The date and time of the last provisioned throughput increase for this table. |
| `LastDecreaseDateTime` | timestamp | no |  | The date and time of the last provisioned throughput decrease for this table. |
| `NumberOfDecreasesToday` | long | no | range 1.. | The number of provisioned throughput decreases for this table during this UTC calendar day. For current maximums on provisioned throughput decreases, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `ReadCapacityUnits` | long | no | range 0.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. Eventually consistent reads require less effort than strongly consistent reads, so a setting of 50 `ReadCapacityUnits` per second provides 100 eventually consistent `ReadCapacityUnits` per second.<br>For a table or global secondary index that uses on-demand capacity mode (`PAY_PER_REQUEST`), this value is `0`, because on-demand mode does not use provisioned throughput. |
| `WriteCapacityUnits` | long | no | range 0.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`.<br>For a table or global secondary index that uses on-demand capacity mode (`PAY_PER_REQUEST`), this value is `0`, because on-demand mode does not use provisioned throughput. |

### ProvisionedThroughputExceededException

- Kind: structure (error, client)
- The request was denied due to request throttling. For detailed information about why the request was throttled and the ARN of the impacted resource, find the [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) field in the returned exception. The Amazon Web Services SDKs for DynamoDB automatically retry requests that receive this exception. Your request is eventually successful, unless your retry queue is too large to finish. Reduce the frequency of requests and use exponential backoff. For more information, go to [Error Retries and Exponential Backoff](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.Errors.html#Programming.Errors.RetryAndBackoff) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | You exceeded your maximum allowed provisioned throughput. |
| `ThrottlingReasons` | list<[ThrottlingReason](shapes-2.md#throttlingreason)> | no |  | A list of [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) that provide detailed diagnostic information about why the request was throttled. |

### ProvisionedThroughputOverride

- Kind: structure
- Replica-specific provisioned throughput settings. If not specified, uses the source table's provisioned throughput settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadCapacityUnits` | long | no | range 1.. | Replica-specific read capacity units. If not specified, uses the source table's read capacity settings. |

### Put

- Kind: structure
- Represents a request to perform a `PutItem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute name to attribute values, representing the primary key of the item to be written by `PutItem`. All of the table's primary key attributes must be specified, and their data types must match those of the table's key schema. If any attributes are present in the item that are part of an index key schema for the table, their types must match the index key schema. |
| `TableName` | string | yes | length 1..1024 | Name of the table in which to write the item. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional update to succeed. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | Use `ReturnValuesOnConditionCheckFailure` to get the item attributes if the `Put` condition fails. For `ReturnValuesOnConditionCheckFailure`, the valid values are: NONE and ALL_OLD. |

### PutRequest

- Kind: structure
- Represents a request to perform a `PutItem` operation on an item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute name to attribute values, representing the primary key of an item to be processed by `PutItem`. All of the table's primary key attributes must be specified, and their data types must match those of the table's key schema. If any attributes are present in the item that are part of an index key schema for the table, their types must match the index key schema. |

### Replica

- Kind: structure
- Represents the properties of a replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The Region where the replica needs to be created. |

### ReplicaAlreadyExistsException

- Kind: structure (error, client)
- The specified replica is already part of the global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicaAutoScalingDescription

- Kind: structure
- Represents the auto scaling settings of the replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The Region where the replica exists. |
| `GlobalSecondaryIndexes` | list<[ReplicaGlobalSecondaryIndexAutoScalingDescription](shapes-2.md#replicaglobalsecondaryindexautoscalingdescription)> | no |  | Replica-specific global secondary index auto scaling settings. |
| `ReplicaProvisionedReadCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  |  |
| `ReplicaProvisionedWriteCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  |  |
| `ReplicaStatus` | [ReplicaStatus](shapes-2.md#replicastatus) | no |  | The current state of the replica:<br>- `CREATING` - The replica is being created.<br>- `UPDATING` - The replica is being updated.<br>- `DELETING` - The replica is being deleted.<br>- `ACTIVE` - The replica is ready for use. |

### ReplicaAutoScalingUpdate

- Kind: structure
- Represents the auto scaling settings of a replica that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region where the replica exists. |
| `ReplicaGlobalSecondaryIndexUpdates` | list<[ReplicaGlobalSecondaryIndexAutoScalingUpdate](shapes-2.md#replicaglobalsecondaryindexautoscalingupdate)> | no |  | Represents the auto scaling settings of global secondary indexes that will be modified. |
| `ReplicaProvisionedReadCapacityAutoScalingUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  |  |

### ReplicaDescription

- Kind: structure
- Contains the details of the replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the Region. |
| `ReplicaStatus` | [ReplicaStatus](shapes-2.md#replicastatus) | no |  | The current state of the replica:<br>- `CREATING` - The replica is being created.<br>- `UPDATING` - The replica is being updated.<br>- `DELETING` - The replica is being deleted.<br>- `ACTIVE` - The replica is ready for use.<br>- `REGION_DISABLED` - The replica is inaccessible because the Amazon Web Services Region has been disabled.<br>Note:<br>If the Amazon Web Services Region remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The replica will not be deleted and replication will stop from and to this region.<br>- `INACCESSIBLE_ENCRYPTION_CREDENTIALS` - The KMS key used to encrypt the table is inaccessible.<br>Note:<br>If the KMS key remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The replica will not be deleted and replication will stop from and to this region. |
| `ReplicaArn` | string | no |  | The Amazon Resource Name (ARN) of the global table replica. |
| `ReplicaStatusDescription` | string | no |  | Detailed information about the replica status. |
| `ReplicaStatusPercentProgress` | string | no |  | Specifies the progress of a Create, Update, or Delete action on the replica as a percentage. |
| `KMSMasterKeyId` | string | no |  | The KMS key of the replica that will be used for KMS encryption. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughputOverride](shapes-2.md#provisionedthroughputoverride) | no |  | Replica-specific provisioned throughput. If not described, uses the source table's provisioned throughput settings. |
| `OnDemandThroughputOverride` | [OnDemandThroughputOverride](shapes-1.md#ondemandthroughputoverride) | no |  | Overrides the maximum on-demand throughput settings for the specified replica table. |
| `WarmThroughput` | [TableWarmThroughputDescription](shapes-2.md#tablewarmthroughputdescription) | no |  | Represents the warm throughput value for this replica. |
| `GlobalSecondaryIndexes` | list<[ReplicaGlobalSecondaryIndexDescription](shapes-2.md#replicaglobalsecondaryindexdescription)> | no |  | Replica-specific global secondary index settings. |
| `ReplicaInaccessibleDateTime` | timestamp | no |  | The time at which the replica was first detected as inaccessible. To determine cause of inaccessibility check the `ReplicaStatus` property. |
| `ReplicaTableClassSummary` | [TableClassSummary](shapes-2.md#tableclasssummary) | no |  |  |
| `GlobalTableSettingsReplicationMode` | [GlobalTableSettingsReplicationMode](shapes-1.md#globaltablesettingsreplicationmode) | no |  | Indicates one of the settings synchronization modes for the global table replica:<br>- `ENABLED`: Indicates that the settings synchronization mode for the global table replica is enabled.<br>- `DISABLED`: Indicates that the settings synchronization mode for the global table replica is disabled.<br>- `ENABLED_WITH_OVERRIDES`: This mode is set by default for a same account global table. Indicates that certain global table settings can be overridden. |

### ReplicaGlobalSecondaryIndex

- Kind: structure
- Represents the properties of a replica global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughputOverride](shapes-2.md#provisionedthroughputoverride) | no |  | Replica table GSI-specific provisioned throughput. If not specified, uses the source table GSI's read capacity settings. |
| `OnDemandThroughputOverride` | [OnDemandThroughputOverride](shapes-1.md#ondemandthroughputoverride) | no |  | Overrides the maximum on-demand throughput settings for the specified global secondary index in the specified replica table. |

### ReplicaGlobalSecondaryIndexAutoScalingDescription

- Kind: structure
- Represents the auto scaling configuration for a replica global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The current state of the replica global secondary index:<br>- `CREATING` - The index is being created.<br>- `UPDATING` - The table/index configuration is being updated. The table/index remains available for data operations when `UPDATING`<br>- `DELETING` - The index is being deleted.<br>- `ACTIVE` - The index is ready for use. |
| `ProvisionedReadCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  |  |
| `ProvisionedWriteCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  |  |

### ReplicaGlobalSecondaryIndexAutoScalingUpdate

- Kind: structure
- Represents the auto scaling settings of a global secondary index for a replica that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `ProvisionedReadCapacityAutoScalingUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  |  |

### ReplicaGlobalSecondaryIndexDescription

- Kind: structure
- Represents the properties of a replica global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughputOverride](shapes-2.md#provisionedthroughputoverride) | no |  | If not described, uses the source table GSI's read capacity settings. |
| `OnDemandThroughputOverride` | [OnDemandThroughputOverride](shapes-1.md#ondemandthroughputoverride) | no |  | Overrides the maximum on-demand throughput for the specified global secondary index in the specified replica table. |
| `WarmThroughput` | [GlobalSecondaryIndexWarmThroughputDescription](shapes-1.md#globalsecondaryindexwarmthroughputdescription) | no |  | Represents the warm throughput of the global secondary index for this replica. |

### ReplicaGlobalSecondaryIndexSettingsDescription

- Kind: structure
- Represents the properties of a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. The name must be unique among all other indexes on this table. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The current status of the global secondary index:<br>- `CREATING` - The global secondary index is being created.<br>- `UPDATING` - The global secondary index is being updated.<br>- `DELETING` - The global secondary index is being deleted.<br>- `ACTIVE` - The global secondary index is ready for use. |
| `ProvisionedReadCapacityUnits` | long | no | range 1.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. |
| `ProvisionedReadCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  | Auto scaling settings for a global secondary index replica's read capacity units. |
| `ProvisionedWriteCapacityUnits` | long | no | range 1.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`. |
| `ProvisionedWriteCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  | Auto scaling settings for a global secondary index replica's write capacity units. |

### ReplicaGlobalSecondaryIndexSettingsUpdate

- Kind: structure
- Represents the settings of a global secondary index for a global table that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. The name must be unique among all other indexes on this table. |
| `ProvisionedReadCapacityUnits` | long | no | range 1.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. |
| `ProvisionedReadCapacityAutoScalingSettingsUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  | Auto scaling settings for managing a global secondary index replica's read capacity units. |

### ReplicaNotFoundException

- Kind: structure (error, client)
- The specified replica is no longer part of the global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicaSettingsDescription

- Kind: structure
- Represents the properties of a replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region name of the replica. |
| `ReplicaStatus` | [ReplicaStatus](shapes-2.md#replicastatus) | no |  | The current state of the Region:<br>- `CREATING` - The Region is being created.<br>- `UPDATING` - The Region is being updated.<br>- `DELETING` - The Region is being deleted.<br>- `ACTIVE` - The Region is ready for use. |
| `ReplicaBillingModeSummary` | [BillingModeSummary](shapes-1.md#billingmodesummary) | no |  | The read/write capacity mode of the replica. |
| `ReplicaProvisionedReadCapacityUnits` | long | no | range 0.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. For more information, see [Specifying Read and Write Requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#ProvisionedThroughput) in the Amazon DynamoDB Developer Guide. |
| `ReplicaProvisionedReadCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  | Auto scaling settings for a global table replica's read capacity units. |
| `ReplicaProvisionedWriteCapacityUnits` | long | no | range 0.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`. For more information, see [Specifying Read and Write Requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#ProvisionedThroughput) in the Amazon DynamoDB Developer Guide. |
| `ReplicaProvisionedWriteCapacityAutoScalingSettings` | [AutoScalingSettingsDescription](shapes-1.md#autoscalingsettingsdescription) | no |  | Auto scaling settings for a global table replica's write capacity units. |
| `ReplicaGlobalSecondaryIndexSettings` | list<[ReplicaGlobalSecondaryIndexSettingsDescription](shapes-2.md#replicaglobalsecondaryindexsettingsdescription)> | no |  | Replica global secondary index settings for the global table. |
| `ReplicaTableClassSummary` | [TableClassSummary](shapes-2.md#tableclasssummary) | no |  |  |

### ReplicaSettingsUpdate

- Kind: structure
- Represents the settings for a global table in a Region that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region of the replica to be added. |
| `ReplicaProvisionedReadCapacityUnits` | long | no | range 1.. | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. For more information, see [Specifying Read and Write Requirements](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#ProvisionedThroughput) in the Amazon DynamoDB Developer Guide. |
| `ReplicaProvisionedReadCapacityAutoScalingSettingsUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  | Auto scaling settings for managing a global table replica's read capacity units. |
| `ReplicaGlobalSecondaryIndexSettingsUpdate` | list<[ReplicaGlobalSecondaryIndexSettingsUpdate](shapes-2.md#replicaglobalsecondaryindexsettingsupdate)> | no | length 1..20 | Represents the settings of a global secondary index for a global table that will be modified. |
| `ReplicaTableClass` | [TableClass](shapes-2.md#tableclass) | no |  | Replica-specific table class. If not specified, uses the source table's table class. |

### ReplicaStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATION_FAILED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |
| `REGION_DISABLED` |  |
| `INACCESSIBLE_ENCRYPTION_CREDENTIALS` |  |
| `ARCHIVING` |  |
| `ARCHIVED` |  |
| `REPLICATION_NOT_AUTHORIZED` |  |

### ReplicaUpdate

- Kind: structure
- Represents one of the following:<br>- A new replica to be added to an existing global table.<br>- New parameters for an existing replica.<br>- An existing replica to be removed from an existing global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Create` | [CreateReplicaAction](shapes-1.md#createreplicaaction) | no |  | The parameters required for creating a replica on an existing global table. |
| `Delete` | [DeleteReplicaAction](shapes-1.md#deletereplicaaction) | no |  | The name of the existing replica to be removed. |

### ReplicatedWriteConflictException

- Kind: structure (error, client)
- The request was rejected because one or more items in the request are being modified by a request in another Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ReplicationGroupUpdate

- Kind: structure
- Represents one of the following:<br>- A new replica to be added to an existing regional table or global table. This request invokes the `CreateTableReplica` action in the destination Region.<br>- New parameters for an existing replica. This request invokes the `UpdateTable` action in the destination Region.<br>- An existing replica to be deleted. The request invokes the `DeleteTableReplica` action in the destination Region, deleting the replica and all if its items in the destination Region.<br>- The local replica to be disassociated from a global table and retained as a standalone regional table.<br>Each `ReplicationGroupUpdate` contains exactly one action. A `Disassociate` action must be the only replica update in the request; including other updates causes the request to fail.<br>Note:<br>When you manually remove a table or global table replica, you do not automatically remove any associated scalable targets, scaling policies, or CloudWatch alarms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Create` | [CreateReplicationGroupMemberAction](shapes-1.md#createreplicationgroupmemberaction) | no |  | The parameters required for creating a replica for the table. |
| `Update` | [UpdateReplicationGroupMemberAction](shapes-2.md#updatereplicationgroupmemberaction) | no |  | The parameters required for updating a replica for the table. |
| `Delete` | [DeleteReplicationGroupMemberAction](shapes-1.md#deletereplicationgroupmemberaction) | no |  | The parameters required for deleting a replica for the table. |
| `Disassociate` | [DisassociateReplicationGroupMemberAction](shapes-1.md#disassociatereplicationgroupmemberaction) | no |  | The parameters for disassociating the local replica from the global table and retaining it as a standalone regional table. |

### RequestLimitExceeded

- Kind: structure (error, client)
- Throughput exceeds the current throughput quota for your account. For detailed information about why the request was throttled and the ARN of the impacted resource, find the [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) field in the returned exception. Contact [Amazon Web Services Support](https://aws.amazon.com/support) to request a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `ThrottlingReasons` | list<[ThrottlingReason](shapes-2.md#throttlingreason)> | no |  | A list of [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) that provide detailed diagnostic information about why the request was throttled. |

### ResourceInUseException

- Kind: structure (error, client)
- The operation conflicts with the resource's availability. For example:<br>- You attempted to recreate an existing table.<br>- You tried to delete a table currently in the `CREATING` state.<br>- You tried to update a resource that was already being updated.<br>When appropriate, wait for the ongoing update to complete and attempt the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The resource which is being attempted to be changed is in use. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The operation tried to access a nonexistent table or index. The resource might not be specified correctly, or its status might not be `ACTIVE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The resource which is being requested does not exist. |

### RestoreSummary

- Kind: structure
- Contains details for the restore.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceBackupArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) of the backup from which the table was restored. |
| `SourceTableArn` | string | no | length 1..1024 | The ARN of the source table of the backup that is being restored. |
| `RestoreDateTime` | timestamp | yes |  | Point in time or source backup time. |
| `RestoreInProgress` | boolean | yes |  | Indicates if a restore is in progress or not. |

### ReturnConsumedCapacity

- Kind: enum
- Determines the level of detail about either provisioned or on-demand throughput consumption that is returned in the response:<br>- `INDEXES` - The response includes the aggregate `ConsumedCapacity` for the operation, together with `ConsumedCapacity` for each table and secondary index that was accessed.<br>Note that some operations, such as `GetItem` and `BatchGetItem`, do not access any indexes at all. In these cases, specifying `INDEXES` will only return `ConsumedCapacity` information for table(s).<br>- `TOTAL` - The response includes only the aggregate `ConsumedCapacity` for the operation.<br>- `NONE` - No `ConsumedCapacity` details are included in the response.

| Value | Description |
|---|---|
| `INDEXES` |  |
| `TOTAL` |  |
| `NONE` |  |

### ReturnItemCollectionMetrics

- Kind: enum

| Value | Description |
|---|---|
| `SIZE` |  |
| `NONE` |  |

### ReturnValue

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ALL_OLD` |  |
| `UPDATED_OLD` |  |
| `ALL_NEW` |  |
| `UPDATED_NEW` |  |

### ReturnValuesOnConditionCheckFailure

- Kind: enum

| Value | Description |
|---|---|
| `ALL_OLD` |  |
| `NONE` |  |

### S3BucketSource

- Kind: structure
- The S3 bucket that is being imported from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The account number of the S3 bucket that is being imported from. If the bucket is owned by the requester this is optional. |
| `S3Bucket` | string | yes | length 0..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The S3 bucket that is being imported from. |
| `S3KeyPrefix` | string | no | length 0..1024 | The key prefix shared by all S3 Objects that are being imported. |

### S3SseAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `KMS` |  |

### SSEDescription

- Kind: structure
- The description of the server-side encryption status on the specified table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SSEStatus](shapes-2.md#ssestatus) | no |  | Represents the current state of server-side encryption. The only supported values are:<br>- `ENABLED` - Server-side encryption is enabled.<br>- `UPDATING` - Server-side encryption is being updated. |
| `SSEType` | [SSEType](shapes-2.md#ssetype) | no |  | Server-side encryption type. The only supported value is:<br>- `KMS` - Server-side encryption that uses Key Management Service. The key is stored in your account and is managed by KMS (KMS charges apply). |
| `KMSMasterKeyArn` | string | no |  | The KMS key ARN used for the KMS encryption. |
| `InaccessibleEncryptionDateTime` | timestamp | no |  | Indicates the time, in UNIX epoch date format, when DynamoDB detected that the table's KMS key was inaccessible. This attribute will automatically be cleared when DynamoDB detects that the table's KMS key is accessible again. DynamoDB will initiate the table archival process when table's KMS key remains inaccessible for more than seven days from this date. |

### SSESpecification

- Kind: structure
- Represents the settings used to enable server-side encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether server-side encryption is done using an Amazon Web Services managed key or an Amazon Web Services owned key. If enabled (true), server-side encryption type is set to `KMS` and an Amazon Web Services managed key is used (KMS charges apply). If disabled (false) or not specified, server-side encryption is set to Amazon Web Services owned key. |
| `SSEType` | [SSEType](shapes-2.md#ssetype) | no |  | Server-side encryption type. The only supported value is:<br>- `KMS` - Server-side encryption that uses Key Management Service. The key is stored in your account and is managed by KMS (KMS charges apply). |
| `KMSMasterKeyId` | string | no |  | The KMS key that should be used for the KMS encryption. To specify a key, use its key ID, Amazon Resource Name (ARN), alias name, or alias ARN. Note that you should only provide this parameter if the key is different from the default DynamoDB key `alias/aws/dynamodb`. |

### SSEStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `UPDATING` |  |

### SSEType

- Kind: enum

| Value | Description |
|---|---|
| `AES256` |  |
| `KMS` |  |

### ScalarAttributeType

- Kind: enum

| Value | Description |
|---|---|
| `S` |  |
| `N` |  |
| `B` |  |

### SearchResultItem

- Kind: structure
- A single result from a `SearchVectors` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | A map of attribute names to `AttributeValue` objects, representing the projected attributes of the item returned by the vector search. |
| `Score` | double | no | model default `0` | The similarity score for this item relative to the search vector. The interpretation depends on the distance function configured for the vector index. |

### SearchSchemaElement

- Kind: structure
- An element in the search schema of a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 0..65535 | The name of the attribute. |
| `SearchSchemaElementType` | [SearchSchemaElementType](shapes-2.md#searchschemaelementtype) | yes |  | The role of the attribute in the search schema. Valid values:<br>- `HASH` - A partition key that partitions the vector index for independent scaling. When specified, you must provide this attribute's value in the `SearchConditionExpression`.<br>- `INLINE_FILTER` - An attribute projected into the vector index for filtering at the storage layer during search. Inline filters are optional in the `SearchConditionExpression`. |

### SearchSchemaElementType

- Kind: enum

| Value | Description |
|---|---|
| `HASH` |  |
| `INLINE_FILTER` |  |

### Select

- Kind: enum

| Value | Description |
|---|---|
| `ALL_ATTRIBUTES` |  |
| `ALL_PROJECTED_ATTRIBUTES` |  |
| `SPECIFIC_ATTRIBUTES` |  |
| `COUNT` |  |

### SourceTableDetails

- Kind: structure
- Contains the details of the table when the backup was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table for which the backup was created. |
| `TableId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier for the table for which the backup was created. |
| `TableArn` | string | no | length 1..1024 | ARN of the table for which backup was created. |
| `TableSizeBytes` | long | no |  | Size of the table in bytes. Note that this is an approximate value. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | yes | length 1.. | Schema of the table. |
| `TableCreationDateTime` | timestamp | yes |  | Time when the source table was created. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | yes |  | Read IOPs and Write IOPS on the table when the backup was created. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  |  |
| `ItemCount` | long | no | range 0.. | Number of items in the table. Note that this is an approximate value. |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | Controls how you are charged for read and write throughput and how you manage capacity. This setting can be changed later.<br>- `PROVISIONED` - Sets the read/write capacity mode to `PROVISIONED`. We recommend using `PROVISIONED` for predictable workloads.<br>- `PAY_PER_REQUEST` - Sets the read/write capacity mode to `PAY_PER_REQUEST`. We recommend using `PAY_PER_REQUEST` for unpredictable workloads. |

### SourceTableFeatureDetails

- Kind: structure
- Contains the details of the features enabled on the table when the backup was created. For example, LSIs, GSIs, streams, TTL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalSecondaryIndexes` | list<[LocalSecondaryIndexInfo](shapes-1.md#localsecondaryindexinfo)> | no |  | Represents the LSI properties for the table when the backup was created. It includes the IndexName, KeySchema and Projection for the LSIs on the table at the time of backup. |
| `GlobalSecondaryIndexes` | list<[GlobalSecondaryIndexInfo](shapes-1.md#globalsecondaryindexinfo)> | no |  | Represents the GSI properties for the table when the backup was created. It includes the IndexName, KeySchema, Projection, and ProvisionedThroughput for the GSIs on the table at the time of backup. |
| `StreamDescription` | [StreamSpecification](shapes-2.md#streamspecification) | no |  | Stream settings on the table when the backup was created. |
| `TimeToLiveDescription` | [TimeToLiveDescription](shapes-2.md#timetolivedescription) | no |  | Time to Live settings on the table when the backup was created. |
| `SSEDescription` | [SSEDescription](shapes-2.md#ssedescription) | no |  | The description of the server-side encryption status on the table when the backup was created. |
| `VectorIndexes` | list<[VectorIndexInfo](shapes-2.md#vectorindexinfo)> | no |  | The vector index properties for the table at the time the backup was created, including the index name, vector attribute, dimensions, distance function, search schema, and projection. |

### StreamSpecification

- Kind: structure
- Represents the DynamoDB Streams configuration for a table in DynamoDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamEnabled` | boolean | yes |  | Indicates whether DynamoDB Streams is enabled (true) or disabled (false) on the table. |
| `StreamViewType` | [StreamViewType](shapes-2.md#streamviewtype) | no |  | When an item in the table is modified, `StreamViewType` determines what information is written to the stream for this table. Valid values for `StreamViewType` are:<br>- `KEYS_ONLY` - Only the key attributes of the modified item are written to the stream.<br>- `NEW_IMAGE` - The entire item, as it appears after it was modified, is written to the stream.<br>- `OLD_IMAGE` - The entire item, as it appeared before it was modified, is written to the stream.<br>- `NEW_AND_OLD_IMAGES` - Both the new and the old item images of the item are written to the stream. |

### StreamViewType

- Kind: enum

| Value | Description |
|---|---|
| `NEW_IMAGE` |  |
| `OLD_IMAGE` |  |
| `NEW_AND_OLD_IMAGES` |  |
| `KEYS_ONLY` |  |

### TableAlreadyExistsException

- Kind: structure (error, client)
- A target table with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TableAutoScalingDescription

- Kind: structure
- Represents the auto scaling configuration for a global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table. |
| `TableStatus` | [TableStatus](shapes-2.md#tablestatus) | no |  | The current state of the table:<br>- `CREATING` - The table is being created.<br>- `UPDATING` - The table is being updated.<br>- `DELETING` - The table is being deleted.<br>- `ACTIVE` - The table is ready for use. |
| `Replicas` | list<[ReplicaAutoScalingDescription](shapes-2.md#replicaautoscalingdescription)> | no |  | Represents replicas of the global table. |

### TableClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `STANDARD_INFREQUENT_ACCESS` |  |

### TableClassSummary

- Kind: structure
- Contains details of the table class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableClass` | [TableClass](shapes-2.md#tableclass) | no |  | The table class of the specified table. Valid values are `STANDARD` and `STANDARD_INFREQUENT_ACCESS`. |
| `LastUpdateDateTime` | timestamp | no |  | The date and time at which the table class was last updated. |

### TableCreationParameters

- Kind: structure
- The parameters for the table created as part of the import operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table created as part of the import operation. |
| `AttributeDefinitions` | list<[AttributeDefinition](shapes-1.md#attributedefinition)> | yes |  | The attributes of the table created as part of the import operation. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | yes | length 1.. | The primary key and option sort key of the table created as part of the import operation. |
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | The billing mode for provisioning the table created as part of the import operation. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  |  |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  |  |
| `SSESpecification` | [SSESpecification](shapes-2.md#ssespecification) | no |  |  |
| `GlobalSecondaryIndexes` | list<[GlobalSecondaryIndex](shapes-1.md#globalsecondaryindex)> | no |  | The Global Secondary Indexes (GSI) of the table to be created as part of the import operation. |
| `VectorIndexes` | list<[VectorIndex](shapes-2.md#vectorindex)> | no |  | The vector indexes of the table to be created as part of the import operation. |

### TableDescription

- Kind: structure
- Represents the properties of a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeDefinitions` | list<[AttributeDefinition](shapes-1.md#attributedefinition)> | no |  | An array of `AttributeDefinition` objects. Each of these objects describes one attribute in the table and index key schema.<br>Each `AttributeDefinition` object in this array is composed of:<br>- `AttributeName` - The name of the attribute.<br>- `AttributeType` - The data type for the attribute. |
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the table. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The primary key structure for the table. Each `KeySchemaElement` consists of:<br>- `AttributeName` - The name of the attribute.<br>- `KeyType` - The role of the attribute:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value.<br>For more information about primary keys, see [Primary Key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DataModel.html#DataModelPrimaryKey) in the Amazon DynamoDB Developer Guide. |
| `TableStatus` | [TableStatus](shapes-2.md#tablestatus) | no |  | The current state of the table:<br>- `CREATING` - The table is being created.<br>- `UPDATING` - The table/index configuration is being updated. The table/index remains available for data operations when `UPDATING`.<br>- `DELETING` - The table is being deleted.<br>- `ACTIVE` - The table is ready for use.<br>- `INACCESSIBLE_ENCRYPTION_CREDENTIALS` - The KMS key used to encrypt the table in inaccessible. Table operations may fail due to failure to use the KMS key. DynamoDB will initiate the table archival process when a table's KMS key remains inaccessible for more than seven days.<br>- `ARCHIVING` - The table is being archived. Operations are not allowed until archival is complete.<br>- `ARCHIVED` - The table has been archived. See the ArchivalReason for more information. |
| `CreationDateTime` | timestamp | no |  | The date and time when the table was created, in [UNIX epoch time](http://www.epochconverter.com/) format. |
| `ProvisionedThroughput` | [ProvisionedThroughputDescription](shapes-2.md#provisionedthroughputdescription) | no |  | The provisioned throughput settings for the table, consisting of read and write capacity units, along with data about increases and decreases. |
| `TableSizeBytes` | long | no |  | The total size of the specified table, in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `ItemCount` | long | no |  | The number of items in the specified table. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `TableArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the table. |
| `TableId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A unique identifier for the table, in UUID format, generated by DynamoDB when the table is created. |
| `BillingModeSummary` | [BillingModeSummary](shapes-1.md#billingmodesummary) | no |  | Contains the details for the read/write capacity mode. |
| `LocalSecondaryIndexes` | list<[LocalSecondaryIndexDescription](shapes-1.md#localsecondaryindexdescription)> | no |  | Represents one or more local secondary indexes on the table. Each index is scoped to a given partition key value. Tables with one or more local secondary indexes are subject to an item collection size limit, where the amount of data within a given item collection cannot exceed 10 GB. Each element is composed of:<br>- `IndexName` - The name of the local secondary index.<br>- `KeySchema` - Specifies the complete index key schema. The attribute names in the key schema must be between 1 and 255 characters (inclusive). The key schema must begin with the same partition key as the table.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. Each attribute specification is composed of:<br>- `ProjectionType` - One of the following:<br>- `KEYS_ONLY` - Only the index and primary keys are projected into the index.<br>- `INCLUDE` - Only the specified table attributes are projected into the index. The list of projected attributes is in `NonKeyAttributes`.<br>- `ALL` - All of the table attributes are projected into the index.<br>- `NonKeyAttributes` - A list of one or more non-key attribute names that are projected into the secondary index. The total count of attributes provided in `NonKeyAttributes`, summed across all of the secondary indexes, must not exceed 100. If you project the same attribute into two different indexes, this counts as two distinct attributes when determining the total. This limit only applies when you specify the ProjectionType of `INCLUDE`. You still can specify the ProjectionType of `ALL` to project all attributes from the source table, even if the table has more than 100 attributes.<br>- `IndexSizeBytes` - Represents the total size of the index, in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.<br>- `ItemCount` - Represents the number of items in the index. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.<br>If the table is in the `DELETING` state, no information about indexes will be returned. |
| `GlobalSecondaryIndexes` | list<[GlobalSecondaryIndexDescription](shapes-1.md#globalsecondaryindexdescription)> | no |  | The global secondary indexes, if any, on the table. Each index is scoped to a given partition key value. Each element is composed of:<br>- `Backfilling` - If true, then the index is currently in the backfilling phase. Backfilling occurs only when a new global secondary index is added to the table. It is the process by which DynamoDB populates the new index with data from the table. (This attribute does not appear for indexes that were created during a `CreateTable` operation.)<br>You can delete an index that is being created during the `Backfilling` phase when `IndexStatus` is set to CREATING and `Backfilling` is true. You can't delete the index that is being created when `IndexStatus` is set to CREATING and `Backfilling` is false. (This attribute does not appear for indexes that were created during a `CreateTable` operation.)<br>- `IndexName` - The name of the global secondary index.<br>- `IndexSizeBytes` - The total size of the global secondary index, in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.<br>- `IndexStatus` - The current status of the global secondary index:<br>- `CREATING` - The index is being created.<br>- `UPDATING` - The index is being updated.<br>- `DELETING` - The index is being deleted.<br>- `ACTIVE` - The index is ready for use.<br>- `ItemCount` - The number of items in the global secondary index. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.<br>- `KeySchema` - Specifies the complete index key schema. The attribute names in the key schema must be between 1 and 255 characters (inclusive). The key schema must begin with the same partition key as the table.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. Each attribute specification is composed of:<br>- `ProjectionType` - One of the following:<br>- `KEYS_ONLY` - Only the index and primary keys are projected into the index.<br>- `INCLUDE` - In addition to the attributes described in `KEYS_ONLY`, the secondary index will include other non-key attributes that you specify.<br>- `ALL` - All of the table attributes are projected into the index.<br>- `NonKeyAttributes` - A list of one or more non-key attribute names that are projected into the secondary index. The total count of attributes provided in `NonKeyAttributes`, summed across all of the secondary indexes, must not exceed 100. If you project the same attribute into two different indexes, this counts as two distinct attributes when determining the total. This limit only applies when you specify the ProjectionType of `INCLUDE`. You still can specify the ProjectionType of `ALL` to project all attributes from the source table, even if the table has more than 100 attributes.<br>- `ProvisionedThroughput` - The provisioned throughput settings for the global secondary index, consisting of read and write capacity units, along with data about increases and decreases.<br>If the table is in the `DELETING` state, no information about indexes will be returned. |
| `StreamSpecification` | [StreamSpecification](shapes-2.md#streamspecification) | no |  | The current DynamoDB Streams configuration for the table. |
| `LatestStreamLabel` | string | no |  | A timestamp, in ISO 8601 format, for this stream.<br>Note that `LatestStreamLabel` is not a unique identifier for the stream, because it is possible that a stream from another table might have the same timestamp. However, the combination of the following three elements is guaranteed to be unique:<br>- Amazon Web Services customer ID<br>- Table name<br>- `StreamLabel` |
| `LatestStreamArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) that uniquely identifies the latest stream for this table. |
| `GlobalTableVersion` | string | no |  | Represents the version of [global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) in use, if the table is replicated across Amazon Web Services Regions. |
| `Replicas` | list<[ReplicaDescription](shapes-2.md#replicadescription)> | no |  | Represents replicas of the table.<br>After a successful disassociation, this list is absent or empty. To confirm disassociation, also verify that `TableStatus` is `ACTIVE`. |
| `GlobalTableWitnesses` | list<[GlobalTableWitnessDescription](shapes-1.md#globaltablewitnessdescription)> | no |  | The witness Region and its current status in the MRSC global table. Only one witness Region can be configured per MRSC global table. |
| `GlobalTableSettingsReplicationMode` | [GlobalTableSettingsReplicationMode](shapes-1.md#globaltablesettingsreplicationmode) | no |  | Indicates one of the settings synchronization modes for the global table:<br>- `ENABLED`: Indicates that the settings synchronization mode for the global table is enabled.<br>- `DISABLED`: Indicates that the settings synchronization mode for the global table is disabled.<br>- `ENABLED_WITH_OVERRIDES`: This mode is set by default for a same account global table. Indicates that certain global table settings can be overridden. |
| `RestoreSummary` | [RestoreSummary](shapes-2.md#restoresummary) | no |  | Contains details for the restore. |
| `SSEDescription` | [SSEDescription](shapes-2.md#ssedescription) | no |  | The description of the server-side encryption status on the specified table. |
| `ArchivalSummary` | [ArchivalSummary](shapes-1.md#archivalsummary) | no |  | Contains information about the table archive. |
| `TableClassSummary` | [TableClassSummary](shapes-2.md#tableclasssummary) | no |  | Contains details of the table class. |
| `DeletionProtectionEnabled` | boolean | no |  | Indicates whether deletion protection is enabled (true) or disabled (false) on the table. |
| `DisassociationProtectionEnabled` | boolean | no |  | Specifies whether disassociation protection is enabled (`true`) or disabled (`false`) for the local global table replica. Protection is enabled by default. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | The maximum number of read and write units for the specified on-demand table. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. |
| `WarmThroughput` | [TableWarmThroughputDescription](shapes-2.md#tablewarmthroughputdescription) | no |  | Describes the warm throughput value of the base table. |
| `MultiRegionConsistency` | [MultiRegionConsistency](shapes-1.md#multiregionconsistency) | no |  | Indicates one of the following consistency modes for a global table:<br>- `EVENTUAL`: Indicates that the global table is configured for multi-Region eventual consistency (MREC).<br>- `STRONG`: Indicates that the global table is configured for multi-Region strong consistency (MRSC).<br>If you don't specify this field, the global table consistency mode defaults to `EVENTUAL`. For more information about global tables consistency modes, see [Consistency modes](https://docs.aws.amazon.com/V2globaltables_HowItWorks.html#V2globaltables_HowItWorks.consistency-modes) in DynamoDB developer guide. |
| `VectorIndexes` | list<[VectorIndexDescription](shapes-2.md#vectorindexdescription)> | no |  | The vector indexes, if any, on the table. Each element is composed of:<br>- `IndexName` - The name of the vector index.<br>- `IndexStatus` - The current status of the vector index: `CREATING`, `ACTIVE`, or `DELETING`.<br>- `Backfilling` - Specifies whether the index is currently backfilling. During backfill, `SearchVectors` operations might return incomplete results.<br>- `VectorAttribute` - The attribute that contains vector embeddings.<br>- `Dimensions` - The number of dimensions in each vector.<br>- `DistanceFunction` - The distance function used to calculate similarity (`COSINE`, `EUCLIDEAN`, or `DOT_PRODUCT`).<br>- `SearchSchema` - The partition key and inline filter attributes for the vector index.<br>- `Projection` - Specifies attributes that are copied (projected) from the table into the vector index.<br>- `IndexArn` - The Amazon Resource Name (ARN) that uniquely identifies the index.<br>- `IndexSizeBytes` - The total size of the vector index, in bytes. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value.<br>- `ItemCount` - The number of items indexed in the vector index. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |

### TableInUseException

- Kind: structure (error, client)
- A target table with the specified name is either being created or deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TableNotFoundException

- Kind: structure (error, client)
- A source table with the name `TableName` does not currently exist within the subscriber's account or the subscriber is operating in the wrong Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TableStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |
| `INACCESSIBLE_ENCRYPTION_CREDENTIALS` |  |
| `ARCHIVING` |  |
| `ARCHIVED` |  |
| `REPLICATION_NOT_AUTHORIZED` |  |

### TableWarmThroughputDescription

- Kind: structure
- Represents the warm throughput value (in read units per second and write units per second) of the table. Warm throughput is applicable for DynamoDB Standard-IA tables and specifies the minimum provisioned capacity maintained for immediate data access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadUnitsPerSecond` | long | no | range 1.. | Represents the base table's warm throughput value in read units per second. |
| `WriteUnitsPerSecond` | long | no | range 1.. | Represents the base table's warm throughput value in write units per second. |
| `Status` | [TableStatus](shapes-2.md#tablestatus) | no |  | Represents warm throughput value of the base table. |

### Tag

- Kind: structure
- Describes a tag. A tag is a key-value pair. You can add up to 50 tags to a single DynamoDB table.<br>Amazon Web Services-assigned tag names and values are automatically assigned the `aws:` prefix, which the user cannot assign. Amazon Web Services-assigned tag names do not count towards the tag limit of 50. User-assigned tag names have the prefix `user:` in the Cost Allocation Report. You cannot backdate the application of a tag.<br>For an overview on tagging DynamoDB resources, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tag. Tag keys are case sensitive. Each DynamoDB table can only have up to one tag with the same key. If you try to add an existing tag (same key), the existing tag value will be updated to the new value. |
| `Value` | string | yes | length 0..256 | The value of the tag. Tag values are case-sensitive and can be null. |

### ThrottlingException

- Kind: structure (error, client, HTTP 400)
- The request was denied due to request throttling. For detailed information about why the request was throttled and the ARN of the impacted resource, find the [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) field in the returned exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `throttlingReasons` | list<[ThrottlingReason](shapes-2.md#throttlingreason)> | no |  | A list of [ThrottlingReason](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_ThrottlingReason.html) that provide detailed diagnostic information about why the request was throttled. |

### ThrottlingReason

- Kind: structure
- Represents the specific reason why a DynamoDB request was throttled and the ARN of the impacted resource. This helps identify exactly what resource is being throttled, what type of operation caused it, and why the throttling occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason for throttling. The throttling reason follows a specific format: `ResourceType+OperationType+LimitType`:<br>- Resource Type (What is being throttled): Table or Index<br>- Operation Type (What kind of operation): Read or Write<br>- Limit Type (Why the throttling occurred):<br>- `ProvisionedThroughputExceeded`: The request rate is exceeding the [provisioned throughput capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) (read or write capacity units) configured for a table or a global secondary index (GSI) in provisioned capacity mode.<br>- `AccountLimitExceeded`: The request rate has caused a table or global secondary index (GSI) in on-demand mode to exceed the [per-table account-level service quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#default-limits-throughput) for read/write throughput in the current Amazon Web Services Region.<br>- `KeyRangeThroughputExceeded`: The request rate directed at a specific partition key value has exceeded the [internal partition-level throughput limits](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html), indicating uneven access patterns across the table's or GSI's key space.<br>- `MaxOnDemandThroughputExceeded`: The request rate has exceeded the [configured maximum throughput limits](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/on-demand-capacity-mode-max-throughput.html) set for a table or index in on-demand capacity mode.<br>Examples of complete throttling reasons:<br>- TableReadProvisionedThroughputExceeded<br>- IndexWriteAccountLimitExceeded<br>This helps identify exactly what resource is being throttled, what type of operation caused it, and why the throttling occurred. |
| `resource` | string | no |  | The Amazon Resource Name (ARN) of the DynamoDB table or index that experienced the throttling event. |

### TimeToLiveDescription

- Kind: structure
- The description of the Time to Live (TTL) status on the specified table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeToLiveStatus` | [TimeToLiveStatus](shapes-2.md#timetolivestatus) | no |  | The TTL status for the table. |
| `AttributeName` | string | no | length 1..255 | The name of the TTL attribute for items in the table. |

### TimeToLiveSpecification

- Kind: structure
- Represents the settings used to enable or disable Time to Live (TTL) for the specified table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether TTL is to be enabled (true) or disabled (false) on the table. |
| `AttributeName` | string | yes | length 1..255 | The name of the TTL attribute used to store the expiration time for items in the table. |

### TimeToLiveStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `DISABLING` |  |
| `ENABLED` |  |
| `DISABLED` |  |

### TransactGetItem

- Kind: structure
- Specifies an item to be retrieved as part of the transaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Get` | [Get](shapes-1.md#get) | yes |  | Contains the primary key that identifies the item to get, together with the name of the table that contains the item, and optionally the specific attributes of the item to retrieve. |

### TransactWriteItem

- Kind: structure
- A list of requests that can perform update, put, delete, or check operations on multiple items in one or more tables atomically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionCheck` | [ConditionCheck](shapes-1.md#conditioncheck) | no |  | A request to perform a check item operation. |
| `Put` | [Put](shapes-2.md#put) | no |  | A request to perform a `PutItem` operation. |
| `Delete` | [Delete](shapes-1.md#delete) | no |  | A request to perform a `DeleteItem` operation. |
| `Update` | [Update](shapes-2.md#update) | no |  | A request to perform an `UpdateItem` operation. |

### TransactionCanceledException

- Kind: structure (error, client)
- The entire transaction request was canceled.<br>DynamoDB cancels a `TransactWriteItems` request under the following circumstances:<br>- A condition in one of the condition expressions is not met.<br>- A table in the `TransactWriteItems` request is in a different account or region.<br>- More than one action in the `TransactWriteItems` operation targets the same item.<br>- There is insufficient provisioned capacity for the transaction to be completed.<br>- An item size becomes too large (larger than 400 KB), or a local secondary index (LSI) becomes too large, or a similar validation error occurs because of changes made by the transaction.<br>- There is a user error, such as an invalid data format.<br>- There is an ongoing `TransactWriteItems` operation that conflicts with a concurrent `TransactWriteItems` request. In this case the `TransactWriteItems` operation fails with a `TransactionCanceledException`.<br>DynamoDB cancels a `TransactGetItems` request under the following circumstances:<br>- There is an ongoing `TransactGetItems` operation that conflicts with a concurrent `PutItem`, `UpdateItem`, `DeleteItem` or `TransactWriteItems` request. In this case the `TransactGetItems` operation fails with a `TransactionCanceledException`.<br>- A table in the `TransactGetItems` request is in a different account or region.<br>- There is insufficient provisioned capacity for the transaction to be completed.<br>- There is a user error, such as an invalid data format.<br>Note:<br>DynamoDB lists the cancellation reasons on the `CancellationReasons` property. Transaction cancellation reasons are ordered in the order of requested items, if an item has no error it will have `None` code and `Null` message. The `None` code is returned as the literal string `"None"`, not a null or absent value; the message field is omitted entirely for an item that has no error. This is important to note when using an SDK that surfaces the code as an optional or nullable type.<br>Cancellation reason codes and possible error messages:<br>- No Errors:<br>- Code: `None`<br>- Message: `null`<br>- Conditional Check Failed:<br>- Code: `ConditionalCheckFailed`<br>- Message: The conditional request failed.<br>- Item Collection Size Limit Exceeded:<br>- Code: `ItemCollectionSizeLimitExceeded`<br>- Message: Collection size exceeded.<br>- Transaction Conflict:<br>- Code: `TransactionConflict`<br>- Message: Transaction is ongoing for the item.<br>- Provisioned Throughput Exceeded:<br>- Code: `ProvisionedThroughputExceeded`<br>- Messages:<br>- The level of configured provisioned throughput for the table was exceeded. Consider increasing your provisioning level with the UpdateTable API.<br>Note:<br>This Message is received when provisioned throughput is exceeded is on a provisioned DynamoDB table.<br>- The level of configured provisioned throughput for one or more global secondary indexes of the table was exceeded. Consider increasing your provisioning level for the under-provisioned global secondary indexes with the UpdateTable API.<br>Note:<br>This message is returned when provisioned throughput is exceeded is on a provisioned GSI.<br>- Throttling Error:<br>- Code: `ThrottlingError`<br>- Messages:<br>- Throughput exceeds the current capacity of your table or index. DynamoDB is automatically scaling your table or index so please try again shortly. If exceptions persist, check if you have a hot key: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html.<br>Note:<br>This message is returned when writes get throttled on an On-Demand table as DynamoDB is automatically scaling the table.<br>- Throughput exceeds the current capacity for one or more global secondary indexes. DynamoDB is automatically scaling your index so please try again shortly.<br>Note:<br>This message is returned when writes get throttled on an On-Demand GSI as DynamoDB is automatically scaling the GSI.<br>- Validation Error:<br>- Code: `ValidationError`<br>- Messages:<br>- One or more parameter values were invalid.<br>- The update expression attempted to update the secondary index key beyond allowed size limits.<br>- The update expression attempted to update the secondary index key to unsupported type.<br>- An operand in the update expression has an incorrect data type.<br>- Item size to update has exceeded the maximum allowed size.<br>- Number overflow. Attempting to store a number with magnitude larger than supported range.<br>- Type mismatch for attribute to update.<br>- Nesting Levels have exceeded supported limits.<br>- The document path provided in the update expression is invalid for update.<br>- The provided expression refers to an attribute that does not exist in the item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `CancellationReasons` | list<[CancellationReason](shapes-1.md#cancellationreason)> | no | length 1..100 | A list of cancellation reasons. |

### TransactionConflictException

- Kind: structure (error, client)
- Operation was rejected because there is an ongoing transaction for the item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TransactionInProgressException

- Kind: structure (error, client)
- The transaction with the given request token is already in progress.<br>Recommended Settings<br>Note:<br>This is a general recommendation for handling the `TransactionInProgressException`. These settings help ensure that the client retries will trigger completion of the ongoing `TransactWriteItems` request.<br>- Set `clientExecutionTimeout` to a value that allows at least one retry to be processed after 5 seconds have elapsed since the first attempt for the `TransactWriteItems` operation.<br>- Set `socketTimeout` to a value a little lower than the `requestTimeout` setting.<br>- `requestTimeout` should be set based on the time taken for the individual retries of a single HTTP request for your use case, but setting it to 1 second or higher should work well to reduce chances of retries and `TransactionInProgressException` errors.<br>- Use exponential backoff when retrying and tune backoff if needed.<br>Assuming [default retry policy](https://github.com/aws/aws-sdk-java/blob/fd409dee8ae23fb8953e0bb4dbde65536a7e0514/aws-java-sdk-core/src/main/java/com/amazonaws/retry/PredefinedRetryPolicies.java#L97), example timeout settings based on the guidelines above are as follows:<br>Example timeline:<br>- 0-1000 first attempt<br>- 1000-1500 first sleep/delay (default retry policy uses 500 ms as base delay for 4xx errors)<br>- 1500-2500 second attempt<br>- 2500-3500 second sleep/delay (500 \* 2, exponential backoff)<br>- 3500-4500 third attempt<br>- 4500-6500 third sleep/delay (500 \* 2^2)<br>- 6500-7500 fourth attempt (this can trigger inline recovery since 5 seconds have elapsed since the first attempt reached TC)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Update

- Kind: structure
- Represents a request to perform an `UpdateItem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | The primary key of the item to be updated. Each element consists of an attribute name and a value for that attribute. |
| `UpdateExpression` | string | yes |  | An expression that defines one or more attributes to be updated, the action to be performed on them, and new value(s) for them. |
| `TableName` | string | yes | length 1..1024 | Name of the table for the `UpdateItem` request. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional update to succeed. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | Use `ReturnValuesOnConditionCheckFailure` to get the item attributes if the `Update` condition fails. For `ReturnValuesOnConditionCheckFailure`, the valid values are: NONE and ALL_OLD. |

### UpdateGlobalSecondaryIndexAction

- Kind: structure
- Represents the new provisioned throughput settings to be applied to a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index to be updated. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Represents the provisioned throughput settings for the specified global secondary index.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | Updates the maximum number of read and write units for the specified global secondary index. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. |
| `WarmThroughput` | [WarmThroughput](shapes-2.md#warmthroughput) | no |  | Represents the warm throughput value of the new provisioned throughput settings to be applied to a global secondary index. |

### UpdateKinesisStreamingConfiguration

- Kind: structure
- Enables updating the configuration for Kinesis Streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApproximateCreationDateTimePrecision` | [ApproximateCreationDateTimePrecision](shapes-1.md#approximatecreationdatetimeprecision) | no |  | Enables updating the precision of Kinesis data stream timestamp. |

### UpdateReplicationGroupMemberAction

- Kind: structure
- Represents a replica to be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region where the replica exists. |
| `KMSMasterKeyId` | string | no |  | The KMS key of the replica that should be used for KMS encryption. To specify a key, use its key ID, Amazon Resource Name (ARN), alias name, or alias ARN. Note that you should only provide this parameter if the key is different from the default DynamoDB KMS key `alias/aws/dynamodb`. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughputOverride](shapes-2.md#provisionedthroughputoverride) | no |  | Replica-specific provisioned throughput. If not specified, uses the source table's provisioned throughput settings. |
| `OnDemandThroughputOverride` | [OnDemandThroughputOverride](shapes-1.md#ondemandthroughputoverride) | no |  | Overrides the maximum on-demand throughput for the replica table. |
| `GlobalSecondaryIndexes` | list<[ReplicaGlobalSecondaryIndex](shapes-2.md#replicaglobalsecondaryindex)> | no | length 1.. | Replica-specific global secondary index settings. |
| `TableClassOverride` | [TableClass](shapes-2.md#tableclass) | no |  | Replica-specific table class. If not specified, uses the source table's table class. |

### VectorAttributeDefinition

- Kind: structure
- The definition of a vector attribute for a vector index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..255 | The name of the vector attribute. |

### VectorCapacity

- Kind: structure
- The consumed capacity for vector index operations, including vector search request bytes and vector write request bytes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VectorSearchRequestBytes` | double | no |  | The number of vector search request bytes consumed by a `SearchVectors` operation. |
| `VectorWriteRequestBytes` | double | no |  | The number of vector write request bytes consumed when writing to a vector index. Reported for write operations that modify attributes indexed by a vector index. |

### VectorDistanceFunction

- Kind: enum

| Value | Description |
|---|---|
| `COSINE` |  |
| `DOT_PRODUCT` |  |
| `EUCLIDEAN` |  |

### VectorIndex

- Kind: structure
- Contains the configuration settings for a vector index, including the index name, vector attribute, dimensions, distance function, search schema, and projection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index. |
| `VectorAttribute` | [VectorAttributeDefinition](shapes-2.md#vectorattributedefinition) | yes |  | The vector attribute configuration for the index. |
| `SearchSchema` | list<[SearchSchemaElement](shapes-2.md#searchschemaelement)> | no | length 1.. | The search schema that defines partition key and inline filter attributes for the vector index. |
| `Projection` | [Projection](shapes-2.md#projection) | yes |  | Specifies attributes that are copied (projected) from the table into the vector index. |
| `Dimensions` | long | yes | range 1.. | The number of dimensions in each vector. |
| `DistanceFunction` | [VectorDistanceFunction](shapes-2.md#vectordistancefunction) | yes |  | The distance function used to calculate similarity between vectors. Valid values: `COSINE`, `EUCLIDEAN`, `DOT_PRODUCT`. |

### VectorIndexDescription

- Kind: structure
- Contains the current state and configuration of a vector index, including its status, size, item count, and the settings specified when the index was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index. |
| `SearchSchema` | list<[SearchSchemaElement](shapes-2.md#searchschemaelement)> | no | length 1.. | The search schema that defines partition key and inline filter attributes for the vector index. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Specifies attributes that are copied (projected) from the table into the vector index. |
| `VectorAttribute` | [VectorAttributeDefinition](shapes-2.md#vectorattributedefinition) | no |  | The vector attribute configuration for the index. |
| `Dimensions` | long | no | range 1.. | The number of dimensions in each vector. |
| `DistanceFunction` | [VectorDistanceFunction](shapes-2.md#vectordistancefunction) | no |  | The distance function used to calculate similarity between vectors. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The current state of the vector index:<br>- `CREATING` - The index is being created.<br>- `ACTIVE` - The index is ready for use.<br>- `DELETING` - The index is being deleted. |
| `Backfilling` | boolean | no |  | Specifies whether the index is currently backfilling. During backfill, `SearchVectors` operations might return incomplete results. |
| `IndexSizeBytes` | long | no |  | The total size of the vector index, in bytes. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `ItemCount` | long | no |  | The number of items indexed in the vector index. Amazon DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `IndexArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the vector index. |

### VectorIndexInfo

- Kind: structure
- Contains the configuration of a vector index as it existed at the time a backup was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index. |
| `VectorAttribute` | [VectorAttributeDefinition](shapes-2.md#vectorattributedefinition) | no |  | The vector attribute configuration for the index. |
| `SearchSchema` | list<[SearchSchemaElement](shapes-2.md#searchschemaelement)> | no | length 1.. | The search schema that defines partition key and inline filter attributes for the vector index. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Specifies attributes that are copied (projected) from the table into the vector index. |
| `Dimensions` | long | no | range 1.. | The number of dimensions in each vector. |
| `DistanceFunction` | [VectorDistanceFunction](shapes-2.md#vectordistancefunction) | no |  | The distance function used to calculate similarity between vectors. |

### VectorIndexUpdate

- Kind: structure
- A vector index to be added to or removed from a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Create` | [CreateVectorIndexAction](shapes-1.md#createvectorindexaction) | no |  | The configuration for creating a new vector index on the table. |
| `Delete` | [DeleteVectorIndexAction](shapes-1.md#deletevectorindexaction) | no |  | The configuration for deleting an existing vector index from the table. |

### WarmThroughput

- Kind: structure
- Provides visibility into the number of read and write operations your table or secondary index can instantaneously support. The settings can be modified using the `UpdateTable` operation to meet the throughput requirements of an upcoming peak event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadUnitsPerSecond` | long | no |  | Represents the number of read operations your base table can instantaneously support. |
| `WriteUnitsPerSecond` | long | no |  | Represents the number of write operations your base table can instantaneously support. |

### WitnessStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |

### WriteRequest

- Kind: structure
- Represents an operation to perform - either `DeleteItem` or `PutItem`. You can only request one of these operations, not both, in a single `WriteRequest`. If you do need to perform both of these operations, you need to provide two separate `WriteRequest` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PutRequest` | [PutRequest](shapes-2.md#putrequest) | no |  | A request to perform a `PutItem` operation. |
| `DeleteRequest` | [DeleteRequest](shapes-1.md#deleterequest) | no |  | A request to perform a `DeleteItem` operation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
