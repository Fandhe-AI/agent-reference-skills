---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json
---

# Amazon DynamoDB data types (dynamodb) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `dynamodb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json#L577-L588 (shape `BackupInUseException`, lines 577-588 of the model file, verbatim):

```json
    "com.amazonaws.dynamodb#BackupInUseException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.dynamodb#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>There is another ongoing conflicting backup control plane operation on the table.\n            The backup is either being created, deleted or restored to a table.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ApproximateCreationDateTimePrecision

- Kind: enum

| Value | Description |
|---|---|
| `MILLISECOND` |  |
| `MICROSECOND` |  |

### ArchivalSummary

- Kind: structure
- Contains details of a table archival operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivalDateTime` | timestamp | no |  | The date and time when table archival was initiated by DynamoDB, in UNIX epoch time format. |
| `ArchivalReason` | string | no |  | The reason DynamoDB archived the table. Currently, the only possible value is:<br>- `INACCESSIBLE_ENCRYPTION_CREDENTIALS` - The table was archived due to the table's KMS key being inaccessible for more than seven days. An On-Demand backup was created at the archival time. |
| `ArchivalBackupArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) of the backup the table was archived to, when applicable in the archival reason. If you wish to restore this backup to the same table name, you will need to delete the original table. |

### AttributeAction

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `PUT` |  |
| `DELETE` |  |

### AttributeDefinition

- Kind: structure
- Represents an attribute for describing the schema for the table and indexes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | yes | length 1..255 | A name for the attribute. |
| `AttributeType` | [ScalarAttributeType](shapes-2.md#scalarattributetype) | yes |  | The data type for the attribute, where:<br>- `S` - the attribute is of type String<br>- `N` - the attribute is of type Number<br>- `B` - the attribute is of type Binary |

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

### AttributeValueUpdate

- Kind: structure
- For the `UpdateItem` operation, represents the attributes to be modified, the action to perform on each, and the new value for each.<br>Note:<br>You cannot use `UpdateItem` to update any primary key attributes. Instead, you will need to delete the item, and then use `PutItem` to create a new item with new attributes.<br>Attribute values cannot be null; string and binary type attributes must have lengths greater than zero; and set type attributes must not be empty. Requests with empty values will be rejected with a `ValidationException` exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Represents the data for an attribute.<br>Each attribute value is described as a name-value pair. The name is the data type, and the value is the data itself.<br>For more information, see [Data Types](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html#HowItWorks.DataTypes) in the Amazon DynamoDB Developer Guide. |
| `Action` | [AttributeAction](shapes-1.md#attributeaction) | no |  | Specifies how to perform the update. Valid values are `PUT` (default), `DELETE`, and `ADD`. The behavior depends on whether the specified primary key already exists in the table.<br>If an item with the specified Key is found in the table:<br>- `PUT` - Adds the specified attribute to the item. If the attribute already exists, it is replaced by the new value.<br>- `DELETE` - If no value is specified, the attribute and its value are removed from the item. The data type of the specified value must match the existing value's data type.<br>If a set of values is specified, then those values are subtracted from the old set. For example, if the attribute value was the set `[a,b,c]` and the `DELETE` action specified `[a,c]`, then the final attribute value would be `[b]`. Specifying an empty set is an error.<br>- `ADD` - If the attribute does not already exist, then the attribute and its values are added to the item. If the attribute does exist, then the behavior of `ADD` depends on the data type of the attribute:<br>- If the existing attribute is a number, and if `Value` is also a number, then the `Value` is mathematically added to the existing attribute. If `Value` is a negative number, then it is subtracted from the existing attribute.<br>Note:<br>If you use `ADD` to increment or decrement a number value for an item that doesn't exist before the update, DynamoDB uses 0 as the initial value.<br>In addition, if you use `ADD` to update an existing item, and intend to increment or decrement an attribute value which does not yet exist, DynamoDB uses `0` as the initial value. For example, suppose that the item you want to update does not yet have an attribute named itemcount, but you decide to `ADD` the number `3` to this attribute anyway, even though it currently does not exist. DynamoDB will create the itemcount attribute, set its initial value to `0`, and finally add `3` to it. The result will be a new itemcount attribute in the item, with a value of `3`.<br>- If the existing data type is a set, and if the `Value` is also a set, then the `Value` is added to the existing set. (This is a set operation, not mathematical addition.) For example, if the attribute value was the set `[1,2]`, and the `ADD` action specified `[3]`, then the final attribute value would be `[1,2,3]`. An error occurs if an Add action is specified for a set attribute and the attribute type specified does not match the existing set type.<br>Both sets must have the same primitive data type. For example, if the existing data type is a set of strings, the `Value` must also be a set of strings. The same holds true for number sets and binary sets.<br>This action is only valid for an existing attribute whose data type is number or is a set. Do not use `ADD` for any other data types.<br>If no item with the specified Key is found:<br>- `PUT` - DynamoDB creates a new item with the specified primary key, and then adds the attribute.<br>- `DELETE` - Nothing happens; there is no attribute to delete.<br>- `ADD` - DynamoDB creates a new item with the supplied primary key and number (or set) for the attribute value. The only data types allowed are number, number set, string set or binary set. |

### AutoScalingPolicyDescription

- Kind: structure
- Represents the properties of the scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..256; pattern `^\p{Print}+$` | The name of the scaling policy. |
| `TargetTrackingScalingPolicyConfiguration` | [AutoScalingTargetTrackingScalingPolicyConfigurationDescription](shapes-1.md#autoscalingtargettrackingscalingpolicyconfigurationdescription) | no |  | Represents a target tracking scaling policy configuration. |

### AutoScalingPolicyUpdate

- Kind: structure
- Represents the auto scaling policy to be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..256; pattern `^\p{Print}+$` | The name of the scaling policy. |
| `TargetTrackingScalingPolicyConfiguration` | [AutoScalingTargetTrackingScalingPolicyConfigurationUpdate](shapes-1.md#autoscalingtargettrackingscalingpolicyconfigurationupdate) | yes |  | Represents a target tracking scaling policy configuration. |

### AutoScalingSettingsDescription

- Kind: structure
- Represents the auto scaling settings for a global table or global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumUnits` | long | no | range 1.. | The minimum capacity units that a global table or global secondary index should be scaled down to. |
| `MaximumUnits` | long | no | range 1.. | The maximum capacity units that a global table or global secondary index should be scaled up to. |
| `AutoScalingDisabled` | boolean | no |  | Disabled auto scaling for this global table or global secondary index. |
| `AutoScalingRoleArn` | string | no |  | Role ARN used for configuring the auto scaling policy. |
| `ScalingPolicies` | list<[AutoScalingPolicyDescription](shapes-1.md#autoscalingpolicydescription)> | no |  | Information about the scaling policies. |

### AutoScalingSettingsUpdate

- Kind: structure
- Represents the auto scaling settings to be modified for a global table or global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumUnits` | long | no | range 1.. | The minimum capacity units that a global table or global secondary index should be scaled down to. |
| `MaximumUnits` | long | no | range 1.. | The maximum capacity units that a global table or global secondary index should be scaled up to. |
| `AutoScalingDisabled` | boolean | no |  | Disabled auto scaling for this global table or global secondary index. |
| `AutoScalingRoleArn` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Role ARN used for configuring auto scaling policy. |
| `ScalingPolicyUpdate` | [AutoScalingPolicyUpdate](shapes-1.md#autoscalingpolicyupdate) | no |  | The scaling policy to apply for scaling target global table or global secondary index capacity units. |

### AutoScalingTargetTrackingScalingPolicyConfigurationDescription

- Kind: structure
- Represents the properties of a target tracking scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisableScaleIn` | boolean | no |  | Indicates whether scale in by the target tracking policy is disabled. If the value is true, scale in is disabled and the target tracking policy won't remove capacity from the scalable resource. Otherwise, scale in is enabled and the target tracking policy can remove capacity from the scalable resource. The default value is false. |
| `ScaleInCooldown` | integer | no |  | The amount of time, in seconds, after a scale in activity completes before another scale in activity can start. The cooldown period is used to block subsequent scale in requests until it has expired. You should scale in conservatively to protect your application's availability. However, if another alarm triggers a scale out policy during the cooldown period after a scale-in, application auto scaling scales out your scalable target immediately. |
| `ScaleOutCooldown` | integer | no |  | The amount of time, in seconds, after a scale out activity completes before another scale out activity can start. While the cooldown period is in effect, the capacity that has been added by the previous scale out event that initiated the cooldown is calculated as part of the desired capacity for the next scale out. You should continuously (but not excessively) scale out. |
| `TargetValue` | double | yes |  | The target value for the metric. The range is 8.515920e-109 to 1.174271e+108 (Base 10) or 2e-360 to 2e360 (Base 2). |

### AutoScalingTargetTrackingScalingPolicyConfigurationUpdate

- Kind: structure
- Represents the settings of a target tracking scaling policy that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisableScaleIn` | boolean | no |  | Indicates whether scale in by the target tracking policy is disabled. If the value is true, scale in is disabled and the target tracking policy won't remove capacity from the scalable resource. Otherwise, scale in is enabled and the target tracking policy can remove capacity from the scalable resource. The default value is false. |
| `ScaleInCooldown` | integer | no |  | The amount of time, in seconds, after a scale in activity completes before another scale in activity can start. The cooldown period is used to block subsequent scale in requests until it has expired. You should scale in conservatively to protect your application's availability. However, if another alarm triggers a scale out policy during the cooldown period after a scale-in, application auto scaling scales out your scalable target immediately. |
| `ScaleOutCooldown` | integer | no |  | The amount of time, in seconds, after a scale out activity completes before another scale out activity can start. While the cooldown period is in effect, the capacity that has been added by the previous scale out event that initiated the cooldown is calculated as part of the desired capacity for the next scale out. You should continuously (but not excessively) scale out. |
| `TargetValue` | double | yes |  | The target value for the metric. The range is 8.515920e-109 to 1.174271e+108 (Base 10) or 2e-360 to 2e360 (Base 2). |

### BackupDescription

- Kind: structure
- Contains the description of the backup created for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupDetails` | [BackupDetails](shapes-1.md#backupdetails) | no |  | Contains the details of the backup created for the table. |
| `SourceTableDetails` | [SourceTableDetails](shapes-2.md#sourcetabledetails) | no |  | Contains the details of the table when the backup was created. |
| `SourceTableFeatureDetails` | [SourceTableFeatureDetails](shapes-2.md#sourcetablefeaturedetails) | no |  | Contains the details of the features enabled on the table when the backup was created. For example, LSIs, GSIs, streams, TTL. |

### BackupDetails

- Kind: structure
- Contains the details of the backup created for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupArn` | string | yes | length 37..1024 | ARN associated with the backup. |
| `BackupName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the requested backup. |
| `BackupSizeBytes` | long | no | range 0.. | Size of the backup in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `BackupStatus` | [BackupStatus](shapes-1.md#backupstatus) | yes |  | Backup can be in one of the following states: CREATING, ACTIVE, DELETED. |
| `BackupType` | [BackupType](shapes-1.md#backuptype) | yes |  | BackupType:<br>- `USER` - You create and manage these using the on-demand backup feature.<br>- `SYSTEM` - If you delete a table with point-in-time recovery enabled, a `SYSTEM` backup is automatically created and is retained for 35 days (at no additional cost). System backups allow you to restore the deleted table to the state it was in just before the point of deletion.<br>- `AWS_BACKUP` - On-demand backup created by you from Backup service. |
| `BackupCreationDateTime` | timestamp | yes |  | Time at which the backup was created. This is the request time of the backup. |
| `BackupExpiryDateTime` | timestamp | no |  | Time at which the automatic on-demand backup created by DynamoDB will expire. This `SYSTEM` on-demand backup expires automatically 35 days after its creation. |

### BackupInUseException

- Kind: structure (error, client)
- There is another ongoing conflicting backup control plane operation on the table. The backup is either being created, deleted or restored to a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BackupNotFoundException

- Kind: structure (error, client)
- Backup not found for the given BackupARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BackupStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETED` |  |
| `AVAILABLE` |  |

### BackupSummary

- Kind: structure
- Contains details for the backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the table. |
| `TableId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique identifier for the table. |
| `TableArn` | string | no | length 1..1024 | ARN associated with the table. |
| `BackupArn` | string | no | length 37..1024 | ARN associated with the backup. |
| `BackupName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the specified backup. |
| `BackupCreationDateTime` | timestamp | no |  | Time at which the backup was created. |
| `BackupExpiryDateTime` | timestamp | no |  | Time at which the automatic on-demand backup created by DynamoDB will expire. This `SYSTEM` on-demand backup expires automatically 35 days after its creation. |
| `BackupStatus` | [BackupStatus](shapes-1.md#backupstatus) | no |  | Backup can be in one of the following states: CREATING, ACTIVE, DELETED. |
| `BackupType` | [BackupType](shapes-1.md#backuptype) | no |  | BackupType:<br>- `USER` - You create and manage these using the on-demand backup feature.<br>- `SYSTEM` - If you delete a table with point-in-time recovery enabled, a `SYSTEM` backup is automatically created and is retained for 35 days (at no additional cost). System backups allow you to restore the deleted table to the state it was in just before the point of deletion.<br>- `AWS_BACKUP` - On-demand backup created by you from Backup service. |
| `BackupSizeBytes` | long | no | range 0.. | Size of the backup in bytes. |

### BackupType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |
| `AWS_BACKUP` |  |

### BackupTypeFilter

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `SYSTEM` |  |
| `AWS_BACKUP` |  |
| `ALL` |  |

### BatchStatementError

- Kind: structure
- An error associated with a statement in a PartiQL batch that was run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [BatchStatementErrorCodeEnum](shapes-1.md#batchstatementerrorcodeenum) | no |  | The error code associated with the failed PartiQL batch statement. |
| `Message` | string | no |  | The error message associated with the PartiQL batch response. |
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The item which caused the condition check to fail. This will be set if ReturnValuesOnConditionCheckFailure is specified as `ALL_OLD`. |

### BatchStatementErrorCodeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ConditionalCheckFailed` |  |
| `ItemCollectionSizeLimitExceeded` |  |
| `RequestLimitExceeded` |  |
| `ValidationError` |  |
| `ProvisionedThroughputExceeded` |  |
| `TransactionConflict` |  |
| `ThrottlingError` |  |
| `InternalServerError` |  |
| `ResourceNotFound` |  |
| `AccessDenied` |  |
| `DuplicateItem` |  |

### BatchStatementRequest

- Kind: structure
- A PartiQL batch statement request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Statement` | string | yes | length 1..8192 | A valid PartiQL statement. |
| `Parameters` | list<[AttributeValue](shapes-1.md#attributevalue)> | no | length 1.. | The parameters associated with a PartiQL statement in the batch request. |
| `ConsistentRead` | boolean | no |  | The read consistency of the PartiQL batch request. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | An optional parameter that returns the item attributes for a PartiQL batch request operation that failed a condition check.<br>There is no additional cost associated with requesting a return value aside from the small network and processing overhead of receiving a larger response. No read capacity units are consumed. |

### BatchStatementResponse

- Kind: structure
- A PartiQL batch statement response..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [BatchStatementError](shapes-1.md#batchstatementerror) | no |  | The error associated with a failed PartiQL batch statement. |
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The table name associated with a failed PartiQL batch statement. |
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | A DynamoDB item associated with a BatchStatementResponse |

### BillingMode

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONED` |  |
| `PAY_PER_REQUEST` |  |

### BillingModeSummary

- Kind: structure
- Contains the details for the read/write capacity mode. This page talks about `PROVISIONED` and `PAY_PER_REQUEST` billing modes. For more information about these modes, see [Read/write capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadWriteCapacityMode.html).<br>Note:<br>You may need to switch to on-demand mode at least once in order to return a `BillingModeSummary` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingMode` | [BillingMode](shapes-1.md#billingmode) | no |  | Controls how you are charged for read and write throughput and how you manage capacity. This setting can be changed later.<br>- `PROVISIONED` - Sets the read/write capacity mode to `PROVISIONED`. We recommend using `PROVISIONED` for predictable workloads.<br>- `PAY_PER_REQUEST` - Sets the read/write capacity mode to `PAY_PER_REQUEST`. We recommend using `PAY_PER_REQUEST` for unpredictable workloads. |
| `LastUpdateToPayPerRequestDateTime` | timestamp | no |  | Represents the time when `PAY_PER_REQUEST` was last set as the read/write capacity mode. |

### BulkOperationBytes

- Kind: structure
- Contains the bulk put bytes used during a bulk operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkPutBytes` | long | no | range 0.. | The number of bulk put bytes. |

### BulkOperationDescription

- Kind: structure
- Contains detailed information about a bulk operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkOperationArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) of the bulk operation. |
| `BulkOperationStatus` | [BulkOperationStatus](shapes-1.md#bulkoperationstatus) | no |  | The current status of the bulk operation can be one of the following values:<br>IN_PROGRESS<br>DynamoDB is processing the input.<br>COMPLETED<br>The bulk operation finished without parsing or validation errors. Condition-check failures do not cause the operation to complete with errors.<br>COMPLETED_WITH_ERRORS<br>The bulk operation finished, but DynamoDB couldn't process at least one input item because of a parsing or validation error. When you enable `ERROR` output, DynamoDB writes the details to the configured Amazon S3 output location.<br>CANCELLING<br>DynamoDB accepted a cancellation request and is stopping the operation.<br>CANCELLED<br>DynamoDB stopped the operation after a cancellation request.<br>FAILED<br>The bulk operation failed. DynamoDB might write some items before the operation reaches this status. See [FailureCode](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BulkOperationDescription.html#DDB-Type-BulkOperationDescription-FailureCode) and [FailureMessage](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BulkOperationDescription.html#DDB-Type-BulkOperationDescription-FailureMessage) for details. |
| `TableDetails` | list<[BulkOperationTableDetail](shapes-1.md#bulkoperationtabledetail)> | no |  | A list containing identifying information for the table targeted by the bulk operation. |
| `ClientToken` | string | no | pattern `^[^\$]+$` | The idempotency token associated with the start request. |
| `InputS3Configuration` | [InputS3Configuration](shapes-1.md#inputs3configuration) | no |  | The Amazon S3 input configuration associated with the bulk operation. |
| `OutputS3Configuration` | [OutputS3Configuration](shapes-2.md#outputs3configuration) | no |  | The Amazon S3 output configuration associated with the bulk operation. |
| `StartTime` | timestamp | no |  | The time when DynamoDB accepted the start request. |
| `EndTime` | timestamp | no |  | The time when the operation reached a terminal status. DynamoDB omits this value while the operation remains in progress. |
| `ProcessedItemCount` | long | no | range 0..; model default `0` | The number of input items that DynamoDB has processed. This count includes successful writes, parsing or validation failures, and condition-check failures. |
| `ProcessedInputBytes` | long | no | range 0.. | The number of bytes that DynamoDB has read from the Amazon S3 input objects. |
| `TotalInputBytes` | long | no | range 0.. | The total size, in bytes, of the Amazon S3 input objects. DynamoDB omits this value until the initial input-size calculation completes. |
| `BulkOperationUsage` | list<[BulkOperationUsage](shapes-1.md#bulkoperationusage)> | no |  | Usage information for the table and its indexes. |
| `FailedItemCount` | long | no | range 0..; model default `0` | The number of processed input items that failed because of parsing or validation errors. This count is included in `ProcessedItemCount`. Condition-check failures do not increase this count. |
| `FailureCode` | string | no |  | A code that identifies why the bulk operation failed or was cancelled. DynamoDB returns this value only when `BulkOperationStatus` is `FAILED` or `CANCELLED`. |
| `FailureMessage` | string | no |  | A message that describes why the bulk operation failed or was cancelled. DynamoDB returns this value only when `BulkOperationStatus` is `FAILED` or `CANCELLED`. |
| `MaxWriteRequestUnits` | long | no | range 1024.. | The maximum write request unit rate configured for the bulk operation. |
| `PerformanceTier` | [BulkOperationPerformanceTier](shapes-1.md#bulkoperationperformancetier) | no |  | The performance tier selected for the bulk operation. Valid values are `STANDARD` and `ACCELERATED`. If the start request omitted this value, DynamoDB uses `STANDARD`. |

### BulkOperationInputFormat

- Kind: enum

| Value | Description |
|---|---|
| `DYNAMODB_JSON` |  |
| `ION` |  |

### BulkOperationPerformanceTier

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `ACCELERATED` |  |

### BulkOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERRORS` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `FAILED` |  |

### BulkOperationSummary

- Kind: structure
- Contains summary information about a bulk operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkOperationArn` | string | yes | length 37..1024 | The Amazon Resource Name (ARN) of the bulk operation. |
| `BulkOperationStatus` | [BulkOperationStatus](shapes-1.md#bulkoperationstatus) | yes |  | The current status of the bulk operation. |
| `StartTime` | timestamp | yes |  | The time when DynamoDB accepted the start request. |
| `EndTime` | timestamp | no |  | The time when the operation reached a terminal status. DynamoDB omits this value while the operation remains in progress. |

### BulkOperationTableDetail

- Kind: structure
- Contains identifying information for a table associated with a bulk operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..1024 | The name or ARN of the table associated with the bulk operation. |
| `TableId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the table associated with the bulk operation. |

### BulkOperationUsage

- Kind: structure
- Contains the bytes used during a bulk operation, including a breakdown for the table and its indexes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..1024 | The name or ARN of the table associated with the reported usage. |
| `BulkPutBytes` | long | no | range 0.. | The total number of bulk put bytes used by the operation. This value excludes bulk put vector bytes. |
| `Table` | [BulkOperationBytes](shapes-1.md#bulkoperationbytes) | no |  | The number of bulk put bytes for the table, excluding its indexes. |
| `LocalSecondaryIndexes` | map<string, [BulkOperationBytes](shapes-1.md#bulkoperationbytes)> | no |  | The bulk put bytes used on each local secondary index affected by the operation, keyed by index name. |
| `GlobalSecondaryIndexes` | map<string, [BulkOperationBytes](shapes-1.md#bulkoperationbytes)> | no |  | The bulk put bytes used on each global secondary index affected by the operation, keyed by index name. |
| `VectorIndexes` | map<string, [BulkOperationVectorBytes](shapes-1.md#bulkoperationvectorbytes)> | no |  | The bulk put vector bytes used on each vector index affected by the operation, keyed by index name. |

### BulkOperationVectorBytes

- Kind: structure
- Contains the bulk put vector bytes used by a vector index during a bulk operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BulkPutVectorBytes` | long | no | range 0.. | The number of bulk put vector bytes used on the vector index. |

### CancellationReason

- Kind: structure
- An ordered list of errors for each item in the request which caused the transaction to get cancelled. The values of the list are ordered according to the ordering of the `TransactWriteItems` request parameter. If no error occurred for the associated item an error with a Null code and Null message will be present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | Item in the request which caused the transaction to get cancelled. |
| `Code` | string | no |  | Status code for the result of the cancelled transaction. |
| `Message` | string | no |  | Cancellation reason message description. |

### Capacity

- Kind: structure
- Represents the amount of provisioned throughput capacity consumed on a table or an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadCapacityUnits` | double | no |  | The total number of read capacity units consumed on a table or an index. |
| `WriteCapacityUnits` | double | no |  | The total number of write capacity units consumed on a table or an index. |
| `CapacityUnits` | double | no |  | The total number of capacity units consumed on a table or an index. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `NE` |  |
| `IN` |  |
| `LE` |  |
| `LT` |  |
| `GE` |  |
| `GT` |  |
| `BETWEEN` |  |
| `NOT_NULL` |  |
| `NULL` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |
| `BEGINS_WITH` |  |

### Condition

- Kind: structure
- Represents the selection criteria for a `Query` or `Scan` operation:<br>- For a `Query` operation, `Condition` is used for specifying the `KeyConditions` to use when querying a table or an index. For `KeyConditions`, only the following comparison operators are supported:<br>`EQ | LE | LT | GE | GT | BEGINS_WITH | BETWEEN`<br>`Condition` is also used in a `QueryFilter`, which evaluates the query results and returns only the desired values.<br>- For a `Scan` operation, `Condition` is used in a `ScanFilter`, which evaluates the scan results and returns only the desired values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeValueList` | list<[AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values to evaluate against the supplied attribute. The number of values in the list depends on the `ComparisonOperator` being used.<br>For type Number, value comparisons are numeric.<br>String value comparisons for greater than, equals, or less than are based on ASCII character code values. For example, `a` is greater than `A`, and `a` is greater than `B`. For a list of code values, see [http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters](http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters).<br>For Binary, DynamoDB treats each byte of the binary data as unsigned when it compares binary values. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | A comparator for evaluating attributes. For example, equals, greater than, less than, etc.<br>The following comparison operators are available:<br>`EQ \| NE \| LE \| LT \| GE \| GT \| NOT_NULL \| NULL \| CONTAINS \| NOT_CONTAINS \| BEGINS_WITH \| IN \| BETWEEN`<br>The following are descriptions of each comparison operator.<br>- `EQ` : Equal. `EQ` is supported for all data types, including lists and maps.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not equal `{"NS":["6", "2", "1"]}`.<br>- `NE` : Not equal. `NE` is supported for all data types, including lists and maps.<br>`AttributeValueList` can contain only one `AttributeValue` of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an `AttributeValue` of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not equal `{"NS":["6", "2", "1"]}`.<br>- `LE` : Less than or equal.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `LT` : Less than.<br>`AttributeValueList` can contain only one `AttributeValue` of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `GE` : Greater than or equal.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `GT` : Greater than.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `NOT_NULL` : The attribute exists. `NOT_NULL` is supported for all data types, including lists and maps.<br>Note:<br>This operator tests for the existence of an attribute, not its data type. If the data type of attribute "`a`" is null, and you evaluate it using `NOT_NULL`, the result is a Boolean `true`. This result is because the attribute "`a`" exists; its data type is not relevant to the `NOT_NULL` comparison operator.<br>- `NULL` : The attribute does not exist. `NULL` is supported for all data types, including lists and maps.<br>Note:<br>This operator tests for the nonexistence of an attribute, not its data type. If the data type of attribute "`a`" is null, and you evaluate it using `NULL`, the result is a Boolean `false`. This is because the attribute "`a`" exists; its data type is not relevant to the `NULL` comparison operator.<br>- `CONTAINS` : Checks for a subsequence, or value in a set.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If the target attribute of the comparison is of type String, then the operator checks for a substring match. If the target attribute of the comparison is of type Binary, then the operator looks for a subsequence of the target that matches the input. If the target attribute of the comparison is a set ("`SS`", "`NS`", or "`BS`"), then the operator evaluates to true if it finds an exact match with any member of the set.<br>CONTAINS is supported for lists: When evaluating "`a CONTAINS b`", "`a`" can be a list; however, "`b`" cannot be a set, a map, or a list.<br>- `NOT_CONTAINS` : Checks for absence of a subsequence, or absence of a value in a set.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If the target attribute of the comparison is a String, then the operator checks for the absence of a substring match. If the target attribute of the comparison is Binary, then the operator checks for the absence of a subsequence of the target that matches the input. If the target attribute of the comparison is a set ("`SS`", "`NS`", or "`BS`"), then the operator evaluates to true if it does not find an exact match with any member of the set.<br>NOT_CONTAINS is supported for lists: When evaluating "`a NOT CONTAINS b`", "`a`" can be a list; however, "`b`" cannot be a set, a map, or a list.<br>- `BEGINS_WITH` : Checks for a prefix.<br>`AttributeValueList` can contain only one `AttributeValue` of type String or Binary (not a Number or a set type). The target attribute of the comparison must be of type String or Binary (not a Number or a set type).<br>- `IN` : Checks for matching elements in a list.<br>`AttributeValueList` can contain one or more `AttributeValue` elements of type String, Number, or Binary. These attributes are compared against an existing attribute of an item. If any elements of the input are equal to the item attribute, the expression evaluates to true.<br>- `BETWEEN` : Greater than or equal to the first value, and less than or equal to the second value.<br>`AttributeValueList` must contain two `AttributeValue` elements of the same type, either String, Number, or Binary (not a set type). A target attribute matches if the target value is greater than, or equal to, the first element and less than, or equal to, the second element. If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not compare to `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`<br>For usage examples of `AttributeValueList` and `ComparisonOperator`, see [Legacy Conditional Parameters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html) in the Amazon DynamoDB Developer Guide. |

### ConditionCheck

- Kind: structure
- Represents a request to perform a check that an item exists or to check the condition of specific attributes of the item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | The primary key of the item to be checked. Each element consists of an attribute name and a value for that attribute. |
| `TableName` | string | yes | length 1..1024 | Name of the table for the check item request. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ConditionExpression` | string | yes |  | A condition that must be satisfied in order for a conditional update to succeed. For more information, see [Condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. For more information, see [Expression attribute names](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ExpressionAttributeNames.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. For more information, see [Condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) in the Amazon DynamoDB Developer Guide. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | Use `ReturnValuesOnConditionCheckFailure` to get the item attributes if the `ConditionCheck` condition fails. For `ReturnValuesOnConditionCheckFailure`, the valid values are: NONE and ALL_OLD. |

### ConditionalCheckFailedException

- Kind: structure (error, client)
- A condition specified in the operation failed to be evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The conditional request failed. |
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | Item which caused the `ConditionalCheckFailedException`. |

### ConditionalOperator

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### ConsumedCapacity

- Kind: structure
- The capacity units consumed by an operation. The data returned includes the total provisioned throughput consumed, along with statistics for the table and any indexes involved in the operation. `ConsumedCapacity` is only returned if the request asked for it. For more information, see [Provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 1..1024 | The name of the table that was affected by the operation. If you had specified the Amazon Resource Name (ARN) of a table in the input, you'll see the table ARN in the response. |
| `CapacityUnits` | double | no |  | The total number of capacity units consumed by the operation. |
| `ReadCapacityUnits` | double | no |  | The total number of read capacity units consumed by the operation. |
| `WriteCapacityUnits` | double | no |  | The total number of write capacity units consumed by the operation. |
| `Table` | [Capacity](shapes-1.md#capacity) | no |  | The amount of throughput consumed on the table affected by the operation. |
| `LocalSecondaryIndexes` | map<string, [Capacity](shapes-1.md#capacity)> | no |  | The amount of throughput consumed on each local index affected by the operation. |
| `GlobalSecondaryIndexes` | map<string, [Capacity](shapes-1.md#capacity)> | no |  | The amount of throughput consumed on each global index affected by the operation. |
| `VectorIndexes` | map<string, [VectorCapacity](shapes-2.md#vectorcapacity)> | no |  | The amount of throughput consumed on each vector index affected by the operation. Each entry contains `VectorWriteRequestBytes` (for write operations) or `VectorSearchRequestBytes` (for search operations). |

### ContinuousBackupsDescription

- Kind: structure
- Represents the continuous backups and point in time recovery settings on the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContinuousBackupsStatus` | [ContinuousBackupsStatus](shapes-1.md#continuousbackupsstatus) | yes |  | `ContinuousBackupsStatus` can be one of the following states: ENABLED, DISABLED |
| `PointInTimeRecoveryDescription` | [PointInTimeRecoveryDescription](shapes-2.md#pointintimerecoverydescription) | no |  | The description of the point in time recovery settings applied to the table. |

### ContinuousBackupsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ContinuousBackupsUnavailableException

- Kind: structure (error, client)
- Backups have not yet been enabled for this table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ContributorInsightsAction

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE` |  |
| `DISABLE` |  |

### ContributorInsightsMode

- Kind: enum

| Value | Description |
|---|---|
| `ACCESSED_AND_THROTTLED_KEYS` |  |
| `THROTTLED_KEYS` |  |

### ContributorInsightsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `FAILED` |  |

### ContributorInsightsSummary

- Kind: structure
- Represents a Contributor Insights summary entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the table associated with the summary. |
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Name of the index associated with the summary, if any. |
| `ContributorInsightsStatus` | [ContributorInsightsStatus](shapes-1.md#contributorinsightsstatus) | no |  | Describes the current status for contributor insights for the given table and index, if applicable. |
| `ContributorInsightsMode` | [ContributorInsightsMode](shapes-1.md#contributorinsightsmode) | no |  | Indicates the current mode of CloudWatch Contributor Insights, specifying whether it tracks all access and throttled events or throttled events only for the DynamoDB table or index. |

### CreateGlobalSecondaryIndexAction

- Kind: structure
- Represents a new global secondary index to be added to an existing table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index to be created. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | yes | length 1.. | The key schema for the global secondary index. Global secondary index supports up to 4 partition and up to 4 sort keys. |
| `Projection` | [Projection](shapes-2.md#projection) | yes |  | Represents attributes that are copied (projected) from the table into an index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Represents the provisioned throughput settings for the specified global secondary index.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | The maximum number of read and write units for the global secondary index being created. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. You must use either `OnDemand Throughput` or `ProvisionedThroughput` based on your table's capacity mode. |
| `WarmThroughput` | [WarmThroughput](shapes-2.md#warmthroughput) | no |  | Represents the warm throughput value (in read units per second and write units per second) when creating a secondary index. |

### CreateGlobalTableWitnessGroupMemberAction

- Kind: structure
- Specifies the action to add a new witness Region to a MRSC global table. A MRSC global table can be configured with either three replicas, or with two replicas and one witness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Amazon Web Services Region name to be added as a witness Region for the MRSC global table. The witness must be in a different Region than the replicas and within the same Region set:<br>- US Region set: US East (N. Virginia), US East (Ohio), US West (Oregon)<br>- EU Region set: Europe (Ireland), Europe (London), Europe (Paris), Europe (Frankfurt)<br>- AP Region set: Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Osaka) |

### CreateReplicaAction

- Kind: structure
- Represents a replica to be added.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region of the replica to be added. |

### CreateReplicationGroupMemberAction

- Kind: structure
- Represents a replica to be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region where the new replica will be created. |
| `KMSMasterKeyId` | string | no |  | The KMS key that should be used for KMS encryption in the new replica. To specify a key, use its key ID, Amazon Resource Name (ARN), alias name, or alias ARN. Note that you should only provide this parameter if the key is different from the default DynamoDB KMS key `alias/aws/dynamodb`. |
| `ProvisionedThroughputOverride` | [ProvisionedThroughputOverride](shapes-2.md#provisionedthroughputoverride) | no |  | Replica-specific provisioned throughput. If not specified, uses the source table's provisioned throughput settings. |
| `OnDemandThroughputOverride` | [OnDemandThroughputOverride](shapes-1.md#ondemandthroughputoverride) | no |  | The maximum on-demand throughput settings for the specified replica table being created. You can only modify `MaxReadRequestUnits`, because you can't modify `MaxWriteRequestUnits` for individual replica tables. |
| `GlobalSecondaryIndexes` | list<[ReplicaGlobalSecondaryIndex](shapes-2.md#replicaglobalsecondaryindex)> | no | length 1.. | Replica-specific global secondary index settings. |
| `TableClassOverride` | [TableClass](shapes-2.md#tableclass) | no |  | Replica-specific table class. If not specified, uses the source table's table class. |

### CreateVectorIndexAction

- Kind: structure
- A new vector index to be added to a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index. Must be unique within the table. |
| `VectorAttribute` | [VectorAttributeDefinition](shapes-2.md#vectorattributedefinition) | yes |  | The attribute that contains vector embeddings. If multiple vector indexes reference the same attribute, they must all use the same number of dimensions. |
| `SearchSchema` | list<[SearchSchemaElement](shapes-2.md#searchschemaelement)> | no | length 1.. | The partition key and inline filter attribute definitions for the vector index. |
| `Projection` | [Projection](shapes-2.md#projection) | yes |  | Specifies attributes that are copied (projected) from the table into the vector index. |
| `Dimensions` | long | yes | range 1.. | The number of dimensions in each vector. |
| `DistanceFunction` | [VectorDistanceFunction](shapes-2.md#vectordistancefunction) | yes |  | The distance function used to calculate similarity. Valid values: `COSINE`, `EUCLIDEAN`, `DOT_PRODUCT`. |

### CsvOptions

- Kind: structure
- Processing options for the CSV file being imported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Delimiter` | string | no | length 1..1; pattern `^[,;:\|\t ]$` | The delimiter used for separating items in the CSV file being imported. |
| `HeaderList` | list<string> | no | length 1..255 | List of the headers used to specify a common header for all source CSV files being imported. If this field is specified then the first line of each CSV file is treated as data instead of the header. If this field is not specified the the first line of each CSV file is treated as the header. |

### Delete

- Kind: structure
- Represents a request to perform a `DeleteItem` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | The primary key of the item to be deleted. Each element consists of an attribute name and a value for that attribute. |
| `TableName` | string | yes | length 1..1024 | Name of the table in which the item to be deleted resides. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ConditionExpression` | string | no |  | A condition that must be satisfied in order for a conditional delete to succeed. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. |
| `ReturnValuesOnConditionCheckFailure` | [ReturnValuesOnConditionCheckFailure](shapes-2.md#returnvaluesonconditioncheckfailure) | no |  | Use `ReturnValuesOnConditionCheckFailure` to get the item attributes if the `Delete` condition fails. For `ReturnValuesOnConditionCheckFailure`, the valid values are: NONE and ALL_OLD. |

### DeleteGlobalSecondaryIndexAction

- Kind: structure
- Represents a global secondary index to be deleted from an existing table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index to be deleted. |

### DeleteGlobalTableWitnessGroupMemberAction

- Kind: structure
- Specifies the action to remove a witness Region from a MRSC global table. You cannot delete a single witness from a MRSC global table - you must delete both a replica and the witness together. The deletion of both a witness and replica converts the remaining replica to a single-Region DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The witness Region name to be removed from the MRSC global table. |

### DeleteReplicaAction

- Kind: structure
- Represents a replica to be removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region of the replica to be removed. |

### DeleteReplicationGroupMemberAction

- Kind: structure
- Represents a replica to be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region where the replica exists. |

### DeleteRequest

- Kind: structure
- Represents a request to perform a `DeleteItem` operation on an item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute name to attribute values, representing the primary key of the item to delete. All of the table's primary key attributes must be specified, and their data types must match those of the table's key schema. |

### DeleteVectorIndexAction

- Kind: structure
- A vector index to be removed from a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the vector index to delete. |

### DestinationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ACTIVE` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `ENABLE_FAILED` |  |
| `UPDATING` |  |

### DisassociateReplicationGroupMemberAction

- Kind: structure
- The parameters for disassociating the local replica from a global table using Version 2019.11.21 with multi-Region eventual consistency (MREC).<br>After disassociation completes, the replica remains a standalone regional table that keeps its data, indexes, and table settings.<br>For request requirements, see [UpdateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateTable.html). For prerequisites, the protection update, and completion checks, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html) in the Amazon DynamoDB Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes |  | The Region of the replica to disassociate. Set this value to the Region where you send the `UpdateTable` request. You must use credentials for the account that owns the replica. |
| `DisassociationMode` | [DisassociationMode](shapes-1.md#disassociationmode) | yes |  | The mode for handling pending replication before disassociation completes. You must specify `WAIT_FOR_REPLICATION`. For more information, see [Disassociating a global table replica](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables-disassociate.html) in the Amazon DynamoDB Developer Guide. |

### DisassociationMode

- Kind: enum
- Specifies how pending replication is handled before a replica is disassociated. `WAIT_FOR_REPLICATION` is the only supported value.

| Value | Description |
|---|---|
| `WAIT_FOR_REPLICATION` |  |

### DuplicateItemException

- Kind: structure (error, client)
- There was an attempt to insert an item with the same primary key as an item that already exists in the DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EnableKinesisStreamingConfiguration

- Kind: structure
- Enables setting the configuration for Kinesis Streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApproximateCreationDateTimePrecision` | [ApproximateCreationDateTimePrecision](shapes-1.md#approximatecreationdatetimeprecision) | no |  | Toggle for the precision of Kinesis data stream timestamp. The values are either `MILLISECOND` or `MICROSECOND`. |

### Endpoint

- Kind: structure
- An endpoint information details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | yes |  | IP address of the endpoint. |
| `CachePeriodInMinutes` | long | yes | model default `0` | Endpoint cache time to live (TTL) value. |

### ExpectedAttributeValue

- Kind: structure
- Represents a condition to be compared with an attribute value. This condition can be used with `DeleteItem`, `PutItem`, or `UpdateItem` operations; if the comparison evaluates to true, the operation succeeds; if not, the operation fails. You can use `ExpectedAttributeValue` in one of two different ways:<br>- Use `AttributeValueList` to specify one or more values to compare against an attribute. Use `ComparisonOperator` to specify how you want to perform the comparison. If the comparison evaluates to true, then the conditional operation succeeds.<br>- Use `Value` to specify a value that DynamoDB will compare against an attribute. If the values match, then `ExpectedAttributeValue` evaluates to true and the conditional operation succeeds. Optionally, you can also set `Exists` to false, indicating that you do not expect to find the attribute value in the table. In this case, the conditional operation succeeds only if the comparison evaluates to false.<br>`Value` and `Exists` are incompatible with `AttributeValueList` and `ComparisonOperator`. Note that if you use both sets of parameters at once, DynamoDB will return a `ValidationException` exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | [AttributeValue](shapes-1.md#attributevalue) | no |  | Represents the data for the expected attribute.<br>Each attribute value is described as a name-value pair. The name is the data type, and the value is the data itself.<br>For more information, see [Data Types](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html#HowItWorks.DataTypes) in the Amazon DynamoDB Developer Guide. |
| `Exists` | boolean | no |  | Causes DynamoDB to evaluate the value before attempting a conditional operation:<br>- If `Exists` is `true`, DynamoDB will check to see if that attribute value already exists in the table. If it is found, then the operation succeeds. If it is not found, the operation fails with a `ConditionCheckFailedException`.<br>- If `Exists` is `false`, DynamoDB assumes that the attribute value does not exist in the table. If in fact the value does not exist, then the assumption is valid and the operation succeeds. If the value is found, despite the assumption that it does not exist, the operation fails with a `ConditionCheckFailedException`.<br>The default setting for `Exists` is `true`. If you supply a `Value` all by itself, DynamoDB assumes the attribute exists: You don't have to set `Exists` to `true`, because it is implied.<br>DynamoDB returns a `ValidationException` if:<br>- `Exists` is `true` but there is no `Value` to check. (You expect a value to exist, but don't specify what that value is.)<br>- `Exists` is `false` but you also provide a `Value`. (You cannot expect an attribute to have a value, while also expecting it not to exist.) |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | A comparator for evaluating attributes in the `AttributeValueList`. For example, equals, greater than, less than, etc.<br>The following comparison operators are available:<br>`EQ \| NE \| LE \| LT \| GE \| GT \| NOT_NULL \| NULL \| CONTAINS \| NOT_CONTAINS \| BEGINS_WITH \| IN \| BETWEEN`<br>The following are descriptions of each comparison operator.<br>- `EQ` : Equal. `EQ` is supported for all data types, including lists and maps.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not equal `{"NS":["6", "2", "1"]}`.<br>- `NE` : Not equal. `NE` is supported for all data types, including lists and maps.<br>`AttributeValueList` can contain only one `AttributeValue` of type String, Number, Binary, String Set, Number Set, or Binary Set. If an item contains an `AttributeValue` of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not equal `{"NS":["6", "2", "1"]}`.<br>- `LE` : Less than or equal.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `LT` : Less than.<br>`AttributeValueList` can contain only one `AttributeValue` of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `GE` : Greater than or equal.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `GT` : Greater than.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not equal `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}`.<br>- `NOT_NULL` : The attribute exists. `NOT_NULL` is supported for all data types, including lists and maps.<br>Note:<br>This operator tests for the existence of an attribute, not its data type. If the data type of attribute "`a`" is null, and you evaluate it using `NOT_NULL`, the result is a Boolean `true`. This result is because the attribute "`a`" exists; its data type is not relevant to the `NOT_NULL` comparison operator.<br>- `NULL` : The attribute does not exist. `NULL` is supported for all data types, including lists and maps.<br>Note:<br>This operator tests for the nonexistence of an attribute, not its data type. If the data type of attribute "`a`" is null, and you evaluate it using `NULL`, the result is a Boolean `false`. This is because the attribute "`a`" exists; its data type is not relevant to the `NULL` comparison operator.<br>- `CONTAINS` : Checks for a subsequence, or value in a set.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If the target attribute of the comparison is of type String, then the operator checks for a substring match. If the target attribute of the comparison is of type Binary, then the operator looks for a subsequence of the target that matches the input. If the target attribute of the comparison is a set ("`SS`", "`NS`", or "`BS`"), then the operator evaluates to true if it finds an exact match with any member of the set.<br>CONTAINS is supported for lists: When evaluating "`a CONTAINS b`", "`a`" can be a list; however, "`b`" cannot be a set, a map, or a list.<br>- `NOT_CONTAINS` : Checks for absence of a subsequence, or absence of a value in a set.<br>`AttributeValueList` can contain only one `AttributeValue` element of type String, Number, or Binary (not a set type). If the target attribute of the comparison is a String, then the operator checks for the absence of a substring match. If the target attribute of the comparison is Binary, then the operator checks for the absence of a subsequence of the target that matches the input. If the target attribute of the comparison is a set ("`SS`", "`NS`", or "`BS`"), then the operator evaluates to true if it does not find an exact match with any member of the set.<br>NOT_CONTAINS is supported for lists: When evaluating "`a NOT CONTAINS b`", "`a`" can be a list; however, "`b`" cannot be a set, a map, or a list.<br>- `BEGINS_WITH` : Checks for a prefix.<br>`AttributeValueList` can contain only one `AttributeValue` of type String or Binary (not a Number or a set type). The target attribute of the comparison must be of type String or Binary (not a Number or a set type).<br>- `IN` : Checks for matching elements in a list.<br>`AttributeValueList` can contain one or more `AttributeValue` elements of type String, Number, or Binary. These attributes are compared against an existing attribute of an item. If any elements of the input are equal to the item attribute, the expression evaluates to true.<br>- `BETWEEN` : Greater than or equal to the first value, and less than or equal to the second value.<br>`AttributeValueList` must contain two `AttributeValue` elements of the same type, either String, Number, or Binary (not a set type). A target attribute matches if the target value is greater than, or equal to, the first element and less than, or equal to, the second element. If an item contains an `AttributeValue` element of a different type than the one provided in the request, the value does not match. For example, `{"S":"6"}` does not compare to `{"N":"6"}`. Also, `{"N":"6"}` does not compare to `{"NS":["6", "2", "1"]}` |
| `AttributeValueList` | list<[AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values to evaluate against the supplied attribute. The number of values in the list depends on the `ComparisonOperator` being used.<br>For type Number, value comparisons are numeric.<br>String value comparisons for greater than, equals, or less than are based on ASCII character code values. For example, `a` is greater than `A`, and `a` is greater than `B`. For a list of code values, see [http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters](http://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters).<br>For Binary, DynamoDB treats each byte of the binary data as unsigned when it compares binary values.<br>For information on specifying data types in JSON, see [JSON Data Format](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DataFormat.html) in the Amazon DynamoDB Developer Guide. |

### ExportConflictException

- Kind: structure (error, client)
- There was a conflict when writing to the specified S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExportDescription

- Kind: structure
- Represents the properties of the exported table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) of the table export. |
| `ExportStatus` | [ExportStatus](shapes-1.md#exportstatus) | no |  | Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED. |
| `StartTime` | timestamp | no |  | The time at which the export task began. |
| `EndTime` | timestamp | no |  | The time at which the export task completed. |
| `ExportManifest` | string | no |  | The name of the manifest file for the export task. |
| `TableArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the table that was exported. |
| `TableId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Unique ID of the table that was exported. |
| `ExportTime` | timestamp | no |  | Point in time from which table data was exported. |
| `ClientToken` | string | no | pattern `^[^\$]+$` | The client token that was provided for the export task. A client token makes calls to `ExportTableToPointInTimeInput` idempotent, meaning that multiple identical calls have the same effect as one single call. |
| `S3Bucket` | string | no | length 0..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the Amazon S3 bucket containing the export. |
| `S3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account that owns the bucket containing the export. |
| `S3Prefix` | string | no | length 0..1024 | The Amazon S3 bucket prefix used as the file name and path of the exported snapshot. |
| `S3SseAlgorithm` | [S3SseAlgorithm](shapes-2.md#s3ssealgorithm) | no |  | Type of encryption used on the bucket where export data is stored. Valid values for `S3SseAlgorithm` are:<br>- `AES256` - server-side encryption with Amazon S3 managed keys<br>- `KMS` - server-side encryption with KMS managed keys |
| `S3SseKmsKeyId` | string | no | length 1..2048 | The ID of the KMS managed key used to encrypt the S3 bucket where export data is stored (if applicable). |
| `FailureCode` | string | no |  | Status code for the result of the failed export. |
| `FailureMessage` | string | no |  | Export failure reason description. |
| `ExportFormat` | [ExportFormat](shapes-1.md#exportformat) | no |  | The format of the exported data. Valid values for `ExportFormat` are `DYNAMODB_JSON` or `ION`. |
| `BilledSizeBytes` | long | no | range 0.. | The billable size of the table export. |
| `ItemCount` | long | no | range 0.. | The number of items exported. |
| `ExportType` | [ExportType](shapes-1.md#exporttype) | no |  | The type of export that was performed. Valid values are `FULL_EXPORT` or `INCREMENTAL_EXPORT`. |
| `IncrementalExportSpecification` | [IncrementalExportSpecification](shapes-1.md#incrementalexportspecification) | no |  | Optional object containing the parameters specific to an incremental export. |
| `FilterSpecification` | [FilterSpecification](shapes-1.md#filterspecification) | no |  | The filter criteria applied to the export. When present, only items that match the specified key conditions and filter expressions are included in the export output. |

### ExportFormat

- Kind: enum

| Value | Description |
|---|---|
| `DYNAMODB_JSON` |  |
| `ION` |  |

### ExportNotFoundException

- Kind: structure (error, client)
- The specified export was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### ExportSummary

- Kind: structure
- Summary information about an export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportArn` | string | no | length 37..1024 | The Amazon Resource Name (ARN) of the export. |
| `ExportStatus` | [ExportStatus](shapes-1.md#exportstatus) | no |  | Export can be in one of the following states: IN_PROGRESS, COMPLETED, or FAILED. |
| `ExportType` | [ExportType](shapes-1.md#exporttype) | no |  | The type of export that was performed. Valid values are `FULL_EXPORT` or `INCREMENTAL_EXPORT`. |

### ExportType

- Kind: enum

| Value | Description |
|---|---|
| `FULL_EXPORT` |  |
| `INCREMENTAL_EXPORT` |  |

### ExportViewType

- Kind: enum

| Value | Description |
|---|---|
| `NEW_IMAGE` |  |
| `NEW_AND_OLD_IMAGES` |  |

### FailureException

- Kind: structure
- Represents a failure a contributor insights operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExceptionName` | string | no |  | Exception name. |
| `ExceptionDescription` | string | no |  | Description of the failure. |

### FilterSpecification

- Kind: structure
- Contains the filter criteria used to limit which items are included in an export. If you don't include this parameter, all items and attributes are exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterExpression` | string | no |  | A condition that filters which items are included in the export. This parameter uses the same syntax as `FilterExpression` in `Query` and `Scan`. If you don't provide `KeyConditionExpression`, this expression can also reference key attributes. If you don't specify this parameter, all items are included in the export. |
| `ProjectionExpression` | string | no |  | The attributes you want to retrieve for items included in the export. Separate attribute names in the expression with commas. If you don't specify this parameter, all attributes are returned. |
| `KeyConditionExpression` | string | no |  | A condition expression that filters items by key values. The expression must test equality on a single partition key value and can optionally compare a sort key value. This parameter uses the same syntax as `KeyConditionExpression` in `Query`. When you provide this parameter, `FilterExpression` can only reference non-key attributes. If you don't specify this parameter, all items are eligible for export. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. For more information, see [Expression Attribute Names](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ExpressionAttributeNames.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeValues` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | One or more values that can be substituted in an expression. For more information, see [Expression Attribute Values](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ExpressionAttributeValues.html) in the Amazon DynamoDB Developer Guide. |

### Get

- Kind: structure
- Specifies an item and related attribute values to retrieve in a `TransactGetItem` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | yes |  | A map of attribute names to `AttributeValue` objects that specifies the primary key of the item to retrieve. |
| `TableName` | string | yes | length 1..1024 | The name of the table from which to retrieve the specified item. You can also provide the Amazon Resource Name (ARN) of the table in this parameter. |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes of the specified item to retrieve from the table. The attributes in the expression must be separated by commas. If no attribute names are specified, then all attributes of the specified item are returned. If any of the requested attributes are not found, they do not appear in the result. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in the ProjectionExpression parameter. |

### GlobalSecondaryIndex

- Kind: structure
- Represents the properties of a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. The name must be unique among all other indexes on this table. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | yes | length 1.. | The complete key schema for a global secondary index, which consists of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | yes |  | Represents attributes that are copied (projected) from the table into the global secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Represents the provisioned throughput settings for the specified global secondary index. You must use either `OnDemandThroughput` or `ProvisionedThroughput` based on your table's capacity mode.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | The maximum number of read and write units for the specified global secondary index. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. You must use either `OnDemandThroughput` or `ProvisionedThroughput` based on your table's capacity mode. |
| `WarmThroughput` | [WarmThroughput](shapes-2.md#warmthroughput) | no |  | Represents the warm throughput value (in read units per second and write units per second) for the specified secondary index. If you use this parameter, you must specify `ReadUnitsPerSecond`, `WriteUnitsPerSecond`, or both. |

### GlobalSecondaryIndexAutoScalingUpdate

- Kind: structure
- Represents the auto scaling settings of a global secondary index for a global table that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `ProvisionedWriteCapacityAutoScalingUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  |  |

### GlobalSecondaryIndexDescription

- Kind: structure
- Represents the properties of a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The complete key schema for a global secondary index, which consists of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Represents attributes that are copied (projected) from the table into the global secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |
| `IndexStatus` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The current state of the global secondary index:<br>- `CREATING` - The index is being created.<br>- `UPDATING` - The index is being updated.<br>- `DELETING` - The index is being deleted.<br>- `ACTIVE` - The index is ready for use. |
| `Backfilling` | boolean | no |  | Indicates whether the index is currently backfilling. Backfilling is the process of reading items from the table and determining whether they can be added to the index. (Not all items will qualify: For example, a partition key cannot have any duplicate values.) If an item can be added to the index, DynamoDB will do so. After all items have been processed, the backfilling operation is complete and `Backfilling` is false.<br>You can delete an index that is being created during the `Backfilling` phase when `IndexStatus` is set to CREATING and `Backfilling` is true. You can't delete the index that is being created when `IndexStatus` is set to CREATING and `Backfilling` is false.<br>Note:<br>For indexes that were created during a `CreateTable` operation, the `Backfilling` attribute does not appear in the `DescribeTable` output. |
| `ProvisionedThroughput` | [ProvisionedThroughputDescription](shapes-2.md#provisionedthroughputdescription) | no |  | Represents the provisioned throughput settings for the specified global secondary index.<br>For current minimum and maximum provisioned throughput values, see [Service, Account, and Table Quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Limits.html) in the Amazon DynamoDB Developer Guide. |
| `IndexSizeBytes` | long | no |  | The total size of the specified index, in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `ItemCount` | long | no |  | The number of items in the specified index. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `IndexArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the index. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  | The maximum number of read and write units for the specified global secondary index. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both. |
| `WarmThroughput` | [GlobalSecondaryIndexWarmThroughputDescription](shapes-1.md#globalsecondaryindexwarmthroughputdescription) | no |  | Represents the warm throughput value (in read units per second and write units per second) for the specified secondary index. |

### GlobalSecondaryIndexInfo

- Kind: structure
- Represents the properties of a global secondary index for the table when the backup was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The complete key schema for a global secondary index, which consists of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Represents attributes that are copied (projected) from the table into the global secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-2.md#provisionedthroughput) | no |  | Represents the provisioned throughput settings for the specified global secondary index. |
| `OnDemandThroughput` | [OnDemandThroughput](shapes-1.md#ondemandthroughput) | no |  |  |

### GlobalSecondaryIndexUpdate

- Kind: structure
- Represents one of the following:<br>- A new global secondary index to be added to an existing table.<br>- New provisioned throughput parameters for an existing global secondary index.<br>- An existing global secondary index to be removed from an existing table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Update` | [UpdateGlobalSecondaryIndexAction](shapes-2.md#updateglobalsecondaryindexaction) | no |  | The name of an existing global secondary index, along with new provisioned throughput settings to be applied to that index. |
| `Create` | [CreateGlobalSecondaryIndexAction](shapes-1.md#createglobalsecondaryindexaction) | no |  | The parameters required for creating a global secondary index on an existing table:<br>- `IndexName`<br>- `KeySchema`<br>- `AttributeDefinitions`<br>- `Projection`<br>- `ProvisionedThroughput` |
| `Delete` | [DeleteGlobalSecondaryIndexAction](shapes-1.md#deleteglobalsecondaryindexaction) | no |  | The name of an existing global secondary index to be removed. |

### GlobalSecondaryIndexWarmThroughputDescription

- Kind: structure
- The description of the warm throughput value on a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadUnitsPerSecond` | long | no | range 1.. | Represents warm throughput read units per second value for a global secondary index. |
| `WriteUnitsPerSecond` | long | no | range 1.. | Represents warm throughput write units per second value for a global secondary index. |
| `Status` | [IndexStatus](shapes-1.md#indexstatus) | no |  | Represents the warm throughput status being created or updated on a global secondary index. The status can only be `UPDATING` or `ACTIVE`. |

### GlobalTable

- Kind: structure
- Represents the properties of a global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalTableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The global table name. |
| `ReplicationGroup` | list<[Replica](shapes-2.md#replica)> | no |  | The Regions where the global table has replicas. |

### GlobalTableAlreadyExistsException

- Kind: structure (error, client)
- The specified global table already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalTableDescription

- Kind: structure
- Contains details about the global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroup` | list<[ReplicaDescription](shapes-2.md#replicadescription)> | no |  | The Regions where the global table has replicas. |
| `GlobalTableArn` | string | no |  | The unique identifier of the global table. |
| `CreationDateTime` | timestamp | no |  | The creation time of the global table. |
| `GlobalTableStatus` | [GlobalTableStatus](shapes-1.md#globaltablestatus) | no |  | The current state of the global table:<br>- `CREATING` - The global table is being created.<br>- `UPDATING` - The global table is being updated.<br>- `DELETING` - The global table is being deleted.<br>- `ACTIVE` - The global table is ready for use. |
| `GlobalTableName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The global table name. |

### GlobalTableGlobalSecondaryIndexSettingsUpdate

- Kind: structure
- Represents the settings of a global secondary index for a global table that will be modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the global secondary index. The name must be unique among all other indexes on this table. |
| `ProvisionedWriteCapacityUnits` | long | no | range 1.. | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException.` |
| `ProvisionedWriteCapacityAutoScalingSettingsUpdate` | [AutoScalingSettingsUpdate](shapes-1.md#autoscalingsettingsupdate) | no |  | Auto scaling settings for managing a global secondary index's write capacity units. |

### GlobalTableNotFoundException

- Kind: structure (error, client)
- The specified global table does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GlobalTableSettingsReplicationMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLED_WITH_OVERRIDES` |  |

### GlobalTableStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `UPDATING` |  |

### GlobalTableWitnessDescription

- Kind: structure
- Represents the properties of a witness Region in a MRSC global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the Amazon Web Services Region that serves as a witness for the MRSC global table. |
| `WitnessStatus` | [WitnessStatus](shapes-2.md#witnessstatus) | no |  | The current status of the witness Region in the MRSC global table. |

### GlobalTableWitnessGroupUpdate

- Kind: structure
- Represents one of the following:<br>- A new witness to be added to a new global table.<br>- An existing witness to be removed from an existing global table.<br>You can configure one witness per MRSC global table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Create` | [CreateGlobalTableWitnessGroupMemberAction](shapes-1.md#createglobaltablewitnessgroupmemberaction) | no |  | Specifies a witness Region to be added to a new MRSC global table. The witness must be added when creating the MRSC global table. |
| `Delete` | [DeleteGlobalTableWitnessGroupMemberAction](shapes-1.md#deleteglobaltablewitnessgroupmemberaction) | no |  | Specifies a witness Region to be removed from an existing global table. Must be done in conjunction with removing a replica. The deletion of both a witness and replica converts the remaining replica to a single-Region DynamoDB table. |

### IdempotentParameterMismatchException

- Kind: structure (error, client)
- DynamoDB rejected the request because you retried a request with a different payload but with an idempotent token that was already used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ImportConflictException

- Kind: structure (error, client)
- There was a conflict when importing from the specified S3 source. This can occur when the current import conflicts with a previous import request that had the same client token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImportNotFoundException

- Kind: structure (error, client)
- The specified import was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `FAILED` |  |

### ImportSummary

- Kind: structure
- Summary information about the source file for the import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportArn` | string | no | length 37..1024 | The Amazon Resource Number (ARN) corresponding to the import request. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | The status of the import operation. |
| `TableArn` | string | no | length 1..1024 | The Amazon Resource Number (ARN) of the table being imported into. |
| `S3BucketSource` | [S3BucketSource](shapes-2.md#s3bucketsource) | no |  | The path and S3 bucket of the source file that is being imported. This includes the S3Bucket (required), S3KeyPrefix (optional) and S3BucketOwner (optional if the bucket is owned by the requester). |
| `CloudWatchLogGroupArn` | string | no | length 1..1024 | The Amazon Resource Number (ARN) of the Cloudwatch Log Group associated with this import task. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | no |  | The format of the source data. Valid values are `CSV`, `DYNAMODB_JSON` or `ION`. |
| `StartTime` | timestamp | no |  | The time at which this import task began. |
| `EndTime` | timestamp | no |  | The time at which this import task ended. |

### ImportTableDescription

- Kind: structure
- Represents the properties of the table being imported into.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportArn` | string | no | length 37..1024 | The Amazon Resource Number (ARN) corresponding to the import request. |
| `ImportStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | The status of the import. |
| `TableArn` | string | no | length 1..1024 | The Amazon Resource Number (ARN) of the table being imported into. |
| `TableId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The table id corresponding to the table created by import table process. |
| `ClientToken` | string | no | pattern `^[^\$]+$` | The client token that was provided for the import task. Reusing the client token on retry makes a call to `ImportTable` idempotent. |
| `S3BucketSource` | [S3BucketSource](shapes-2.md#s3bucketsource) | no |  | Values for the S3 bucket the source file is imported from. Includes bucket name (required), key prefix (optional) and bucket account owner ID (optional). |
| `ErrorCount` | long | no | range 0..; model default `0` | The number of errors occurred on importing the source file into the target table. |
| `CloudWatchLogGroupArn` | string | no | length 1..1024 | The Amazon Resource Number (ARN) of the Cloudwatch Log Group associated with the target table. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | no |  | The format of the source data going into the target table. |
| `InputFormatOptions` | [InputFormatOptions](shapes-1.md#inputformatoptions) | no |  | The format options for the data that was imported into the target table. There is one value, CsvOption. |
| `InputCompressionType` | [InputCompressionType](shapes-1.md#inputcompressiontype) | no |  | The compression options for the data that has been imported into the target table. The values are NONE, GZIP, or ZSTD. |
| `TableCreationParameters` | [TableCreationParameters](shapes-2.md#tablecreationparameters) | no |  | The parameters for the new table that is being imported into. |
| `StartTime` | timestamp | no |  | The time when this import task started. |
| `EndTime` | timestamp | no |  | The time at which the creation of the table associated with this import task completed. |
| `ProcessedSizeBytes` | long | no |  | The total size of data processed from the source file, in Bytes. |
| `ProcessedItemCount` | long | no | range 0..; model default `0` | The total number of items processed from the source file. |
| `ImportedItemCount` | long | no | range 0..; model default `0` | The number of items successfully imported into the new table. |
| `FailureCode` | string | no |  | The error code corresponding to the failure that the import job ran into during execution. |
| `FailureMessage` | string | no |  | The error message corresponding to the failure that the import job ran into during execution. |

### IncrementalExportSpecification

- Kind: structure
- Optional object containing the parameters specific to an incremental export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportFromTime` | timestamp | no |  | Time in the past which provides the inclusive start range for the export table's data, counted in seconds from the start of the Unix epoch. The incremental export will reflect the table's state including and after this point in time. |
| `ExportToTime` | timestamp | no |  | Time in the past which provides the exclusive end range for the export table's data, counted in seconds from the start of the Unix epoch. The incremental export will reflect the table's state just prior to this point in time. If this is not provided, the latest time with data available will be used. |
| `ExportViewType` | [ExportViewType](shapes-1.md#exportviewtype) | no |  | The view type that was chosen for the export. Valid values are `NEW_AND_OLD_IMAGES` and `NEW_IMAGES`. The default value is `NEW_AND_OLD_IMAGES`.<br>`NEW_AND_OLD_IMAGES` exports both the new and old images of each changed item, while `NEW_IMAGES` exports only the new (latest) image. The view type you choose determines the structure of each item in the output for `insert`, `update`, and `delete` operations. For details and examples of how each view type shapes the export output, see [DynamoDB table export output format](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Output.html) in the Amazon DynamoDB Developer Guide. |

### IndexNotFoundException

- Kind: structure (error, client)
- The operation tried to access a nonexistent index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |

### InputCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `GZIP` |  |
| `ZSTD` |  |
| `NONE` |  |

### InputFormat

- Kind: enum

| Value | Description |
|---|---|
| `DYNAMODB_JSON` |  |
| `ION` |  |
| `CSV` |  |

### InputFormatOptions

- Kind: structure
- The format options for the data that was imported into the target table. There is one value, CsvOption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Csv` | [CsvOptions](shapes-1.md#csvoptions) | no |  | The options for imported source files in CSV format. The values are Delimiter and HeaderList. |

### InputS3Configuration

- Kind: structure
- Contains the Amazon S3 location and format settings for bulk operation input. The `S3Bucket` and `InputFormat` fields are required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketOwner` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the input bucket owner. If you omit this value, DynamoDB uses the Amazon Web Services account ID of the requester.<br>Note:<br>`S3BucketOwner` is required when the bucket is owned by another Amazon Web Services account. |
| `S3Bucket` | string | yes | length 0..255; pattern `^[a-z0-9A-Z]+[\.\-\w]*[a-z0-9A-Z]+$` | The name of the Amazon S3 bucket that contains the input objects. |
| `S3KeyPrefix` | string | no | length 0..1024 | An optional key prefix that limits the input to matching objects in the Amazon S3 bucket. |
| `InputFormat` | [BulkOperationInputFormat](shapes-1.md#bulkoperationinputformat) | yes |  | The format of the input objects. `DYNAMODB_JSON` uses JSON Lines, with one JSON record per line. `ION` uses a sequence of Ion structs. |
| `InputCompressionType` | [InputCompressionType](shapes-1.md#inputcompressiontype) | no |  | The compression type of the input objects. Valid values are `GZIP`, `ZSTD`, and `NONE`. If you don't specify a value, DynamoDB uses `NONE`. |

### InternalServerError

- Kind: structure (error, server)
- An error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The server encountered an internal error trying to fulfill the request. |

### InvalidEndpointException

- Kind: structure (error, client, HTTP 421)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidExportTimeException

- Kind: structure (error, client)
- The specified `ExportTime` is outside of the point in time recovery window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidRestoreTimeException

- Kind: structure (error, client)
- An invalid restore time was specified. RestoreDateTime must be between EarliestRestorableDateTime and LatestRestorableDateTime.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ItemCollectionMetrics

- Kind: structure
- Information about item collections, if any, that were affected by the operation. `ItemCollectionMetrics` is only returned if the request asked for it. If the table does not have any local secondary indexes, this information is not returned in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemCollectionKey` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | The partition key value of the item collection. This value is the same as the partition key value of the item. |
| `SizeEstimateRangeGB` | list<double> | no |  | An estimate of item collection size, in gigabytes. This value is a two-element array containing a lower bound and an upper bound for the estimate. The estimate includes the size of all the items in the table, plus the size of all attributes projected into all of the local secondary indexes on that table. Use this estimate to measure whether a local secondary index is approaching its size limit.<br>The estimate is subject to change over time; therefore, do not rely on the precision or accuracy of the estimate. |

### ItemCollectionSizeLimitExceededException

- Kind: structure (error, client)
- An item collection is too large. This exception is only returned for tables that have one or more local secondary indexes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The total size of an item collection has exceeded the maximum limit of 10 gigabytes. |

### ItemResponse

- Kind: structure
- Details for the requested item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Item` | map<string, [AttributeValue](shapes-1.md#attributevalue)> | no |  | Map of attribute data consisting of the data type and attribute value. |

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

### KeysAndAttributes

- Kind: structure
- Represents a set of primary keys and, for each key, the attributes to retrieve from the table.<br>For each primary key, you must provide all of the key attributes. For example, with a simple primary key, you only need to provide the partition key. For a composite primary key, you must provide both the partition key and the sort key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keys` | list<map<string, [AttributeValue](shapes-1.md#attributevalue)>> | yes | length 1..100 | The primary key attribute values that define the items and the attributes associated with the items. |
| `AttributesToGet` | list<string> | no | length 1.. | This is a legacy parameter. Use `ProjectionExpression` instead. For more information, see [Legacy Conditional Parameters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/LegacyConditionalParameters.html) in the Amazon DynamoDB Developer Guide. |
| `ConsistentRead` | boolean | no |  | The consistency of a read operation. If set to `true`, then a strongly consistent read is used; otherwise, an eventually consistent read is used. |
| `ProjectionExpression` | string | no |  | A string that identifies one or more attributes to retrieve from the table. These attributes can include scalars, sets, or elements of a JSON document. The attributes in the `ProjectionExpression` must be separated by commas.<br>If no attribute names are specified, then all attributes will be returned. If any of the requested attributes are not found, they will not appear in the result.<br>For more information, see [Accessing Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |
| `ExpressionAttributeNames` | map<string, string> | no |  | One or more substitution tokens for attribute names in an expression. The following are some use cases for using `ExpressionAttributeNames`:<br>- To access an attribute whose name conflicts with a DynamoDB reserved word.<br>- To create a placeholder for repeating occurrences of an attribute name in an expression.<br>- To prevent special characters in an attribute name from being misinterpreted in an expression.<br>Use the # character in an expression to dereference an attribute name. For example, consider the following attribute name:<br>- `Percentile`<br>The name of this attribute conflicts with a reserved word, so it cannot be used directly in an expression. (For the complete list of reserved words, see [Reserved Words](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ReservedWords.html) in the Amazon DynamoDB Developer Guide). To work around this, you could specify the following for `ExpressionAttributeNames`:<br>- `{"#P":"Percentile"}`<br>You could then use this substitution in an expression, as in this example:<br>- `#P = :val`<br>Note:<br>Tokens that begin with the : character are expression attribute values, which are placeholders for the actual value at runtime.<br>For more information on expression attribute names, see [Accessing Item Attributes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.AccessingItemAttributes.html) in the Amazon DynamoDB Developer Guide. |

### KinesisDataStreamDestination

- Kind: structure
- Describes a Kinesis data stream destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamArn` | string | no | length 37..1024 | The ARN for a specific Kinesis data stream. |
| `DestinationStatus` | [DestinationStatus](shapes-1.md#destinationstatus) | no |  | The current status of replication. |
| `DestinationStatusDescription` | string | no |  | The human-readable string that corresponds to the replica status. |
| `ApproximateCreationDateTimePrecision` | [ApproximateCreationDateTimePrecision](shapes-1.md#approximatecreationdatetimeprecision) | no |  | The precision of the Kinesis data stream timestamp. The values are either `MILLISECOND` or `MICROSECOND`. |

### LimitExceededException

- Kind: structure (error, client)
- There is no limit to the number of daily on-demand backups that can be taken.<br>For most purposes, up to 500 simultaneous table operations are allowed per account. These operations include `CreateTable`, `UpdateTable`, `DeleteTable`,`UpdateTimeToLive`, `RestoreTableFromBackup`, and `RestoreTableToPointInTime`.<br>When you are creating a table with one or more secondary indexes, you can have up to 250 such requests running at a time. However, if the table or index specifications are complex, then DynamoDB might temporarily reduce the number of concurrent operations.<br>When importing into DynamoDB, up to 50 simultaneous import table operations are allowed per account.<br>There is a soft account quota of 2,500 tables.<br>GetRecords was called with a value of more than 1000 for the limit request parameter.<br>More than 2 processes are reading from the same streams shard at the same time. Exceeding this limit may result in request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Too many operations for a given subscriber. |

### LocalSecondaryIndex

- Kind: structure
- Represents the properties of a local secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | yes | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | The name of the local secondary index. The name must be unique among all other indexes on this table. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | yes | length 1.. | The complete key schema for the local secondary index, consisting of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | yes |  | Represents attributes that are copied (projected) from the table into the local secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |

### LocalSecondaryIndexDescription

- Kind: structure
- Represents the properties of a local secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Represents the name of the local secondary index. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The complete key schema for the local secondary index, consisting of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Represents attributes that are copied (projected) from the table into the global secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |
| `IndexSizeBytes` | long | no |  | The total size of the specified index, in bytes. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `ItemCount` | long | no |  | The number of items in the specified index. DynamoDB updates this value approximately every six hours. Recent changes might not be reflected in this value. |
| `IndexArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the index. |

### LocalSecondaryIndexInfo

- Kind: structure
- Represents the properties of a local secondary index for the table when the backup was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | length 3..255; pattern `^[a-zA-Z0-9_.-]+$` | Represents the name of the local secondary index. |
| `KeySchema` | list<[KeySchemaElement](shapes-1.md#keyschemaelement)> | no | length 1.. | The complete key schema for a local secondary index, which consists of one or more pairs of attribute names and key types:<br>- `HASH` - partition key<br>- `RANGE` - sort key<br>Note:<br>The partition key of an item is also known as its hash attribute. The term "hash attribute" derives from DynamoDB's usage of an internal hash function to evenly distribute data items across partitions, based on their partition key values.<br>The sort key of an item is also known as its range attribute. The term "range attribute" derives from the way DynamoDB stores items with the same partition key physically close together, in sorted order by the sort key value. |
| `Projection` | [Projection](shapes-2.md#projection) | no |  | Represents attributes that are copied (projected) from the table into the global secondary index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |

### MultiRegionConsistency

- Kind: enum

| Value | Description |
|---|---|
| `EVENTUAL` |  |
| `STRONG` |  |

### OnDemandThroughput

- Kind: structure
- Sets the maximum number of read and write units for the specified on-demand table. If you use this parameter, you must specify `MaxReadRequestUnits`, `MaxWriteRequestUnits`, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxReadRequestUnits` | long | no |  | Maximum number of read request units for the specified table.<br>To specify a maximum `OnDemandThroughput` on your table, set the value of `MaxReadRequestUnits` as greater than or equal to 1. To remove the maximum `OnDemandThroughput` that is currently set on your table, set the value of `MaxReadRequestUnits` to -1. |
| `MaxWriteRequestUnits` | long | no |  | Maximum number of write request units for the specified table.<br>To specify a maximum `OnDemandThroughput` on your table, set the value of `MaxWriteRequestUnits` as greater than or equal to 1. To remove the maximum `OnDemandThroughput` that is currently set on your table, set the value of `MaxWriteRequestUnits` to -1. |

### OnDemandThroughputOverride

- Kind: structure
- Overrides the on-demand throughput settings for this replica table. If you don't specify a value for this parameter, it uses the source table's on-demand throughput settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxReadRequestUnits` | long | no |  | Maximum number of read request units for the specified replica table. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Source inconsistency: the model documentation of `IncrementalExportSpecification.ExportViewType` says "Valid values are NEW_AND_OLD_IMAGES and NEW_IMAGES"; the Amazon DynamoDB API Reference (IncrementalExportSpecification, `ExportViewType`) (https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_IncrementalExportSpecification.html, retrieved 2026-12-02) states "Valid values are `NEW_AND_OLD_IMAGES` and `NEW_IMAGE`."; the enum `ExportViewType` has `NEW_IMAGE`. The table keeps the model text.

## Related

- [README](README.md)
