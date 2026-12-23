---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 2/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L5626-L5639 (shape `AwsDmsReplicationInstanceReplicationSubnetGroupDetails`, lines 5626-5639 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#AwsDmsReplicationInstanceReplicationSubnetGroupDetails": {
      "type": "structure",
      "members": {
        "ReplicationSubnetGroupIdentifier": {
          "target": "com.amazonaws.securityhub#NonEmptyString",
          "traits": {
            "smithy.api#documentation": "<p>\n            The identifier of the replication subnet group.\n        </p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n            Provides details about the replication subnet group.</p>"
      }
    },
```

## Options / Props

### AwsApiGatewayV2ApiDetails

- Kind: structure
- Contains information about a version 2 API in Amazon API Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiEndpoint` | string | no | pattern `\S` | The URI of the API.<br>Uses the format `<api-id>.execute-api.<region>.amazonaws.com`<br>The stage name is typically appended to the URI to form a complete path to a deployed API stage. |
| `ApiId` | string | no | pattern `\S` | The identifier of the API. |
| `ApiKeySelectionExpression` | string | no | pattern `\S` | An API key selection expression. Supported only for WebSocket APIs. |
| `CreatedDate` | string | no | pattern `\S` | Indicates when the API was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Description` | string | no | pattern `\S` | A description of the API. |
| `Version` | string | no | pattern `\S` | The version identifier for the API. |
| `Name` | string | no | pattern `\S` | The name of the API. |
| `ProtocolType` | string | no | pattern `\S` | The API protocol for the API.<br>Valid values: `WEBSOCKET` \| `HTTP` |
| `RouteSelectionExpression` | string | no | pattern `\S` | The route selection expression for the API.<br>For HTTP APIs, must be `${request.method} ${request.path}`. This is the default value for HTTP APIs.<br>For WebSocket APIs, there is no default value. |
| `CorsConfiguration` | [AwsCorsConfiguration](shapes-1.md#awscorsconfiguration) | no |  | A cross-origin resource sharing (CORS) configuration. Supported only for HTTP APIs. |

### AwsDmsEndpointDetails

- Kind: structure
- Provides details about an Database Migration Service (DMS) endpoint. An endpoint provides connection, data store type, and location information about your data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) for the SSL certificate that encrypts connections between the DMS endpoint and the replication instance. |
| `DatabaseName` | string | no | pattern `\S` | The name of the endpoint database. |
| `EndpointArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the endpoint. |
| `EndpointIdentifier` | string | no | pattern `\S` | The database endpoint identifier. |
| `EndpointType` | string | no | pattern `\S` | The type of endpoint. Valid values are source and target. |
| `EngineName` | string | no | pattern `\S` | The type of engine for the endpoint, depending on the `EndpointType` value. |
| `ExternalId` | string | no | pattern `\S` | A value that can be used for cross-account validation. |
| `ExtraConnectionAttributes` | string | no | pattern `\S` | Additional attributes associated with the connection. |
| `KmsKeyId` | string | no | pattern `\S` | An DMS key identifier that is used to encrypt the connection parameters for the endpoint. If you don't specify a value for the `KmsKeyId` parameter, then DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `Port` | integer | no |  | The port used to access the endpoint. |
| `ServerName` | string | no | pattern `\S` | The name of the server where the endpoint database resides. |
| `SslMode` | string | no | pattern `\S` | The SSL mode used to connect to the endpoint. The default is none. |
| `Username` | string | no | pattern `\S` | The user name to be used to log in to the endpoint database. |

### AwsDmsReplicationInstanceDetails

- Kind: structure
- Provides details about an Database Migration Service (DMS) replication instance. DMS uses a replication instance to connect to your source data store, read the source data, and format the data for consumption by the target data store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) that is allocated for the replication instance. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates whether minor engine upgrades are applied automatically to the replication instance during the maintenance window. |
| `AvailabilityZone` | string | no | pattern `\S` | The Availability Zone that the replication instance is created in. The default value is a random, system-chosen Availability Zone in the endpoint's Amazon Web Services Region, such as `us-east-1d`. |
| `EngineVersion` | string | no | pattern `\S` | The engine version number of the replication instance. If an engine version number is not specified when a replication instance is created, the default is the latest engine version available. |
| `KmsKeyId` | string | no | pattern `\S` | An KMS key identifier that is used to encrypt the data on the replication instance. If you don't specify a value for the `KmsKeyId` parameter, DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web Services Region. |
| `MultiAZ` | boolean | no |  | Specifies whether the replication instance is deployed across multiple Availability Zones (AZs). You can't set the `AvailabilityZone` parameter if the `MultiAZ` parameter is set to `true`. |
| `PreferredMaintenanceWindow` | string | no | pattern `\S` | The maintenance window times for the replication instance. Upgrades to the replication instance are performed during this time. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the replication instance. A value of `true` represents an instance with a public IP address. A value of `false` represents an instance with a private IP address. The default value is `true`. |
| `ReplicationInstanceClass` | string | no | pattern `\S` | The compute and memory capacity of the replication instance as defined for the specified replication instance class. |
| `ReplicationInstanceIdentifier` | string | no | pattern `\S` | The replication instance identifier. |
| `ReplicationSubnetGroup` | [AwsDmsReplicationInstanceReplicationSubnetGroupDetails](shapes-2.md#awsdmsreplicationinstancereplicationsubnetgroupdetails) | no |  | The subnet group for the replication instance. |
| `VpcSecurityGroups` | list<[AwsDmsReplicationInstanceVpcSecurityGroupsDetails](shapes-2.md#awsdmsreplicationinstancevpcsecuritygroupsdetails)> | no |  | The virtual private cloud (VPC) security group for the replication instance. |

### AwsDmsReplicationInstanceReplicationSubnetGroupDetails

- Kind: structure
- Provides details about the replication subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationSubnetGroupIdentifier` | string | no | pattern `\S` | The identifier of the replication subnet group. |

### AwsDmsReplicationInstanceVpcSecurityGroupsDetails

- Kind: structure
- Provides details about the virtual private cloud (VPC) security group that’s associated with the replication instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no | pattern `\S` | The identifier of the VPC security group that’s associated with the replication instance. |

### AwsDmsReplicationTaskDetails

- Kind: structure
- Provides details about an Database Migration Service (DMS) replication task. A replication task moves a set of data from the source endpoint to the target endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CdcStartPosition` | string | no | pattern `\S` | Indicates when you want a change data capture (CDC) operation to start. `CCdcStartPosition` or `CCdcStartTime` specifies when you want a CDC operation to start. Only a value for one of these fields is included. |
| `CdcStartTime` | string | no | pattern `\S` | Indicates the start time for a CDC operation. `CdcStartPosition` or `CCdcStartTime` specifies when you want a CDC operation to start. Only a value for one of these fields is included. |
| `CdcStopPosition` | string | no | pattern `\S` | Indicates when you want a CDC operation to stop. The value can be either server time or commit time. |
| `MigrationType` | string | no | pattern `\S` | The migration type. |
| `Id` | string | no | pattern `\S` | The identifier of the replication task. |
| `ResourceIdentifier` | string | no | pattern `\S` | A display name for the resource identifier at the end of the `EndpointArn` response parameter. If you don't specify a `ResourceIdentifier` value, DMS generates a default identifier value for the end of `EndpointArn`. |
| `ReplicationInstanceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of a replication instance. |
| `ReplicationTaskIdentifier` | string | no | pattern `\S` | The user-defined replication task identifier or name. |
| `ReplicationTaskSettings` | string | no | pattern `\S` | The settings for the replication task. |
| `SourceEndpointArn` | string | no | pattern `\S` | The ARN of the source endpoint. |
| `TableMappings` | string | no | pattern `\S` | The table mappings for the replication task, in JSON format. |
| `TargetEndpointArn` | string | no | pattern `\S` | The ARN of the target endpoint. |
| `TaskData` | string | no | pattern `\S` | Supplemental information that the task requires to migrate the data for certain source and target endpoints. |

### AwsDynamoDbTableAttributeDefinition

- Kind: structure
- Contains a definition of an attribute for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | pattern `\S` | The name of the attribute. |
| `AttributeType` | string | no | pattern `\S` | The type of the attribute. |

### AwsDynamoDbTableBillingModeSummary

- Kind: structure
- Provides information about the billing for read/write capacity on the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingMode` | string | no | pattern `\S` | The method used to charge for read and write throughput and to manage capacity. |
| `LastUpdateToPayPerRequestDateTime` | string | no | pattern `\S` | If the billing mode is `PAY_PER_REQUEST`, indicates when the billing mode was set to that value.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsDynamoDbTableDetails

- Kind: structure
- Provides details about a DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeDefinitions` | list<[AwsDynamoDbTableAttributeDefinition](shapes-2.md#awsdynamodbtableattributedefinition)> | no |  | A list of attribute definitions for the table. |
| `BillingModeSummary` | [AwsDynamoDbTableBillingModeSummary](shapes-2.md#awsdynamodbtablebillingmodesummary) | no |  | Information about the billing for read/write capacity on the table. |
| `CreationDateTime` | string | no | pattern `\S` | Indicates when the table was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `GlobalSecondaryIndexes` | list<[AwsDynamoDbTableGlobalSecondaryIndex](shapes-2.md#awsdynamodbtableglobalsecondaryindex)> | no |  | List of global secondary indexes for the table. |
| `GlobalTableVersion` | string | no | pattern `\S` | The version of global tables being used. |
| `ItemCount` | integer | no |  | The number of items in the table. |
| `KeySchema` | list<[AwsDynamoDbTableKeySchema](shapes-2.md#awsdynamodbtablekeyschema)> | no |  | The primary key structure for the table. |
| `LatestStreamArn` | string | no | pattern `\S` | The ARN of the latest stream for the table. |
| `LatestStreamLabel` | string | no | pattern `\S` | The label of the latest stream. The label is not a unique identifier. |
| `LocalSecondaryIndexes` | list<[AwsDynamoDbTableLocalSecondaryIndex](shapes-2.md#awsdynamodbtablelocalsecondaryindex)> | no |  | The list of local secondary indexes for the table. |
| `ProvisionedThroughput` | [AwsDynamoDbTableProvisionedThroughput](shapes-2.md#awsdynamodbtableprovisionedthroughput) | no |  | Information about the provisioned throughput for the table. |
| `Replicas` | list<[AwsDynamoDbTableReplica](shapes-2.md#awsdynamodbtablereplica)> | no |  | The list of replicas of this table. |
| `RestoreSummary` | [AwsDynamoDbTableRestoreSummary](shapes-2.md#awsdynamodbtablerestoresummary) | no |  | Information about the restore for the table. |
| `SseDescription` | [AwsDynamoDbTableSseDescription](shapes-2.md#awsdynamodbtablessedescription) | no |  | Information about the server-side encryption for the table. |
| `StreamSpecification` | [AwsDynamoDbTableStreamSpecification](shapes-2.md#awsdynamodbtablestreamspecification) | no |  | The current DynamoDB Streams configuration for the table. |
| `TableId` | string | no | pattern `\S` | The identifier of the table. |
| `TableName` | string | no | pattern `\S` | The name of the table. |
| `TableSizeBytes` | long | no |  | The total size of the table in bytes. |
| `TableStatus` | string | no | pattern `\S` | The current status of the table. Valid values are as follows:<br>- `ACTIVE`<br>- `ARCHIVED`<br>- `ARCHIVING`<br>- `CREATING`<br>- `DELETING`<br>- `INACCESSIBLE_ENCRYPTION_CREDENTIALS`<br>- `UPDATING` |
| `DeletionProtectionEnabled` | boolean | no |  | Indicates whether deletion protection is to be enabled (true) or disabled (false) on the table. |

### AwsDynamoDbTableGlobalSecondaryIndex

- Kind: structure
- Information abut a global secondary index for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Backfilling` | boolean | no |  | Whether the index is currently backfilling. |
| `IndexArn` | string | no | pattern `\S` | The ARN of the index. |
| `IndexName` | string | no | pattern `\S` | The name of the index. |
| `IndexSizeBytes` | long | no |  | The total size in bytes of the index. |
| `IndexStatus` | string | no | pattern `\S` | The current status of the index.<br>- `ACTIVE`<br>- `CREATING`<br>- `DELETING`<br>- `UPDATING` |
| `ItemCount` | integer | no |  | The number of items in the index. |
| `KeySchema` | list<[AwsDynamoDbTableKeySchema](shapes-2.md#awsdynamodbtablekeyschema)> | no |  | The key schema for the index. |
| `Projection` | [AwsDynamoDbTableProjection](shapes-2.md#awsdynamodbtableprojection) | no |  | Attributes that are copied from the table into an index. |
| `ProvisionedThroughput` | [AwsDynamoDbTableProvisionedThroughput](shapes-2.md#awsdynamodbtableprovisionedthroughput) | no |  | Information about the provisioned throughput settings for the indexes. |

### AwsDynamoDbTableKeySchema

- Kind: structure
- A component of the key schema for the DynamoDB table, a global secondary index, or a local secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | pattern `\S` | The name of the key schema attribute. |
| `KeyType` | string | no | pattern `\S` | The type of key used for the key schema attribute. Valid values are `HASH` or `RANGE`. |

### AwsDynamoDbTableLocalSecondaryIndex

- Kind: structure
- Information about a local secondary index for a DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexArn` | string | no | pattern `\S` | The ARN of the index. |
| `IndexName` | string | no | pattern `\S` | The name of the index. |
| `KeySchema` | list<[AwsDynamoDbTableKeySchema](shapes-2.md#awsdynamodbtablekeyschema)> | no |  | The complete key schema for the index. |
| `Projection` | [AwsDynamoDbTableProjection](shapes-2.md#awsdynamodbtableprojection) | no |  | Attributes that are copied from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected. |

### AwsDynamoDbTableProjection

- Kind: structure
- For global and local secondary indexes, identifies the attributes that are copied from the table into the index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NonKeyAttributes` | list<string> | no |  | The nonkey attributes that are projected into the index. For each attribute, provide the attribute name. |
| `ProjectionType` | string | no | pattern `\S` | The types of attributes that are projected into the index. Valid values are as follows:<br>- `ALL`<br>- `INCLUDE`<br>- `KEYS_ONLY` |

### AwsDynamoDbTableProvisionedThroughput

- Kind: structure
- Information about the provisioned throughput for the table or for a global secondary index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastDecreaseDateTime` | string | no | pattern `\S` | Indicates when the provisioned throughput was last decreased.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastIncreaseDateTime` | string | no | pattern `\S` | Indicates when the provisioned throughput was last increased.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `NumberOfDecreasesToday` | integer | no |  | The number of times during the current UTC calendar day that the provisioned throughput was decreased. |
| `ReadCapacityUnits` | integer | no |  | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`. |
| `WriteCapacityUnits` | integer | no |  | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`. |

### AwsDynamoDbTableProvisionedThroughputOverride

- Kind: structure
- Replica-specific configuration for the provisioned throughput.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReadCapacityUnits` | integer | no |  | The read capacity units for the replica. |

### AwsDynamoDbTableReplica

- Kind: structure
- Information about a replica of a DynamoDB table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalSecondaryIndexes` | list<[AwsDynamoDbTableReplicaGlobalSecondaryIndex](shapes-2.md#awsdynamodbtablereplicaglobalsecondaryindex)> | no |  | List of global secondary indexes for the replica. |
| `KmsMasterKeyId` | string | no | pattern `\S` | The identifier of the KMS key that will be used for KMS encryption for the replica. |
| `ProvisionedThroughputOverride` | [AwsDynamoDbTableProvisionedThroughputOverride](shapes-2.md#awsdynamodbtableprovisionedthroughputoverride) | no |  | Replica-specific configuration for the provisioned throughput. |
| `RegionName` | string | no | pattern `\S` | The name of the Region where the replica is located. |
| `ReplicaStatus` | string | no | pattern `\S` | The current status of the replica. Valid values are as follows:<br>- `ACTIVE`<br>- `CREATING`<br>- `CREATION_FAILED`<br>- `DELETING`<br>- `UPDATING` |
| `ReplicaStatusDescription` | string | no | pattern `\S` | Detailed information about the replica status. |

### AwsDynamoDbTableReplicaGlobalSecondaryIndex

- Kind: structure
- Information about a global secondary index for a DynamoDB table replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexName` | string | no | pattern `\S` | The name of the index. |
| `ProvisionedThroughputOverride` | [AwsDynamoDbTableProvisionedThroughputOverride](shapes-2.md#awsdynamodbtableprovisionedthroughputoverride) | no |  | Replica-specific configuration for the provisioned throughput for the index. |

### AwsDynamoDbTableRestoreSummary

- Kind: structure
- Information about the restore for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceBackupArn` | string | no | pattern `\S` | The ARN of the source backup from which the table was restored. |
| `SourceTableArn` | string | no | pattern `\S` | The ARN of the source table for the backup. |
| `RestoreDateTime` | string | no | pattern `\S` | Indicates the point in time that the table was restored to.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `RestoreInProgress` | boolean | no |  | Whether a restore is currently in progress. |

### AwsDynamoDbTableSseDescription

- Kind: structure
- Information about the server-side encryption for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InaccessibleEncryptionDateTime` | string | no | pattern `\S` | If the key is inaccessible, the date and time when DynamoDB detected that the key was inaccessible.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Status` | string | no | pattern `\S` | The status of the server-side encryption. |
| `SseType` | string | no | pattern `\S` | The type of server-side encryption. |
| `KmsMasterKeyArn` | string | no | pattern `\S` | The ARN of the KMS key that is used for the KMS encryption. |

### AwsDynamoDbTableStreamSpecification

- Kind: structure
- The current DynamoDB Streams configuration for the table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamEnabled` | boolean | no |  | Indicates whether DynamoDB Streams is enabled on the table. |
| `StreamViewType` | string | no | pattern `\S` | Determines the information that is written to the table. |

### AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails

- Kind: structure
- Provides details about an Active Directory that’s used to authenticate an Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `\S` | The ID of the Active Directory used for authentication. |

### AwsEc2ClientVpnEndpointAuthenticationOptionsDetails

- Kind: structure
- Information about the authentication method used by the Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The authentication type used. |
| `ActiveDirectory` | [AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails](shapes-2.md#awsec2clientvpnendpointauthenticationoptionsactivedirectorydetails) | no |  | Information about the Active Directory, if applicable. With Active Directory authentication, clients are authenticated against existing Active Directory groups. |
| `MutualAuthentication` | [AwsEc2ClientVpnEndpointAuthenticationOptionsMutualAuthenticationDetails](shapes-2.md#awsec2clientvpnendpointauthenticationoptionsmutualauthenticationdetails) | no |  | Information about the authentication certificates, if applicable. |
| `FederatedAuthentication` | [AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails](shapes-2.md#awsec2clientvpnendpointauthenticationoptionsfederatedauthenticationdetails) | no |  | Information about the IAM SAML identity provider, if applicable. |

### AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails

- Kind: structure
- Describes the IAM SAML identity providers used for federated authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamlProviderArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the IAM SAML identity provider. |
| `SelfServiceSamlProviderArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal. |

### AwsEc2ClientVpnEndpointAuthenticationOptionsMutualAuthenticationDetails

- Kind: structure
- Information about the client certificate used for authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRootCertificateChain` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the client certificate. |

### AwsEc2ClientVpnEndpointClientConnectOptionsDetails

- Kind: structure
- The options for managing connection authorization for new client connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether client connect options are enabled. |
| `LambdaFunctionArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Lambda function used for connection authorization. |
| `Status` | [AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails](shapes-2.md#awsec2clientvpnendpointclientconnectoptionsstatusdetails) | no |  | The status of any updates to the client connect options. |

### AwsEc2ClientVpnEndpointClientConnectOptionsStatusDetails

- Kind: structure
- Describes the status of the Client VPN endpoint attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | pattern `\S` | The status code. |
| `Message` | string | no | pattern `\S` | The status message. |

### AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails

- Kind: structure
- Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Current state of text banner feature. |
| `BannerText` | string | no | pattern `\S` | Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session is established. |

### AwsEc2ClientVpnEndpointConnectionLogOptionsDetails

- Kind: structure
- Information about the client connection logging options for the Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether client connection logging is enabled for the Client VPN endpoint. |
| `CloudwatchLogGroup` | string | no | pattern `\S` | The name of the Amazon CloudWatch Logs log group to which connection logging data is published. |
| `CloudwatchLogStream` | string | no | pattern `\S` | The name of the Amazon CloudWatch Logs log stream to which connection logging data is published. |

### AwsEc2ClientVpnEndpointDetails

- Kind: structure
- Describes an Client VPN endpoint. A Client VPN endpoint is the resource that you create and configure to enable and manage client VPN sessions. It's the termination point for all client VPN sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | no | pattern `\S` | The ID of the Client VPN endpoint. |
| `Description` | string | no | pattern `\S` | A brief description of the endpoint. |
| `ClientCidrBlock` | string | no | pattern `\S` | The IPv4 address range, in CIDR notation, from which client IP addresses are assigned. |
| `DnsServer` | list<string> | no |  | Information about the DNS servers to be used for DNS resolution. |
| `SplitTunnel` | boolean | no |  | Indicates whether split-tunnel is enabled in the Client VPN endpoint. |
| `TransportProtocol` | string | no | pattern `\S` | The transport protocol used by the Client VPN endpoint. |
| `VpnPort` | integer | no |  | The port number for the Client VPN endpoint. |
| `ServerCertificateArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the server certificate. |
| `AuthenticationOptions` | list<[AwsEc2ClientVpnEndpointAuthenticationOptionsDetails](shapes-2.md#awsec2clientvpnendpointauthenticationoptionsdetails)> | no |  | Information about the authentication method used by the Client VPN endpoint. |
| `ConnectionLogOptions` | [AwsEc2ClientVpnEndpointConnectionLogOptionsDetails](shapes-2.md#awsec2clientvpnendpointconnectionlogoptionsdetails) | no |  | Information about the client connection logging options for the Client VPN endpoint. |
| `SecurityGroupIdSet` | list<string> | no |  | The IDs of the security groups for the target network. |
| `VpcId` | string | no | pattern `\S` | The ID of the VPC. |
| `SelfServicePortalUrl` | string | no | pattern `\S` | The URL of the self-service portal. |
| `ClientConnectOptions` | [AwsEc2ClientVpnEndpointClientConnectOptionsDetails](shapes-2.md#awsec2clientvpnendpointclientconnectoptionsdetails) | no |  | The options for managing connection authorization for new client connections. |
| `SessionTimeoutHours` | integer | no |  | The maximum VPN session duration time in hours. |
| `ClientLoginBannerOptions` | [AwsEc2ClientVpnEndpointClientLoginBannerOptionsDetails](shapes-2.md#awsec2clientvpnendpointclientloginbanneroptionsdetails) | no |  | Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established. |

### AwsEc2EipDetails

- Kind: structure
- Information about an Elastic IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | pattern `\S` | The identifier of the EC2 instance. |
| `PublicIp` | string | no | pattern `\S` | A public IP address that is associated with the EC2 instance. |
| `AllocationId` | string | no | pattern `\S` | The identifier that Amazon Web Services assigns to represent the allocation of the Elastic IP address for use with Amazon VPC. |
| `AssociationId` | string | no | pattern `\S` | The identifier that represents the association of the Elastic IP address with an EC2 instance. |
| `Domain` | string | no | pattern `\S` | The domain in which to allocate the address.<br>If the address is for use with EC2 instances in a VPC, then `Domain` is `vpc`. Otherwise, `Domain` is `standard`. |
| `PublicIpv4Pool` | string | no | pattern `\S` | The identifier of an IP address pool. This parameter allows Amazon EC2 to select an IP address from the address pool. |
| `NetworkBorderGroup` | string | no | pattern `\S` | The name of the location from which the Elastic IP address is advertised. |
| `NetworkInterfaceId` | string | no | pattern `\S` | The identifier of the network interface. |
| `NetworkInterfaceOwnerId` | string | no | pattern `\S` | The Amazon Web Services account ID of the owner of the network interface. |
| `PrivateIpAddress` | string | no | pattern `\S` | The private IP address that is associated with the Elastic IP address. |

### AwsEc2InstanceDetails

- Kind: structure
- The details of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The instance type of the instance. |
| `ImageId` | string | no | pattern `\S` | The Amazon Machine Image (AMI) ID of the instance. |
| `IpV4Addresses` | list<string> | no |  | The IPv4 addresses associated with the instance. |
| `IpV6Addresses` | list<string> | no |  | The IPv6 addresses associated with the instance. |
| `KeyName` | string | no | pattern `\S` | The key name associated with the instance. |
| `IamInstanceProfileArn` | string | no | pattern `\S` | The IAM profile ARN of the instance. |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC that the instance was launched in. |
| `SubnetId` | string | no | pattern `\S` | The identifier of the subnet that the instance was launched in. |
| `LaunchedAt` | string | no | pattern `\S` | Indicates when the instance was launched.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `NetworkInterfaces` | list<[AwsEc2InstanceNetworkInterfacesDetails](shapes-2.md#awsec2instancenetworkinterfacesdetails)> | no |  | The identifiers of the network interfaces for the EC2 instance. The details for each network interface are in a corresponding `AwsEc2NetworkInterfacesDetails` object. |
| `VirtualizationType` | string | no | pattern `\S` | The virtualization type of the Amazon Machine Image (AMI) required to launch the instance. |
| `MetadataOptions` | [AwsEc2InstanceMetadataOptions](shapes-2.md#awsec2instancemetadataoptions) | no |  | Details about the metadata options for the Amazon EC2 instance. |
| `Monitoring` | [AwsEc2InstanceMonitoringDetails](shapes-2.md#awsec2instancemonitoringdetails) | no |  | Describes the type of monitoring that’s turned on for an instance. |

### AwsEc2InstanceMetadataOptions

- Kind: structure
- Metadata options that allow you to configure and secure the Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpEndpoint` | string | no | pattern `\S` | Enables or disables the HTTP metadata endpoint on the instance. |
| `HttpProtocolIpv6` | string | no | pattern `\S` | Enables or disables the IPv6 endpoint for the instance metadata service. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel. |
| `HttpTokens` | string | no | pattern `\S` | The state of token usage for your instance metadata requests. |
| `InstanceMetadataTags` | string | no | pattern `\S` | Specifies whether to allow access to instance tags from the instance metadata. |

### AwsEc2InstanceMonitoringDetails

- Kind: structure
- The type of monitoring that’s turned on for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | string | no | pattern `\S` | Indicates whether detailed monitoring is turned on. Otherwise, basic monitoring is turned on. |

### AwsEc2InstanceNetworkInterfacesDetails

- Kind: structure
- Identifies a network interface for the Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | no | pattern `\S` | The identifier of the network interface. The details are in a corresponding `AwsEc2NetworkInterfacesDetails` object. |

### AwsEc2LaunchTemplateDataBlockDeviceMappingSetDetails

- Kind: structure
- Information about a block device mapping for an Amazon Elastic Compute Cloud (Amazon EC2) launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no | pattern `\S` | The device name. |
| `Ebs` | [AwsEc2LaunchTemplateDataBlockDeviceMappingSetEbsDetails](shapes-2.md#awsec2launchtemplatedatablockdevicemappingsetebsdetails) | no |  | Parameters used to automatically set up Amazon EBS volumes when the instance is launched. |
| `NoDevice` | string | no | pattern `\S` | Omits the device from the block device mapping when an empty string is specified. |
| `VirtualName` | string | no | pattern `\S` | The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. An instance type with 2 available instance store volumes can specify mappings for `ephemeral0` and `ephemeral1`. The number of available instance store volumes depends on the instance type. |

### AwsEc2LaunchTemplateDataBlockDeviceMappingSetEbsDetails

- Kind: structure
- Parameters for a block device for an Amazon Elastic Block Store (Amazon EBS) volume in an Amazon EC2 launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Indicates whether the EBS volume is deleted on instance termination. |
| `Encrypted` | boolean | no |  | Indicates whether the EBS volume is encrypted. Encrypted volumes can only be attached to instances that support Amazon EBS encryption. If you're creating a volume from a snapshot, you can't specify an encryption value. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS). |
| `KmsKeyId` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the symmetric Key Management Service (KMS) customer managed key used for encryption. |
| `SnapshotId` | string | no | pattern `\S` | The ID of the EBS snapshot. |
| `Throughput` | integer | no |  | The throughput to provision for a gp3 volume, with a maximum of 1,000 MiB/s. |
| `VolumeSize` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. |
| `VolumeType` | string | no | pattern `\S` | The volume type. |

### AwsEc2LaunchTemplateDataCapacityReservationSpecificationCapacityReservationTargetDetails

- Kind: structure
- Information about the target Capacity Reservation or Capacity Reservation group in which to run an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no | pattern `\S` | The ID of the Capacity Reservation in which to run the instance. |
| `CapacityReservationResourceGroupArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Capacity Reservation resource group in which to run the instance. |

### AwsEc2LaunchTemplateDataCapacityReservationSpecificationDetails

- Kind: structure
- Specifies the Capacity Reservation targeting option of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | string | no | pattern `\S` | Indicates the instance's Capacity Reservation preferences. If equal to `open`, the instance can run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). If equal to `none`, the instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity. |
| `CapacityReservationTarget` | [AwsEc2LaunchTemplateDataCapacityReservationSpecificationCapacityReservationTargetDetails](shapes-2.md#awsec2launchtemplatedatacapacityreservationspecificationcapacityreservationtargetdetails) | no |  | Specifies a target Capacity Reservation. |

### AwsEc2LaunchTemplateDataCpuOptionsDetails

- Kind: structure
- Specifies the CPU options for an Amazon EC2 instance. For more information, see [Optimize CPU options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) in the Amazon Elastic Compute Cloud User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreCount` | integer | no |  | The number of CPU cores for the instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads per CPU core. A value of `1` disables multithreading for the instance, The default value is `2`. |

### AwsEc2LaunchTemplateDataCreditSpecificationDetails

- Kind: structure
- Specifies the credit option for CPU usage of a T2, T3, or T3a Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CpuCredits` | string | no | pattern `\S` | The credit option for CPU usage of a T instance. |

### AwsEc2LaunchTemplateDataDetails

- Kind: structure
- The information to include in an Amazon Elastic Compute Cloud (Amazon EC2) launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockDeviceMappingSet` | list<[AwsEc2LaunchTemplateDataBlockDeviceMappingSetDetails](shapes-2.md#awsec2launchtemplatedatablockdevicemappingsetdetails)> | no |  | Information about a block device mapping for an Amazon EC2 launch template. |
| `CapacityReservationSpecification` | [AwsEc2LaunchTemplateDataCapacityReservationSpecificationDetails](shapes-2.md#awsec2launchtemplatedatacapacityreservationspecificationdetails) | no |  | Specifies an instance's Capacity Reservation targeting option. You can specify only one option at a time. |
| `CpuOptions` | [AwsEc2LaunchTemplateDataCpuOptionsDetails](shapes-2.md#awsec2launchtemplatedatacpuoptionsdetails) | no |  | Specifies the CPU options for an instance. For more information, see [Optimize CPU options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) in the Amazon Elastic Compute Cloud User Guide. |
| `CreditSpecification` | [AwsEc2LaunchTemplateDataCreditSpecificationDetails](shapes-2.md#awsec2launchtemplatedatacreditspecificationdetails) | no |  | Specifies the credit option for CPU usage of a T2, T3, or T3a instance. |
| `DisableApiStop` | boolean | no |  | Indicates whether to enable the instance for stop protection. For more information, see [Enable stop protection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Stop_Start.html#Using_StopProtection) in the Amazon EC2 User Guide. |
| `DisableApiTermination` | boolean | no |  | If you set this parameter to `true`, you can't terminate the instance using the Amazon EC2 console, CLI, or API. If set to `false`, you can. |
| `EbsOptimized` | boolean | no |  | Indicates whether the instance is optimized for Amazon EBS I/O. |
| `ElasticGpuSpecificationSet` | list<[AwsEc2LaunchTemplateDataElasticGpuSpecificationSetDetails](shapes-2.md#awsec2launchtemplatedataelasticgpuspecificationsetdetails)> | no |  | Provides details about Elastic Graphics accelerators to associate with the instance. |
| `ElasticInferenceAcceleratorSet` | list<[AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails](shapes-2.md#awsec2launchtemplatedataelasticinferenceacceleratorsetdetails)> | no |  | The Amazon Elastic Inference accelerator for the instance. |
| `EnclaveOptions` | [AwsEc2LaunchTemplateDataEnclaveOptionsDetails](shapes-2.md#awsec2launchtemplatedataenclaveoptionsdetails) | no |  | Indicates whether the Amazon EC2 instance is enabled for Amazon Web Services Nitro Enclaves. |
| `HibernationOptions` | [AwsEc2LaunchTemplateDataHibernationOptionsDetails](shapes-2.md#awsec2launchtemplatedatahibernationoptionsdetails) | no |  | Specifies whether your Amazon EC2 instance is configured for hibernation. |
| `IamInstanceProfile` | [AwsEc2LaunchTemplateDataIamInstanceProfileDetails](shapes-2.md#awsec2launchtemplatedataiaminstanceprofiledetails) | no |  | The name or Amazon Resource Name (ARN) of an IAM instance profile. |
| `ImageId` | string | no | pattern `\S` | The ID of the Amazon Machine Image (AMI). |
| `InstanceInitiatedShutdownBehavior` | string | no | pattern `\S` | Provides the options for specifying the instance initiated shutdown behavior. |
| `InstanceMarketOptions` | [AwsEc2LaunchTemplateDataInstanceMarketOptionsDetails](shapes-2.md#awsec2launchtemplatedatainstancemarketoptionsdetails) | no |  | Specifies the market (purchasing) option for an instance. |
| `InstanceRequirements` | [AwsEc2LaunchTemplateDataInstanceRequirementsDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsdetails) | no |  | The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes. If you specify `InstanceRequirements`, you can't specify `InstanceType`. |
| `InstanceType` | string | no | pattern `\S` | The instance type. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. If you specify `InstanceType`, you can't specify `InstanceRequirements`. |
| `KernelId` | string | no | pattern `\S` | The ID of the kernel. |
| `KeyName` | string | no | pattern `\S` | The name of the key pair that allows users to connect to the instance. |
| `LicenseSet` | list<[AwsEc2LaunchTemplateDataLicenseSetDetails](shapes-2.md#awsec2launchtemplatedatalicensesetdetails)> | no |  | Specifies a license configuration for an instance. |
| `MaintenanceOptions` | [AwsEc2LaunchTemplateDataMaintenanceOptionsDetails](shapes-2.md#awsec2launchtemplatedatamaintenanceoptionsdetails) | no |  | The maintenance options of your instance. |
| `MetadataOptions` | [AwsEc2LaunchTemplateDataMetadataOptionsDetails](shapes-2.md#awsec2launchtemplatedatametadataoptionsdetails) | no |  | The metadata options for the instance. For more information, see [Instance metadata and user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the Amazon EC2 User Guide. |
| `Monitoring` | [AwsEc2LaunchTemplateDataMonitoringDetails](shapes-2.md#awsec2launchtemplatedatamonitoringdetails) | no |  | The monitoring for the instance. |
| `NetworkInterfaceSet` | list<[AwsEc2LaunchTemplateDataNetworkInterfaceSetDetails](shapes-2.md#awsec2launchtemplatedatanetworkinterfacesetdetails)> | no |  | Specifies the parameters for a network interface that is attached to the instance. |
| `Placement` | [AwsEc2LaunchTemplateDataPlacementDetails](shapes-2.md#awsec2launchtemplatedataplacementdetails) | no |  | Specifies the placement of an instance. |
| `PrivateDnsNameOptions` | [AwsEc2LaunchTemplateDataPrivateDnsNameOptionsDetails](shapes-2.md#awsec2launchtemplatedataprivatednsnameoptionsdetails) | no |  | The options for the instance hostname. |
| `RamDiskId` | string | no | pattern `\S` | The ID of the RAM disk. |
| `SecurityGroupIdSet` | list<string> | no |  | One or more security group IDs. |
| `SecurityGroupSet` | list<string> | no |  | One or more security group names. For a nondefault VPC, you must use security group IDs instead. You cannot specify both a security group ID and security name in the same request. |
| `UserData` | string | no | pattern `\S` | The user data to make available to the instance. |

### AwsEc2LaunchTemplateDataElasticGpuSpecificationSetDetails

- Kind: structure
- Provides details about an Elastic Graphics specification for an Amazon EC2 launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of Elastic Graphics accelerator. |

### AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails

- Kind: structure
- Provides details for an Amazon Elastic Inference accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of Elastic Inference accelerators to attach to the instance. |
| `Type` | string | no | pattern `\S` | The type of Elastic Inference accelerator. |

### AwsEc2LaunchTemplateDataEnclaveOptionsDetails

- Kind: structure
- Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If this parameter is set to `true`, the instance is enabled for Amazon Web Services Nitro Enclaves. |

### AwsEc2LaunchTemplateDataHibernationOptionsDetails

- Kind: structure
- Specifies whether your Amazon EC2 instance is configured for hibernation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configured` | boolean | no |  | If you set this parameter to `true`, the instance is enabled for hibernation. |

### AwsEc2LaunchTemplateDataIamInstanceProfileDetails

- Kind: structure
- Provides details for an Identity and Access Management (IAM) instance profile, which is a container for an IAM role for your instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the instance profile. |
| `Name` | string | no | pattern `\S` | The name of the instance profile. |

### AwsEc2LaunchTemplateDataInstanceMarketOptionsDetails

- Kind: structure
- Provides details about the market (purchasing) option for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketType` | string | no | pattern `\S` | The market type. |
| `SpotOptions` | [AwsEc2LaunchTemplateDataInstanceMarketOptionsSpotOptionsDetails](shapes-2.md#awsec2launchtemplatedatainstancemarketoptionsspotoptionsdetails) | no |  | The options for Spot Instances. |

### AwsEc2LaunchTemplateDataInstanceMarketOptionsSpotOptionsDetails

- Kind: structure
- Provides details about the market (purchasing) options for Spot Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockDurationMinutes` | integer | no |  | Deprecated. |
| `InstanceInterruptionBehavior` | string | no | pattern `\S` | The behavior when a Spot Instance is interrupted. |
| `MaxPrice` | string | no | pattern `\S` | The maximum hourly price you're willing to pay for the Spot Instances. |
| `SpotInstanceType` | string | no | pattern `\S` | The Spot Instance request type. |
| `ValidUntil` | string | no | pattern `\S` | The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ), for persistent requests. |

### AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorCountDetails

- Kind: structure
- The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum number of accelerators. If this parameter isn't specified, there's no maximum limit. To exclude accelerator-enabled instance types, set `Max` to `0`. |
| `Min` | integer | no |  | The minimum number of accelerators. If this parameter isn't specified, there's no minimum limit. |

### AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails

- Kind: structure
- The minimum and maximum amount of memory, in MiB, for the accelerators on an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum amount of memory, in MiB. If this parameter isn't specified, there's no maximum limit. |
| `Min` | integer | no |  | The minimum amount of memory, in MiB. If `0` is specified, there's no maximum limit. |

### AwsEc2LaunchTemplateDataInstanceRequirementsBaselineEbsBandwidthMbpsDetails

- Kind: structure
- The minimum and maximum baseline bandwidth to Amazon Elastic Block Store (Amazon EBS), in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum baseline bandwidth, in Mbps. If this parameter is omitted, there's no maximum limit. |
| `Min` | integer | no |  | The minimum baseline bandwidth, in Mbps. If this parameter is omitted, there's no minimum limit. |

### AwsEc2LaunchTemplateDataInstanceRequirementsDetails

- Kind: structure
- The attributes for the Amazon EC2 instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorCount` | [AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorCountDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsacceleratorcountdetails) | no |  | The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an instance. |
| `AcceleratorManufacturers` | list<string> | no |  | Indicates whether instance types must have accelerators by specific manufacturers. |
| `AcceleratorNames` | list<string> | no |  | The accelerators that must be on the instance type. |
| `AcceleratorTotalMemoryMiB` | [AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsacceleratortotalmemorymibdetails) | no |  | The minimum and maximum amount of total accelerator memory, in MiB. |
| `AcceleratorTypes` | list<string> | no |  | The accelerator types that must be on the instance type. |
| `BareMetal` | string | no | pattern `\S` | Indicates whether bare metal instance types must be included, excluded, or required. |
| `BaselineEbsBandwidthMbps` | [AwsEc2LaunchTemplateDataInstanceRequirementsBaselineEbsBandwidthMbpsDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsbaselineebsbandwidthmbpsdetails) | no |  | The minimum and maximum baseline bandwidth to Amazon EBS, in Mbps. For more information, see [Amazon EBS optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide. |
| `BurstablePerformance` | string | no | pattern `\S` | Indicates whether burstable performance T instance types are included, excluded, or required. For more information, [Burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances.html) in the Amazon EC2 User Guide. |
| `CpuManufacturers` | list<string> | no |  | The CPU manufacturers to include. |
| `ExcludedInstanceTypes` | list<string> | no |  | The instance types to exclude. |
| `InstanceGenerations` | list<string> | no |  | Indicates whether current or previous generation instance types are included. |
| `LocalStorage` | string | no | pattern `\S` | Indicates whether instance types with instance store volumes are included, excluded, or required. For more information, see [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the Amazon EC2 User Guide. |
| `LocalStorageTypes` | list<string> | no |  | The type of local storage that is required. |
| `MemoryGiBPerVCpu` | [AwsEc2LaunchTemplateDataInstanceRequirementsMemoryGiBPerVCpuDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsmemorygibpervcpudetails) | no |  | The minimum and maximum amount of memory per vCPU, in GiB. |
| `MemoryMiB` | [AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsmemorymibdetails) | no |  | The minimum and maximum amount of memory, in MiB. |
| `NetworkInterfaceCount` | [AwsEc2LaunchTemplateDataInstanceRequirementsNetworkInterfaceCountDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsnetworkinterfacecountdetails) | no |  | The minimum and maximum number of network interfaces. |
| `OnDemandMaxPricePercentageOverLowestPrice` | integer | no |  | The price protection threshold for On-Demand Instances. This is the maximum you'll pay for an On-Demand Instance, expressed as a percentage above the least expensive current generation M, C, or R instance type with your specified attributes. When Amazon EC2 selects instance types with your attributes, it excludes instance types priced above your threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>A high value, such as `999999`, turns off price protection. |
| `RequireHibernateSupport` | boolean | no |  | Indicates whether instance types must support hibernation for On-Demand Instances. |
| `SpotMaxPricePercentageOverLowestPrice` | integer | no |  | The price protection threshold for Spot Instances. This is the maximum you'll pay for a Spot Instance, expressed as a percentage above the least expensive current generation M, C, or R instance type with your specified attributes. When Amazon EC2 selects instance types with your attributes, it excludes instance types priced above your threshold.<br>The parameter accepts an integer, which Amazon EC2 interprets as a percentage.<br>A high value, such as `999999`, turns off price protection. |
| `TotalLocalStorageGB` | [AwsEc2LaunchTemplateDataInstanceRequirementsTotalLocalStorageGBDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementstotallocalstoragegbdetails) | no |  | The minimum and maximum amount of total local storage, in GB. |
| `VCpuCount` | [AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails](shapes-2.md#awsec2launchtemplatedatainstancerequirementsvcpucountdetails) | no |  | The minimum and maximum number of vCPUs. |

### AwsEc2LaunchTemplateDataInstanceRequirementsMemoryGiBPerVCpuDetails

- Kind: structure
- The minimum and maximum amount of memory per vCPU, in GiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | double | no |  | The maximum amount of memory per vCPU, in GiB. If this parameter is omitted, there's no maximum limit. |
| `Min` | double | no |  | The minimum amount of memory per vCPU, in GiB. If this parameter is omitted, there's no maximum limit. |

### AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails

- Kind: structure
- The minimum and maximum amount of memory, in MiB, for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum amount of memory, in MiB. |
| `Min` | integer | no |  | The minimum amount of memory, in MiB. |

### AwsEc2LaunchTemplateDataInstanceRequirementsNetworkInterfaceCountDetails

- Kind: structure
- The minimum and maximum number of network interfaces to be attached to an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum number of network interfaces. |
| `Min` | integer | no |  | The minimum number of network interfaces. |

### AwsEc2LaunchTemplateDataInstanceRequirementsTotalLocalStorageGBDetails

- Kind: structure
- The minimum and maximum amount of total local storage, in GB, that an Amazon EC2 instance uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | double | no |  | The maximum amount of total local storage, in GB. |
| `Min` | double | no |  | The minimum amount of total local storage, in GB. |

### AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails

- Kind: structure
- The minimum and maximum number of vCPUs for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Max` | integer | no |  | The maximum number of vCPUs. |
| `Min` | integer | no |  | The minimum number of vCPUs. |

### AwsEc2LaunchTemplateDataLicenseSetDetails

- Kind: structure
- Provides details about the license configuration for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the license configuration. |

### AwsEc2LaunchTemplateDataMaintenanceOptionsDetails

- Kind: structure
- The maintenance options of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRecovery` | string | no | pattern `\S` | Disables the automatic recovery behavior of your instance or sets it to default. |

### AwsEc2LaunchTemplateDataMetadataOptionsDetails

- Kind: structure
- Specifies the metadata options for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpEndpoint` | string | no | pattern `\S` | Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default state is enabled. If you specify a value of `disabled`, you will not be able to access your instance metadata. |
| `HttpProtocolIpv6` | string | no | pattern `\S` | Enables or disables the IPv6 endpoint for the instance metadata service. |
| `HttpTokens` | string | no | pattern `\S` | The state of token usage for your instance metadata requests. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel. |
| `InstanceMetadataTags` | string | no | pattern `\S` | When set to `enabled`, this parameter allows access to instance tags from the instance metadata. When set to `disabled`, it turns off access to instance tags from the instance metadata. For more information, see [Work with instance tags in instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#work-with-tags-in-IMDS) in the Amazon EC2 User Guide. |

### AwsEc2LaunchTemplateDataMonitoringDetails

- Kind: structure
- The monitoring for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables detailed monitoring when `true` is specified. Otherwise, basic monitoring is enabled. For more information about detailed monitoring, see [Enable or turn off detailed monitoring for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-cloudwatch-new.html) in the Amazon EC2 User Guide. |

### AwsEc2LaunchTemplateDataNetworkInterfaceSetDetails

- Kind: structure
- One or more network interfaces to attach to an Amazon EC2 instance. If you specify a network interface, you must specify security groups and subnets as part of the network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociateCarrierIpAddress` | boolean | no |  | Indicates whether to associate a Carrier IP address with eth0 for a new network interface. You use this option when you launch an instance in a Wavelength Zone and want to associate a Carrier IP address with the network interface. For more information, see [Carrier IP address](https://docs.aws.amazon.com/wavelength/latest/developerguide/how-wavelengths-work.html#provider-owned-ip) in the Wavelength Developer Guide. |
| `AssociatePublicIpAddress` | boolean | no |  | Associates a public IPv4 address with eth0 for a new network interface. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `Description` | string | no | pattern `\S` | A description for the network interface. |
| `DeviceIndex` | integer | no |  | The device index for the network interface attachment. |
| `Groups` | list<string> | no |  | The IDs of one or more security groups. |
| `InterfaceType` | string | no | pattern `\S` | The type of network interface. |
| `Ipv4PrefixCount` | integer | no |  | The number of IPv4 prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv4Prefixes` option. |
| `Ipv4Prefixes` | list<[AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesDetails](shapes-2.md#awsec2launchtemplatedatanetworkinterfacesetipv4prefixesdetails)> | no |  | One or more IPv4 prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv4PrefixCount` option. |
| `Ipv6AddressCount` | integer | no |  | The number of IPv6 addresses to assign to a network interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range. You can't use this option if you use `Ipv6Addresses`. |
| `Ipv6Addresses` | list<[AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv6AddressesDetails](shapes-2.md#awsec2launchtemplatedatanetworkinterfacesetipv6addressesdetails)> | no |  | One or more specific IPv6 addresses from the IPv6 CIDR block range of your subnet. You can't use this option if you use `Ipv6AddressCount`. |
| `Ipv6PrefixCount` | integer | no |  | The number of IPv6 prefixes to be automatically assigned to the network interface. You cannot use this option if you use the `Ipv6Prefix` option. |
| `Ipv6Prefixes` | list<[AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv6PrefixesDetails](shapes-2.md#awsec2launchtemplatedatanetworkinterfacesetipv6prefixesdetails)> | no |  | One or more IPv6 prefixes to be assigned to the network interface. You cannot use this option if you use the `Ipv6PrefixCount` option. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. Some instance types support multiple network cards. The primary network interface must be assigned to network card index `0`. The default is network card index `0`. |
| `NetworkInterfaceId` | string | no | pattern `\S` | The ID of the network interface. |
| `PrivateIpAddress` | string | no | pattern `\S` | The primary private IPv4 address of the network interface. |
| `PrivateIpAddresses` | list<[AwsEc2LaunchTemplateDataNetworkInterfaceSetPrivateIpAddressesDetails](shapes-2.md#awsec2launchtemplatedatanetworkinterfacesetprivateipaddressesdetails)> | no |  | One or more private IPv4 addresses. |
| `SecondaryPrivateIpAddressCount` | integer | no |  | The number of secondary private IPv4 addresses to assign to a network interface. |
| `SubnetId` | string | no | pattern `\S` | The ID of the subnet for the network interface. |

### AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesDetails

- Kind: structure
- Provides details on one or more IPv4 prefixes for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4Prefix` | string | no | pattern `\S` | The IPv4 prefix. For more information, see [Assigning prefixes to Amazon EC2 network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-prefix-eni.html) in the Amazon Elastic Compute Cloud User Guide. |

### AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv6AddressesDetails

- Kind: structure
- Specifies an IPv6 address in an Amazon EC2 launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no | pattern `\S` | One or more specific IPv6 addresses from the IPv6 CIDR block range of your subnet. |

### AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv6PrefixesDetails

- Kind: structure
- Provides details on one or more IPv6 prefixes to be assigned to the network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Prefix` | string | no | pattern `\S` | The IPv6 prefix. |

### AwsEc2LaunchTemplateDataNetworkInterfaceSetPrivateIpAddressesDetails

- Kind: structure
- One or more private IPv4 addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Primary` | boolean | no |  | Indicates whether the private IPv4 address is the primary private IPv4 address. Only one IPv4 address can be designated as primary. |
| `PrivateIpAddress` | string | no | pattern `\S` | The private IPv4 address. |

### AwsEc2LaunchTemplateDataPlacementDetails

- Kind: structure
- Provides details about the placement of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Affinity` | string | no | pattern `\S` | The affinity setting for an instance on an EC2 Dedicated Host. |
| `AvailabilityZone` | string | no | pattern `\S` | The Availability Zone for the instance. |
| `GroupName` | string | no | pattern `\S` | The name of the placement group for the instance. |
| `HostId` | string | no | pattern `\S` | The ID of the Dedicated Host for the instance. |
| `HostResourceGroupArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the host resource group in which to launch the instances. |
| `PartitionNumber` | integer | no |  | The number of the partition the instance should launch in. |
| `SpreadDomain` | string | no | pattern `\S` | Reserved for future use. |
| `Tenancy` | string | no | pattern `\S` | The tenancy of the instance (if the instance is running in a VPC). An instance with a tenancy of dedicated runs on single-tenant hardware. |

### AwsEc2LaunchTemplateDataPrivateDnsNameOptionsDetails

- Kind: structure
- Describes the options for Amazon EC2 instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `HostnameType` | string | no | pattern `\S` | The type of hostname for EC2 instances. |

### AwsEc2LaunchTemplateDetails

- Kind: structure
- Specifies the properties for creating an Amazon Elastic Compute Cloud (Amazon EC2) launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateName` | string | no | pattern `\S` | A name for the launch template. |
| `Id` | string | no | pattern `\S` | An ID for the launch template. |
| `LaunchTemplateData` | [AwsEc2LaunchTemplateDataDetails](shapes-2.md#awsec2launchtemplatedatadetails) | no |  | The information to include in the launch template. |
| `DefaultVersionNumber` | long | no |  | The default version of the launch template. |
| `LatestVersionNumber` | long | no |  | The latest version of the launch template. |

### AwsEc2NetworkAclAssociation

- Kind: structure
- An association between the network ACL and a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkAclAssociationId` | string | no | pattern `\S` | The identifier of the association between the network ACL and the subnet. |
| `NetworkAclId` | string | no | pattern `\S` | The identifier of the network ACL. |
| `SubnetId` | string | no | pattern `\S` | The identifier of the subnet that is associated with the network ACL. |

### AwsEc2NetworkInterfaceAttachment

- Kind: structure
- Information about the network interface attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | string | no | pattern `\S` | Indicates when the attachment initiated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `AttachmentId` | string | no | pattern `\S` | The identifier of the network interface attachment |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `DeviceIndex` | integer | no |  | The device index of the network interface attachment on the instance. |
| `InstanceId` | string | no | pattern `\S` | The ID of the instance. |
| `InstanceOwnerId` | string | no | pattern `\S` | The Amazon Web Services account ID of the owner of the instance. |
| `Status` | string | no | pattern `\S` | The attachment state.<br>Valid values: `attaching` \| `attached` \| `detaching` \| `detached` |

### AwsEc2NetworkInterfaceDetails

- Kind: structure
- Details about the network interface

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachment` | [AwsEc2NetworkInterfaceAttachment](shapes-2.md#awsec2networkinterfaceattachment) | no |  | The network interface attachment. |
| `NetworkInterfaceId` | string | no | pattern `\S` | The ID of the network interface. |
| `SecurityGroups` | list<[AwsEc2NetworkInterfaceSecurityGroup](shapes-2.md#awsec2networkinterfacesecuritygroup)> | no |  | Security groups for the network interface. |
| `SourceDestCheck` | boolean | no |  | Indicates whether traffic to or from the instance is validated. |
| `IpV6Addresses` | list<[AwsEc2NetworkInterfaceIpV6AddressDetail](shapes-2.md#awsec2networkinterfaceipv6addressdetail)> | no |  | The IPv6 addresses associated with the network interface. |
| `PrivateIpAddresses` | list<[AwsEc2NetworkInterfacePrivateIpAddressDetail](shapes-2.md#awsec2networkinterfaceprivateipaddressdetail)> | no |  | The private IPv4 addresses associated with the network interface. |
| `PublicDnsName` | string | no | pattern `\S` | The public DNS name of the network interface. |
| `PublicIp` | string | no | pattern `\S` | The address of the Elastic IP address bound to the network interface. |

### AwsEc2NetworkInterfaceIpV6AddressDetail

- Kind: structure
- Provides information about an IPV6 address that is associated with the network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpV6Address` | string | no | pattern `\S` | The IPV6 address. |

### AwsEc2NetworkInterfacePrivateIpAddressDetail

- Kind: structure
- Provides information about a private IPv4 address that is with the network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no | pattern `\S` | The IP address. |
| `PrivateDnsName` | string | no | pattern `\S` | The private DNS name for the IP address. |

### AwsEc2NetworkInterfaceSecurityGroup

- Kind: structure
- A security group associated with the network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | pattern `\S` | The name of the security group. |
| `GroupId` | string | no | pattern `\S` | The ID of the security group. |

### AwsEc2SecurityGroupDetails

- Kind: structure
- Details about an Amazon EC2 security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | pattern `\S` | The name of the security group. |
| `GroupId` | string | no | pattern `\S` | The ID of the security group. |
| `OwnerId` | string | no | pattern `\S` | The Amazon Web Services account ID of the owner of the security group. |
| `VpcId` | string | no | pattern `\S` | [VPC only] The ID of the VPC for the security group. |
| `IpPermissions` | list<[AwsEc2SecurityGroupIpPermission](shapes-2.md#awsec2securitygroupippermission)> | no |  | The inbound rules associated with the security group. |
| `IpPermissionsEgress` | list<[AwsEc2SecurityGroupIpPermission](shapes-2.md#awsec2securitygroupippermission)> | no |  | [VPC only] The outbound rules associated with the security group. |

### AwsEc2SecurityGroupIpPermission

- Kind: structure
- An IP permission for an EC2 security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpProtocol` | string | no | pattern `\S` | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number.<br>[VPC only] Use `-1` to specify all protocols.<br>When authorizing security group rules, specifying `-1` or a protocol number other than `tcp`, `udp`, `icmp`, or `icmpv6` allows traffic on all ports, regardless of any port range you specify.<br>For `tcp`, `udp`, and `icmp`, you must specify a port range.<br>For `icmpv6`, the port range is optional. If you omit the port range, traffic for all types and codes is allowed. |
| `FromPort` | integer | no |  | The start of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 type number.<br>A value of -1 indicates all ICMP/ICMPv6 types. If you specify all ICMP/ICMPv6 types, you must specify all codes. |
| `ToPort` | integer | no |  | The end of the port range for the TCP and UDP protocols, or an ICMP/ICMPv6 code.<br>A value of `-1` indicates all ICMP/ICMPv6 codes. If you specify all ICMP/ICMPv6 types, you must specify all codes. |
| `UserIdGroupPairs` | list<[AwsEc2SecurityGroupUserIdGroupPair](shapes-2.md#awsec2securitygroupuseridgrouppair)> | no |  | The security group and Amazon Web Services account ID pairs. |
| `IpRanges` | list<[AwsEc2SecurityGroupIpRange](shapes-2.md#awsec2securitygroupiprange)> | no |  | The IPv4 ranges. |
| `Ipv6Ranges` | list<[AwsEc2SecurityGroupIpv6Range](shapes-2.md#awsec2securitygroupipv6range)> | no |  | The IPv6 ranges. |
| `PrefixListIds` | list<[AwsEc2SecurityGroupPrefixListId](shapes-2.md#awsec2securitygroupprefixlistid)> | no |  | [VPC only] The prefix list IDs for an Amazon Web Services service. With outbound rules, this is the Amazon Web Services service to access through a VPC endpoint from instances associated with the security group. |

### AwsEc2SecurityGroupIpRange

- Kind: structure
- A range of IPv4 addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIp` | string | no | pattern `\S` | The IPv4 CIDR range. You can specify either a CIDR range or a source security group, but not both. To specify a single IPv4 address, use the /32 prefix length. |

### AwsEc2SecurityGroupIpv6Range

- Kind: structure
- A range of IPv6 addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIpv6` | string | no | pattern `\S` | The IPv6 CIDR range. You can specify either a CIDR range or a source security group, but not both. To specify a single IPv6 address, use the /128 prefix length. |

### AwsEc2SecurityGroupPrefixListId

- Kind: structure
- A prefix list ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixListId` | string | no | pattern `\S` | The ID of the prefix. |

### AwsEc2SecurityGroupUserIdGroupPair

- Kind: structure
- A relationship between a security group and a user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no | pattern `\S` | The ID of the security group. |
| `GroupName` | string | no | pattern `\S` | The name of the security group. |
| `PeeringStatus` | string | no | pattern `\S` | The status of a VPC peering connection, if applicable. |
| `UserId` | string | no | pattern `\S` | The ID of an Amazon Web Services account.<br>For a referenced security group in another VPC, the account ID of the referenced security group is returned in the response. If the referenced security group is deleted, this value is not returned.<br>[EC2-Classic] Required when adding or removing rules that reference a security group in another VPC. |
| `VpcId` | string | no | pattern `\S` | The ID of the VPC for the referenced security group, if applicable. |
| `VpcPeeringConnectionId` | string | no | pattern `\S` | The ID of the VPC peering connection, if applicable. |

### AwsEc2TransitGatewayDetails

- Kind: structure
- Information about an Amazon Web Services Amazon EC2 Transit Gateway that interconnects virtual private clouds (VPCs) and on-premises networks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The ID of the transit gateway. |
| `Description` | string | no | pattern `\S` | The description of the transit gateway. |
| `DefaultRouteTablePropagation` | string | no | pattern `\S` | Turn on or turn off automatic propagation of routes to the default propagation route table. |
| `AutoAcceptSharedAttachments` | string | no | pattern `\S` | Turn on or turn off automatic acceptance of attachment requests. |
| `DefaultRouteTableAssociation` | string | no | pattern `\S` | Turn on or turn off automatic association with the default association route table. |
| `TransitGatewayCidrBlocks` | list<string> | no |  | The transit gateway Classless Inter-Domain Routing (CIDR) blocks. |
| `AssociationDefaultRouteTableId` | string | no | pattern `\S` | The ID of the default association route table. |
| `PropagationDefaultRouteTableId` | string | no | pattern `\S` | The ID of the default propagation route table. |
| `VpnEcmpSupport` | string | no | pattern `\S` | Turn on or turn off Equal Cost Multipath Protocol (ECMP) support. |
| `DnsSupport` | string | no | pattern `\S` | Turn on or turn off DNS support. |
| `MulticastSupport` | string | no | pattern `\S` | Indicates whether multicast is supported on the transit gateway. |
| `AmazonSideAsn` | integer | no |  | A private Autonomous System Number (ASN) for the Amazon side of a BGP session. |

### AwsEc2VolumeAttachment

- Kind: structure
- An attachment to an Amazon EC2 volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | string | no | pattern `\S` | The datetime when the attachment initiated. |
| `DeleteOnTermination` | boolean | no |  | Whether the EBS volume is deleted when the EC2 instance is terminated. |
| `InstanceId` | string | no | pattern `\S` | The identifier of the EC2 instance. |
| `Status` | string | no | pattern `\S` | The attachment state of the volume. Valid values are as follows:<br>- `attaching`<br>- `attached`<br>- `busy`<br>- `detaching`<br>- `detached` |

### AwsEc2VolumeDetails

- Kind: structure
- Details about an EC2 volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateTime` | string | no | pattern `\S` | Indicates when the volume was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DeviceName` | string | no | pattern `\S` | The device name for the volume that is attached to the instance. |
| `Encrypted` | boolean | no |  | Specifies whether the volume is encrypted. |
| `Size` | integer | no |  | The size of the volume, in GiBs. |
| `SnapshotId` | string | no | pattern `\S` | The snapshot from which the volume was created. |
| `Status` | string | no | pattern `\S` | The volume state. Valid values are as follows:<br>- `available`<br>- `creating`<br>- `deleted`<br>- `deleting`<br>- `error`<br>- `in-use` |
| `KmsKeyId` | string | no | pattern `\S` | The ARN of the KMS key that was used to protect the volume encryption key for the volume. |
| `Attachments` | list<[AwsEc2VolumeAttachment](shapes-2.md#awsec2volumeattachment)> | no |  | The volume attachments. |
| `VolumeId` | string | no | pattern `\S` | The ID of the volume. |
| `VolumeType` | string | no | pattern `\S` | The volume type. |
| `VolumeScanStatus` | string | no | pattern `\S` | Indicates whether the volume was scanned or skipped. |

### AwsEc2VpcEndpointServiceDetails

- Kind: structure
- Contains details about the service configuration for a VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptanceRequired` | boolean | no |  | Whether requests from other Amazon Web Services accounts to create an endpoint to the service must first be accepted. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones where the service is available. |
| `BaseEndpointDnsNames` | list<string> | no |  | The DNS names for the service. |
| `ManagesVpcEndpoints` | boolean | no |  | Whether the service manages its VPC endpoints. |
| `GatewayLoadBalancerArns` | list<string> | no |  | The ARNs of the Gateway Load Balancers for the service. |
| `NetworkLoadBalancerArns` | list<string> | no |  | The ARNs of the Network Load Balancers for the service. |
| `PrivateDnsName` | string | no | pattern `\S` | The private DNS name for the service. |
| `ServiceId` | string | no | pattern `\S` | The identifier of the service. |
| `ServiceName` | string | no | pattern `\S` | The name of the service. |
| `ServiceState` | string | no | pattern `\S` | The current state of the service. Valid values are as follows:<br>- `Available`<br>- `Deleted`<br>- `Deleting`<br>- `Failed`<br>- `Pending` |
| `ServiceType` | list<[AwsEc2VpcEndpointServiceServiceTypeDetails](shapes-2.md#awsec2vpcendpointserviceservicetypedetails)> | no |  | The types for the service. |

### AwsEc2VpcEndpointServiceServiceTypeDetails

- Kind: structure
- The service type information for a VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | string | no | pattern `\S` | The type of service. |

### AwsEc2VpcPeeringConnectionStatusDetails

- Kind: structure
- Details about the status of the VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | pattern `\S` | The status of the VPC peering connection. |
| `Message` | string | no | pattern `\S` | A message that provides more information about the status, if applicable. |

### AwsEc2VpnConnectionDetails

- Kind: structure
- Details about an Amazon EC2 VPN connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | no | pattern `\S` | The identifier of the VPN connection. |
| `State` | string | no | pattern `\S` | The current state of the VPN connection. Valid values are as follows:<br>- `available`<br>- `deleted`<br>- `deleting`<br>- `pending` |
| `CustomerGatewayId` | string | no | pattern `\S` | The identifier of the customer gateway that is at your end of the VPN connection. |
| `CustomerGatewayConfiguration` | string | no | pattern `\S` | The configuration information for the VPN connection's customer gateway, in the native XML format. |
| `Type` | string | no | pattern `\S` | The type of VPN connection. |
| `VpnGatewayId` | string | no | pattern `\S` | The identifier of the virtual private gateway that is at the Amazon Web Services side of the VPN connection. |
| `Category` | string | no | pattern `\S` | The category of the VPN connection. `VPN` indicates an Amazon Web Services VPN connection. `VPN-Classic` indicates an Amazon Web Services Classic VPN connection. |
| `VgwTelemetry` | list<[AwsEc2VpnConnectionVgwTelemetryDetails](shapes-2.md#awsec2vpnconnectionvgwtelemetrydetails)> | no |  | Information about the VPN tunnel. |
| `Options` | [AwsEc2VpnConnectionOptionsDetails](shapes-2.md#awsec2vpnconnectionoptionsdetails) | no |  | The VPN connection options. |
| `Routes` | list<[AwsEc2VpnConnectionRoutesDetails](shapes-2.md#awsec2vpnconnectionroutesdetails)> | no |  | The static routes that are associated with the VPN connection. |
| `TransitGatewayId` | string | no | pattern `\S` | The identifier of the transit gateway that is associated with the VPN connection. |

### AwsEc2VpnConnectionOptionsDetails

- Kind: structure
- VPN connection options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StaticRoutesOnly` | boolean | no |  | Whether the VPN connection uses static routes only. |
| `TunnelOptions` | list<[AwsEc2VpnConnectionOptionsTunnelOptionsDetails](shapes-2.md#awsec2vpnconnectionoptionstunneloptionsdetails)> | no |  | The VPN tunnel options. |

### AwsEc2VpnConnectionOptionsTunnelOptionsDetails

- Kind: structure
- The VPN tunnel options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DpdTimeoutSeconds` | integer | no |  | The number of seconds after which a Dead Peer Detection (DPD) timeout occurs. |
| `IkeVersions` | list<string> | no |  | The Internet Key Exchange (IKE) versions that are permitted for the VPN tunnel. |
| `OutsideIpAddress` | string | no | pattern `\S` | The external IP address of the VPN tunnel. |
| `Phase1DhGroupNumbers` | list<integer> | no |  | The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase1EncryptionAlgorithms` | list<string> | no |  | The permitted encryption algorithms for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase1IntegrityAlgorithms` | list<string> | no |  | The permitted integrity algorithms for the VPN tunnel for phase 1 IKE negotiations. |
| `Phase1LifetimeSeconds` | integer | no |  | The lifetime for phase 1 of the IKE negotiation, in seconds. |
| `Phase2DhGroupNumbers` | list<integer> | no |  | The permitted Diffie-Hellman group numbers for the VPN tunnel for phase 2 IKE negotiations. |
| `Phase2EncryptionAlgorithms` | list<string> | no |  | The permitted encryption algorithms for the VPN tunnel for phase 2 IKE negotiations. |
| `Phase2IntegrityAlgorithms` | list<string> | no |  | The permitted integrity algorithms for the VPN tunnel for phase 2 IKE negotiations. |
| `Phase2LifetimeSeconds` | integer | no |  | The lifetime for phase 2 of the IKE negotiation, in seconds. |
| `PreSharedKey` | string | no | pattern `\S` | The preshared key to establish initial authentication between the virtual private gateway and the customer gateway. |
| `RekeyFuzzPercentage` | integer | no |  | The percentage of the rekey window, which is determined by `RekeyMarginTimeSeconds` during which the rekey time is randomly selected. |
| `RekeyMarginTimeSeconds` | integer | no |  | The margin time, in seconds, before the phase 2 lifetime expires, during which the Amazon Web Services side of the VPN connection performs an IKE rekey. |
| `ReplayWindowSize` | integer | no |  | The number of packets in an IKE replay window. |
| `TunnelInsideCidr` | string | no | pattern `\S` | The range of inside IPv4 addresses for the tunnel. |

### AwsEc2VpnConnectionRoutesDetails

- Kind: structure
- A static routes associated with the VPN connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no | pattern `\S` | The CIDR block associated with the local subnet of the customer data center. |
| `State` | string | no | pattern `\S` | The current state of the static route. |

### AwsEc2VpnConnectionVgwTelemetryDetails

- Kind: structure
- Information about the VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptedRouteCount` | integer | no |  | The number of accepted routes. |
| `CertificateArn` | string | no | pattern `\S` | The ARN of the VPN tunnel endpoint certificate. |
| `LastStatusChange` | string | no | pattern `\S` | The date and time of the last change in status.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `OutsideIpAddress` | string | no | pattern `\S` | The Internet-routable IP address of the virtual private gateway's outside interface. |
| `Status` | string | no | pattern `\S` | The status of the VPN tunnel. Valid values are `DOWN` or `UP`. |
| `StatusMessage` | string | no | pattern `\S` | If an error occurs, a description of the error. |

### AwsEcrContainerImageDetails

- Kind: structure
- Information about an Amazon ECR image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegistryId` | string | no | pattern `\S` | The Amazon Web Services account identifier that is associated with the registry that the image belongs to. |
| `RepositoryName` | string | no | pattern `\S` | The name of the repository that the image belongs to. |
| `Architecture` | string | no | pattern `\S` | The architecture of the image. Valid values are as follows:<br>- `arm64`<br>- `i386`<br>- `x86_64` |
| `ImageDigest` | string | no | pattern `\S` | The sha256 digest of the image manifest. |
| `ImageTags` | list<string> | no |  | The list of tags that are associated with the image. |
| `ImagePublishedAt` | string | no | pattern `\S` | The date and time when the image was pushed to the repository.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsEcrRepositoryDetails

- Kind: structure
- Provides information about an Amazon Elastic Container Registry repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the repository. |
| `ImageScanningConfiguration` | [AwsEcrRepositoryImageScanningConfigurationDetails](shapes-2.md#awsecrrepositoryimagescanningconfigurationdetails) | no |  | The image scanning configuration for a repository. |
| `ImageTagMutability` | string | no | pattern `\S` | The tag mutability setting for the repository. Valid values are `IMMUTABLE` or `MUTABLE`. |
| `LifecyclePolicy` | [AwsEcrRepositoryLifecyclePolicyDetails](shapes-2.md#awsecrrepositorylifecyclepolicydetails) | no |  | Information about the lifecycle policy for the repository. |
| `RepositoryName` | string | no | pattern `\S` | The name of the repository. |
| `RepositoryPolicyText` | string | no | pattern `\S` | The text of the repository policy. |

### AwsEcrRepositoryImageScanningConfigurationDetails

- Kind: structure
- The image scanning configuration for a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanOnPush` | boolean | no |  | Whether to scan images after they are pushed to a repository. |

### AwsEcrRepositoryLifecyclePolicyDetails

- Kind: structure
- Information about the lifecycle policy for the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecyclePolicyText` | string | no | pattern `\S` | The text of the lifecycle policy. |
| `RegistryId` | string | no | pattern `\S` | The Amazon Web Services account identifier that is associated with the registry that contains the repository. |

### AwsEcsClusterClusterSettingsDetails

- Kind: structure
- Indicates whether to enable CloudWatch Container Insights for the ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the setting. The valid value is `containerInsights`. |
| `Value` | string | no | pattern `\S` | The value of the setting. Valid values are `disabled` or `enabled`. |

### AwsEcsClusterConfigurationDetails

- Kind: structure
- The run command configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecuteCommandConfiguration` | [AwsEcsClusterConfigurationExecuteCommandConfigurationDetails](shapes-2.md#awsecsclusterconfigurationexecutecommandconfigurationdetails) | no |  | Contains the run command configuration for the cluster. |

### AwsEcsClusterConfigurationExecuteCommandConfigurationDetails

- Kind: structure
- Contains the run command configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | pattern `\S` | The identifier of the KMS key that is used to encrypt the data between the local client and the container. |
| `LogConfiguration` | [AwsEcsClusterConfigurationExecuteCommandConfigurationLogConfigurationDetails](shapes-2.md#awsecsclusterconfigurationexecutecommandconfigurationlogconfigurationdetails) | no |  | The log configuration for the results of the run command actions. Required if `Logging` is `OVERRIDE`. |
| `Logging` | string | no | pattern `\S` | The log setting to use for redirecting logs for run command results. |

### AwsEcsClusterConfigurationExecuteCommandConfigurationLogConfigurationDetails

- Kind: structure
- The log configuration for the results of the run command actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchEncryptionEnabled` | boolean | no |  | Whether to enable encryption on the CloudWatch logs. |
| `CloudWatchLogGroupName` | string | no | pattern `\S` | The name of the CloudWatch log group to send the logs to. |
| `S3BucketName` | string | no | pattern `\S` | The name of the S3 bucket to send logs to. |
| `S3EncryptionEnabled` | boolean | no |  | Whether to encrypt the logs that are sent to the S3 bucket. |
| `S3KeyPrefix` | string | no | pattern `\S` | Identifies the folder in the S3 bucket to send the logs to. |

### AwsEcsClusterDefaultCapacityProviderStrategyDetails

- Kind: structure
- The default capacity provider strategy for the cluster. The default capacity provider strategy is used when services or tasks are run without a specified launch type or capacity provider strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Base` | integer | no |  | The minimum number of tasks to run on the specified capacity provider. |
| `CapacityProvider` | string | no | pattern `\S` | The name of the capacity provider. |
| `Weight` | integer | no |  | The relative percentage of the total number of tasks launched that should use the capacity provider. |

### AwsEcsClusterDetails

- Kind: structure
- Provides details about an Amazon ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) that identifies the cluster. |
| `ActiveServicesCount` | integer | no |  | The number of services that are running on the cluster in an `ACTIVE` state. You can view these services with the Amazon ECS [`ListServices`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListServices.html) API operation. |
| `CapacityProviders` | list<string> | no |  | The short name of one or more capacity providers to associate with the cluster. |
| `ClusterSettings` | list<[AwsEcsClusterClusterSettingsDetails](shapes-2.md#awsecsclusterclustersettingsdetails)> | no |  | The setting to use to create the cluster. Specifically used to configure whether to enable CloudWatch Container Insights for the cluster. |
| `Configuration` | [AwsEcsClusterConfigurationDetails](shapes-2.md#awsecsclusterconfigurationdetails) | no |  | The run command configuration for the cluster. |
| `DefaultCapacityProviderStrategy` | list<[AwsEcsClusterDefaultCapacityProviderStrategyDetails](shapes-2.md#awsecsclusterdefaultcapacityproviderstrategydetails)> | no |  | The default capacity provider strategy for the cluster. The default capacity provider strategy is used when services or tasks are run without a specified launch type or capacity provider strategy. |
| `ClusterName` | string | no | pattern `\S` | A name that you use to identify your cluster. |
| `RegisteredContainerInstancesCount` | integer | no |  | The number of container instances registered into the cluster. This includes container instances in both `ACTIVE` and `DRAINING` status. |
| `RunningTasksCount` | integer | no |  | The number of tasks in the cluster that are in the `RUNNING` state. |
| `Status` | string | no | pattern `\S` | The status of the cluster. |

### AwsEcsServiceCapacityProviderStrategyDetails

- Kind: structure
- Strategy item for the capacity provider strategy that the service uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Base` | integer | no |  | The minimum number of tasks to run on the capacity provider. Only one strategy item can specify a value for `Base`.<br>The value must be between 0 and 100000. |
| `CapacityProvider` | string | no | pattern `\S` | The short name of the capacity provider. |
| `Weight` | integer | no |  | The relative percentage of the total number of tasks that should use the capacity provider.<br>If no weight is specified, the default value is 0. At least one capacity provider must have a weight greater than 0.<br>The value can be between 0 and 1000. |

### AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails

- Kind: structure
- Determines whether a service deployment fails if a service cannot reach a steady state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enable` | boolean | no |  | Whether to enable the deployment circuit breaker logic for the service. |
| `Rollback` | boolean | no |  | Whether to roll back the service if a service deployment fails. If rollback is enabled, when a service deployment fails, the service is rolled back to the last deployment that completed successfully. |

### AwsEcsServiceDeploymentConfigurationDetails

- Kind: structure
- Optional deployment parameters for the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentCircuitBreaker` | [AwsEcsServiceDeploymentConfigurationDeploymentCircuitBreakerDetails](shapes-2.md#awsecsservicedeploymentconfigurationdeploymentcircuitbreakerdetails) | no |  | Determines whether a service deployment fails if a service cannot reach a steady state. |
| `MaximumPercent` | integer | no |  | For a service that uses the rolling update (`ECS`) deployment type, the maximum number of tasks in a service that are allowed in the `RUNNING` or `PENDING` state during a deployment, and for tasks that use the EC2 launch type, when any container instances are in the `DRAINING` state. Provided as a percentage of the desired number of tasks. The default value is 200%.<br>For a service that uses the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types, and tasks that use the EC2 launch type, the maximum number of tasks in the service that remain in the `RUNNING` state while the container instances are in the `DRAINING` state.<br>For the Fargate launch type, the maximum percent value is not used. |
| `MinimumHealthyPercent` | integer | no |  | For a service that uses the rolling update (`ECS`) deployment type, the minimum number of tasks in a service that must remain in the `RUNNING` state during a deployment, and while any container instances are in the `DRAINING` state if the service contains tasks using the EC2 launch type. Expressed as a percentage of the desired number of tasks. The default value is 100%.<br>For a service that uses the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types and tasks that use the EC2 launch type, the minimum number of the tasks in the service that remain in the `RUNNING` state while the container instances are in the `DRAINING` state.<br>For the Fargate launch type, the minimum healthy percent value is not used. |

### AwsEcsServiceDeploymentControllerDetails

- Kind: structure
- Information about the deployment controller type that the service uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The rolling update (`ECS`) deployment type replaces the current running version of the container with the latest version.<br>The blue/green (`CODE_DEPLOY`) deployment type uses the blue/green deployment model that is powered by CodeDeploy. This deployment model a new deployment of a service can be verified before production traffic is sent to it.<br>The external (`EXTERNAL`) deployment type allows the use of any third-party deployment controller for full control over the deployment process for an Amazon ECS service.<br>Valid values: `ECS` \| `CODE_DEPLOY` \| `EXTERNAL` |

### AwsEcsServiceDetails

- Kind: structure
- Provides details about a service within an ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityProviderStrategy` | list<[AwsEcsServiceCapacityProviderStrategyDetails](shapes-2.md#awsecsservicecapacityproviderstrategydetails)> | no |  | The capacity provider strategy that the service uses. |
| `Cluster` | string | no | pattern `\S` | The ARN of the cluster that hosts the service. |
| `DeploymentConfiguration` | [AwsEcsServiceDeploymentConfigurationDetails](shapes-2.md#awsecsservicedeploymentconfigurationdetails) | no |  | Deployment parameters for the service. Includes the number of tasks that run and the order in which to start and stop tasks. |
| `DeploymentController` | [AwsEcsServiceDeploymentControllerDetails](shapes-2.md#awsecsservicedeploymentcontrollerdetails) | no |  | Contains the deployment controller type that the service uses. |
| `DesiredCount` | integer | no |  | The number of instantiations of the task definition to run on the service. |
| `EnableEcsManagedTags` | boolean | no |  | Whether to enable Amazon ECS managed tags for the tasks in the service. |
| `EnableExecuteCommand` | boolean | no |  | Whether the execute command functionality is enabled for the service. |
| `HealthCheckGracePeriodSeconds` | integer | no |  | After a task starts, the amount of time in seconds that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing target health checks. |
| `LaunchType` | string | no | pattern `\S` | The launch type that the service uses.<br>Valid values: `EC2` \| `FARGATE` \| `EXTERNAL` |
| `LoadBalancers` | list<[AwsEcsServiceLoadBalancersDetails](shapes-2.md#awsecsserviceloadbalancersdetails)> | no |  | Information about the load balancers that the service uses. |
| `Name` | string | no | pattern `\S` | The name of the service. |
| `NetworkConfiguration` | [AwsEcsServiceNetworkConfigurationDetails](shapes-2.md#awsecsservicenetworkconfigurationdetails) | no |  | For tasks that use the `awsvpc` networking mode, the VPC subnet and security group configuration. |
| `PlacementConstraints` | list<[AwsEcsServicePlacementConstraintsDetails](shapes-2.md#awsecsserviceplacementconstraintsdetails)> | no |  | The placement constraints for the tasks in the service. |
| `PlacementStrategies` | list<[AwsEcsServicePlacementStrategiesDetails](shapes-2.md#awsecsserviceplacementstrategiesdetails)> | no |  | Information about how tasks for the service are placed. |
| `PlatformVersion` | string | no | pattern `\S` | The platform version on which to run the service. Only specified for tasks that are hosted on Fargate. If a platform version is not specified, the `LATEST` platform version is used by default. |
| `PropagateTags` | string | no | pattern `\S` | Indicates whether to propagate the tags from the task definition to the task or from the service to the task. If no value is provided, then tags are not propagated.<br>Valid values: `TASK_DEFINITION` \| `SERVICE` |
| `Role` | string | no | pattern `\S` | The ARN of the IAM role that is associated with the service. The role allows the Amazon ECS container agent to register container instances with an Elastic Load Balancing load balancer. |
| `SchedulingStrategy` | string | no | pattern `\S` | The scheduling strategy to use for the service.<br>The `REPLICA` scheduling strategy places and maintains the desired number of tasks across the cluster. By default, the service scheduler spreads tasks across Availability Zones. Task placement strategies and constraints are used to customize task placement decisions.<br>The `DAEMON` scheduling strategy deploys exactly one task on each active container instance that meets all of the task placement constraints that are specified in the cluster. The service scheduler also evaluates the task placement constraints for running tasks and stops tasks that don't meet the placement constraints.<br>Valid values: `REPLICA` \| `DAEMON` |
| `ServiceArn` | string | no | pattern `\S` | The ARN of the service. |
| `ServiceName` | string | no | pattern `\S` | The name of the service.<br>The name can contain up to 255 characters. It can use letters, numbers, underscores, and hyphens. |
| `ServiceRegistries` | list<[AwsEcsServiceServiceRegistriesDetails](shapes-2.md#awsecsserviceserviceregistriesdetails)> | no |  | Information about the service discovery registries to assign to the service. |
| `TaskDefinition` | string | no | pattern `\S` | The task definition to use for tasks in the service. |

### AwsEcsServiceLoadBalancersDetails

- Kind: structure
- Information about a load balancer that the service uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerName` | string | no | pattern `\S` | The name of the container to associate with the load balancer. |
| `ContainerPort` | integer | no |  | The port on the container to associate with the load balancer. This port must correspond to a `containerPort` in the task definition the tasks in the service are using. For tasks that use the EC2 launch type, the container instance they are launched on must allow ingress traffic on the `hostPort` of the port mapping. |
| `LoadBalancerName` | string | no | pattern `\S` | The name of the load balancer to associate with the Amazon ECS service or task set.<br>Only specified when using a Classic Load Balancer. For an Application Load Balancer or a Network Load Balancer, the load balancer name is omitted. |
| `TargetGroupArn` | string | no | pattern `\S` | The ARN of the Elastic Load Balancing target group or groups associated with a service or task set.<br>Only specified when using an Application Load Balancer or a Network Load Balancer. For a Classic Load Balancer, the target group ARN is omitted. |

### AwsEcsServiceNetworkConfigurationAwsVpcConfigurationDetails

- Kind: structure
- For tasks that use the `awsvpc` networking mode, the VPC subnet and security group configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignPublicIp` | string | no | pattern `\S` | Whether the task's elastic network interface receives a public IP address. The default value is `DISABLED`.<br>Valid values: `ENABLED` \| `DISABLED` |
| `SecurityGroups` | list<string> | no |  | The IDs of the security groups associated with the task or service.<br>You can provide up to five security groups. |
| `Subnets` | list<string> | no |  | The IDs of the subnets associated with the task or service.<br>You can provide up to 16 subnets. |

### AwsEcsServiceNetworkConfigurationDetails

- Kind: structure
- For tasks that use the `awsvpc` networking mode, the VPC subnet and security group configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsVpcConfiguration` | [AwsEcsServiceNetworkConfigurationAwsVpcConfigurationDetails](shapes-2.md#awsecsservicenetworkconfigurationawsvpcconfigurationdetails) | no |  | The VPC subnet and security group configuration. |

### AwsEcsServicePlacementConstraintsDetails

- Kind: structure
- A placement constraint for the tasks in the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | pattern `\S` | A cluster query language expression to apply to the constraint. You cannot specify an expression if the constraint type is `distinctInstance`. |
| `Type` | string | no | pattern `\S` | The type of constraint. Use `distinctInstance` to run each task in a particular group on a different container instance. Use `memberOf` to restrict the selection to a group of valid candidates.<br>Valid values: `distinctInstance` \| `memberOf` |

### AwsEcsServicePlacementStrategiesDetails

- Kind: structure
- A placement strategy that determines how to place the tasks for the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | no | pattern `\S` | The field to apply the placement strategy against.<br>For the `spread` placement strategy, valid values are `instanceId` (or `host`, which has the same effect), or any platform or custom attribute that is applied to a container instance, such as `attribute:ecs.availability-zone`.<br>For the `binpack` placement strategy, valid values are `cpu` and `memory`.<br>For the `random` placement strategy, this attribute is not used. |
| `Type` | string | no | pattern `\S` | The type of placement strategy.<br>The `random` placement strategy randomly places tasks on available candidates.<br>The `spread` placement strategy spreads placement across available candidates evenly based on the value of `Field`.<br>The `binpack` strategy places tasks on available candidates that have the least available amount of the resource that is specified in `Field`.<br>Valid values: `random` \| `spread` \| `binpack` |

### AwsEcsServiceServiceRegistriesDetails

- Kind: structure
- Information about a service discovery registry to assign to the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerName` | string | no | pattern `\S` | The container name value to use for the service discovery service.<br>If the task definition uses the `bridge` or `host` network mode, you must specify `ContainerName` and `ContainerPort`.<br>If the task definition uses the `awsvpc` network mode and a type SRV DNS record, you must specify either `ContainerName` and `ContainerPort`, or `Port` , but not both. |
| `ContainerPort` | integer | no |  | The port value to use for the service discovery service.<br>If the task definition uses the `bridge` or `host` network mode, you must specify `ContainerName` and `ContainerPort`.<br>If the task definition uses the `awsvpc` network mode and a type SRV DNS record, you must specify either `ContainerName` and `ContainerPort`, or `Port` , but not both. |
| `Port` | integer | no |  | The port value to use for a service discovery service that specifies an SRV record. This field can be used if both the `awsvpc`awsvpc network mode and SRV records are used. |
| `RegistryArn` | string | no | pattern `\S` | The ARN of the service registry. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AwsEc2LaunchTemplateDataInstanceMarketOptionsSpotOptionsDetails`: the model description of `BlockDurationMinutes` says "Deprecated.".
- Corrected from the official docs: the model documentation of `AwsEc2LaunchTemplateDataDetails.DisableApiTermination` says "If set to true, you can."; the second sentence repeats `true`, so the two sentences contradict each other; for the launch template data of Amazon EC2 the value that lets you terminate the instance is `false`. The Security Hub API Reference page of `AwsEc2LaunchTemplateDataDetails` (https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_AwsEc2LaunchTemplateDataDetails.html, retrieved 2026-12-15) repeats the model text. The Amazon EC2 API Reference (RequestLaunchTemplateData, `DisableApiTermination`) (https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestLaunchTemplateData.html, retrieved 2026-12-15) states "The default is `false`, which means that you can terminate the instance using the Amazon EC2 console, command line tools, or API.". The table shows the corrected text "If you set this parameter to `true`, you can't terminate the instance using the Amazon EC2 console, CLI, or API. If set to `false`, you can." instead of the model text.
- Corrected from the official docs: the model documentation of `AwsEc2LaunchTemplateDataMetadataOptionsDetails.HttpEndpoint` says "the default state is enabled, and you won't be able to access your instance metadata."; the loss of access to the instance metadata belongs to the value `disabled` of the HTTP metadata endpoint, not to the default state `enabled`. The Security Hub API Reference page of `AwsEc2LaunchTemplateDataMetadataOptionsDetails` (https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_AwsEc2LaunchTemplateDataMetadataOptionsDetails.html, retrieved 2026-12-15) repeats the model text. The Amazon EC2 API Reference (LaunchTemplateInstanceMetadataOptionsRequest, `HttpEndpoint`) (https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_LaunchTemplateInstanceMetadataOptionsRequest.html, retrieved 2026-12-15) states "If the parameter is not specified, the default state is `enabled`. If you specify a value of `disabled`, you will not be able to access your instance metadata.". The table shows the corrected text "Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default state is enabled. If you specify a value of `disabled`, you will not be able to access your instance metadata." instead of the model text.
- Corrected from the official docs: the model documentation of `AwsEcsClusterConfigurationExecuteCommandConfigurationDetails.LogConfiguration` says "Required if Logging is NONE."; with `NONE` the session is not logged; in the Amazon ECS cluster setting that this shape describes (`ExecuteCommandConfiguration`), the log configuration is required when the log setting is `OVERRIDE`. The Security Hub API Reference page of `AwsEcsClusterConfigurationExecuteCommandConfigurationDetails` (https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_AwsEcsClusterConfigurationExecuteCommandConfigurationDetails.html, retrieved 2026-12-15) repeats the model text. The Amazon ECS API Reference (ExecuteCommandConfiguration, `logConfiguration`) (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ExecuteCommandConfiguration.html, retrieved 2026-12-15) states "When `logging=OVERRIDE` is specified, a `logConfiguration` must be provided.". The table shows the corrected text "The log configuration for the results of the run command actions. Required if `Logging` is `OVERRIDE`." instead of the model text.

## Related

- [README](README.md)
