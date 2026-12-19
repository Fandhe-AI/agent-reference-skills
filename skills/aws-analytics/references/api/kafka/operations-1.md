---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json
---

# Managed Streaming for Kafka operations (kafka) (part 1/2)

## Signature / Usage

Operations of `kafka` (sdkId `Kafka`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchAssociateScramSecret`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/clusters/{ClusterArn}/scram-secrets HTTP/1.1
```

## Options / Props

### `BatchAssociateScramSecret`

- Associates one or more Scram Secrets with an Amazon MSK cluster.
- HTTP: `POST /v1/clusters/{ClusterArn}/scram-secrets` (success 200)
- CLI: `aws kafka batch-associate-scram-secret`
- boto3: `batch_associate_scram_secret` (client `kafka`)
- IAM actions: `kafka:BatchAssociateScramSecret`

Request (`BatchAssociateScramSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to be updated. |
| `SecretArnList` | list<string> | body | yes |  | List of AWS Secrets Manager secret ARNs. |

Response (`BatchAssociateScramSecretResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `UnprocessedScramSecrets` | list<[UnprocessedScramSecret](shapes-2.md#unprocessedscramsecret)> | body |  | List of errors when associating secrets to cluster. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `BatchDisassociateScramSecret`

- Disassociates one or more Scram Secrets from an Amazon MSK cluster.
- HTTP: `PATCH /v1/clusters/{ClusterArn}/scram-secrets` (success 200)
- CLI: `aws kafka batch-disassociate-scram-secret`
- boto3: `batch_disassociate_scram_secret` (client `kafka`)
- IAM actions: `kafka:BatchDisassociateScramSecret`

Request (`BatchDisassociateScramSecretRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to be updated. |
| `SecretArnList` | list<string> | body | yes |  | List of AWS Secrets Manager secret ARNs. |

Response (`BatchDisassociateScramSecretResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `UnprocessedScramSecrets` | list<[UnprocessedScramSecret](shapes-2.md#unprocessedscramsecret)> | body |  | List of errors when disassociating secrets to cluster. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateAssessment`

- Creates a new assessment for the specified cluster. Kicks off an asynchronous scan.
- HTTP: `POST /v1/clusters/{ClusterArn}/assessments` (success 200)
- CLI: `aws kafka create-assessment`
- boto3: `create_assessment` (client `kafka`)
- IAM actions: `kafka:CreateAssessment`, `kafka:TagResource`

Request (`CreateAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssessmentParameters` | [AssessmentParameters](shapes-1.md#assessmentparameters) | body | no |  | Optional type-specific parameters for the assessment. |
| `AssessmentType` | [AssessmentType](shapes-1.md#assessmenttype) | body | yes |  | The type of assessment to perform. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to assess. |
| `Tags` | map<string, string> | body | no |  | The tags to attach to the assessment. |

Response (`CreateAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssessmentArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the assessment. |
| `AssessmentType` | [AssessmentType](shapes-1.md#assessmenttype) | body |  | The type of assessment. |
| `ClusterArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the cluster being assessed. |
| `CreationTime` | timestamp | body |  | The time when the assessment was created. |
| `Status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body |  | The current status of the assessment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateChannel`

- Creates a Channel that streams records from an Amazon MSK Express cluster topic to Amazon S3 or Apache Iceberg.
- HTTP: `POST /v1/clusters/{ClusterArn}/channels` (success 200)
- CLI: `aws kafka create-channel`
- boto3: `create_channel` (client `kafka`)
- IAM actions: `kafka:CreateChannel`, `kafka:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChannelName` | string | body | yes |  | The name of the channel. Must be unique within the cluster. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The encryption configuration applied to the channel. |
| `IcebergDestinationConfiguration` | [IcebergDestinationConfiguration](shapes-1.md#icebergdestinationconfiguration) | body | no |  | The Apache Iceberg destination for the channel. Mutually exclusive with s3DestinationConfiguration. |
| `S3DestinationConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | body | no |  | The Amazon S3 destination for the channel. Mutually exclusive with icebergDestinationConfiguration. |
| `Tags` | map<string, string> | body | no |  | The tags attached to the channel. |
| `TopicConfigurationList` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body | yes |  | The list of topic configurations for the channel. Currently exactly one topic must be specified. |
| `LoggingInfo` | [ChannelLoggingInfo](shapes-1.md#channellogginginfo) | body | no |  | The destinations to which the channel publishes operational logs. |

Response (`CreateChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateCluster`

- Creates a new MSK cluster.
- HTTP: `POST /v1/clusters` (success 200)
- CLI: `aws kafka create-cluster`
- boto3: `create_cluster` (client `kafka`)
- IAM actions: `kafka:CreateCluster`, `kafka:TagResource`

Request (`CreateClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerNodeGroupInfo` | [BrokerNodeGroupInfo](shapes-2.md#brokernodegroupinfo) | body | yes |  | Information about the broker nodes in the cluster. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | body | no |  | Specifies if intelligent rebalancing should be turned on for the new MSK Provisioned cluster with Express brokers. By default, intelligent rebalancing status is ACTIVE for all new clusters. |
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | body | no |  | Includes all client authentication related information. |
| `ClusterName` | string | body | yes | length 1..64 | The name of the cluster. |
| `ConfigurationInfo` | [ConfigurationInfo](shapes-1.md#configurationinfo) | body | no |  | Represents the configuration that you want MSK to use for the brokers in a cluster. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | body | no |  | Includes all encryption-related information. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | body | no |  | Specifies the level of monitoring for the MSK cluster. The possible values are DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION. |
| `OpenMonitoring` | [OpenMonitoringInfo](shapes-1.md#openmonitoringinfo) | body | no |  | The settings for open monitoring. |
| `KafkaVersion` | string | body | yes | length 1..128 | The version of Apache Kafka. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | body | no |  |  |
| `NumberOfBrokerNodes` | integer | body | yes | range 1..15 | The number of broker nodes in the cluster. |
| `Tags` | map<string, string> | body | no |  | Create tags when creating the cluster. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | body | no |  | This controls storage mode for supported storage tiers. |

Response (`CreateClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterName` | string | body |  | The name of the MSK cluster. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | body |  | The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateClusterV2`

- Creates a new MSK cluster.
- HTTP: `POST /api/v2/clusters` (success 200)
- CLI: `aws kafka create-cluster-v2`
- boto3: `create_cluster_v2` (client `kafka`)
- IAM actions: `kafka:CreateClusterV2`, `kafka:TagResource`

Request (`CreateClusterV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterName` | string | body | yes | length 1..64 | The name of the cluster. |
| `Tags` | map<string, string> | body | no |  | A map of tags that you want the cluster to have. |
| `Provisioned` | [ProvisionedRequest](shapes-2.md#provisionedrequest) | body | no |  | Information about the provisioned cluster. |
| `Serverless` | [ServerlessRequest](shapes-2.md#serverlessrequest) | body | no |  | Information about the serverless cluster. |

Response (`CreateClusterV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterName` | string | body |  | The name of the MSK cluster. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | body |  | The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING. |
| `ClusterType` | [ClusterType](shapes-1.md#clustertype) | body |  | The type of the cluster. The possible states are PROVISIONED or SERVERLESS. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateConfiguration`

- Creates a new MSK configuration.
- HTTP: `POST /v1/configurations` (success 200)
- CLI: `aws kafka create-configuration`
- boto3: `create_configuration` (client `kafka`)
- IAM actions: `kafka:CreateConfiguration`

Request (`CreateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no |  | The description of the configuration. |
| `KafkaVersions` | list<string> | body | no |  | The versions of Apache Kafka with which you can use this MSK configuration. |
| `Name` | string | body | yes |  | The name of the configuration. |
| `ServerProperties` | blob | body | yes |  | Contents of the \<filename>server.properties\</filename> file. When using the API, you must ensure that the contents of the file are base64 encoded. When using the AWS Management Console, the SDK, or the AWS CLI, the contents of \<filename>server.properties\</filename> can be in plaintext. |

Response (`CreateConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the configuration. |
| `CreationTime` | timestamp | body |  | The time when the configuration was created. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | Latest revision of the configuration. |
| `Name` | string | body |  | The name of the configuration. |
| `State` | [ConfigurationState](shapes-1.md#configurationstate) | body |  | The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateReplicator`

- Creates the replicator.
- HTTP: `POST /replication/v1/replicators` (success 200)
- CLI: `aws kafka create-replicator`
- boto3: `create_replicator` (client `kafka`)
- IAM actions: `kafka:CreateReplicator`, `kafka:DescribeClusterV2`, `kafka:GetBootstrapBrokers`, `kafka:TagResource`, `iam:PassRole`

Request (`CreateReplicatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Description` | string | body | no | length 0..1024 | A summary description of the replicator. |
| `KafkaClusters` | list<[KafkaCluster](shapes-1.md#kafkacluster)> | body | yes |  | Kafka Clusters to use in setting up sources / targets for replication. |
| `ReplicationInfoList` | list<[ReplicationInfo](shapes-2.md#replicationinfo)> | body | yes |  | A list of replication configurations, where each configuration targets a given source cluster to target cluster replication flow. |
| `ReplicatorName` | string | body | yes | length 1..128; pattern `^[0-9A-Za-z][0-9A-Za-z-]{0,}$` | The name of the replicator. Alpha-numeric characters with '-' are allowed. |
| `ServiceExecutionRoleArn` | string | body | yes |  | The ARN of the IAM role used by the replicator to access resources in the customer's account (e.g source and target clusters) |
| `Tags` | map<string, string> | body | no |  | List of tags to attach to created Replicator. |
| `LogDelivery` | [LogDelivery](shapes-1.md#logdelivery) | body | no |  | Configuration for delivering replicator logs to customer destinations. |

Response (`CreateReplicatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicatorArn` | string | body |  | The Amazon Resource Name (ARN) of the replicator. |
| `ReplicatorName` | string | body |  | Name of the replicator provided by the customer. |
| `ReplicatorState` | [ReplicatorState](shapes-1.md#replicatorstate) | body |  | State of the replicator. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `CreateTopic`

- Creates a topic in the specified MSK cluster.
- HTTP: `POST /v1/clusters/{ClusterArn}/topics` (success 200)
- CLI: `aws kafka create-topic`
- boto3: `create_topic` (client `kafka`)
- IAM actions: `kafka-cluster:Connect`, `kafka-cluster:CreateTopic`

Request (`CreateTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TopicName` | string | body | yes |  | The name of the topic to create. |
| `PartitionCount` | integer | body | yes | range 1.. | The number of partitions for the topic. |
| `ReplicationFactor` | integer | body | yes | range 1.. | The replication factor for the topic. |
| `Configs` | string | body | no |  | Topic configurations encoded as a Base64 string. |

Response (`CreateTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicName` | string | body |  | The name of the topic that was created. |
| `Status` | [TopicState](shapes-2.md#topicstate) | body |  | The status of the topic creation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClusterConnectivityException`](shapes-1.md#clusterconnectivityexception), [`ConflictException`](shapes-1.md#conflictexception), [`ControllerMovedException`](shapes-1.md#controllermovedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GroupSubscribedToTopicException`](shapes-1.md#groupsubscribedtotopicexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`KafkaRequestException`](shapes-1.md#kafkarequestexception), [`KafkaTimeoutException`](shapes-1.md#kafkatimeoutexception), [`NotControllerException`](shapes-1.md#notcontrollerexception), [`ReassignmentInProgressException`](shapes-1.md#reassignmentinprogressexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TopicExistsException`](shapes-2.md#topicexistsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception), [`UnknownTopicOrPartitionException`](shapes-2.md#unknowntopicorpartitionexception)

### `CreateVpcConnection`

- Creates a new MSK VPC connection.
- HTTP: `POST /v1/vpc-connection` (success 200)
- CLI: `aws kafka create-vpc-connection`
- boto3: `create_vpc_connection` (client `kafka`)
- IAM actions: `kafka:CreateVpcConnection`, `kafka:TagResource`

Request (`CreateVpcConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetClusterArn` | string | body | yes |  | The cluster Amazon Resource Name (ARN) for the VPC connection. |
| `Authentication` | string | body | yes |  | The authentication type of VPC connection. |
| `VpcId` | string | body | yes |  | The VPC ID of VPC connection. |
| `ClientSubnets` | list<string> | body | yes |  | The list of client subnets. |
| `SecurityGroups` | list<string> | body | yes |  | The list of security groups. |
| `Tags` | map<string, string> | body | no |  | A map of tags for the VPC connection. |

Response (`CreateVpcConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | body |  | The VPC connection ARN. |
| `State` | [VpcConnectionState](shapes-2.md#vpcconnectionstate) | body |  | The State of Vpc Connection. |
| `Authentication` | string | body |  | The authentication type of VPC connection. |
| `VpcId` | string | body |  | The VPC ID of the VPC connection. |
| `ClientSubnets` | list<string> | body |  | The list of client subnets. |
| `SecurityGroups` | list<string> | body |  | The list of security groups. |
| `CreationTime` | timestamp | body |  | The creation time of VPC connection. |
| `Tags` | map<string, string> | body |  | A map of tags for the VPC connection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DeleteAssessment`

- Deletes an assessment and its findings. Frees one slot against the cluster's assessment quota.
- HTTP: `DELETE /v1/clusters/{ClusterArn}/assessments/{AssessmentArn}` (success 200)
- CLI: `aws kafka delete-assessment`
- boto3: `delete_assessment` (client `kafka`)
- IAM actions: `kafka:DeleteAssessment`
- Idempotent

Request (`DeleteAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssessmentArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the assessment to delete. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |

Response (`DeleteAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssessmentArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the assessment being deleted. |
| `Status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body |  | The current status of the assessment. Will be DELETING. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DeleteChannel`

- Deletes the channel specified by channelArn from the cluster specified by clusterArn. The channel transitions through DELETING and is removed when the asynchronous delete completes.
- HTTP: `DELETE /v1/clusters/{ClusterArn}/channels/{ChannelArn}` (success 200)
- CLI: `aws kafka delete-channel`
- boto3: `delete_channel` (client `kafka`)
- IAM actions: `kafka:DeleteChannel`
- Idempotent

Request (`DeleteChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChannelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |

Response (`DeleteChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DeleteCluster`

- Deletes the MSK cluster specified by the Amazon Resource Name (ARN) in the request.
- HTTP: `DELETE /v1/clusters/{ClusterArn}` (success 200)
- CLI: `aws kafka delete-cluster`
- boto3: `delete_cluster` (client `kafka`)
- IAM actions: `kafka:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | query `currentVersion` | no |  | The current version of the MSK cluster. |

Response (`DeleteClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | body |  | The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteClusterPolicy`

- Deletes the MSK cluster policy specified by the Amazon Resource Name (ARN) in the request.
- HTTP: `DELETE /v1/clusters/{ClusterArn}/policy` (success 200)
- CLI: `aws kafka delete-cluster-policy`
- boto3: `delete_cluster_policy` (client `kafka`)
- IAM actions: `kafka:DeleteClusterPolicy`

Request (`DeleteClusterPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |

Response (`DeleteClusterPolicyResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteConfiguration`

- Deletes an MSK Configuration.
- HTTP: `DELETE /v1/configurations/{Arn}` (success 200)
- CLI: `aws kafka delete-configuration`
- boto3: `delete_configuration` (client `kafka`)
- IAM actions: `kafka:DeleteConfiguration`

Request (`DeleteConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration. |

Response (`DeleteConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration. |
| `State` | [ConfigurationState](shapes-1.md#configurationstate) | body |  | The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteReplicator`

- Deletes a replicator.
- HTTP: `DELETE /replication/v1/replicators/{ReplicatorArn}` (success 200)
- CLI: `aws kafka delete-replicator`
- boto3: `delete_replicator` (client `kafka`)
- IAM actions: `kafka:DeleteReplicator`

Request (`DeleteReplicatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CurrentVersion` | string | query `currentVersion` | no |  | The current version of the replicator. |
| `ReplicatorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the replicator to be deleted. |

Response (`DeleteReplicatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicatorArn` | string | body |  | The Amazon Resource Name (ARN) of the replicator. |
| `ReplicatorState` | [ReplicatorState](shapes-1.md#replicatorstate) | body |  | The state of the replicator. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DeleteTopic`

- Deletes a topic in the specified MSK cluster.
- HTTP: `DELETE /v1/clusters/{ClusterArn}/topics/{TopicName}` (success 200)
- CLI: `aws kafka delete-topic`
- boto3: `delete_topic` (client `kafka`)
- IAM actions: `kafka-cluster:Connect`, `kafka-cluster:DeleteTopic`, `kafka-cluster:DescribeTopic`

Request (`DeleteTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TopicName` | string | uri | yes |  | The name of the topic to delete. |

Response (`DeleteTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicName` | string | body |  | The name of the topic that was deleted. |
| `Status` | [TopicState](shapes-2.md#topicstate) | body |  | The status of the topic deletion. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClusterConnectivityException`](shapes-1.md#clusterconnectivityexception), [`ControllerMovedException`](shapes-1.md#controllermovedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GroupSubscribedToTopicException`](shapes-1.md#groupsubscribedtotopicexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`KafkaRequestException`](shapes-1.md#kafkarequestexception), [`KafkaTimeoutException`](shapes-1.md#kafkatimeoutexception), [`NotControllerException`](shapes-1.md#notcontrollerexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ReassignmentInProgressException`](shapes-1.md#reassignmentinprogressexception), [`UnknownTopicOrPartitionException`](shapes-2.md#unknowntopicorpartitionexception)

### `DeleteVpcConnection`

- Deletes a MSK VPC connection.
- HTTP: `DELETE /v1/vpc-connection/{Arn}` (success 200)
- CLI: `aws kafka delete-vpc-connection`
- boto3: `delete_vpc_connection` (client `kafka`)
- IAM actions: `kafka:DeleteVpcConnection`

Request (`DeleteVpcConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK VPC connection. |

Response (`DeleteVpcConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK VPC connection. |
| `State` | [VpcConnectionState](shapes-2.md#vpcconnectionstate) | body |  | The state of the VPC connection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeAssessment`

- Returns the status and summary of an assessment.
- HTTP: `GET /v1/clusters/{ClusterArn}/assessments/{AssessmentArn}` (success 200)
- CLI: `aws kafka describe-assessment`
- boto3: `describe_assessment` (client `kafka`)
- IAM actions: `kafka:DescribeAssessment`

Request (`DescribeAssessmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssessmentArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the assessment. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |

Response (`DescribeAssessmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AssessmentArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the assessment. |
| `AssessmentParameters` | [AssessmentParameters](shapes-1.md#assessmentparameters) | body |  | The parameters that were provided when creating the assessment. |
| `AssessmentType` | [AssessmentType](shapes-1.md#assessmenttype) | body |  | The type of assessment. |
| `ClusterArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the cluster that was assessed. |
| `CompletionTime` | timestamp | body |  | The time when the assessment completed. Present only when status is COMPLETE or FAILED. |
| `CreationTime` | timestamp | body |  | The time when the assessment was created. |
| `Status` | [AssessmentStatus](shapes-1.md#assessmentstatus) | body |  | The current status of the assessment. |
| `StatusMessage` | string | body |  | Additional information about the current status. Present when status is FAILED. |
| `Summary` | [AssessmentSummary](shapes-1.md#assessmentsummary) | body |  | Summary of findings by category and severity. Present only when status is COMPLETE. |
| `Tags` | map<string, string> | body |  | The tags attached to the assessment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeChannel`

- Returns the current configuration and state of a channel.
- HTTP: `GET /v1/clusters/{ClusterArn}/channels/{ChannelArn}` (success 200)
- CLI: `aws kafka describe-channel`
- boto3: `describe_channel` (client `kafka`)
- IAM actions: `kafka:DescribeChannel`

Request (`DescribeChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChannelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |

Response (`DescribeChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ChannelName` | string | body |  | The name of the channel. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The encryption configuration applied to the channel. |
| `IcebergDestinationConfiguration` | [IcebergDestinationConfiguration](shapes-1.md#icebergdestinationconfiguration) | body |  | The Apache Iceberg destination for the channel, if configured. |
| `S3DestinationConfiguration` | [S3DestinationConfiguration](shapes-1.md#s3destinationconfiguration) | body |  | The Amazon S3 destination for the channel, if configured. |
| `Status` | [ChannelStatus](shapes-1.md#channelstatus) | body |  | The current lifecycle state of the channel. |
| `DestinationType` | [ChannelDestinationType](shapes-1.md#channeldestinationtype) | body |  | The type of destination configured for the channel. |
| `CreationTime` | timestamp | body |  | The time when the channel was created. |
| `TopicConfigurationList` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body |  | The list of topic configurations for the channel. |
| `LoggingInfo` | [ChannelLoggingInfo](shapes-1.md#channellogginginfo) | body |  | The destinations to which the channel publishes operational logs. |
| `StateInfo` | [ChannelStateInfo](shapes-1.md#channelstateinfo) | body |  | Additional context for the current channel state, populated when the channel is in FAILED. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the in-flight cluster operation. Returned only while the channel is in CREATING, UPDATING, or DELETING. |
| `Tags` | map<string, string> | body |  | The tags attached to the channel. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeCluster`

- Returns a description of the MSK cluster whose Amazon Resource Name (ARN) is specified in the request.
- HTTP: `GET /v1/clusters/{ClusterArn}` (success 200)
- CLI: `aws kafka describe-cluster`
- boto3: `describe_cluster` (client `kafka`)
- IAM actions: `kafka:DescribeCluster`

Request (`DescribeClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |

Response (`DescribeClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterInfo` | [ClusterInfo](shapes-2.md#clusterinfo) | body |  | The cluster information. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeClusterOperation`

- Returns a description of the cluster operation specified by the ARN.
- HTTP: `GET /v1/operations/{ClusterOperationArn}` (success 200)
- CLI: `aws kafka describe-cluster-operation`
- boto3: `describe_cluster_operation` (client `kafka`)
- IAM actions: `kafka:DescribeClusterOperation`

Request (`DescribeClusterOperationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterOperationArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the MSK cluster operation. |

Response (`DescribeClusterOperationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterOperationInfo` | [ClusterOperationInfo](shapes-2.md#clusteroperationinfo) | body |  | Cluster operation information |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeClusterOperationV2`

- Returns a description of the cluster operation specified by the ARN.
- HTTP: `GET /api/v2/operations/{ClusterOperationArn}` (success 200)
- CLI: `aws kafka describe-cluster-operation-v2`
- boto3: `describe_cluster_operation_v2` (client `kafka`)
- IAM actions: `kafka:DescribeClusterOperationV2`

Request (`DescribeClusterOperationV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterOperationArn` | string | uri | yes |  | ARN of the cluster operation to describe. |

Response (`DescribeClusterOperationV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterOperationInfo` | [ClusterOperationV2](shapes-2.md#clusteroperationv2) | body |  | Cluster operation information |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeClusterV2`

- Returns a description of the MSK cluster whose Amazon Resource Name (ARN) is specified in the request.
- HTTP: `GET /api/v2/clusters/{ClusterArn}` (success 200)
- CLI: `aws kafka describe-cluster-v2`
- boto3: `describe_cluster_v2` (client `kafka`)
- IAM actions: `kafka:DescribeClusterV2`

Request (`DescribeClusterV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |

Response (`DescribeClusterV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterInfo` | [Cluster](shapes-2.md#cluster) | body |  | The cluster information. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeConfiguration`

- Returns a description of this MSK configuration.
- HTTP: `GET /v1/configurations/{Arn}` (success 200)
- CLI: `aws kafka describe-configuration`
- boto3: `describe_configuration` (client `kafka`)
- IAM actions: `kafka:DescribeConfiguration`

Request (`DescribeConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration and all of its revisions. |

Response (`DescribeConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the configuration. |
| `CreationTime` | timestamp | body |  | The time when the configuration was created. |
| `Description` | string | body |  | The description of the configuration. |
| `KafkaVersions` | list<string> | body |  | The versions of Apache Kafka with which you can use this MSK configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | Latest revision of the configuration. |
| `Name` | string | body |  | The name of the configuration. |
| `State` | [ConfigurationState](shapes-1.md#configurationstate) | body |  | The state of the configuration. The possible states are ACTIVE, DELETING, and DELETE_FAILED. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeConfigurationRevision`

- Returns a description of this revision of the configuration.
- HTTP: `GET /v1/configurations/{Arn}/revisions/{Revision}` (success 200)
- CLI: `aws kafka describe-configuration-revision`
- boto3: `describe_configuration_revision` (client `kafka`)
- IAM actions: `kafka:DescribeConfigurationRevision`

Request (`DescribeConfigurationRevisionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration and all of its revisions. |
| `Revision` | long | uri | yes |  | A string that uniquely identifies a revision of an MSK configuration. |

Response (`DescribeConfigurationRevisionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the configuration. |
| `CreationTime` | timestamp | body |  | The time when the configuration was created. |
| `Description` | string | body |  | The description of the configuration. |
| `Revision` | long | body |  | The revision number. |
| `ServerProperties` | blob | body |  | Contents of the \<filename>server.properties\</filename> file. When using the API, you must ensure that the contents of the file are base64 encoded. When using the AWS Management Console, the SDK, or the AWS CLI, the contents of \<filename>server.properties\</filename> can be in plaintext. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeReplicator`

- Describes a replicator.
- HTTP: `GET /replication/v1/replicators/{ReplicatorArn}` (success 200)
- CLI: `aws kafka describe-replicator`
- boto3: `describe_replicator` (client `kafka`)
- IAM actions: `kafka:DescribeReplicator`, `kafka:ListTagsForResource`

Request (`DescribeReplicatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReplicatorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the replicator to be described. |

Response (`DescribeReplicatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | body |  | The time when the replicator was created. |
| `CurrentVersion` | string | body |  | The current version number of the replicator. |
| `IsReplicatorReference` | boolean | body |  | Whether this resource is a replicator reference. |
| `KafkaClusters` | list<[KafkaClusterDescription](shapes-1.md#kafkaclusterdescription)> | body |  | Kafka Clusters used in setting up sources / targets for replication. |
| `ReplicationInfoList` | list<[ReplicationInfoDescription](shapes-2.md#replicationinfodescription)> | body |  | A list of replication configurations, where each configuration targets a given source cluster to target cluster replication flow. |
| `ReplicatorArn` | string | body |  | The Amazon Resource Name (ARN) of the replicator. |
| `ReplicatorDescription` | string | body |  | The description of the replicator. |
| `ReplicatorName` | string | body |  | The name of the replicator. |
| `ReplicatorResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the replicator resource in the region where the replicator was created. |
| `ReplicatorState` | [ReplicatorState](shapes-1.md#replicatorstate) | body |  | State of the replicator. |
| `ServiceExecutionRoleArn` | string | body |  | The Amazon Resource Name (ARN) of the IAM role used by the replicator to access resources in the customer's account (e.g source and target clusters) |
| `StateInfo` | [ReplicationStateInfo](shapes-1.md#replicationstateinfo) | body |  | Details about the state of the replicator. |
| `Tags` | map<string, string> | body |  | List of tags attached to the Replicator. |
| `LogDelivery` | [LogDelivery](shapes-1.md#logdelivery) | body |  | Configuration for log delivery. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeTopic`

- Returns topic details of this topic on a MSK cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/topics/{TopicName}` (success 200)
- CLI: `aws kafka describe-topic`
- boto3: `describe_topic` (client `kafka`)
- IAM actions: `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`, `kafka-cluster:DescribeTopicDynamicConfiguration`

Request (`DescribeTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TopicName` | string | uri | yes |  | The Kafka topic name that uniquely identifies the topic. |

Response (`DescribeTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicName` | string | body |  | The Kafka topic name of the topic. |
| `ReplicationFactor` | integer | body |  | The replication factor of the topic. |
| `PartitionCount` | integer | body |  | The partition count of the topic. |
| `Configs` | string | body |  | Topic configurations encoded as a Base64 string. |
| `Status` | [TopicState](shapes-2.md#topicstate) | body |  | The status of the topic. |
| `ReplicaIds` | list<integer> | body |  | The broker IDs hosting replicas of this topic's partitions. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeTopicPartitions`

- Returns partition details of this topic on a MSK cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/topics/{TopicName}/partitions` (success 200)
- CLI: `aws kafka describe-topic-partitions`
- boto3: `describe_topic_partitions` (client `kafka`)
- IAM actions: `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`, `kafka-cluster:DescribeTopicDynamicConfiguration`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Partitions`, pageSize `MaxResults`

Request (`DescribeTopicPartitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TopicName` | string | uri | yes |  | The Kafka topic name that uniquely identifies the topic. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`DescribeTopicPartitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Partitions` | list<[TopicPartitionInfo](shapes-2.md#topicpartitioninfo)> | body |  | The list of partition information for the topic. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a DescribeTopicPartitions operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeTopicReassignment`

- Returns the status and progress of a topic reassignment operation.
- HTTP: `GET /v1/clusters/{ClusterArn}/topic-reassignments/{TopicReassignmentOperationArn}` (success 200)
- CLI: `aws kafka describe-topic-reassignment`
- boto3: `describe_topic_reassignment` (client `kafka`)
- IAM actions: `kafka:DescribeTopicReassignment`

Request (`DescribeTopicReassignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `TopicReassignmentOperationArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the topic reassignment operation. |

Response (`DescribeTopicReassignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the cluster. |
| `CompletedTopics` | integer | body |  | Number of topics fully migrated to the target broker type. |
| `CreationTime` | timestamp | body |  | When the operation was created. |
| `ErrorInfo` | [ErrorInfo](shapes-1.md#errorinfo) | body |  | Error details. Present only when status is FAILED. |
| `LastUpdateTime` | timestamp | body |  | Last time the status or progress counters were updated. |
| `MigratedPartitions` | integer | body |  | Number of partitions confirmed on the target broker type. |
| `Status` | [TopicReassignmentStatus](shapes-2.md#topicreassignmentstatus) | body |  | The current status of the reassignment operation. |
| `TargetInstanceType` | string | body |  | The target broker instance type for this reassignment. |
| `TopicReassignmentOperationArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the topic reassignment operation. |
| `TopicsToExclude` | list<string> | body |  | The original exclude patterns provided in the request. |
| `TopicsToInclude` | list<string> | body |  | The original include patterns provided in the request. |
| `TotalPartitions` | integer | body |  | Total number of partitions across all matched topics. |
| `TotalTopics` | integer | body |  | Total number of topics matching the selector at resolution time. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `DescribeVpcConnection`

- Returns a description of this MSK VPC connection.
- HTTP: `GET /v1/vpc-connection/{Arn}` (success 200)
- CLI: `aws kafka describe-vpc-connection`
- boto3: `describe_vpc_connection` (client `kafka`)
- IAM actions: `kafka:DescribeVpcConnection`

Request (`DescribeVpcConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies a MSK VPC connection. |

Response (`DescribeVpcConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies a MSK VPC connection. |
| `TargetClusterArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK cluster. |
| `State` | [VpcConnectionState](shapes-2.md#vpcconnectionstate) | body |  | The state of VPC connection. |
| `Authentication` | string | body |  | The authentication type of VPC connection. |
| `VpcId` | string | body |  | The VPC Id for the VPC connection. |
| `Subnets` | list<string> | body |  | The list of subnets for the VPC connection. |
| `SecurityGroups` | list<string> | body |  | The list of security groups for the VPC connection. |
| `CreationTime` | timestamp | body |  | The creation time of the VPC connection. |
| `Tags` | map<string, string> | body |  | A map of tags for the VPC connection. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `GetBootstrapBrokers`

- A list of brokers that a client application can use to bootstrap. This list doesn't necessarily include all of the brokers in the cluster. The following Python 3.6 example shows how you can use the Amazon Resource Name (ARN) of a cluster to get its bootstrap brokers. If you don't know the ARN of your cluster, you can use the `ListClusters` operation to get the ARNs of all the clusters in this account and Region.
- HTTP: `GET /v1/clusters/{ClusterArn}/bootstrap-brokers` (success 200)
- CLI: `aws kafka get-bootstrap-brokers`
- boto3: `get_bootstrap_brokers` (client `kafka`)
- IAM actions: `kafka:GetBootstrapBrokers`

Request (`GetBootstrapBrokersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |

Response (`GetBootstrapBrokersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BootstrapBrokerString` | string | body |  | A string containing one or more hostname:port pairs. |
| `BootstrapBrokerStringTls` | string | body |  | A string containing one or more DNS names (or IP) and TLS port pairs. |
| `BootstrapBrokerStringSaslScram` | string | body |  | A string containing one or more DNS names (or IP) and Sasl Scram port pairs. |
| `BootstrapBrokerStringSaslIam` | string | body |  | A string that contains one or more DNS names (or IP addresses) and SASL IAM port pairs. |
| `BootstrapBrokerStringPublicTls` | string | body |  | A string containing one or more DNS names (or IP) and TLS port pairs. |
| `BootstrapBrokerStringPublicSaslScram` | string | body |  | A string containing one or more DNS names (or IP) and Sasl Scram port pairs. |
| `BootstrapBrokerStringPublicSaslIam` | string | body |  | A string that contains one or more DNS names (or IP addresses) and SASL IAM port pairs. |
| `BootstrapBrokerStringVpcConnectivityTls` | string | body |  | A string containing one or more DNS names (or IP) and TLS port pairs for VPC connectivity. |
| `BootstrapBrokerStringVpcConnectivitySaslScram` | string | body |  | A string containing one or more DNS names (or IP) and SASL/SCRAM port pairs for VPC connectivity. |
| `BootstrapBrokerStringVpcConnectivitySaslIam` | string | body |  | A string containing one or more DNS names (or IP) and SASL/IAM port pairs for VPC connectivity. |
| `BootstrapBrokerStringIpv6` | string | body |  | A string that contains one or more DNS names (or IP) and port pairs for IPv6 connectivity. |
| `BootstrapBrokerStringTlsIpv6` | string | body |  | A string that contains one or more DNS names (or IP) and TLS port pairs for IPv6 connectivity. |
| `BootstrapBrokerStringSaslScramIpv6` | string | body |  | A string that contains one or more DNS names (or IP) and SASL SCRAM port pairs for IPv6 connectivity. |
| `BootstrapBrokerStringSaslIamIpv6` | string | body |  | A string that contains one or more DNS names (or IP) and SASL IAM port pairs for IPv6 connectivity. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `GetClusterPolicy`

- Get the MSK cluster policy specified by the Amazon Resource Name (ARN) in the request.
- HTTP: `GET /v1/clusters/{ClusterArn}/policy` (success 200)
- CLI: `aws kafka get-cluster-policy`
- boto3: `get_cluster_policy` (client `kafka`)
- IAM actions: `kafka:GetClusterPolicy`

Request (`GetClusterPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |

Response (`GetClusterPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CurrentVersion` | string | body |  | The version of cluster policy. |
| `Policy` | string | body |  | The cluster policy. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetCompatibleKafkaVersions`

- Gets the Apache Kafka versions to which you can update the MSK cluster.
- HTTP: `GET /v1/compatible-kafka-versions` (success 200)
- CLI: `aws kafka get-compatible-kafka-versions`
- boto3: `get_compatible_kafka_versions` (client `kafka`)
- IAM actions: `kafka:GetCompatibleKafkaVersions`

Request (`GetCompatibleKafkaVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | query `clusterArn` | no |  | The Amazon Resource Name (ARN) of the cluster check. |

Response (`GetCompatibleKafkaVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CompatibleKafkaVersions` | list<[CompatibleKafkaVersion](shapes-1.md#compatiblekafkaversion)> | body |  | A list of CompatibleKafkaVersion objects. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListAssessmentFindings`

- Returns the findings for a completed assessment. Paginated.
- HTTP: `GET /v1/clusters/{ClusterArn}/assessments/{AssessmentArn}/findings` (success 200)
- CLI: `aws kafka list-assessment-findings`
- boto3: `list_assessment_findings` (client `kafka`)
- IAM actions: `kafka:ListAssessmentFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Findings`, pageSize `MaxResults`

Request (`ListAssessmentFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssessmentArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the assessment. |
| `Category` | string | query `category` | no |  | Optional filter. Only return findings matching this category. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..500 | Maximum number of findings to return. Default 100, maximum 500. |
| `NextToken` | string | query `nextToken` | no |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |
| `Severity` | string | query `severity` | no |  | Optional filter. Only return findings matching this severity. |

Response (`ListAssessmentFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Findings` | list<[AssessmentFinding](shapes-1.md#assessmentfinding)> | body |  | A list of findings from the assessment. |
| `NextToken` | string | body |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListAssessments`

- Returns a list of assessments for the specified cluster. Optionally filterable by assessment type.
- HTTP: `GET /v1/clusters/{ClusterArn}/assessments` (success 200)
- CLI: `aws kafka list-assessments`
- boto3: `list_assessments` (client `kafka`)
- IAM actions: `kafka:ListAssessments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Assessments`, pageSize `MaxResults`

Request (`ListAssessmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssessmentType` | string | query `assessmentType` | no |  | Optional filter. The type of assessment to filter by. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to list assessments for. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of assessments to return. Default 25, maximum 100. |
| `NextToken` | string | query `nextToken` | no |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |

Response (`ListAssessmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Assessments` | list<[AssessmentInfo](shapes-1.md#assessmentinfo)> | body |  | A list of assessment summaries. |
| `NextToken` | string | body |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListChannels`

- Returns the list of channels in a cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/channels` (success 200)
- CLI: `aws kafka list-channels`
- boto3: `list_channels` (client `kafka`)
- IAM actions: `kafka:ListChannels`

Request (`ListChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of channels to return in a single response. |
| `NextToken` | string | query `nextToken` | no |  | If the response of ListChannels is truncated, it returns a nextToken in the response. This nextToken should be sent in the subsequent request to ListChannels. |
| `TopicNameFilter` | string | query `topicNameFilter` | no |  | Filters results to channels whose topic name matches the specified value. |

Response (`ListChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Channels` | list<[ChannelInfo](shapes-1.md#channelinfo)> | body |  | The list of channels in the cluster. |
| `NextToken` | string | body |  | If the response from ListChannels is truncated, this token is included. Send it as the nextToken parameter on a subsequent ListChannels call to retrieve the next page. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListClientVpcConnections`

- Returns a list of all the VPC connections in this Region.
- HTTP: `GET /v1/clusters/{ClusterArn}/client-vpc-connections` (success 200)
- CLI: `aws kafka list-client-vpc-connections`
- boto3: `list_client_vpc_connections` (client `kafka`)
- IAM actions: `kafka:ListClientVpcConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClientVpcConnections`, pageSize `MaxResults`

Request (`ListClientVpcConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListClientVpcConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClientVpcConnections` | list<[ClientVpcConnection](shapes-2.md#clientvpcconnection)> | body |  | List of client VPC connections. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListClientVpcConnections operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListClusterOperations`

- Returns a list of all the operations that have been performed on the specified MSK cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/operations` (success 200)
- CLI: `aws kafka list-cluster-operations`
- boto3: `list_cluster_operations` (client `kafka`)
- IAM actions: `kafka:ListClusterOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterOperationInfoList`, pageSize `MaxResults`

Request (`ListClusterOperationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListClusterOperationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterOperationInfoList` | list<[ClusterOperationInfo](shapes-2.md#clusteroperationinfo)> | body |  | An array of cluster operation information objects. |
| `NextToken` | string | body |  | If the response of ListClusterOperations is truncated, it returns a NextToken in the response. This Nexttoken should be sent in the subsequent request to ListClusterOperations. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListClusterOperationsV2`

- Returns a list of all the operations that have been performed on the specified MSK cluster.
- HTTP: `GET /api/v2/clusters/{ClusterArn}/operations` (success 200)
- CLI: `aws kafka list-cluster-operations-v2`
- boto3: `list_cluster_operations_v2` (client `kafka`)
- IAM actions: `kafka:ListClusterOperationsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterOperationInfoList`, pageSize `MaxResults`

Request (`ListClusterOperationsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The arn of the cluster whose operations are being requested. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maxResults of the query. |
| `NextToken` | string | query `nextToken` | no |  | The nextToken of the query. |

Response (`ListClusterOperationsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterOperationInfoList` | list<[ClusterOperationV2Summary](shapes-1.md#clusteroperationv2summary)> | body |  | An array of cluster operation information objects. |
| `NextToken` | string | body |  | If the response of ListClusterOperationsV2 is truncated, it returns a NextToken in the response. This NextToken should be sent in the subsequent request to ListClusterOperationsV2. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListClusters`

- Returns a list of all the MSK clusters in the current Region.
- HTTP: `GET /v1/clusters` (success 200)
- CLI: `aws kafka list-clusters`
- boto3: `list_clusters` (client `kafka`)
- IAM actions: `kafka:ListClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterInfoList`, pageSize `MaxResults`

Request (`ListClustersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterNameFilter` | string | query `clusterNameFilter` | no |  | Specify a prefix of the name of the clusters that you want to list. The service lists all the clusters whose names start with this prefix. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListClustersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterInfoList` | list<[ClusterInfo](shapes-2.md#clusterinfo)> | body |  | Information on each of the MSK clusters in the response. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListClusters operation is truncated, the call returns NextToken in the response. To get another batch of clusters, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListClustersV2`

- Returns a list of all the MSK clusters in the current Region.
- HTTP: `GET /api/v2/clusters` (success 200)
- CLI: `aws kafka list-clusters-v2`
- boto3: `list_clusters_v2` (client `kafka`)
- IAM actions: `kafka:ListClustersV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterInfoList`, pageSize `MaxResults`

Request (`ListClustersV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterNameFilter` | string | query `clusterNameFilter` | no |  | Specify a prefix of the names of the clusters that you want to list. The service lists all the clusters whose names start with this prefix. |
| `ClusterTypeFilter` | string | query `clusterTypeFilter` | no |  | Specify either PROVISIONED or SERVERLESS. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListClustersV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterInfoList` | list<[Cluster](shapes-2.md#cluster)> | body |  | Information on each of the MSK clusters in the response. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListClusters operation is truncated, the call returns NextToken in the response. To get another batch of clusters, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListConfigurationRevisions`

- Returns a list of all the MSK configurations in this Region.
- HTTP: `GET /v1/configurations/{Arn}/revisions` (success 200)
- CLI: `aws kafka list-configuration-revisions`
- boto3: `list_configuration_revisions` (client `kafka`)
- IAM actions: `kafka:ListConfigurationRevisions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Revisions`, pageSize `MaxResults`

Request (`ListConfigurationRevisionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies an MSK configuration and all of its revisions. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListConfigurationRevisionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | Paginated results marker. |
| `Revisions` | list<[ConfigurationRevision](shapes-1.md#configurationrevision)> | body |  | List of ConfigurationRevision objects. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListConfigurations`

- Returns a list of all the MSK configurations in this Region.
- HTTP: `GET /v1/configurations` (success 200)
- CLI: `aws kafka list-configurations`
- boto3: `list_configurations` (client `kafka`)
- IAM actions: `kafka:ListConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Configurations`, pageSize `MaxResults`

Request (`ListConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configurations` | list<[Configuration](shapes-1.md#configuration)> | body |  | An array of MSK configurations. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListConfigurations operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListKafkaVersions`

- Returns a list of Apache Kafka versions.
- HTTP: `GET /v1/kafka-versions` (success 200)
- CLI: `aws kafka list-kafka-versions`
- boto3: `list_kafka_versions` (client `kafka`)
- IAM actions: `kafka:ListKafkaVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `KafkaVersions`, pageSize `MaxResults`

Request (`ListKafkaVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListKafkaVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KafkaVersions` | list<[KafkaVersion](shapes-1.md#kafkaversion)> | body |  |  |
| `NextToken` | string | body |  |  |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListNodes`

- Returns a list of the broker nodes in the cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/nodes` (success 200)
- CLI: `aws kafka list-nodes`
- boto3: `list_nodes` (client `kafka`)
- IAM actions: `kafka:ListNodes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NodeInfoList`, pageSize `MaxResults`

Request (`ListNodesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListNodesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListNodes operation is truncated, the call returns NextToken in the response. To get another batch of nodes, provide this token in your next request. |
| `NodeInfoList` | list<[NodeInfo](shapes-2.md#nodeinfo)> | body |  | List containing a NodeInfo object. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListReplicators`

- Lists the replicators.
- HTTP: `GET /replication/v1/replicators` (success 200)
- CLI: `aws kafka list-replicators`
- boto3: `list_replicators` (client `kafka`)
- IAM actions: `kafka:ListReplicators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Replicators`, pageSize `MaxResults`

Request (`ListReplicatorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | If the response of ListReplicators is truncated, it returns a NextToken in the response. This NextToken should be sent in the subsequent request to ListReplicators. |
| `ReplicatorNameFilter` | string | query `replicatorNameFilter` | no |  | Returns replicators starting with given name. |

Response (`ListReplicatorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If the response of ListReplicators is truncated, it returns a NextToken in the response. This NextToken should be sent in the subsequent request to ListReplicators. |
| `Replicators` | list<[ReplicatorSummary](shapes-1.md#replicatorsummary)> | body |  | List containing information of each of the replicators in the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListScramSecrets`

- Returns a list of the Scram Secrets associated with an Amazon MSK cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/scram-secrets` (success 200)
- CLI: `aws kafka list-scram-secrets`
- boto3: `list_scram_secrets` (client `kafka`)
- IAM actions: `kafka:ListScramSecrets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecretArnList`, pageSize `MaxResults`

Request (`ListScramSecretsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The arn of the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maxResults of the query. |
| `NextToken` | string | query `nextToken` | no |  | The nextToken of the query. |

Response (`ListScramSecretsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | Paginated results marker. |
| `SecretArnList` | list<string> | body |  | The list of scram secrets associated with the cluster. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListTagsForResource`

- Returns a list of the tags associated with the specified resource.
- HTTP: `GET /v1/tags/{ResourceArn}` (success 200)
- CLI: `aws kafka list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `kafka`)
- IAM actions: `kafka:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource that's associated with the tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The key-value pair for the resource tag. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTopicReassignments`

- Lists topic reassignment operations for a cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/topic-reassignments` (success 200)
- CLI: `aws kafka list-topic-reassignments`
- boto3: `list_topic_reassignments` (client `kafka`)
- IAM actions: `kafka:ListTopicReassignments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Reassignments`, pageSize `MaxResults`

Request (`ListTopicReassignmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of reassignment operations to return. Default 50, maximum 100. |
| `NextToken` | string | query `nextToken` | no |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |
| `StatusFilter` | string | query `statusFilter` | no |  | Optional filter. Only return reassignments matching these statuses. |

Response (`ListTopicReassignmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results. |
| `Reassignments` | list<[TopicReassignmentInfo](shapes-2.md#topicreassignmentinfo)> | body |  | A list of topic reassignment operation summaries. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListTopics`

- List topics in a MSK cluster.
- HTTP: `GET /v1/clusters/{ClusterArn}/topics` (success 200)
- CLI: `aws kafka list-topics`
- boto3: `list_topics` (client `kafka`)
- IAM actions: `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Topics`, pageSize `MaxResults`

Request (`ListTopicsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |
| `TopicNameFilter` | string | query `topicNameFilter` | no |  | Returns topics starting with given name. |

Response (`ListTopicsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Topics` | list<[TopicInfo](shapes-2.md#topicinfo)> | body |  | List containing topics info. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListTopics operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `ListVpcConnections`

- Returns a list of all the VPC connections in this Region.
- HTTP: `GET /v1/vpc-connections` (success 200)
- CLI: `aws kafka list-vpc-connections`
- boto3: `list_vpc_connections` (client `kafka`)
- IAM actions: `kafka:ListVpcConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `VpcConnections`, pageSize `MaxResults`

Request (`ListVpcConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If there are more results, the response includes a NextToken parameter. |
| `NextToken` | string | query `nextToken` | no |  | The paginated results marker. When the result of the operation is truncated, the call returns NextToken in the response. To get the next batch, provide this token in your next request. |

Response (`ListVpcConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcConnections` | list<[VpcConnection](shapes-2.md#vpcconnection)> | body |  | List of VPC connections. |
| `NextToken` | string | body |  | The paginated results marker. When the result of a ListClientVpcConnections operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `PutClusterPolicy`

- Creates or updates the MSK cluster policy specified by the cluster Amazon Resource Name (ARN) in the request.
- HTTP: `PUT /v1/clusters/{ClusterArn}/policy` (success 200)
- CLI: `aws kafka put-cluster-policy`
- boto3: `put_cluster_policy` (client `kafka`)
- IAM actions: `kafka:PutClusterPolicy`

Request (`PutClusterPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `CurrentVersion` | string | body | no |  | The policy version. |
| `Policy` | string | body | yes |  | The policy. |

Response (`PutClusterPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CurrentVersion` | string | body |  | The policy version. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception)

### `RebootBroker`

- Reboots brokers.
- HTTP: `PUT /v1/clusters/{ClusterArn}/reboot-broker` (success 200)
- CLI: `aws kafka reboot-broker`
- boto3: `reboot_broker` (client `kafka`)
- IAM actions: `kafka:RebootBroker`

Request (`RebootBrokerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BrokerIds` | list<string> | body | yes |  | The list of broker IDs to be rebooted. The reboot-broker operation supports rebooting one broker at a time. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to be updated. |

Response (`RebootBrokerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kafka/2018-11-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kafka/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
