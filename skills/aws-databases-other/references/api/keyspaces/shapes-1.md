---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json
---

# Amazon Keyspaces data types (keyspaces)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `keyspaces`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json#L34-L47 (shape `AutoScalingPolicy`, lines 34-47 of the model file, verbatim):

```json
    "com.amazonaws.keyspaces#AutoScalingPolicy": {
      "type": "structure",
      "members": {
        "targetTrackingScalingPolicyConfiguration": {
          "target": "com.amazonaws.keyspaces#TargetTrackingScalingPolicyConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>Auto scaling scales up capacity automatically when traffic exceeds this target utilization rate, and then back down when it falls below the target. A <code>double</code> between 20 and 90.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Amazon Keyspaces supports the <code>target tracking</code> auto scaling policy. With this policy, Amazon Keyspaces auto scaling ensures that the table's ratio of consumed to provisioned capacity stays at or near the target value that you specify. You define the target value as a percentage between 20 and 90.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | You don't have the required permissions to perform this operation. Verify your IAM permissions and try again. |

### AutoScalingPolicy

- Kind: structure
- Amazon Keyspaces supports the `target tracking` auto scaling policy. With this policy, Amazon Keyspaces auto scaling ensures that the table's ratio of consumed to provisioned capacity stays at or near the target value that you specify. You define the target value as a percentage between 20 and 90.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetTrackingScalingPolicyConfiguration` | [TargetTrackingScalingPolicyConfiguration](shapes-1.md#targettrackingscalingpolicyconfiguration) | no |  | Auto scaling scales up capacity automatically when traffic exceeds this target utilization rate, and then back down when it falls below the target. A `double` between 20 and 90. |

### AutoScalingSettings

- Kind: structure
- The optional auto scaling settings for a table with provisioned throughput capacity.<br>To turn on auto scaling for a table in `throughputMode:PROVISIONED`, you must specify the following parameters.<br>Configure the minimum and maximum capacity units. The auto scaling policy ensures that capacity never goes below the minimum or above the maximum range.<br>- `minimumUnits`: The minimum level of throughput the table should always be ready to support. The value must be between 1 and the max throughput per second quota for your account (40,000 by default).<br>- `maximumUnits`: The maximum level of throughput the table should always be ready to support. The value must be between 1 and the max throughput per second quota for your account (40,000 by default).<br>- `scalingPolicy`: Amazon Keyspaces supports the `target tracking` scaling policy. The auto scaling target is the provisioned capacity of the table.<br>- `targetTrackingScalingPolicyConfiguration`: To define the target tracking policy, you must define the target value.<br>- `targetValue`: The target utilization rate of the table. Amazon Keyspaces auto scaling ensures that the ratio of consumed capacity to provisioned capacity stays at or near this value. You define `targetValue` as a percentage. A `double` between 20 and 90. (Required)<br>- `disableScaleIn`: A `boolean` that specifies if `scale-in` is disabled or enabled for the table. This parameter is disabled by default. To turn on `scale-in`, set the `boolean` value to `FALSE`. This means that capacity for a table can be automatically scaled down on your behalf. (Optional)<br>- `scaleInCooldown`: A cooldown period in seconds between scaling activities that lets the table stabilize before another scale in activity starts. If no value is provided, the default is 0. (Optional)<br>- `scaleOutCooldown`: A cooldown period in seconds between scaling activities that lets the table stabilize before another scale out activity starts. If no value is provided, the default is 0. (Optional)<br>For more information, see [Managing throughput capacity automatically with Amazon Keyspaces auto scaling](https://docs.aws.amazon.com/keyspaces/latest/devguide/autoscaling.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScalingDisabled` | boolean | no | model default `false` | This optional parameter enables auto scaling for the table if set to `false`. |
| `minimumUnits` | long | no | range 1.. | The minimum level of throughput the table should always be ready to support. The value must be between 1 and the max throughput per second quota for your account (40,000 by default). |
| `maximumUnits` | long | no | range 1.. | Manage costs by specifying the maximum amount of throughput to provision. The value must be between 1 and the max throughput per second quota for your account (40,000 by default). |
| `scalingPolicy` | [AutoScalingPolicy](shapes-1.md#autoscalingpolicy) | no |  | Amazon Keyspaces supports the `target tracking` auto scaling policy. With this policy, Amazon Keyspaces auto scaling ensures that the table's ratio of consumed to provisioned capacity stays at or near the target value that you specify. You define the target value as a percentage between 20 and 90. |

### AutoScalingSpecification

- Kind: structure
- The optional auto scaling capacity settings for a table in provisioned capacity mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `writeCapacityAutoScaling` | [AutoScalingSettings](shapes-1.md#autoscalingsettings) | no |  | The auto scaling settings for the table's write capacity. |
| `readCapacityAutoScaling` | [AutoScalingSettings](shapes-1.md#autoscalingsettings) | no |  | The auto scaling settings for the table's read capacity. |

### CapacitySpecification

- Kind: structure
- Amazon Keyspaces has two read/write capacity modes for processing reads and writes on your tables:<br>- On-demand (default)<br>- Provisioned<br>The read/write capacity mode that you choose controls how you are charged for read and write throughput and how table throughput capacity is managed.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `throughputMode` | string | yes |  | The read/write throughput capacity mode for a table. The options are:<br>- `throughputMode:PAY_PER_REQUEST` and<br>- `throughputMode:PROVISIONED` - Provisioned capacity mode requires `readCapacityUnits` and `writeCapacityUnits` as input.<br>The default is `throughput_mode:PAY_PER_REQUEST`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide. |
| `readCapacityUnits` | long | no | range 1.. | The throughput capacity specified for `read` operations defined in `read capacity units` `(RCUs)`. |
| `writeCapacityUnits` | long | no | range 1.. | The throughput capacity specified for `write` operations defined in `write capacity units` `(WCUs)`. |

### CapacitySpecificationSummary

- Kind: structure
- The read/write throughput capacity mode for a table. The options are:<br>- `throughputMode:PAY_PER_REQUEST` and<br>- `throughputMode:PROVISIONED`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `throughputMode` | string | yes |  | The read/write throughput capacity mode for a table. The options are:<br>- `throughputMode:PAY_PER_REQUEST` and<br>- `throughputMode:PROVISIONED` - Provisioned capacity mode requires `readCapacityUnits` and `writeCapacityUnits` as input.<br>The default is `throughput_mode:PAY_PER_REQUEST`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide. |
| `readCapacityUnits` | long | no | range 1.. | The throughput capacity specified for `read` operations defined in `read capacity units` `(RCUs)`. |
| `writeCapacityUnits` | long | no | range 1.. | The throughput capacity specified for `write` operations defined in `write capacity units` `(WCUs)`. |
| `lastUpdateToPayPerRequestTimestamp` | timestamp | no |  | The timestamp of the last operation that changed the provisioned throughput capacity of a table. |

### CdcSpecification

- Kind: structure
- The settings for the CDC stream of a table. For more information about CDC streams, see [Working with change data capture (CDC) streams in Amazon Keyspaces](https://docs.aws.amazon.com/keyspaces/latest/devguide/cdc.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The status of the CDC stream. You can enable or disable a stream for a table. |
| `viewType` | string | no |  | The view type specifies the changes Amazon Keyspaces records for each changed row in the stream. After you create the stream, you can't make changes to this selection.<br>The options are:<br>- `NEW_AND_OLD_IMAGES` - both versions of the row, before and after the change. This is the default.<br>- `NEW_IMAGE` - the version of the row after the change.<br>- `OLD_IMAGE` - the version of the row before the change.<br>- `KEYS_ONLY` - the partition and clustering keys of the row that was changed. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..60 | The tags (key-value pairs) that you want to apply to the stream. |
| `propagateTags` | string | no |  | Specifies that the stream inherits the tags from the table. |

### CdcSpecificationSummary

- Kind: structure
- The settings of the CDC stream of the table. For more information about CDC streams, see [Working with change data capture (CDC) streams in Amazon Keyspaces](https://docs.aws.amazon.com/keyspaces/latest/devguide/cdc.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The status of the CDC stream. Specifies if the table has a CDC stream. |
| `viewType` | string | no |  | The view type specifies the changes Amazon Keyspaces records for each changed row in the stream. This setting can't be changed, after the stream has been created.<br>The options are:<br>- `NEW_AND_OLD_IMAGES` - both versions of the row, before and after the change. This is the default.<br>- `NEW_IMAGE` - the version of the row after the change.<br>- `OLD_IMAGE` - the version of the row before the change.<br>- `KEYS_ONLY` - the partition and clustering keys of the row that was changed. |

### ClientSideTimestamps

- Kind: structure
- The client-side timestamp setting of the table.<br>For more information, see [How it works: Amazon Keyspaces client-side timestamps](https://docs.aws.amazon.com/keyspaces/latest/devguide/client-side-timestamps-how-it-works.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Shows how to enable client-side timestamps settings for the specified table. |

### ClusteringKey

- Kind: structure
- The optional clustering column portion of your primary key determines how the data is clustered and sorted within each partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name(s) of the clustering column(s). |
| `orderBy` | string | yes |  | Sets the ascendant (`ASC`) or descendant (`DESC`) order modifier. |

### ColumnDefinition

- Kind: structure
- The names and data types of regular columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the column. |
| `type` | string | yes |  | The data type of the column. For a list of available data types, see [Data types](https://docs.aws.amazon.com/keyspaces/latest/devguide/cql.elements.html#cql.data-types) in the Amazon Keyspaces Developer Guide. |

### Comment

- Kind: structure
- An optional comment that describes the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | An optional description of the table. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Amazon Keyspaces couldn't complete the requested action. This error may occur if you try to perform an action and the same or a different action is already in progress, or if you try to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The requested operation conflicts with the current state of the resource or another concurrent operation. |

### EncryptionSpecification

- Kind: structure
- Amazon Keyspaces encrypts and decrypts the table data at rest transparently and integrates with Key Management Service for storing and managing the encryption key. You can choose one of the following KMS keys (KMS keys):<br>- Amazon Web Services owned key - This is the default encryption type. The key is owned by Amazon Keyspaces (no additional charge).<br>- Customer managed key - This key is stored in your account and is created, owned, and managed by you. You have full control over the customer managed key (KMS charges apply).<br>For more information about encryption at rest in Amazon Keyspaces, see [Encryption at rest](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Amazon Keyspaces Developer Guide.<br>For more information about KMS, see [KMS management service concepts](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The encryption option specified for the table. You can choose one of the following KMS keys (KMS keys):<br>- `type:AWS_OWNED_KMS_KEY` - This key is owned by Amazon Keyspaces.<br>- `type:CUSTOMER_MANAGED_KMS_KEY` - This key is stored in your account and is created, owned, and managed by you. This option requires the `kms_key_identifier` of the KMS key in Amazon Resource Name (ARN) format as input.<br>The default is `type:AWS_OWNED_KMS_KEY`.<br>For more information, see [Encryption at rest](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Amazon Keyspaces Developer Guide. |
| `kmsKeyIdentifier` | string | no | length 1..5096 | The Amazon Resource Name (ARN) of the customer managed KMS key, for example `kms_key_identifier:ARN`. |

### FieldDefinition

- Kind: structure
- A field definition consists out of a name and a type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128 | The identifier. |
| `type` | string | yes |  | Any supported Cassandra data type, including collections and other user-defined types that are contained in the same keyspace.<br>For more information, see [Cassandra data type support](https://docs.aws.amazon.com/keyspaces/latest/devguide/cassandra-apis.html#cassandra-data-type) in the Amazon Keyspaces Developer Guide. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Amazon Keyspaces was unable to fully process this request because of an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | An internal service error occurred. Retry your request. If the problem persists, contact Amazon Web Services Support. |

### KeyspaceSummary

- Kind: structure
- Represents the properties of a keyspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `resourceArn` | string | yes | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN). |
| `replicationStrategy` | string | yes | length 1..20 | This property specifies if a keyspace is a single Region keyspace or a multi-Region keyspace. The available values are `SINGLE_REGION` or `MULTI_REGION`. |
| `replicationRegions` | list<string> | no | length 2.. | If the `replicationStrategy` of the keyspace is `MULTI_REGION`, a list of replication Regions is returned. |

### PartitionKey

- Kind: structure
- The partition key portion of the primary key is required and determines how Amazon Keyspaces stores the data. The partition key can be a single column, or it can be a compound value composed of two or more columns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name(s) of the partition key column(s). |

### PointInTimeRecovery

- Kind: structure
- Point-in-time recovery (PITR) helps protect your Amazon Keyspaces tables from accidental write or delete operations by providing you continuous backups of your table data.<br>For more information, see [Point-in-time recovery](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The options are:<br>- `status=ENABLED`<br>- `status=DISABLED` |

### PointInTimeRecoverySummary

- Kind: structure
- The point-in-time recovery status of the specified table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Shows if point-in-time recovery is enabled or disabled for the specified table. |
| `earliestRestorableTimestamp` | timestamp | no |  | Specifies the earliest possible restore point of the table in ISO 8601 format. |

### ReplicaAutoScalingSpecification

- Kind: structure
- The auto scaling settings of a multi-Region table in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 2..25 | The Amazon Web Services Region. |
| `autoScalingSpecification` | [AutoScalingSpecification](shapes-1.md#autoscalingspecification) | no |  | The auto scaling settings for a multi-Region table in the specified Amazon Web Services Region. |

### ReplicaSpecification

- Kind: structure
- The Amazon Web Services Region specific settings of a multi-Region table.<br>For a multi-Region table, you can configure the table's read capacity differently per Amazon Web Services Region. You can do this by configuring the following parameters.<br>- `region`: The Region where these settings are applied. (Required)<br>- `readCapacityUnits`: The provisioned read capacity units. (Optional)<br>- `readCapacityAutoScaling`: The read capacity auto scaling settings for the table. (Optional)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 2..25 | The Amazon Web Services Region. |
| `readCapacityUnits` | long | no | range 1.. | The provisioned read capacity units for the multi-Region table in the specified Amazon Web Services Region. |
| `readCapacityAutoScaling` | [AutoScalingSettings](shapes-1.md#autoscalingsettings) | no |  | The read capacity auto scaling settings for the multi-Region table in the specified Amazon Web Services Region. |

### ReplicaSpecificationSummary

- Kind: structure
- The Region-specific settings of a multi-Region table in the specified Amazon Web Services Region.<br>If the multi-Region table is using provisioned capacity and has optional auto scaling policies configured, note that the Region specific summary returns both read and write capacity settings. But only Region specific read capacity settings can be configured for a multi-Region table. In a multi-Region table, your write capacity units will be synced across all Amazon Web Services Regions to ensure that there is enough capacity to replicate write events across Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | length 2..25 | The Amazon Web Services Region. |
| `status` | string | no |  | The status of the multi-Region table in the specified Amazon Web Services Region. |
| `capacitySpecification` | [CapacitySpecificationSummary](shapes-1.md#capacityspecificationsummary) | no |  |  |
| `warmThroughputSpecification` | [WarmThroughputSpecificationSummary](shapes-1.md#warmthroughputspecificationsummary) | no |  | The warm throughput settings for this replica, including the current status and configured read and write capacity units. |

### ReplicationGroupStatus

- Kind: structure
- This shows the summary status of the keyspace after a new Amazon Web Services Region was added.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 2..25 | The name of the Region that was added to the keyspace. |
| `keyspaceStatus` | string | yes |  | The status of the keyspace. |
| `tablesReplicationProgress` | string | no | length 2..7; pattern `^[0-9]{1,3}(?:[.][0-9]{1,2})?%$` | This shows the replication progress of tables in the keyspace. The value is expressed as a percentage of the newly replicated tables with status `Active` compared to the total number of tables in the keyspace. |

### ReplicationSpecification

- Kind: structure
- The replication specification of the keyspace includes:<br>- `regionList` - the Amazon Web Services Regions where the keyspace is replicated in.<br>- `replicationStrategy` - the required value is `SINGLE_REGION` or `MULTI_REGION`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationStrategy` | string | yes | length 1..20 | The `replicationStrategy` of a keyspace, the required value is `SINGLE_REGION` or `MULTI_REGION`. |
| `regionList` | list<string> | no | length 2.. | The `regionList` contains the Amazon Web Services Regions where the keyspace is replicated in. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access a keyspace, table, or type that doesn't exist. The resource might not be specified correctly, or its status might not be `ACTIVE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The specified resource was not found. Verify the resource identifier and ensure the resource exists and is in an ACTIVE state. |
| `resourceArn` | string | no | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier in the format of Amazon Resource Name (ARN) for the resource couldn't be found. |

### SchemaDefinition

- Kind: structure
- Describes the schema of the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allColumns` | list<[ColumnDefinition](shapes-1.md#columndefinition)> | yes | length 1.. | The regular columns of the table. |
| `partitionKeys` | list<[PartitionKey](shapes-1.md#partitionkey)> | yes | length 1.. | The columns that are part of the partition key of the table . |
| `clusteringKeys` | list<[ClusteringKey](shapes-1.md#clusteringkey)> | no |  | The columns that are part of the clustering key of the table. |
| `staticColumns` | list<[StaticColumn](shapes-1.md#staticcolumn)> | no |  | The columns that have been defined as `STATIC`. Static columns store values that are shared by all rows in the same partition. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The operation exceeded the service quota for this resource. For more information on service quotas, see [Quotas](https://docs.aws.amazon.com/keyspaces/latest/devguide/quotas.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The requested operation would exceed the service quota for this resource. Review the service quotas and adjust your request accordingly. |

### StaticColumn

- Kind: structure
- The static columns of the table. Static columns store values that are shared by all rows in the same partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the static column. |

### TableSummary

- Kind: structure
- Returns the name of the specified table, the keyspace it is stored in, and the unique identifier in the format of an Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that the table is stored in. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |
| `resourceArn` | string | yes | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the table in the format of an Amazon Resource Name (ARN). |

### Tag

- Kind: structure
- Describes a tag. A tag is a key-value pair. You can add up to 50 tags to a single Amazon Keyspaces resource.<br>Amazon Web Services-assigned tag names and values are automatically assigned the `aws:` prefix, which the user cannot assign. Amazon Web Services-assigned tag names do not count towards the tag limit of 50. User-assigned tag names have the prefix `user:` in the Cost Allocation Report. You cannot backdate the application of a tag.<br>For more information, see [Adding tags and labels to Amazon Keyspaces resources](https://docs.aws.amazon.com/keyspaces/latest/devguide/tagging-keyspaces.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key of the tag. Tag keys are case sensitive. Each Amazon Keyspaces resource can only have up to one tag with the same key. If you try to add an existing tag (same key), the existing tag value will be updated to the new value. |
| `value` | string | yes | length 1..256 | The value of the tag. Tag values are case-sensitive and can be null. |

### TargetTrackingScalingPolicyConfiguration

- Kind: structure
- The auto scaling policy that scales a table based on the ratio of consumed to provisioned capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `disableScaleIn` | boolean | no | model default `false` | Specifies if `scale-in` is enabled.<br>When auto scaling automatically decreases capacity for a table, the table scales in. When scaling policies are set, they can't scale in the table lower than its minimum capacity. |
| `scaleInCooldown` | integer | no | model default `0` | Specifies a `scale-in` cool down period.<br>A cooldown period in seconds between scaling activities that lets the table stabilize before another scaling activity starts. |
| `scaleOutCooldown` | integer | no | model default `0` | Specifies a scale out cool down period.<br>A cooldown period in seconds between scaling activities that lets the table stabilize before another scaling activity starts. |
| `targetValue` | double | yes | model default `0` | Specifies the target value for the target tracking auto scaling policy.<br>Amazon Keyspaces auto scaling scales up capacity automatically when traffic exceeds this target utilization rate, and then back down when it falls below the target. This ensures that the ratio of consumed capacity to provisioned capacity stays at or near this value. You define `targetValue` as a percentage. A `double` between 20 and 90. |

### TimeToLive

- Kind: structure
- Enable custom Time to Live (TTL) settings for rows and columns without setting a TTL default for the specified table.<br>For more information, see [Enabling TTL on tables](https://docs.aws.amazon.com/keyspaces/latest/devguide/TTL-how-it-works.html#ttl-howitworks_enabling) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Shows how to enable custom Time to Live (TTL) settings for the specified table. |

### ValidationException

- Kind: structure (error, client)
- The operation failed due to an invalid or malformed request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The request parameters are invalid or malformed. Review the API documentation and correct the request format. |

### WarmThroughputSpecification

- Kind: structure
- Specifies the warm throughput settings for a table. Pre-warming a table by specifying warm throughput pre-provisions read and write capacity units to help avoid capacity exceeded exceptions and reduce latency when your table starts receiving traffic.<br>For more information about pre-warming in Amazon Keyspaces, see [Pre-warm a table in Amazon Keyspaces](https://docs.aws.amazon.com/keyspaces/latest/devguide/warm-throughput.html) in the Amazon Keyspaces Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `readUnitsPerSecond` | long | no | range 1.. | The number of read capacity units per second to pre-warm the table for read capacity throughput. The minimum value is 1. |
| `writeUnitsPerSecond` | long | no | range 1.. | The number of write capacity units per second to pre-warm the table for write capacity throughput. The minimum value is 1. |

### WarmThroughputSpecificationSummary

- Kind: structure
- Contains the current warm throughput settings for a table, including the configured capacity units and the current status of the warm throughput configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `readUnitsPerSecond` | long | yes |  | The number of read capacity units per second currently configured for warm throughput. |
| `writeUnitsPerSecond` | long | yes |  | The number of write capacity units per second currently configured for warm throughput. |
| `status` | string | yes |  | The current status of the warm throughput configuration. Valid values are `AVAILABLE` when the configuration is active, and `UPDATING` when changes are being applied. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
