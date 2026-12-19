---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json
---

# Managed Streaming for Kafka operations (kafka) (part 2/2)

## Signature / Usage

Operations of `kafka` (sdkId `Kafka`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `RejectClientVpcConnection`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /v1/clusters/{ClusterArn}/client-vpc-connection HTTP/1.1
```

## Options / Props

### `RejectClientVpcConnection`

- Returns empty response.
- HTTP: `PUT /v1/clusters/{ClusterArn}/client-vpc-connection` (success 200)
- CLI: `aws kafka reject-client-vpc-connection`
- boto3: `reject_client_vpc_connection` (client `kafka`)
- IAM actions: `kafka:RejectClientVpcConnection`

Request (`RejectClientVpcConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `VpcConnectionArn` | string | body | yes |  | The VPC connection ARN. |

Response (`RejectClientVpcConnectionResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `StartTopicReassignment`

- Initiates topic partition reassignment between broker types in a mixed-mode cluster.
- HTTP: `POST /v1/clusters/{ClusterArn}/topic-reassignments` (success 200)
- CLI: `aws kafka start-topic-reassignment`
- boto3: `start_topic_reassignment` (client `kafka`)
- IAM actions: `kafka:StartTopicReassignment`

Request (`StartTopicReassignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token within 24 hours, the API returns the original response without creating a duplicate operation. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `TargetInstanceType` | string | body | yes | length 1..256 | Instance type of the target brokers. Must exist in the cluster. Use Express instance type (e.g., express.m7g.large) for Standard-to-Express migration. Use Standard instance type (e.g., kafka.m7g.large) to move topics back to Standard. |
| `TopicsToExclude` | list<string> | body | no |  | Regex patterns for topics to exclude from reassignment. Evaluated after include patterns. |
| `TopicsToInclude` | list<string> | body | yes |  | Regex patterns for topics to reassign. Use ['.\*'] for all topics. Max 10 patterns. |

Response (`StartTopicReassignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the cluster. |
| `Status` | [TopicReassignmentStatus](shapes-2.md#topicreassignmentstatus) | body |  | The current status of the reassignment operation. |
| `TopicReassignmentOperationArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the topic reassignment operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `StopTopicReassignment`

- Stops an active topic reassignment operation.
- HTTP: `POST /v1/clusters/{ClusterArn}/topic-reassignments/{TopicReassignmentOperationArn}/stop` (success 200)
- CLI: `aws kafka stop-topic-reassignment`
- boto3: `stop_topic_reassignment` (client `kafka`)
- IAM actions: `kafka:StopTopicReassignment`

Request (`StopTopicReassignmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `TopicReassignmentOperationArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the topic reassignment operation to stop. |

Response (`StopTopicReassignmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TopicReassignmentStatus](shapes-2.md#topicreassignmentstatus) | body |  | The current status of the operation. Will be STOPPING. |
| `TopicReassignmentOperationArn` | string | body | length 0..2048 | The Amazon Resource Name (ARN) of the topic reassignment operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `TagResource`

- Adds tags to the specified MSK resource.
- HTTP: `POST /v1/tags/{ResourceArn}` (success 204)
- CLI: `aws kafka tag-resource`
- boto3: `tag_resource` (client `kafka`)
- IAM actions: `kafka:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource that's associated with the tags. |
| `Tags` | map<string, string> | body | yes |  | The key-value pair for the resource tag. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Removes the tags associated with the keys that are provided in the query.
- HTTP: `DELETE /v1/tags/{ResourceArn}` (success 204)
- CLI: `aws kafka untag-resource`
- boto3: `untag_resource` (client `kafka`)
- IAM actions: `kafka:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the resource that's associated with the tags. |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | Tag keys must be unique for a given cluster. In addition, the following restrictions apply:<br>- Each tag key must be unique. If you add a tag with a key that's already in use, your new tag overwrites the existing key-value pair.<br>- You can't start a tag key with aws: because this prefix is reserved for use by AWS. AWS creates tags that begin with this prefix on your behalf, but you can't edit or delete them.<br>- Tag keys must be between 1 and 128 Unicode characters in length.<br>- Tag keys must consist of the following characters: Unicode letters, digits, white space, and the following special characters: \_ . / = + - @. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateBrokerCount`

- Updates the number of broker nodes in the cluster.
- HTTP: `PUT /v1/clusters/{ClusterArn}/nodes/count` (success 200)
- CLI: `aws kafka update-broker-count`
- boto3: `update_broker_count` (client `kafka`)
- IAM actions: `kafka:UpdateBrokerCount`

Request (`UpdateBrokerCountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | body | yes |  | The version of cluster to update from. A successful operation will then generate a new version. |
| `TargetNumberOfBrokerNodes` | integer | body | yes | range 1..15 | The number of broker nodes that you want the cluster to have after this operation completes successfully. |

Response (`UpdateBrokerCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateBrokerStorage`

- Updates the EBS storage associated with MSK brokers.
- HTTP: `PUT /v1/clusters/{ClusterArn}/nodes/storage` (success 200)
- CLI: `aws kafka update-broker-storage`
- boto3: `update_broker_storage` (client `kafka`)
- IAM actions: `kafka:UpdateBrokerStorage`

Request (`UpdateBrokerStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | body | yes |  | The version of cluster to update from. A successful operation will then generate a new version. |
| `TargetBrokerEBSVolumeInfo` | list<[BrokerEBSVolumeInfo](shapes-1.md#brokerebsvolumeinfo)> | body | yes |  | Describes the target volume size and the ID of the broker to apply the update to. |

Response (`UpdateBrokerStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateBrokerType`

- Updates EC2 instance type.
- HTTP: `PUT /v1/clusters/{ClusterArn}/nodes/type` (success 200)
- CLI: `aws kafka update-broker-type`
- boto3: `update_broker_type` (client `kafka`)
- IAM actions: `kafka:UpdateBrokerType`

Request (`UpdateBrokerTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | body | yes |  | The cluster version that you want to change. After this operation completes successfully, the cluster will have a new version. |
| `TargetInstanceType` | string | body | yes |  | The type of Amazon EC2 instances to use for Kafka brokers. For in-place upgrades to Express, use the composite format to initiate mixed mode, the Express instance type to complete the upgrade, or the Standard instance type to rollback. |
| `TopicReassignment` | [TopicReassignment](shapes-2.md#topicreassignment) | body | no |  | Controls automatic topic reassignment when entering mixed broker mode. When set to AUTO, MSK automatically reassigns all topics to the target broker type after adding new brokers. When set to MANUAL (default), customers manage topic reassignment using the StartTopicReassignment API. Only valid when targetInstanceType is a composite mixed-mode value. Must be set to MANUAL before completing the upgrade or rolling back. |

Response (`UpdateBrokerTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateChannel`

- Updates the destination configuration of an existing channel. Exactly one of icebergDestinationUpdate or s3DestinationUpdate must be supplied.
- HTTP: `PUT /v1/clusters/{ClusterArn}/channels/{ChannelArn}` (success 200)
- CLI: `aws kafka update-channel`
- boto3: `update_channel` (client `kafka`)
- IAM actions: `kafka:UpdateChannel`
- Idempotent

Request (`UpdateChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ChannelArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `IcebergDestinationUpdate` | [IcebergDestinationUpdate](shapes-1.md#icebergdestinationupdate) | body | no |  | Updates fields on an Apache Iceberg destination. Use only when the channel was created with an Iceberg destination. |
| `S3DestinationUpdate` | [S3DestinationUpdate](shapes-1.md#s3destinationupdate) | body | no |  | Updates fields on an Amazon S3 destination. Use only when the channel was created with an Amazon S3 destination. |

Response (`UpdateChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChannelArn` | string | body |  | The Amazon Resource Name (ARN) that uniquely identifies the channel. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateClusterConfiguration`

- Updates the cluster with the configuration that is specified in the request body.
- HTTP: `PUT /v1/clusters/{ClusterArn}/configuration` (success 200)
- CLI: `aws kafka update-cluster-configuration`
- boto3: `update_cluster_configuration` (client `kafka`)
- IAM actions: `kafka:UpdateClusterConfiguration`

Request (`UpdateClusterConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `ConfigurationInfo` | [ConfigurationInfo](shapes-1.md#configurationinfo) | body | yes |  | Represents the configuration that you want MSK to use for the brokers in a cluster. |
| `CurrentVersion` | string | body | yes |  | The version of the cluster that needs to be updated. |

Response (`UpdateClusterConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateClusterKafkaVersion`

- Updates the Apache Kafka version for the cluster.
- HTTP: `PUT /v1/clusters/{ClusterArn}/version` (success 200)
- CLI: `aws kafka update-cluster-kafka-version`
- boto3: `update_cluster_kafka_version` (client `kafka`)
- IAM actions: `kafka:UpdateClusterKafkaVersion`

Request (`UpdateClusterKafkaVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to be updated. |
| `ConfigurationInfo` | [ConfigurationInfo](shapes-1.md#configurationinfo) | body | no |  | The custom configuration that should be applied on the new version of cluster. |
| `CurrentVersion` | string | body | yes |  | Current cluster version. |
| `TargetKafkaVersion` | string | body | yes |  | Target Kafka version. |

Response (`UpdateClusterKafkaVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateConfiguration`

- Updates an MSK configuration.
- HTTP: `PUT /v1/configurations/{Arn}` (success 200)
- CLI: `aws kafka update-configuration`
- boto3: `update_configuration` (client `kafka`)
- IAM actions: `kafka:UpdateConfiguration`

Request (`UpdateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the configuration. |
| `Description` | string | body | no |  | The description of the configuration revision. |
| `ServerProperties` | blob | body | yes |  | Contents of the \<filename>server.properties\</filename> file. When using the API, you must ensure that the contents of the file are base64 encoded. When using the AWS Management Console, the SDK, or the AWS CLI, the contents of \<filename>server.properties\</filename> can be in plaintext. |

Response (`UpdateConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the configuration. |
| `LatestRevision` | [ConfigurationRevision](shapes-1.md#configurationrevision) | body |  | Latest revision of the configuration. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateConnectivity`

- Updates the cluster's connectivity configuration.
- HTTP: `PUT /v1/clusters/{ClusterArn}/connectivity` (success 200)
- CLI: `aws kafka update-connectivity`
- boto3: `update_connectivity` (client `kafka`)
- IAM actions: `kafka:UpdateConnectivity`

Request (`UpdateConnectivityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the configuration. |
| `ConnectivityInfo` | [ConnectivityInfo](shapes-2.md#connectivityinfo) | body | no |  | Information about the broker access configuration. |
| `CurrentVersion` | string | body | yes |  | The version of the MSK cluster to update. Cluster versions aren't simple numbers. You can describe an MSK cluster to find its version. When this update operation is successful, it generates a new cluster version. |
| `ZookeeperAccess` | [ZookeeperAccess](shapes-2.md#zookeeperaccess) | body | no |  | Access control settings for zookeeper |

Response (`UpdateConnectivityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateMonitoring`

- Updates the monitoring settings for the cluster. You can use this operation to specify which Apache Kafka metrics you want Amazon MSK to send to Amazon CloudWatch. You can also specify settings for open monitoring with Prometheus.
- HTTP: `PUT /v1/clusters/{ClusterArn}/monitoring` (success 200)
- CLI: `aws kafka update-monitoring`
- boto3: `update_monitoring` (client `kafka`)
- IAM actions: `kafka:UpdateMonitoring`

Request (`UpdateMonitoringRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | body | yes |  | The version of the MSK cluster to update. Cluster versions aren't simple numbers. You can describe an MSK cluster to find its version. When this update operation is successful, it generates a new cluster version. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | body | no |  | Specifies which Apache Kafka metrics Amazon MSK gathers and sends to Amazon CloudWatch for this cluster. |
| `OpenMonitoring` | [OpenMonitoringInfo](shapes-1.md#openmonitoringinfo) | body | no |  | The settings for open monitoring. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | body | no |  |  |

Response (`UpdateMonitoringResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateRebalancing`

- Use this resource to update the intelligent rebalancing status of an Amazon MSK Provisioned cluster with Express brokers.
- HTTP: `PUT /v1/clusters/{ClusterArn}/rebalancing` (success 200)
- CLI: `aws kafka update-rebalancing`
- boto3: `update_rebalancing` (client `kafka`)
- IAM actions: `kafka:UpdateRebalancing`

Request (`UpdateRebalancingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster. |
| `CurrentVersion` | string | body | yes |  | The current version of the cluster. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | body | yes |  | Specifies if intelligent rebalancing should be turned on for your cluster. The default intelligent rebalancing status is ACTIVE for all new MSK Provisioned clusters that you create with Express brokers. |

Response (`UpdateRebalancingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster whose intelligent rebalancing status you've updated. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateReplicationInfo`

- Updates replication info of a replicator.
- HTTP: `PUT /replication/v1/replicators/{ReplicatorArn}/replication-info` (success 200)
- CLI: `aws kafka update-replication-info`
- boto3: `update_replication_info` (client `kafka`)
- IAM actions: `kafka:UpdateReplicationInfo`

Request (`UpdateReplicationInfoRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConsumerGroupReplication` | [ConsumerGroupReplicationUpdate](shapes-1.md#consumergroupreplicationupdate) | body | no |  | Updated consumer group replication information. |
| `CurrentVersion` | string | body | yes |  | Current replicator version. |
| `ReplicatorArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the replicator to be updated. |
| `SourceKafkaClusterArn` | string | body | no |  | The ARN of the source Kafka cluster. |
| `SourceKafkaClusterId` | string | body | no |  | The ID of the source Kafka cluster. |
| `TargetKafkaClusterArn` | string | body | no |  | The ARN of the target Kafka cluster. |
| `TargetKafkaClusterId` | string | body | no |  | The ID of the target Kafka cluster. |
| `TopicReplication` | [TopicReplicationUpdate](shapes-2.md#topicreplicationupdate) | body | no |  | Updated topic replication information. |
| `LogDelivery` | [LogDelivery](shapes-1.md#logdelivery) | body | no |  | Configuration for delivering replicator logs to customer destinations. |

Response (`UpdateReplicationInfoResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicatorArn` | string | body |  | The Amazon Resource Name (ARN) of the replicator. |
| `ReplicatorState` | [ReplicatorState](shapes-1.md#replicatorstate) | body |  | State of the replicator. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateSecurity`

- Updates the security settings for the cluster. You can use this operation to specify encryption and authentication on existing clusters.
- HTTP: `PATCH /v1/clusters/{ClusterArn}/security` (success 200)
- CLI: `aws kafka update-security`
- boto3: `update_security` (client `kafka`)
- IAM actions: `kafka:UpdateSecurity`

Request (`UpdateSecurityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | body | no |  | Includes all client authentication related information. |
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `CurrentVersion` | string | body | yes |  | The version of the MSK cluster to update. Cluster versions aren't simple numbers. You can describe an MSK cluster to find its version. When this update operation is successful, it generates a new cluster version. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | body | no |  | Includes all encryption-related information. |

Response (`UpdateSecurityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateStorage`

- Updates cluster broker volume size (or) sets cluster storage mode to TIERED.
- HTTP: `PUT /v1/clusters/{ClusterArn}/storage` (success 200)
- CLI: `aws kafka update-storage`
- boto3: `update_storage` (client `kafka`)
- IAM actions: `kafka:UpdateStorage`

Request (`UpdateStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the cluster to be updated. |
| `CurrentVersion` | string | body | yes |  | The version of cluster to update from. A successful operation will then generate a new version. |
| `ProvisionedThroughput` | [ProvisionedThroughput](shapes-1.md#provisionedthroughput) | body | no |  | EBS volume provisioned throughput information. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | body | no |  | Controls storage mode for supported storage tiers. |
| `VolumeSizeGB` | integer | body | no |  | size of the EBS volume to update. |

Response (`UpdateStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster. |
| `ClusterOperationArn` | string | body |  | The Amazon Resource Name (ARN) of the cluster operation. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception)

### `UpdateTopic`

- Updates the configuration of the specified topic.
- HTTP: `PUT /v1/clusters/{ClusterArn}/topics/{TopicName}` (success 200)
- CLI: `aws kafka update-topic`
- boto3: `update_topic` (client `kafka`)
- IAM actions: `kafka-cluster:AlterTopic`, `kafka-cluster:AlterTopicDynamicConfiguration`, `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`

Request (`UpdateTopicRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClusterArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `TopicName` | string | uri | yes |  | The name of the topic to update configuration for. |
| `Configs` | string | body | no |  | The new topic configurations encoded as a Base64 string. |
| `PartitionCount` | integer | body | no |  | The new total number of partitions for the topic. |

Response (`UpdateTopicResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | body |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicName` | string | body |  | The name of the topic whose configuration was updated. |
| `Status` | [TopicState](shapes-2.md#topicstate) | body |  | The status of the topic update. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ClusterConnectivityException`](shapes-1.md#clusterconnectivityexception), [`ControllerMovedException`](shapes-1.md#controllermovedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`GroupSubscribedToTopicException`](shapes-1.md#groupsubscribedtotopicexception), [`InternalServerErrorException`](shapes-1.md#internalservererrorexception), [`KafkaRequestException`](shapes-1.md#kafkarequestexception), [`KafkaTimeoutException`](shapes-1.md#kafkatimeoutexception), [`NotControllerException`](shapes-1.md#notcontrollerexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ReassignmentInProgressException`](shapes-1.md#reassignmentinprogressexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`UnauthorizedException`](shapes-2.md#unauthorizedexception), [`UnknownTopicOrPartitionException`](shapes-2.md#unknowntopicorpartitionexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kafka/2018-11-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kafka/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
