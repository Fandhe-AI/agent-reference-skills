---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json
---

# Managed Streaming for Kafka data types (kafka) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kafka`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json#L12654-L12665 (shape `Unauthenticated`, lines 12654-12665 of the model file, verbatim):

```json
    "com.amazonaws.kafka#Unauthenticated": {
      "type": "structure",
      "members": {
        "Enabled": {
          "target": "com.amazonaws.kafka#__boolean",
          "traits": {
            "smithy.api#documentation": "<p>Specifies whether you want to turn on or turn off unauthenticated traffic to your cluster.</p>",
            "smithy.api#jsonName": "enabled"
          }
        }
      }
    },
```

## Options / Props

### BrokerNodeGroupInfo

- Kind: structure
- Describes the setup to be used for Apache Kafka broker nodes in the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerAZDistribution` | [BrokerAZDistribution](shapes-1.md#brokerazdistribution) | no |  | The distribution of broker nodes across Availability Zones. This is an optional parameter. If you don't specify it, Amazon MSK gives it the value DEFAULT. You can also explicitly set this parameter to the value DEFAULT. No other values are currently allowed.<br>Amazon MSK distributes the broker nodes evenly across the Availability Zones that correspond to the subnets you provide when you create the cluster. |
| `ClientSubnets` | list<string> | yes |  | The list of subnets to connect to in the client virtual private cloud (VPC). AWS creates elastic network interfaces inside these subnets. Client applications use elastic network interfaces to produce and consume data. Client subnets can't occupy the Availability Zone with ID use use1-az3. |
| `InstanceType` | string | yes | length 5..64 | The type of Amazon EC2 instances to use for Apache Kafka brokers. The following instance types are allowed: kafka.m5.large, kafka.m5.xlarge, kafka.m5.2xlarge, kafka.m5.4xlarge, kafka.m5.12xlarge, and kafka.m5.24xlarge. |
| `SecurityGroups` | list<string> | no |  | The AWS security groups to associate with the elastic network interfaces in order to specify who can connect to and communicate with the Amazon MSK cluster. If you don't specify a security group, Amazon MSK uses the default security group associated with the VPC. |
| `StorageInfo` | [StorageInfo](shapes-1.md#storageinfo) | no |  | Contains information about storage volumes attached to MSK broker nodes. |
| `ConnectivityInfo` | [ConnectivityInfo](shapes-2.md#connectivityinfo) | no |  | Information about the broker access configuration. |
| `ZoneIds` | list<string> | no |  | The list of zoneIds for the cluster in the virtual private cloud (VPC). |

### BrokerTypeUpgradeInfo

- Kind: structure
- Information about the topic reassignment of an UpdateBrokerType operation that upgrades a cluster from Standard brokers to Express brokers. Present only on the operation that initiated the upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicReassignmentMode` | [TopicReassignmentMode](shapes-2.md#topicreassignmentmode) | no |  | How topics are reassigned to the Express brokers. |
| `TopicReassignmentOperationArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the topic reassignment operation that Amazon MSK started for this upgrade. Present once that reassignment has started. Under MANUAL you start reassignments yourself, so Amazon MSK starts none. |

### ClientAuthentication

- Kind: structure
- Includes all client authentication information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sasl` | [Sasl](shapes-1.md#sasl) | no |  | Details for ClientAuthentication using SASL. |
| `Tls` | [Tls](shapes-1.md#tls) | no |  | Details for ClientAuthentication using TLS. |
| `Unauthenticated` | [Unauthenticated](shapes-2.md#unauthenticated) | no |  | Contains information about unauthenticated traffic to the cluster. |

### ClientVpcConnection

- Kind: structure
- The client VPC connection object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Authentication` | string | no |  | Information about the auth scheme of Vpc Connection. |
| `CreationTime` | timestamp | no |  | Creation time of the Vpc Connection. |
| `State` | [VpcConnectionState](shapes-2.md#vpcconnectionstate) | no |  | State of the Vpc Connection. |
| `VpcConnectionArn` | string | yes |  | The ARN that identifies the Vpc Connection. |
| `Owner` | string | no |  | The Owner of the Vpc Connection. |

### Cluster

- Kind: structure
- Returns information about a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveOperationArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies a cluster operation. |
| `ClusterType` | [ClusterType](shapes-1.md#clustertype) | no |  | Cluster Type. |
| `ClusterArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `ClusterName` | string | no |  | The name of the cluster. |
| `CreationTime` | timestamp | no |  | The time when the cluster was created. |
| `CurrentVersion` | string | no |  | The current version of the MSK cluster. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | no |  | The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING. |
| `StateInfo` | [StateInfo](shapes-1.md#stateinfo) | no |  | State Info for the Amazon MSK cluster. |
| `Tags` | map<string, string> | no |  | Tags attached to the cluster. |
| `Provisioned` | [Provisioned](shapes-2.md#provisioned) | no |  | Information about the provisioned cluster. |
| `Serverless` | [Serverless](shapes-2.md#serverless) | no |  | Information about the serverless cluster. |

### ClusterInfo

- Kind: structure
- Returns information about a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActiveOperationArn` | string | no |  | Arn of active cluster operation. |
| `BrokerNodeGroupInfo` | [BrokerNodeGroupInfo](shapes-2.md#brokernodegroupinfo) | no |  | Information about the broker nodes. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | no |  | Contains information about intelligent rebalancing for new MSK Provisioned clusters with Express brokers. By default, intelligent rebalancing status is ACTIVE. |
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | no |  | Includes all client authentication information. |
| `ClusterArn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies the cluster. |
| `ClusterName` | string | no |  | The name of the cluster. |
| `CreationTime` | timestamp | no |  | The time when the cluster was created. |
| `CurrentBrokerSoftwareInfo` | [BrokerSoftwareInfo](shapes-1.md#brokersoftwareinfo) | no |  | Information about the version of software currently deployed on the Apache Kafka brokers in the cluster. |
| `CurrentVersion` | string | no |  | The current version of the MSK cluster. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | no |  | Includes all encryption-related information. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | no |  | Specifies which metrics are gathered for the MSK cluster. This property has the following possible values: DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION. For a list of the metrics associated with each of these levels of monitoring, see [Monitoring](https://docs.aws.amazon.com/msk/latest/developerguide/monitoring.html). |
| `OpenMonitoring` | [OpenMonitoring](shapes-1.md#openmonitoring) | no |  | Settings for open monitoring using Prometheus. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | no |  |  |
| `NumberOfBrokerNodes` | integer | no |  | The number of broker nodes in the cluster. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | no |  | The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING. |
| `StateInfo` | [StateInfo](shapes-1.md#stateinfo) | no |  |  |
| `Tags` | map<string, string> | no |  | Tags attached to the cluster. |
| `ZookeeperConnectString` | string | no |  | The connection string to use to connect to the Apache ZooKeeper cluster. |
| `ZookeeperConnectStringTls` | string | no |  | The connection string to use to connect to zookeeper cluster on Tls port. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | no |  | This controls storage mode for supported storage tiers. |
| `CustomerActionStatus` | [CustomerActionStatus](shapes-1.md#customeractionstatus) | no |  | Determines if there is an action required from the customer. |

### ClusterOperationInfo

- Kind: structure
- Returns information about a cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerTypeUpgradeInfo` | [BrokerTypeUpgradeInfo](shapes-2.md#brokertypeupgradeinfo) | no |  | Topic reassignment details of the UpdateBrokerType operation that started an upgrade from Standard brokers to Express brokers. |
| `ClientRequestId` | string | no |  | The ID of the API request that triggered this operation. |
| `ClusterArn` | string | no |  | ARN of the cluster. |
| `CreationTime` | timestamp | no |  | The time that the operation was created. |
| `EndTime` | timestamp | no |  | The time at which the operation finished. |
| `ErrorInfo` | [ErrorInfo](shapes-1.md#errorinfo) | no |  | Describes the error if the operation fails. |
| `OperationArn` | string | no |  | ARN of the cluster operation. |
| `OperationState` | string | no |  | State of the cluster operation. |
| `OperationSteps` | list<[ClusterOperationStep](shapes-1.md#clusteroperationstep)> | no |  | Steps completed during the operation. |
| `OperationType` | string | no |  | Type of the cluster operation. |
| `SourceClusterInfo` | [MutableClusterInfo](shapes-2.md#mutableclusterinfo) | no |  | Information about cluster attributes before a cluster is updated. |
| `TargetClusterInfo` | [MutableClusterInfo](shapes-2.md#mutableclusterinfo) | no |  | Information about cluster attributes after a cluster is updated. |
| `VpcConnectionInfo` | [VpcConnectionInfo](shapes-2.md#vpcconnectioninfo) | no |  | Description of the VPC connection for CreateVpcConnection and DeleteVpcConnection operations. |

### ClusterOperationV2

- Kind: structure
- Returns information about a cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no |  | ARN of the cluster. |
| `ClusterType` | [ClusterType](shapes-1.md#clustertype) | no |  | Type of the backend cluster. |
| `StartTime` | timestamp | no |  | The time at which operation was started. |
| `EndTime` | timestamp | no |  | The time at which the operation finished. |
| `ErrorInfo` | [ErrorInfo](shapes-1.md#errorinfo) | no |  | If cluster operation failed from an error, it describes the error. |
| `OperationArn` | string | no |  | ARN of the cluster operation. |
| `OperationState` | string | no |  | State of the cluster operation. |
| `OperationType` | string | no |  | Type of the cluster operation. |
| `Provisioned` | [ClusterOperationV2Provisioned](shapes-2.md#clusteroperationv2provisioned) | no |  | Properties of a provisioned cluster. |
| `Serverless` | [ClusterOperationV2Serverless](shapes-2.md#clusteroperationv2serverless) | no |  | Properties of a serverless cluster. |

### ClusterOperationV2Provisioned

- Kind: structure
- Returns information about a provisioned cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerTypeUpgradeInfo` | [BrokerTypeUpgradeInfo](shapes-2.md#brokertypeupgradeinfo) | no |  | Topic reassignment details of the UpdateBrokerType operation that started an upgrade from Standard brokers to Express brokers. |
| `OperationSteps` | list<[ClusterOperationStep](shapes-1.md#clusteroperationstep)> | no |  | Steps completed during the operation. |
| `SourceClusterInfo` | [MutableClusterInfo](shapes-2.md#mutableclusterinfo) | no |  | Information about cluster attributes before a cluster is updated. |
| `TargetClusterInfo` | [MutableClusterInfo](shapes-2.md#mutableclusterinfo) | no |  | Information about cluster attributes after a cluster is updated. |
| `VpcConnectionInfo` | [VpcConnectionInfo](shapes-2.md#vpcconnectioninfo) | no |  | Description of the VPC connection for CreateVpcConnection and DeleteVpcConnection operations. |

### ClusterOperationV2Serverless

- Kind: structure
- Returns information about a serverless cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceClusterInfo` | [ServerlessConnectivityInfo](shapes-1.md#serverlessconnectivityinfo) | no |  | Describes the cluster's attributes before any updates are applied. For example, networkType, which can be either IPv4 or DUAL. |
| `TargetClusterInfo` | [ServerlessConnectivityInfo](shapes-1.md#serverlessconnectivityinfo) | no |  | Describes the cluster's attributes after any updates are applied. For example, networkType, which can be either IPv4 or DUAL. |
| `VpcConnectionInfo` | [VpcConnectionInfoServerless](shapes-2.md#vpcconnectioninfoserverless) | no |  | Description of the VPC connection for CreateVpcConnection and DeleteVpcConnection operations. |

### ConnectivityInfo

- Kind: structure
- Information about the broker access configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicAccess` | [PublicAccess](shapes-1.md#publicaccess) | no |  | Public access control for brokers. |
| `VpcConnectivity` | [VpcConnectivity](shapes-2.md#vpcconnectivity) | no |  | VPC connectivity access control for brokers. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the cluster, which is IPv4 or DUAL. The DUAL network type uses both IPv4 and IPv6 addresses for your cluster and its resources.<br>By default, a cluster uses the IPv4 network type. |

### MutableClusterInfo

- Kind: structure
- Information about cluster attributes that can be updated via update APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerEBSVolumeInfo` | list<[BrokerEBSVolumeInfo](shapes-1.md#brokerebsvolumeinfo)> | no |  | Specifies the size of the EBS volume and the ID of the associated broker. |
| `ConfigurationInfo` | [ConfigurationInfo](shapes-1.md#configurationinfo) | no |  | Information about the changes in the configuration of the brokers. |
| `NumberOfBrokerNodes` | integer | no |  | The number of broker nodes in the cluster. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | no |  | Specifies which Apache Kafka metrics Amazon MSK gathers and sends to Amazon CloudWatch for this cluster. |
| `OpenMonitoring` | [OpenMonitoring](shapes-1.md#openmonitoring) | no |  | The settings for open monitoring. |
| `ZookeeperAccess` | [ZookeeperAccess](shapes-2.md#zookeeperaccess) | no |  | Access control settings for zookeeper |
| `KafkaVersion` | string | no |  | The Apache Kafka version. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | no |  | You can configure your MSK cluster to send broker logs to different destination types. This is a container for the configuration details related to broker logs. |
| `InstanceType` | string | no |  | Information about the Amazon MSK broker type. |
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | no |  | Includes all client authentication information. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | no |  | Includes all encryption-related information. |
| `ConnectivityInfo` | [ConnectivityInfo](shapes-2.md#connectivityinfo) | no |  | Information about the broker access configuration. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | no |  | This controls storage mode for supported storage tiers. |
| `BrokerCountUpdateInfo` | [BrokerCountUpdateInfo](shapes-1.md#brokercountupdateinfo) | no |  | Describes brokers being changed during a broker count update. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | no |  | Describes the intelligent rebalancing configuration of an MSK Provisioned cluster with Express brokers. |

### NodeInfo

- Kind: structure
- The node information object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddedToClusterTime` | string | no |  | The start time. |
| `BrokerNodeInfo` | [BrokerNodeInfo](shapes-1.md#brokernodeinfo) | no |  | The broker node info. |
| `ControllerNodeInfo` | [ControllerNodeInfo](shapes-1.md#controllernodeinfo) | no |  | The ControllerNodeInfo. |
| `InstanceType` | string | no |  | The instance type. |
| `NodeARN` | string | no |  | The Amazon Resource Name (ARN) of the node. |
| `NodeType` | [NodeType](shapes-1.md#nodetype) | no |  | The node type. |
| `ZookeeperNodeInfo` | [ZookeeperNodeInfo](shapes-2.md#zookeepernodeinfo) | no |  | The ZookeeperNodeInfo. |

### Provisioned

- Kind: structure
- Provisioned cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerNodeGroupInfo` | [BrokerNodeGroupInfo](shapes-2.md#brokernodegroupinfo) | yes |  | Information about the brokers. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | no |  | Specifies whether or not intelligent rebalancing is turned on for a newly created MSK Provisioned cluster with Express brokers. Intelligent rebalancing performs automatic partition balancing operations when you scale your clusters up or down. By default, intelligent rebalancing is ACTIVE for all new Express-based clusters. |
| `CurrentBrokerSoftwareInfo` | [BrokerSoftwareInfo](shapes-1.md#brokersoftwareinfo) | no |  | Information about the Apache Kafka version deployed on the brokers. |
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | no |  | Includes all client authentication information. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | no |  | Includes all encryption-related information. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | no |  | Specifies the level of monitoring for the MSK cluster. The possible values are DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION. |
| `OpenMonitoring` | [OpenMonitoringInfo](shapes-1.md#openmonitoringinfo) | no |  | The settings for open monitoring. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | no |  | Log delivery information for the cluster. |
| `NumberOfBrokerNodes` | integer | yes | range 1..15 | The number of broker nodes in the cluster. |
| `ZookeeperConnectString` | string | no |  | The connection string to use to connect to the Apache ZooKeeper cluster. |
| `ZookeeperConnectStringTls` | string | no |  | The connection string to use to connect to the Apache ZooKeeper cluster on a TLS port. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | no |  | This controls storage mode for supported storage tiers. |
| `CustomerActionStatus` | [CustomerActionStatus](shapes-1.md#customeractionstatus) | no |  | Determines if there is an action required from the customer. |

### ProvisionedRequest

- Kind: structure
- Provisioned cluster request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrokerNodeGroupInfo` | [BrokerNodeGroupInfo](shapes-2.md#brokernodegroupinfo) | yes |  | Information about the brokers. |
| `Rebalancing` | [Rebalancing](shapes-1.md#rebalancing) | no |  | Specifies if intelligent rebalancing is turned on for your MSK Provisioned cluster with Express brokers. For all new Express-based clusters that you create, intelligent rebalancing is turned on by default. |
| `ClientAuthentication` | [ClientAuthentication](shapes-2.md#clientauthentication) | no |  | Includes all client authentication information. |
| `ConfigurationInfo` | [ConfigurationInfo](shapes-1.md#configurationinfo) | no |  | Represents the configuration that you want Amazon MSK to use for the brokers in a cluster. |
| `EncryptionInfo` | [EncryptionInfo](shapes-1.md#encryptioninfo) | no |  | Includes all encryption-related information. |
| `EnhancedMonitoring` | [EnhancedMonitoring](shapes-1.md#enhancedmonitoring) | no |  | Specifies the level of monitoring for the MSK cluster. The possible values are DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION. |
| `OpenMonitoring` | [OpenMonitoringInfo](shapes-1.md#openmonitoringinfo) | no |  | The settings for open monitoring. |
| `KafkaVersion` | string | yes | length 1..128 | The Apache Kafka version that you want for the cluster. |
| `LoggingInfo` | [LoggingInfo](shapes-1.md#logginginfo) | no |  | Log delivery information for the cluster. |
| `NumberOfBrokerNodes` | integer | yes | range 1..15 | The number of broker nodes in the cluster. |
| `StorageMode` | [StorageMode](shapes-1.md#storagemode) | no |  | This controls storage mode for supported storage tiers. |

### RecordConverter

- Kind: structure
- Configuration that controls how Apache Kafka record values are deserialized for the destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueConverter` | [ValueConverter](shapes-2.md#valueconverter) | yes |  | The deserialization format applied to Apache Kafka record values. |

### ReplicationInfo

- Kind: structure
- Specifies configuration for replication between a source and target Kafka cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupReplication` | [ConsumerGroupReplication](shapes-1.md#consumergroupreplication) | yes |  | Configuration relating to consumer group replication. |
| `SourceKafkaClusterArn` | string | no |  | The ARN of the source Kafka cluster. |
| `SourceKafkaClusterId` | string | no |  | The ID of the source Kafka cluster. |
| `TargetCompressionType` | [TargetCompressionType](shapes-1.md#targetcompressiontype) | yes |  | The compression type to use when producing records to target cluster. |
| `TargetKafkaClusterArn` | string | no |  | The ARN of the target Kafka cluster. |
| `TargetKafkaClusterId` | string | no |  | The ID of the target Kafka cluster. |
| `TopicReplication` | [TopicReplication](shapes-2.md#topicreplication) | yes |  | Configuration relating to topic replication. |

### ReplicationInfoDescription

- Kind: structure
- Specifies configuration for replication between a source and target Kafka cluster (sourceKafkaClusterAlias -> targetKafkaClusterAlias)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerGroupReplication` | [ConsumerGroupReplication](shapes-1.md#consumergroupreplication) | no |  | Configuration relating to consumer group replication. |
| `SourceKafkaClusterAlias` | string | no |  | The alias of the source Kafka cluster. |
| `TargetCompressionType` | [TargetCompressionType](shapes-1.md#targetcompressiontype) | no |  | The compression type to use when producing records to target cluster. |
| `TargetKafkaClusterAlias` | string | no |  | The alias of the target Kafka cluster. |
| `TopicReplication` | [TopicReplication](shapes-2.md#topicreplication) | no |  | Configuration relating to topic replication. |

### Serverless

- Kind: structure
- Serverless cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfigs` | list<[VpcConfig](shapes-2.md#vpcconfig)> | yes |  | The configuration of the Amazon VPCs for the cluster. |
| `ClientAuthentication` | [ServerlessClientAuthentication](shapes-1.md#serverlessclientauthentication) | no |  | Includes all client authentication information. |
| `ConnectivityInfo` | [ServerlessConnectivityInfo](shapes-1.md#serverlessconnectivityinfo) | no |  | Describes the cluster's connectivity information, such as its network type, which is IPv4 or DUAL. |

### ServerlessRequest

- Kind: structure
- Serverless cluster request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConfigs` | list<[VpcConfig](shapes-2.md#vpcconfig)> | yes |  | The configuration of the Amazon VPCs for the cluster. |
| `ClientAuthentication` | [ServerlessClientAuthentication](shapes-1.md#serverlessclientauthentication) | no |  | Includes all client authentication information. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### TopicConfiguration

- Kind: structure
- Configuration of an Apache Kafka topic that feeds a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordConverter` | [RecordConverter](shapes-2.md#recordconverter) | yes |  | Configuration that controls how Apache Kafka record values are deserialized for the destination. |
| `RecordSchema` | [RecordSchema](shapes-1.md#recordschema) | no |  | The schema used to validate records when the value converter requires one (for example, JSON_SCHEMA_GSR). |
| `TopicArn` | string | yes |  | The Amazon Resource Name (ARN) that uniquely identifies the topic. |

### TopicExistsException

- Kind: structure (error, client, HTTP 409)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### TopicInfo

- Kind: structure
- Includes identification info about the topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The Amazon Resource Name (ARN) of the topic. |
| `TopicName` | string | no |  | Name for a topic. |
| `ReplicationFactor` | integer | no |  | Replication factor for a topic. |
| `PartitionCount` | integer | no |  | Partition count for a topic. |
| `OutOfSyncReplicaCount` | integer | no |  | Number of out-of-sync replicas for a topic. |
| `ReplicaIds` | list<integer> | no |  | The broker IDs hosting replicas of this topic's partitions. |

### TopicPartitionInfo

- Kind: structure
- Contains information about a topic partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Partition` | integer | no |  | The partition ID. |
| `Leader` | integer | no |  | The leader broker ID for the partition. |
| `Replicas` | list<integer> | no |  | The list of replica broker IDs for the partition. |
| `Isr` | list<integer> | no |  | The list of in-sync replica broker IDs for the partition. |

### TopicReassignment

- Kind: enum
- Controls automatic topic reassignment when entering mixed broker mode.

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### TopicReassignmentInfo

- Kind: structure
- Summary information about a topic reassignment operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletedTopics` | integer | no |  | Number of topics fully migrated. |
| `CreationTime` | timestamp | no |  | When the operation was created. |
| `Status` | [TopicReassignmentStatus](shapes-2.md#topicreassignmentstatus) | no |  | The current status of the reassignment operation. |
| `TargetInstanceType` | string | no |  | The target broker instance type for this reassignment. |
| `TopicReassignmentOperationArn` | string | no | length 0..2048 | The Amazon Resource Name (ARN) of the topic reassignment operation. |
| `TotalTopics` | integer | no |  | Total number of topics matching the selector. |

### TopicReassignmentMode

- Kind: enum
- How topics are reassigned to the target broker type after an UpdateBrokerType operation adds brokers of that type. AUTO: Amazon MSK reassigns all topics. MANUAL: you reassign topics with the StartTopicReassignment operation.

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### TopicReassignmentStatus

- Kind: enum
- The lifecycle status of a topic reassignment operation.

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `STOPPING` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `STOPPED` |  |

### TopicReplication

- Kind: structure
- Details about topic replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CopyAccessControlListsForTopics` | boolean | no |  | Whether to periodically configure remote topic ACLs to match their corresponding upstream topics. |
| `CopyTopicConfigurations` | boolean | no |  | Whether to periodically configure remote topics to match their corresponding upstream topics. |
| `DetectAndCopyNewTopics` | boolean | no |  | Whether to periodically check for new topics and partitions. |
| `StartingPosition` | [ReplicationStartingPosition](shapes-1.md#replicationstartingposition) | no |  | Configuration for specifying the position in the topics to start replicating from. |
| `TopicNameConfiguration` | [ReplicationTopicNameConfiguration](shapes-1.md#replicationtopicnameconfiguration) | no |  | Configuration for specifying replicated topic names should be the same as their corresponding upstream topics or prefixed with source cluster alias. |
| `TopicsToExclude` | list<string> | no |  | List of regular expression patterns indicating the topics that should not be replicated. |
| `TopicsToReplicate` | list<string> | yes |  | List of regular expression patterns indicating the topics to copy. |

### TopicReplicationUpdate

- Kind: structure
- Details for updating the topic replication of a replicator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CopyAccessControlListsForTopics` | boolean | yes |  | Whether to periodically configure remote topic ACLs to match their corresponding upstream topics. |
| `CopyTopicConfigurations` | boolean | yes |  | Whether to periodically configure remote topics to match their corresponding upstream topics. |
| `DetectAndCopyNewTopics` | boolean | yes |  | Whether to periodically check for new topics and partitions. |
| `TopicsToExclude` | list<string> | yes |  | List of regular expression patterns indicating the topics that should not be replicated. |
| `TopicsToReplicate` | list<string> | yes |  | List of regular expression patterns indicating the topics to copy. |

### TopicState

- Kind: enum
- The state of a topic request.

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |

### Unauthenticated

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies whether you want to turn on or turn off unauthenticated traffic to your cluster. |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### UnknownTopicOrPartitionException

- Kind: structure (error, client, HTTP 404)
- Returns information about an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameter` | string | no |  | The parameter that caused the error. |
| `Message` | string | no |  | The description of the error. |

### UnprocessedScramSecret

- Kind: structure
- Error info for scram secret associate/disassociate failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | Error code for associate/disassociate failure. |
| `ErrorMessage` | string | no |  | Error message for associate/disassociate failure. |
| `SecretArn` | string | no |  | AWS Secrets Manager secret ARN. |

### UserIdentity

- Kind: structure
- Description of the requester that calls the API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [UserIdentityType](shapes-2.md#useridentitytype) | no |  | The identity type of the requester that calls the API operation. |
| `PrincipalId` | string | no |  | A unique identifier for the requester that calls the API operation. |

### UserIdentityType

- Kind: enum
- The identity type of the requester that calls the API operation.

| Value | Description |
|---|---|
| `AWSACCOUNT` |  |
| `AWSSERVICE` |  |

### ValueConverter

- Kind: enum
- The deserialization format applied to Apache Kafka record values.

| Value | Description |
|---|---|
| `BYTE_ARRAY` |  |
| `JSON` |  |
| `JSON_SCHEMA_GSR` |  |
| `STRING` |  |

### VpcConfig

- Kind: structure
- The configuration of the Amazon VPCs for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes |  | The IDs of the subnets associated with the cluster. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups associated with the cluster. |

### VpcConnection

- Kind: structure
- The VPC connection object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | yes |  | The ARN that identifies the Vpc Connection. |
| `TargetClusterArn` | string | yes |  | The ARN that identifies the Cluster which the Vpc Connection belongs to. |
| `CreationTime` | timestamp | no |  | Creation time of the Vpc Connection. |
| `Authentication` | string | no |  | Information about the auth scheme of Vpc Connection. |
| `VpcId` | string | no |  | The vpcId that belongs to the Vpc Connection. |
| `State` | [VpcConnectionState](shapes-2.md#vpcconnectionstate) | no |  | State of the Vpc Connection. |

### VpcConnectionInfo

- Kind: structure
- Description of the VPC connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectionArn` | string | no |  | The Amazon Resource Name (ARN) of the VPC connection. |
| `Owner` | string | no |  | The owner of the VPC Connection. |
| `UserIdentity` | [UserIdentity](shapes-2.md#useridentity) | no |  | Description of the requester that calls the API operation. |
| `CreationTime` | timestamp | no |  | The time when Amazon MSK creates the VPC Connnection. |

### VpcConnectionInfoServerless

- Kind: structure
- Description of the VPC connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | no |  | The time when Amazon MSK creates the VPC Connnection. |
| `Owner` | string | no |  | The owner of the VPC Connection. |
| `UserIdentity` | [UserIdentity](shapes-2.md#useridentity) | no |  | Description of the requester that calls the API operation. |
| `VpcConnectionArn` | string | no |  | The Amazon Resource Name (ARN) of the VPC connection. |

### VpcConnectionState

- Kind: enum
- The state of a VPC connection.

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `INACTIVE` |  |
| `DEACTIVATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `REJECTED` |  |
| `REJECTING` |  |

### VpcConnectivity

- Kind: structure
- VPC connectivity access control for brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientAuthentication` | [VpcConnectivityClientAuthentication](shapes-2.md#vpcconnectivityclientauthentication) | no |  | Includes all client authentication information for VPC connectivity. |

### VpcConnectivityClientAuthentication

- Kind: structure
- Includes all client authentication information for VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sasl` | [VpcConnectivitySasl](shapes-2.md#vpcconnectivitysasl) | no |  | SASL authentication type details for VPC connectivity. |
| `Tls` | [VpcConnectivityTls](shapes-2.md#vpcconnectivitytls) | no |  | TLS authentication type details for VPC connectivity. |

### VpcConnectivityIam

- Kind: structure
- Details for IAM access control for VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | SASL/IAM authentication is on or off for VPC connectivity. |

### VpcConnectivitySasl

- Kind: structure
- Details for SASL client authentication for VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scram` | [VpcConnectivityScram](shapes-2.md#vpcconnectivityscram) | no |  | Details for SASL/SCRAM client authentication for VPC connectivity. |
| `Iam` | [VpcConnectivityIam](shapes-2.md#vpcconnectivityiam) | no |  | Details for SASL/IAM client authentication for VPC connectivity. |

### VpcConnectivityScram

- Kind: structure
- Details for SASL/SCRAM client authentication for VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | SASL/SCRAM authentication is on or off for VPC connectivity. |

### VpcConnectivityTls

- Kind: structure
- Details for TLS client authentication for VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | TLS authentication is on or off for VPC connectivity. |

### ZookeeperAccess

- Kind: structure
- Access control settings for zookeeper

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Zookeeper Access was on or off for the cluster |

### ZookeeperNodeInfo

- Kind: structure
- Zookeeper node information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachedENIId` | string | no |  | The attached elastic network interface of the broker. |
| `ClientVpcIpAddress` | string | no |  | The virtual private cloud (VPC) IP address of the client. |
| `Endpoints` | list<string> | no |  | Endpoints for accessing the ZooKeeper. |
| `ZookeeperId` | double | no |  | The role-specific ID for Zookeeper. |
| `ZookeeperVersion` | string | no |  | The version of Zookeeper. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kafka/service/2018-11-14/kafka-2018-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
