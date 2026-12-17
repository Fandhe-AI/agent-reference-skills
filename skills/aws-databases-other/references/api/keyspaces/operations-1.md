---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json
---

# Amazon Keyspaces operations (keyspaces)

## Signature / Usage

Operations of `keyspaces` (sdkId `Keyspaces`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateKeyspace`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: KeyspacesService.CreateKeyspace
```

## Options / Props

### `CreateKeyspace`

- The `CreateKeyspace` operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace names must be unique within each Region.<br>`CreateKeyspace` is an asynchronous operation. You can monitor the creation status of the new keyspace by using the `GetKeyspace` operation.<br>For more information, see [Create a keyspace](https://docs.aws.amazon.com/keyspaces/latest/devguide/getting-started.keyspaces.html) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.CreateKeyspace`
- CLI: `aws keyspaces create-keyspace`
- boto3: `create_keyspace` (client `keyspaces`)
- IAM actions: `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:TagResource`

Request (`CreateKeyspaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace to be created. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..60 | A list of key-value pair tags to be attached to the keyspace.<br>For more information, see [Adding tags and labels to Amazon Keyspaces resources](https://docs.aws.amazon.com/keyspaces/latest/devguide/tagging-keyspaces.html) in the Amazon Keyspaces Developer Guide. |
| `replicationSpecification` | [ReplicationSpecification](shapes-1.md#replicationspecification) | no |  | The replication specification of the keyspace includes:<br>- `replicationStrategy` - the required value is `SINGLE_REGION` or `MULTI_REGION`.<br>- `regionList` - if the `replicationStrategy` is `MULTI_REGION`, the `regionList` requires the current Region and at least one additional Amazon Web Services Region where the keyspace is going to be replicated in. |

Response (`CreateKeyspaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTable`

- The `CreateTable` operation adds a new table to the specified keyspace. Within a keyspace, table names must be unique.<br>`CreateTable` is an asynchronous operation. When the request is received, the status of the table is set to `CREATING`. You can monitor the creation status of the new table by using the `GetTable` operation, which returns the current `status` of the table. You can start using a table when the status is `ACTIVE`.<br>For more information, see [Create a table](https://docs.aws.amazon.com/keyspaces/latest/devguide/getting-started.tables.html) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.CreateTable`
- CLI: `aws keyspaces create-table`
- boto3: `create_table` (client `keyspaces`)
- IAM actions: `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:TagResource`

Request (`CreateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that the table is going to be created in. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |
| `schemaDefinition` | [SchemaDefinition](shapes-1.md#schemadefinition) | yes |  | The `schemaDefinition` consists of the following parameters.<br>For each column to be created:<br>- `name` - The name of the column.<br>- `type` - An Amazon Keyspaces data type. For more information, see [Data types](https://docs.aws.amazon.com/keyspaces/latest/devguide/cql.elements.html#cql.data-types) in the Amazon Keyspaces Developer Guide.<br>The primary key of the table consists of the following columns:<br>- `partitionKeys` - The partition key can be a single column, or it can be a compound value composed of two or more columns. The partition key portion of the primary key is required and determines how Amazon Keyspaces stores your data.<br>- `name` - The name of each partition key column.<br>- `clusteringKeys` - The optional clustering column portion of your primary key determines how the data is clustered and sorted within each partition.<br>- `name` - The name of the clustering column.<br>- `orderBy` - Sets the ascendant (`ASC`) or descendant (`DESC`) order modifier.<br>To define a column as static use `staticColumns` - Static columns store values that are shared by all rows in the same partition:<br>- `name` - The name of the column.<br>- `type` - An Amazon Keyspaces data type. |
| `comment` | [Comment](shapes-1.md#comment) | no |  | This parameter allows to enter a description of the table. |
| `capacitySpecification` | [CapacitySpecification](shapes-1.md#capacityspecification) | no |  | Specifies the read/write throughput capacity mode for the table. The options are:<br>- `throughputMode:PAY_PER_REQUEST` and<br>- `throughputMode:PROVISIONED` - Provisioned capacity mode requires `readCapacityUnits` and `writeCapacityUnits` as input.<br>The default is `throughput_mode:PAY_PER_REQUEST`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide. |
| `encryptionSpecification` | [EncryptionSpecification](shapes-1.md#encryptionspecification) | no |  | Specifies how the encryption key for encryption at rest is managed for the table. You can choose one of the following KMS key (KMS key):<br>- `type:AWS_OWNED_KMS_KEY` - This key is owned by Amazon Keyspaces.<br>- `type:CUSTOMER_MANAGED_KMS_KEY` - This key is stored in your account and is created, owned, and managed by you. This option requires the `kms_key_identifier` of the KMS key in Amazon Resource Name (ARN) format as input.<br>The default is `type:AWS_OWNED_KMS_KEY`.<br>For more information, see [Encryption at rest](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Amazon Keyspaces Developer Guide. |
| `pointInTimeRecovery` | [PointInTimeRecovery](shapes-1.md#pointintimerecovery) | no |  | Specifies if `pointInTimeRecovery` is enabled or disabled for the table. The options are:<br>- `status=ENABLED`<br>- `status=DISABLED`<br>If it's not specified, the default is `status=DISABLED`.<br>For more information, see [Point-in-time recovery](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery.html) in the Amazon Keyspaces Developer Guide. |
| `ttl` | [TimeToLive](shapes-1.md#timetolive) | no |  | Enables Time to Live custom settings for the table. The options are:<br>- `status:enabled`<br>- `status:disabled`<br>The default is `status:disabled`. After `ttl` is enabled, you can't disable it for the table.<br>For more information, see [Expiring data by using Amazon Keyspaces Time to Live (TTL)](https://docs.aws.amazon.com/keyspaces/latest/devguide/TTL.html) in the Amazon Keyspaces Developer Guide. |
| `defaultTimeToLive` | integer | no | range 0..630720000 | The default Time to Live setting in seconds for the table.<br>For more information, see [Setting the default TTL value for a table](https://docs.aws.amazon.com/keyspaces/latest/devguide/TTL-how-it-works.html#ttl-howitworks_default_ttl) in the Amazon Keyspaces Developer Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..60 | A list of key-value pair tags to be attached to the resource.<br>For more information, see [Adding tags and labels to Amazon Keyspaces resources](https://docs.aws.amazon.com/keyspaces/latest/devguide/tagging-keyspaces.html) in the Amazon Keyspaces Developer Guide. |
| `clientSideTimestamps` | [ClientSideTimestamps](shapes-1.md#clientsidetimestamps) | no |  | Enables client-side timestamps for the table. By default, the setting is disabled. You can enable client-side timestamps with the following option:<br>- `status: "enabled"`<br>Once client-side timestamps are enabled for a table, this setting cannot be disabled. |
| `autoScalingSpecification` | [AutoScalingSpecification](shapes-1.md#autoscalingspecification) | no |  | The optional auto scaling settings for a table in provisioned capacity mode. Specifies if the service can manage throughput capacity automatically on your behalf.<br>Auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and decreasing your table's read and write capacity automatically in response to application traffic. For more information, see [Managing throughput capacity automatically with Amazon Keyspaces auto scaling](https://docs.aws.amazon.com/keyspaces/latest/devguide/autoscaling.html) in the Amazon Keyspaces Developer Guide.<br>By default, auto scaling is disabled for a table. |
| `replicaSpecifications` | list<[ReplicaSpecification](shapes-1.md#replicaspecification)> | no | length 1.. | The optional Amazon Web Services Region specific settings of a multi-Region table. These settings overwrite the general settings of the table for the specified Region.<br>For a multi-Region table in provisioned capacity mode, you can configure the table's read capacity differently for each Region's replica. The write capacity, however, remains synchronized between all replicas to ensure that there's enough capacity to replicate writes across all Regions. To define the read capacity for a table replica in a specific Region, you can do so by configuring the following parameters.<br>- `region`: The Region where these settings are applied. (Required)<br>- `readCapacityUnits`: The provisioned read capacity units. (Optional)<br>- `readCapacityAutoScaling`: The read capacity auto scaling settings for the table. (Optional) |
| `cdcSpecification` | [CdcSpecification](shapes-1.md#cdcspecification) | no |  | The CDC stream settings of the table. |
| `warmThroughputSpecification` | [WarmThroughputSpecification](shapes-1.md#warmthroughputspecification) | no |  | Specifies the warm throughput settings for the table. Pre-warming a table helps you avoid capacity exceeded exceptions by pre-provisioning read and write capacity units to reduce cold start latency when your table receives traffic.<br>For more information about pre-warming in Amazon Keyspaces, see [Pre-warm a table in Amazon Keyspaces](https://docs.aws.amazon.com/keyspaces/latest/devguide/warm-throughput.html) in the Amazon Keyspaces Developer Guide. |

Response (`CreateTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the table in the format of an Amazon Resource Name (ARN). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateType`

- The `CreateType` operation creates a new user-defined type in the specified keyspace.<br>To configure the required permissions, see [Permissions to create a UDT](https://docs.aws.amazon.com/keyspaces/latest/devguide/configure-udt-permissions.html#udt-permissions-create) in the Amazon Keyspaces Developer Guide.<br>For more information, see [User-defined types (UDTs)](https://docs.aws.amazon.com/keyspaces/latest/devguide/udts.html) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.CreateType`
- CLI: `aws keyspaces create-type`
- boto3: `create_type` (client `keyspaces`)
- IAM actions: `cassandra:Create`, `cassandra:CreateMultiRegionResource`

Request (`CreateTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `typeName` | string | yes | length 1..48 | The name of the user-defined type.<br>UDT names must contain 48 characters or less, must begin with an alphabetic character, and can only contain alpha-numeric characters and underscores. Amazon Keyspaces converts upper case characters automatically into lower case characters.<br>Alternatively, you can declare a UDT name in double quotes. When declaring a UDT name inside double quotes, Amazon Keyspaces preserves upper casing and allows special characters.<br>You can also use double quotes as part of the name when you create the UDT, but you must escape each double quote character with an additional double quote character. |
| `fieldDefinitions` | list<[FieldDefinition](shapes-1.md#fielddefinition)> | yes | length 1.. | The field definitions, consisting of names and types, that define this type. |

Response (`CreateTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace that contains the new type in the format of an Amazon Resource Name (ARN). |
| `typeName` | string | length 1..48 | The formatted name of the user-defined type that was created. Note that Amazon Keyspaces requires the formatted name of the type for other operations, for example `GetType`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteKeyspace`

- The `DeleteKeyspace` operation deletes a keyspace and all of its tables.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.DeleteKeyspace`
- CLI: `aws keyspaces delete-keyspace`
- boto3: `delete_keyspace` (client `keyspaces`)
- IAM actions: `cassandra:Drop`, `cassandra:DropMultiRegionResource`

Request (`DeleteKeyspaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace to be deleted. |

Response (`DeleteKeyspaceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTable`

- The `DeleteTable` operation deletes a table and all of its data. After a `DeleteTable` request is received, the specified table is in the `DELETING` state until Amazon Keyspaces completes the deletion. If the table is in the `ACTIVE` state, you can delete it. If a table is either in the `CREATING` or `UPDATING` states, then Amazon Keyspaces returns a `ResourceInUseException`. If the specified table does not exist, Amazon Keyspaces returns a `ResourceNotFoundException`. If the table is already in the `DELETING` state, no error is returned.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.DeleteTable`
- CLI: `aws keyspaces delete-table`
- boto3: `delete_table` (client `keyspaces`)
- IAM actions: `cassandra:Drop`, `cassandra:DropMultiRegionResource`

Request (`DeleteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace of the to be deleted table. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table to be deleted. |

Response (`DeleteTableResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteType`

- The `DeleteType` operation deletes a user-defined type (UDT). You can only delete a type that is not used in a table or another UDT.<br>To configure the required permissions, see [Permissions to delete a UDT](https://docs.aws.amazon.com/keyspaces/latest/devguide/configure-udt-permissions.html#udt-permissions-drop) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.DeleteType`
- CLI: `aws keyspaces delete-type`
- boto3: `delete_type` (client `keyspaces`)
- IAM actions: `cassandra:Drop`, `cassandra:DropMultiRegionResource`

Request (`DeleteTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace of the to be deleted type. |
| `typeName` | string | yes | length 1..48 | The name of the type to be deleted. |

Response (`DeleteTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace from which the type was deleted in the format of an Amazon Resource Name (ARN). |
| `typeName` | string | length 1..48 | The name of the type that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetKeyspace`

- Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an `UpdateKeyspace` operation.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.GetKeyspace`
- CLI: `aws keyspaces get-keyspace`
- boto3: `get_keyspace` (client `keyspaces`)
- IAM actions: `cassandra:Select`

Request (`GetKeyspaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |

Response (`GetKeyspaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | Returns the ARN of the keyspace. |
| `replicationStrategy` | string | length 1..20 | Returns the replication strategy of the keyspace. The options are `SINGLE_REGION` or `MULTI_REGION`. |
| `replicationRegions` | list<string> | length 2.. | If the `replicationStrategy` of the keyspace is `MULTI_REGION`, a list of replication Regions is returned. |
| `replicationGroupStatuses` | list<[ReplicationGroupStatus](shapes-1.md#replicationgroupstatus)> | length 2.. | A list of all Regions the keyspace is replicated in after the update keyspace operation and their status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTable`

- Returns information about the table, including the table's name and current status, the keyspace name, configuration settings, and metadata.<br>To read table metadata using `GetTable`, the IAM principal needs `Select` action permissions for the table and the system keyspace.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.GetTable`
- CLI: `aws keyspaces get-table`
- boto3: `get_table` (client `keyspaces`)
- IAM actions: `cassandra:Select`

Request (`GetTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that the table is stored in. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |

Response (`GetTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that the specified table is stored in. |
| `tableName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the specified table. |
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the specified table. |
| `creationTimestamp` | timestamp |  | The creation timestamp of the specified table. |
| `status` | string |  | The current status of the specified table. |
| `schemaDefinition` | [SchemaDefinition](shapes-1.md#schemadefinition) |  | The schema definition of the specified table. |
| `capacitySpecification` | [CapacitySpecificationSummary](shapes-1.md#capacityspecificationsummary) |  | The read/write throughput capacity mode for a table. The options are:<br>- `throughputMode:PAY_PER_REQUEST`<br>- `throughputMode:PROVISIONED` |
| `encryptionSpecification` | [EncryptionSpecification](shapes-1.md#encryptionspecification) |  | The encryption settings of the specified table. |
| `pointInTimeRecovery` | [PointInTimeRecoverySummary](shapes-1.md#pointintimerecoverysummary) |  | The point-in-time recovery status of the specified table. |
| `ttl` | [TimeToLive](shapes-1.md#timetolive) |  | The custom Time to Live settings of the specified table. |
| `defaultTimeToLive` | integer | range 0..630720000 | The default Time to Live settings in seconds of the specified table. |
| `comment` | [Comment](shapes-1.md#comment) |  | The the description of the specified table. |
| `clientSideTimestamps` | [ClientSideTimestamps](shapes-1.md#clientsidetimestamps) |  | The client-side timestamps setting of the table. |
| `replicaSpecifications` | list<[ReplicaSpecificationSummary](shapes-1.md#replicaspecificationsummary)> | length 0.. | Returns the Amazon Web Services Region specific settings of all Regions a multi-Region table is replicated in. |
| `latestStreamArn` | string | length 1..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the stream. |
| `cdcSpecification` | [CdcSpecificationSummary](shapes-1.md#cdcspecificationsummary) |  | The CDC stream settings of the table. |
| `warmThroughputSpecification` | [WarmThroughputSpecificationSummary](shapes-1.md#warmthroughputspecificationsummary) |  | The warm throughput settings for the table, including the current status and configured read and write capacity units. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTableAutoScalingSettings`

- Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region table, the Amazon Web Services Region specific auto scaling settings of the table are included.<br>Amazon Keyspaces auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and decreasing your table's read and write capacity automatically in response to application traffic. For more information, see [Managing throughput capacity automatically with Amazon Keyspaces auto scaling](https://docs.aws.amazon.com/keyspaces/latest/devguide/autoscaling.html) in the Amazon Keyspaces Developer Guide.<br>Important:<br>`GetTableAutoScalingSettings` can't be used as an action in an IAM policy.<br>To define permissions for `GetTableAutoScalingSettings`, you must allow the following two actions in the IAM policy statement's `Action` element:<br>- `application-autoscaling:DescribeScalableTargets`<br>- `application-autoscaling:DescribeScalingPolicies`
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.GetTableAutoScalingSettings`
- CLI: `aws keyspaces get-table-auto-scaling-settings`
- boto3: `get_table_auto_scaling_settings` (client `keyspaces`)
- IAM actions: `cassandra:Select`, `cassandra:SelectMultiRegionResource`, `application-autoscaling:DescribeScalableTargets`, `application-autoscaling:DescribeScalingPolicies`

Request (`GetTableAutoScalingSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |

Response (`GetTableAutoScalingSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `tableName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the table. |
| `autoScalingSpecification` | [AutoScalingSpecification](shapes-1.md#autoscalingspecification) |  | The auto scaling settings of the table. |
| `replicaSpecifications` | list<[ReplicaAutoScalingSpecification](shapes-1.md#replicaautoscalingspecification)> | length 0.. | The Amazon Web Services Region specific settings of a multi-Region table. Returns the settings for all Regions the table is replicated in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetType`

- The `GetType` operation returns information about the type, for example the field definitions, the timestamp when the type was last modified, the level of nesting, the status, and details about if the type is used in other types and tables.<br>To read keyspace metadata using `GetType`, the IAM principal needs `Select` action permissions for the system keyspace. To configure the required permissions, see [Permissions to view a UDT](https://docs.aws.amazon.com/keyspaces/latest/devguide/configure-udt-permissions.html#udt-permissions-view) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.GetType`
- CLI: `aws keyspaces get-type`
- boto3: `get_type` (client `keyspaces`)
- IAM actions: `cassandra:Select`

Request (`GetTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that contains this type. |
| `typeName` | string | yes | length 1..48 | The formatted name of the type. For example, if the name of the type was created without double quotes, Amazon Keyspaces saved the name in lower-case characters. If the name was created in double quotes, you must use double quotes to specify the type name. |

Response (`GetTypeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyspaceName` | string | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that contains this type. |
| `typeName` | string | length 1..48 | The name of the type. |
| `fieldDefinitions` | list<[FieldDefinition](shapes-1.md#fielddefinition)> | length 1.. | The names and types that define this type. |
| `lastModifiedTimestamp` | timestamp |  | The timestamp that shows when this type was last modified. |
| `status` | string |  | The status of this type. |
| `directReferringTables` | list<string> |  | The tables that use this type. |
| `directParentTypes` | list<string> |  | The types that use this type. |
| `maxNestingDepth` | integer | model default `0` | The level of nesting implemented for this type. |
| `keyspaceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace that contains this type in the format of an Amazon Resource Name (ARN). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListKeyspaces`

- The `ListKeyspaces` operation returns a list of keyspaces.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.ListKeyspaces`
- CLI: `aws keyspaces list-keyspaces`
- boto3: `list_keyspaces` (client `keyspaces`)
- IAM actions: `cassandra:Select`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `keyspaces`

Request (`ListKeyspacesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | The pagination token. To resume pagination, provide the `NextToken` value as argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..1000 | The total number of keyspaces to return in the output. If the total number of keyspaces available is more than the value specified, a `NextToken` is provided in the output. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |

Response (`ListKeyspacesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..2048 | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response. |
| `keyspaces` | list<[KeyspaceSummary](shapes-1.md#keyspacesummary)> |  | A list of keyspaces. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTables`

- The `ListTables` operation returns a list of tables for a specified keyspace.<br>To read keyspace metadata using `ListTables`, the IAM principal needs `Select` action permissions for the system keyspace.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.ListTables`
- CLI: `aws keyspaces list-tables`
- boto3: `list_tables` (client `keyspaces`)
- IAM actions: `cassandra:Select`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tables`

Request (`ListTablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | The pagination token. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..1000 | The total number of tables to return in the output. If the total number of tables available is more than the value specified, a `NextToken` is provided in the output. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |

Response (`ListTablesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..2048 | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response. |
| `tables` | list<[TableSummary](shapes-1.md#tablesummary)> |  | A list of tables. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of all tags associated with the specified Amazon Keyspaces resource.<br>To read keyspace metadata using `ListTagsForResource`, the IAM principal needs `Select` action permissions for the specified resource and the system keyspace.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.ListTagsForResource`
- CLI: `aws keyspaces list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `keyspaces`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tags`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the Amazon Keyspaces resource. |
| `nextToken` | string | no | length 1..2048 | The pagination token. To resume pagination, provide the `NextToken` value as argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..1000 | The total number of tags to return in the output. If the total number of tags available is more than the value specified, a `NextToken` is provided in the output. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..2048 | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response. |
| `tags` | list<[Tag](shapes-1.md#tag)> | length 1..60 | A list of tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTypes`

- The `ListTypes` operation returns a list of types for a specified keyspace.<br>To read keyspace metadata using `ListTypes`, the IAM principal needs `Select` action permissions for the system keyspace. To configure the required permissions, see [Permissions to view a UDT](https://docs.aws.amazon.com/keyspaces/latest/devguide/configure-udt-permissions.html#udt-permissions-view) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.ListTypes`
- CLI: `aws keyspaces list-types`
- boto3: `list_types` (client `keyspaces`)
- IAM actions: `cassandra:Select`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `types`

Request (`ListTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | The pagination token. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |
| `maxResults` | integer | no | range 1..1000 | The total number of types to return in the output. If the total number of types available is more than the value specified, a `NextToken` is provided in the output. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace that contains the listed types. |

Response (`ListTypesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 1..2048 | The pagination token. To resume pagination, provide the `NextToken` value as an argument of a subsequent API invocation. |
| `types` | list<string> |  | The list of types contained in the specified keyspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreTable`

- Restores the table to the specified point in time within the `earliest_restorable_timestamp` and the current time. For more information about restore points, see [Time window for PITR continuous backups](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery_HowItWorks.html#howitworks_backup_window) in the Amazon Keyspaces Developer Guide.<br>Any number of users can execute up to 4 concurrent restores (any type of restore) in a given account.<br>When you restore using point in time recovery, Amazon Keyspaces restores your source table's schema and data to the state based on the selected timestamp `(day:hour:minute:second)` to a new table. The Time to Live (TTL) settings are also restored to the state based on the selected timestamp.<br>In addition to the table's schema, data, and TTL settings, `RestoreTable` restores the capacity mode, auto scaling settings, encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data and TTL settings, which are restored based on the selected timestamp, these settings are always restored based on the table's settings as of the current time or when the table was deleted.<br>You can also overwrite these settings during restore:<br>- Read/write capacity mode<br>- Provisioned throughput capacity units<br>- Auto scaling settings<br>- Point-in-time (PITR) settings<br>- Tags<br>For more information, see [PITR restore settings](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery_HowItWorks.html#howitworks_backup_settings) in the Amazon Keyspaces Developer Guide.<br>Note that the following settings are not restored, and you must configure them manually for the new table:<br>- Identity and Access Management (IAM) policies<br>- Amazon CloudWatch metrics and alarms
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.RestoreTable`
- CLI: `aws keyspaces restore-table`
- boto3: `restore_table` (client `keyspaces`)
- IAM actions: `cassandra:Restore`, `cassandra:RestoreMultiRegionTable`, `cassandra:Select`

Request (`RestoreTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceKeyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The keyspace name of the source table. |
| `sourceTableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the source table. |
| `targetKeyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the target keyspace. |
| `targetTableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the target table. |
| `restoreTimestamp` | timestamp | no |  | The restore timestamp in ISO 8601 format. |
| `capacitySpecificationOverride` | [CapacitySpecification](shapes-1.md#capacityspecification) | no |  | Specifies the read/write throughput capacity mode for the target table. The options are:<br>- `throughputMode:PAY_PER_REQUEST`<br>- `throughputMode:PROVISIONED` - Provisioned capacity mode requires `readCapacityUnits` and `writeCapacityUnits` as input.<br>The default is `throughput_mode:PAY_PER_REQUEST`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide. |
| `encryptionSpecificationOverride` | [EncryptionSpecification](shapes-1.md#encryptionspecification) | no |  | Specifies the encryption settings for the target table. You can choose one of the following KMS key (KMS key):<br>- `type:AWS_OWNED_KMS_KEY` - This key is owned by Amazon Keyspaces.<br>- `type:CUSTOMER_MANAGED_KMS_KEY` - This key is stored in your account and is created, owned, and managed by you. This option requires the `kms_key_identifier` of the KMS key in Amazon Resource Name (ARN) format as input.<br>The default is `type:AWS_OWNED_KMS_KEY`.<br>For more information, see [Encryption at rest](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Amazon Keyspaces Developer Guide. |
| `pointInTimeRecoveryOverride` | [PointInTimeRecovery](shapes-1.md#pointintimerecovery) | no |  | Specifies the `pointInTimeRecovery` settings for the target table. The options are:<br>- `status=ENABLED`<br>- `status=DISABLED`<br>If it's not specified, the default is `status=DISABLED`.<br>For more information, see [Point-in-time recovery](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery.html) in the Amazon Keyspaces Developer Guide. |
| `tagsOverride` | list<[Tag](shapes-1.md#tag)> | no | length 1..60 | A list of key-value pair tags to be attached to the restored table.<br>For more information, see [Adding tags and labels to Amazon Keyspaces resources](https://docs.aws.amazon.com/keyspaces/latest/devguide/tagging-keyspaces.html) in the Amazon Keyspaces Developer Guide. |
| `autoScalingSpecification` | [AutoScalingSpecification](shapes-1.md#autoscalingspecification) | no |  | The optional auto scaling settings for the restored table in provisioned capacity mode. Specifies if the service can manage throughput capacity of a provisioned table automatically on your behalf. Amazon Keyspaces auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and decreasing your table's read and write capacity automatically in response to application traffic.<br>For more information, see [Managing throughput capacity automatically with Amazon Keyspaces auto scaling](https://docs.aws.amazon.com/keyspaces/latest/devguide/autoscaling.html) in the Amazon Keyspaces Developer Guide. |
| `replicaSpecifications` | list<[ReplicaSpecification](shapes-1.md#replicaspecification)> | no | length 1.. | The optional Region specific settings of a multi-Regional table. |

Response (`RestoreTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `restoredTableARN` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the restored table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so that they appear on the Cost Management Console for cost allocation tracking. For more information, see [Adding tags and labels to Amazon Keyspaces resources](https://docs.aws.amazon.com/keyspaces/latest/devguide/tagging-keyspaces.html) in the Amazon Keyspaces Developer Guide.<br>For IAM policy examples that show how to control access to Amazon Keyspaces resources based on tags, see [Amazon Keyspaces resource access based on tags](https://docs.aws.amazon.com/keyspaces/latest/devguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-tags) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.TagResource`
- CLI: `aws keyspaces tag-resource`
- boto3: `tag_resource` (client `keyspaces`)
- IAM actions: `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:TagMultiRegionResource`, `cassandra:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the Amazon Keyspaces resource to which to add tags. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..60 | The tags to be assigned to the Amazon Keyspaces resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the association of tags from a Amazon Keyspaces resource.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.UntagResource`
- CLI: `aws keyspaces untag-resource`
- boto3: `untag_resource` (client `keyspaces`)
- IAM actions: `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:UnTagMultiRegionResource`, `cassandra:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Keyspaces resource that the tags will be removed from. This value is an Amazon Resource Name (ARN). |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..60 | A list of existing tags to be removed from the Amazon Keyspaces resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateKeyspace`

- Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for conflict resolution. To enable client-side timestamps, specify `clientSideTimestamps.status = enabled` when invoking the API. For more information about client-side timestamps, see [Client-side timestamps in Amazon Keyspaces](https://docs.aws.amazon.com/keyspaces/latest/devguide/client-side-timestamps.html) in the Amazon Keyspaces Developer Guide.<br>To add a Region to a keyspace using the `UpdateKeyspace` API, the IAM principal needs permissions for the following IAM actions:<br>- `cassandra:Alter`<br>- `cassandra:AlterMultiRegionResource`<br>- `cassandra:Create`<br>- `cassandra:CreateMultiRegionResource`<br>- `cassandra:Select`<br>- `cassandra:SelectMultiRegionResource`<br>- `cassandra:Modify`<br>- `cassandra:ModifyMultiRegionResource`<br>If the keyspace contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM actions need to be allowed.<br>- `application-autoscaling:RegisterScalableTarget`<br>- `application-autoscaling:DeregisterScalableTarget`<br>- `application-autoscaling:DescribeScalableTargets`<br>- `application-autoscaling:PutScalingPolicy`<br>- `application-autoscaling:DescribeScalingPolicies`<br>To use the `UpdateKeyspace` API, the IAM principal also needs permissions to create a service-linked role with the following elements:<br>- `iam:CreateServiceLinkedRole` - The action the principal can perform.<br>- `arn:aws:iam::*:role/aws-service-role/replication.cassandra.amazonaws.com/AWSServiceRoleForKeyspacesReplication` - The resource that the action can be performed on.<br>- `iam:AWSServiceName: replication.cassandra.amazonaws.com` - The only Amazon Web Services service that this role can be attached to is Amazon Keyspaces.<br>For more information, see [Configure the IAM permissions required to add an Amazon Web Services Region to a keyspace](https://docs.aws.amazon.com/keyspaces/latest/devguide/howitworks_replication_permissions_addReplica.html) in the Amazon Keyspaces Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.UpdateKeyspace`
- CLI: `aws keyspaces update-keyspace`
- boto3: `update_keyspace` (client `keyspaces`)
- IAM actions: `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:Modify`, `cassandra:ModifyMultiRegionResource`, `cassandra:Select`, `cassandra:SelectMultiRegionResource`, `cassandra:TagMultiRegionResource`, `cassandra:TagResource`, `application-autoscaling:DescribeScalableTargets`, `application-autoscaling:DescribeScalingPolicies`, `application-autoscaling:PutScalingPolicy`, `application-autoscaling:RegisterScalableTarget`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `application-autoscaling:DeregisterScalableTarget`, `iam:CreateServiceLinkedRole`

Request (`UpdateKeyspaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace. |
| `replicationSpecification` | [ReplicationSpecification](shapes-1.md#replicationspecification) | yes |  |  |
| `clientSideTimestamps` | [ClientSideTimestamps](shapes-1.md#clientsidetimestamps) | no |  |  |

Response (`UpdateKeyspaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTable`

- Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table setting per update operation.
- HTTP: `POST /` with `X-Amz-Target: KeyspacesService.UpdateTable`
- CLI: `aws keyspaces update-table`
- boto3: `update_table` (client `keyspaces`)
- IAM actions: `cassandra:Alter`, `cassandra:AlterMultiRegionResource`

Request (`UpdateTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyspaceName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the keyspace the specified table is stored in. |
| `tableName` | string | yes | length 1..48; pattern `^[a-zA-Z0-9][a-zA-Z0-9_]{0,47}$` | The name of the table. |
| `addColumns` | list<[ColumnDefinition](shapes-1.md#columndefinition)> | no | length 1.. | For each column to be added to the specified table:<br>- `name` - The name of the column.<br>- `type` - An Amazon Keyspaces data type. For more information, see [Data types](https://docs.aws.amazon.com/keyspaces/latest/devguide/cql.elements.html#cql.data-types) in the Amazon Keyspaces Developer Guide. |
| `capacitySpecification` | [CapacitySpecification](shapes-1.md#capacityspecification) | no |  | Modifies the read/write throughput capacity mode for the table. The options are:<br>- `throughputMode:PAY_PER_REQUEST` and<br>- `throughputMode:PROVISIONED` - Provisioned capacity mode requires `readCapacityUnits` and `writeCapacityUnits` as input.<br>The default is `throughput_mode:PAY_PER_REQUEST`.<br>For more information, see [Read/write capacity modes](https://docs.aws.amazon.com/keyspaces/latest/devguide/ReadWriteCapacityMode.html) in the Amazon Keyspaces Developer Guide. |
| `encryptionSpecification` | [EncryptionSpecification](shapes-1.md#encryptionspecification) | no |  | Modifies the encryption settings of the table. You can choose one of the following KMS key (KMS key):<br>- `type:AWS_OWNED_KMS_KEY` - This key is owned by Amazon Keyspaces.<br>- `type:CUSTOMER_MANAGED_KMS_KEY` - This key is stored in your account and is created, owned, and managed by you. This option requires the `kms_key_identifier` of the KMS key in Amazon Resource Name (ARN) format as input.<br>The default is `AWS_OWNED_KMS_KEY`.<br>For more information, see [Encryption at rest](https://docs.aws.amazon.com/keyspaces/latest/devguide/EncryptionAtRest.html) in the Amazon Keyspaces Developer Guide. |
| `pointInTimeRecovery` | [PointInTimeRecovery](shapes-1.md#pointintimerecovery) | no |  | Modifies the `pointInTimeRecovery` settings of the table. The options are:<br>- `status=ENABLED`<br>- `status=DISABLED`<br>If it's not specified, the default is `status=DISABLED`.<br>For more information, see [Point-in-time recovery](https://docs.aws.amazon.com/keyspaces/latest/devguide/PointInTimeRecovery.html) in the Amazon Keyspaces Developer Guide. |
| `ttl` | [TimeToLive](shapes-1.md#timetolive) | no |  | Modifies Time to Live custom settings for the table. The options are:<br>- `status:enabled`<br>- `status:disabled`<br>The default is `status:disabled`. After `ttl` is enabled, you can't disable it for the table.<br>For more information, see [Expiring data by using Amazon Keyspaces Time to Live (TTL)](https://docs.aws.amazon.com/keyspaces/latest/devguide/TTL.html) in the Amazon Keyspaces Developer Guide. |
| `defaultTimeToLive` | integer | no | range 0..630720000 | The default Time to Live setting in seconds for the table.<br>For more information, see [Setting the default TTL value for a table](https://docs.aws.amazon.com/keyspaces/latest/devguide/TTL-how-it-works.html#ttl-howitworks_default_ttl) in the Amazon Keyspaces Developer Guide. |
| `clientSideTimestamps` | [ClientSideTimestamps](shapes-1.md#clientsidetimestamps) | no |  | Enables client-side timestamps for the table. By default, the setting is disabled. You can enable client-side timestamps with the following option:<br>- `status: "enabled"`<br>Once client-side timestamps are enabled for a table, this setting cannot be disabled. |
| `autoScalingSpecification` | [AutoScalingSpecification](shapes-1.md#autoscalingspecification) | no |  | The optional auto scaling settings to update for a table in provisioned capacity mode. Specifies if the service can manage throughput capacity of a provisioned table automatically on your behalf. Amazon Keyspaces auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and decreasing your table's read and write capacity automatically in response to application traffic.<br>If auto scaling is already enabled for the table, you can use `UpdateTable` to update the minimum and maximum values or the auto scaling policy settings independently.<br>For more information, see [Managing throughput capacity automatically with Amazon Keyspaces auto scaling](https://docs.aws.amazon.com/keyspaces/latest/devguide/autoscaling.html) in the Amazon Keyspaces Developer Guide. |
| `replicaSpecifications` | list<[ReplicaSpecification](shapes-1.md#replicaspecification)> | no | length 1.. | The Region specific settings of a multi-Regional table. |
| `cdcSpecification` | [CdcSpecification](shapes-1.md#cdcspecification) | no |  | The CDC stream settings of the table. |
| `warmThroughputSpecification` | [WarmThroughputSpecification](shapes-1.md#warmthroughputspecification) | no |  | Modifies the warm throughput settings for the table. You can update the read and write capacity units to adjust the pre-provisioned throughput. |

Response (`UpdateTableResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 20..1000; pattern `^arn:(aws[a-zA-Z0-9-]*):cassandra:.+` | The Amazon Resource Name (ARN) of the modified table. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspaces/service/2022-02-10/keyspaces-2022-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/keyspaces/2022-02-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/keyspaces/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
