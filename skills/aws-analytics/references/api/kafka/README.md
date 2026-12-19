# Managed Streaming for Kafka API (kafka)

| Name | Description | Path |
|---|---|---|
| `BatchAssociateScramSecret` | Associates one or more Scram Secrets with an Amazon MSK cluster. | [operations-1.md](operations-1.md#batchassociatescramsecret) |
| `BatchDisassociateScramSecret` | Disassociates one or more Scram Secrets from an Amazon MSK cluster. | [operations-1.md](operations-1.md#batchdisassociatescramsecret) |
| `CreateAssessment` | Creates a new assessment for the specified cluster. | [operations-1.md](operations-1.md#createassessment) |
| `CreateChannel` | Creates a Channel that streams records from an Amazon MSK Express cluster topic to Amazon S3 or Apache Iceberg. | [operations-1.md](operations-1.md#createchannel) |
| `CreateCluster` | Creates a new MSK cluster. | [operations-1.md](operations-1.md#createcluster) |
| `CreateClusterV2` | Creates a new MSK cluster. | [operations-1.md](operations-1.md#createclusterv2) |
| `CreateConfiguration` | Creates a new MSK configuration. | [operations-1.md](operations-1.md#createconfiguration) |
| `CreateReplicator` | Creates the replicator. | [operations-1.md](operations-1.md#createreplicator) |
| `CreateTopic` | Creates a topic in the specified MSK cluster. | [operations-1.md](operations-1.md#createtopic) |
| `CreateVpcConnection` | Creates a new MSK VPC connection. | [operations-1.md](operations-1.md#createvpcconnection) |
| `DeleteAssessment` | Deletes an assessment and its findings. | [operations-1.md](operations-1.md#deleteassessment) |
| `DeleteChannel` | Deletes the channel specified by channelArn from the cluster specified by clusterArn. | [operations-1.md](operations-1.md#deletechannel) |
| `DeleteCluster` | Deletes the MSK cluster specified by the Amazon Resource Name (ARN) in the request. | [operations-1.md](operations-1.md#deletecluster) |
| `DeleteClusterPolicy` | Deletes the MSK cluster policy specified by the Amazon Resource Name (ARN) in the request. | [operations-1.md](operations-1.md#deleteclusterpolicy) |
| `DeleteConfiguration` | Deletes an MSK Configuration. | [operations-1.md](operations-1.md#deleteconfiguration) |
| `DeleteReplicator` | Deletes a replicator. | [operations-1.md](operations-1.md#deletereplicator) |
| `DeleteTopic` | Deletes a topic in the specified MSK cluster. | [operations-1.md](operations-1.md#deletetopic) |
| `DeleteVpcConnection` | Deletes a MSK VPC connection. | [operations-1.md](operations-1.md#deletevpcconnection) |
| `DescribeAssessment` | Returns the status and summary of an assessment. | [operations-1.md](operations-1.md#describeassessment) |
| `DescribeChannel` | Returns the current configuration and state of a channel. | [operations-1.md](operations-1.md#describechannel) |
| `DescribeCluster` | Returns a description of the MSK cluster whose Amazon Resource Name (ARN) is specified in the request. | [operations-1.md](operations-1.md#describecluster) |
| `DescribeClusterOperation` | Returns a description of the cluster operation specified by the ARN. | [operations-1.md](operations-1.md#describeclusteroperation) |
| `DescribeClusterOperationV2` | Returns a description of the cluster operation specified by the ARN. | [operations-1.md](operations-1.md#describeclusteroperationv2) |
| `DescribeClusterV2` | Returns a description of the MSK cluster whose Amazon Resource Name (ARN) is specified in the request. | [operations-1.md](operations-1.md#describeclusterv2) |
| `DescribeConfiguration` | Returns a description of this MSK configuration. | [operations-1.md](operations-1.md#describeconfiguration) |
| `DescribeConfigurationRevision` | Returns a description of this revision of the configuration. | [operations-1.md](operations-1.md#describeconfigurationrevision) |
| `DescribeReplicator` | Describes a replicator. | [operations-1.md](operations-1.md#describereplicator) |
| `DescribeTopic` | Returns topic details of this topic on a MSK cluster. | [operations-1.md](operations-1.md#describetopic) |
| `DescribeTopicPartitions` | Returns partition details of this topic on a MSK cluster. | [operations-1.md](operations-1.md#describetopicpartitions) |
| `DescribeTopicReassignment` | Returns the status and progress of a topic reassignment operation. | [operations-1.md](operations-1.md#describetopicreassignment) |
| `DescribeVpcConnection` | Returns a description of this MSK VPC connection. | [operations-1.md](operations-1.md#describevpcconnection) |
| `GetBootstrapBrokers` | A list of brokers that a client application can use to bootstrap. | [operations-1.md](operations-1.md#getbootstrapbrokers) |
| `GetClusterPolicy` | Get the MSK cluster policy specified by the Amazon Resource Name (ARN) in the request. | [operations-1.md](operations-1.md#getclusterpolicy) |
| `GetCompatibleKafkaVersions` | Gets the Apache Kafka versions to which you can update the MSK cluster. | [operations-1.md](operations-1.md#getcompatiblekafkaversions) |
| `ListAssessmentFindings` | Returns the findings for a completed assessment. | [operations-1.md](operations-1.md#listassessmentfindings) |
| `ListAssessments` | Returns a list of assessments for the specified cluster. | [operations-1.md](operations-1.md#listassessments) |
| `ListChannels` | Returns the list of channels in a cluster. | [operations-1.md](operations-1.md#listchannels) |
| `ListClientVpcConnections` | Returns a list of all the VPC connections in this Region. | [operations-1.md](operations-1.md#listclientvpcconnections) |
| `ListClusterOperations` | Returns a list of all the operations that have been performed on the specified MSK cluster. | [operations-1.md](operations-1.md#listclusteroperations) |
| `ListClusterOperationsV2` | Returns a list of all the operations that have been performed on the specified MSK cluster. | [operations-1.md](operations-1.md#listclusteroperationsv2) |
| `ListClusters` | Returns a list of all the MSK clusters in the current Region. | [operations-1.md](operations-1.md#listclusters) |
| `ListClustersV2` | Returns a list of all the MSK clusters in the current Region. | [operations-1.md](operations-1.md#listclustersv2) |
| `ListConfigurationRevisions` | Returns a list of all the MSK configurations in this Region. | [operations-1.md](operations-1.md#listconfigurationrevisions) |
| `ListConfigurations` | Returns a list of all the MSK configurations in this Region. | [operations-1.md](operations-1.md#listconfigurations) |
| `ListKafkaVersions` | Returns a list of Apache Kafka versions. | [operations-1.md](operations-1.md#listkafkaversions) |
| `ListNodes` | Returns a list of the broker nodes in the cluster. | [operations-1.md](operations-1.md#listnodes) |
| `ListReplicators` | Lists the replicators. | [operations-1.md](operations-1.md#listreplicators) |
| `ListScramSecrets` | Returns a list of the Scram Secrets associated with an Amazon MSK cluster. | [operations-1.md](operations-1.md#listscramsecrets) |
| `ListTagsForResource` | Returns a list of the tags associated with the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTopicReassignments` | Lists topic reassignment operations for a cluster. | [operations-1.md](operations-1.md#listtopicreassignments) |
| `ListTopics` | List topics in a MSK cluster. | [operations-1.md](operations-1.md#listtopics) |
| `ListVpcConnections` | Returns a list of all the VPC connections in this Region. | [operations-1.md](operations-1.md#listvpcconnections) |
| `PutClusterPolicy` | Creates or updates the MSK cluster policy specified by the cluster Amazon Resource Name (ARN) in the request. | [operations-1.md](operations-1.md#putclusterpolicy) |
| `RebootBroker` | Reboots brokers. | [operations-1.md](operations-1.md#rebootbroker) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `kafka`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `kafka`. | [shapes-2.md](shapes-2.md) |
