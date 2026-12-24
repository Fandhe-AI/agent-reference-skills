---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka.html
---

# Amazon Managed Streaming for Apache Kafka IAM actions, resources and condition keys (`kafka`)

## Signature / Usage

Use `kafka:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kafka` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/msk/latest/developerguide/security_iam_id-based-policy-examples-access-one-cluster.html (lines 13-28 of its Markdown twin https://docs.aws.amazon.com/msk/latest/developerguide/security_iam_id-based-policy-examples-access-one-cluster.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"UpdateCluster",
         "Effect":"Allow",
         "Action":[
            "kafka:Describe*",
            "kafka:Get*",
            "kafka:List*",
            "kafka:Update*"
         ],
         "Resource":"arn:aws:kafka:us-east-1:012345678012:cluster/purchaseQueriesCluster/abcdefab-1234-abcd-5678-cdef0123ab01-2"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kafka:BatchAssociateScramSecret` | Grants permission to associate one or more Scram Secrets with an Amazon MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:BatchDisassociateScramSecret` | Grants permission to disassociate one or more Scram Secrets from an Amazon MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:CreateAssessment` | Grants permission to create an assessment of an MSK cluster | Write | assessment\*, cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:CreateChannel` | Grants permission to create an MSK Data Channel for an MSK cluster | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:CreateCluster` | Grants permission to create an MSK cluster | Write | cluster\*, configuration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:CreateClusterV2` | Grants permission to create an MSK cluster | Write | cluster\*, configuration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:CreateConfiguration` | Grants permission to create an MSK configuration | Write | configuration\* | not listed |
| `kafka:CreateReplicator` | Grants permission to create a MSK replicator | Write | replicator\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:CreateTopic` | Grants permission to create a Kafka topic in an MSK cluster | Write | topic\* | not listed |
| `kafka:CreateVpcConnection` | Grants permission to create a MSK VPC connection | Write | cluster\*, vpc-connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:DeleteAssessment` | Grants permission to delete an assessment of an MSK cluster and its findings | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DeleteChannel` | Grants permission to delete an MSK Data Channel | Write | channel\*, cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DeleteCluster` | Grants permission to delete an MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DeleteClusterPolicy` | Grants permission to delete a cluster resource-based policy | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DeleteConfiguration` | Grants permission to delete the specified MSK configuration | Write | configuration\* | not listed |
| `kafka:DeleteReplicator` | Grants permission to delete a MSK replicator | Write | replicator\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DeleteTopic` | Grants permission to delete a Kafka topic from an MSK cluster | Write | topic\* | not listed |
| `kafka:DeleteVpcConnection` | Grants permission to delete a MSK VPC connection | Write | vpc-connection\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeAssessment` | Grants permission to describe an assessment of an MSK cluster | Read | assessment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeChannel` | Grants permission to describe an MSK Data Channel | Read | channel\*, cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeCluster` | Grants permission to describe an MSK cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeClusterOperation` | Grants permission to describe the cluster operation that is specified by the given ARN | Read | not listed | not listed |
| `kafka:DescribeClusterOperationV2` | Grants permission to describe the cluster operation that is specified by the given ARN | Read | not listed | not listed |
| `kafka:DescribeClusterV2` | Grants permission to describe an MSK cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeConfiguration` | Grants permission to describe an MSK configuration | Read | configuration\* | not listed |
| `kafka:DescribeConfigurationRevision` | Grants permission to describe an MSK configuration revision | Read | configuration\* | not listed |
| `kafka:DescribeReplicator` | Grants permission to describe a MSK replicator | Read | replicator\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeTopic` | Grants permission to return metadata details about a specific Kafka topic | Read | topic\* | not listed |
| `kafka:DescribeTopicPartitions` | Grants permission to list all partitions of a specific topic | Read | topic\* | not listed |
| `kafka:DescribeTopicReassignment` | Grants permission to describe a topic reassignment in an Amazon MSK cluster | Read | cluster\*, topic-reassignment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:DescribeVpcConnection` | Grants permission to describe a MSK VPC connection | Read | vpc-connection\* | `aws:ResourceTag/${TagKey}` |
| `kafka:GetBootstrapBrokers` | Grants permission to get connection details for the brokers in an MSK cluster | Read | not listed | not listed |
| `kafka:GetClusterPolicy` | Grants permission to describe a cluster resource-based policy | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:GetCompatibleKafkaVersions` | Grants permission to get a list of the Apache Kafka versions to which you can update an MSK cluster | List | not listed | not listed |
| `kafka:ListAssessmentFindings` | Grants permission to list the findings of an assessment of an MSK cluster | List | assessment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListAssessments` | Grants permission to list the assessments of an MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListChannels` | Grants permission to list all MSK Data Channels for a specified MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListClientVpcConnections` | Grants permission to list all MSK VPC connections created for a cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListClusterOperations` | Grants permission to return a list of all the operations that have been performed on the specified MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListClusterOperationsV2` | Grants permission to return a list of all the operations that have been performed on the specified MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListClusters` | Grants permission to list all MSK clusters in this account | List | not listed | not listed |
| `kafka:ListClustersV2` | Grants permission to list all MSK clusters in this account | List | not listed | not listed |
| `kafka:ListConfigurationRevisions` | Grants permission to list all revisions for an MSK configuration in this account | List | configuration\* | not listed |
| `kafka:ListConfigurations` | Grants permission to list all MSK configurations in this account | List | not listed | not listed |
| `kafka:ListKafkaVersions` | Grants permission to list all Apache Kafka versions supported by Amazon MSK | List | not listed | not listed |
| `kafka:ListNodes` | Grants permission to list brokers in an MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListReplicators` | Grants permission to list all MSK replicators in this account | List | not listed | not listed |
| `kafka:ListScramSecrets` | Grants permission to list the Scram Secrets associated with an Amazon MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListTagsForResource` | Grants permission to list tags of an MSK resource | Read | assessment, cluster | `aws:ResourceTag/${TagKey}` |
| `kafka:ListTopicReassignments` | Grants permission to list the topic reassignments of an Amazon MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListTopics` | Grants permission to list all Kafka topics for a specified MSK cluster | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:ListVpcConnections` | Grants permission to list all MSK VPC connections that this account uses | List | not listed | not listed |
| `kafka:PutClusterPolicy` | Grants permission to create or update the resource-based policy for a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:RebootBroker` | Grants permission to reboot broker | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:RejectClientVpcConnection` | Grants permission to reject a MSK VPC connection | Write | cluster\*, vpc-connection\* | `aws:ResourceTag/${TagKey}` |
| `kafka:StartTopicReassignment` | Grants permission to start a topic reassignment that moves topic partitions between broker types in an Amazon MSK cluster | Write | cluster\*, topic-reassignment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:StopTopicReassignment` | Grants permission to stop a topic reassignment in an Amazon MSK cluster | Write | cluster\*, topic-reassignment\* | `aws:ResourceTag/${TagKey}` |
| `kafka:TagResource` | Grants permission to tag an MSK resource | Tagging, Write | assessment, cluster, vpc-connection | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:UntagResource` | Grants permission to remove tags from an MSK resource | Tagging, Write | assessment, cluster, vpc-connection | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafka:UpdateBrokerCount` | Grants permission to update the number of brokers of the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateBrokerStorage` | Grants permission to update the storage size of the brokers of the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateBrokerType` | Grants permission to update the broker type of an Amazon MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateChannel` | Grants permission to update the configuration of an MSK Data Channel | Write | channel\*, cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateClusterConfiguration` | Grants permission to update the configuration of the MSK cluster | Write | cluster\*, configuration\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateClusterKafkaVersion` | Grants permission to update the MSK cluster to the specified Apache Kafka version | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateConfiguration` | Grants permission to create a new revision of the MSK configuration | Write | configuration\* | not listed |
| `kafka:UpdateConnectivity` | Grants permission to update the connectivity settings for the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `kafka:publicAccessEnabled` |
| `kafka:UpdateMonitoring` | Grants permission to update the monitoring settings for the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateRebalancing` | Grants permission to update the intelligent rebalancing status of the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateReplicationInfo` | Grants permission to update the replication info of the MSK replicator | Write | replicator\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateSecurity` | Grants permission to update the security settings for the MSK cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateStorage` | Grants permission to update the EBS storage (size or provisioned throughput) associated with MSK brokers or set cluster storage mode to TIERED | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka:UpdateTopic` | Grants permission to update the configuration of a Kafka topic in an MSK cluster | Write | topic\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `assessment` | `arn:${Partition}:kafka:${Region}:${Account}:assessment/${ClusterUuid}/${Uuid}` | `aws:ResourceTag/${TagKey}` |
| `channel` | `arn:${Partition}:kafka:${Region}:${Account}:channel/${ClusterName}/${ClusterUuid}/${ChannelName}/${Uuid}` | `aws:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:kafka:${Region}:${Account}:cluster/${ClusterName}/${Uuid}` | `aws:ResourceTag/${TagKey}` |
| `configuration` | `arn:${Partition}:kafka:${Region}:${Account}:configuration/${ConfigurationName}/${Uuid}` | not listed |
| `group` | `arn:${Partition}:kafka:${Region}:${Account}:group/${ClusterName}/${ClusterUuid}/${GroupName}` | not listed |
| `replicator` | `arn:${Partition}:kafka:${Region}:${Account}:replicator/${ReplicatorName}/${Uuid}` | `aws:ResourceTag/${TagKey}` |
| `topic` | `arn:${Partition}:kafka:${Region}:${Account}:topic/${ClusterName}/${ClusterUuid}/${TopicName}` | not listed |
| `topic-reassignment` | `arn:${Partition}:kafka:${Region}:${Account}:topic-reassignment/${ClusterName}/${ClusterUuid}/${Uuid}` | not listed |
| `transactional-id` | `arn:${Partition}:kafka:${Region}:${Account}:transactional-id/${ClusterName}/${ClusterUuid}/${TransactionalId}` | not listed |
| `vpc-connection` | `arn:${Partition}:kafka:${Region}:${VpcOwnerAccount}:vpc-connection/${ClusterOwnerAccount}/${ClusterName}/${Uuid}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `kafka:publicAccessEnabled` | Filters access by the presence of public access enabled in the request | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchAssociateScramSecret` | not listed | `kafka:BatchAssociateScramSecret` |
| `BatchDisassociateScramSecret` | not listed | `kafka:BatchDisassociateScramSecret` |
| `CreateAssessment` | not listed | `kafka:CreateAssessment`, `kafka:TagResource` |
| `CreateChannel` | not listed | `kafka:CreateChannel`, `kafka:TagResource`, `iam:PassRole` |
| `CreateCluster` | not listed | `kafka:CreateCluster`, `kafka:TagResource` |
| `CreateClusterV2` | not listed | `kafka:CreateClusterV2`, `kafka:TagResource` |
| `CreateConfiguration` | not listed | `kafka:CreateConfiguration` |
| `CreateReplicator` | not listed | `kafka:CreateReplicator`, `kafka:DescribeClusterV2`, `kafka:GetBootstrapBrokers`, `kafka:TagResource`, `iam:PassRole` |
| `CreateTopic` | not listed | `kafka-cluster:Connect`, `kafka-cluster:CreateTopic` |
| `CreateVpcConnection` | not listed | `kafka:CreateVpcConnection`, `kafka:TagResource` |
| `DeleteAssessment` | not listed | `kafka:DeleteAssessment` |
| `DeleteChannel` | not listed | `kafka:DeleteChannel` |
| `DeleteCluster` | not listed | `kafka:DeleteCluster` |
| `DeleteClusterPolicy` | not listed | `kafka:DeleteClusterPolicy` |
| `DeleteConfiguration` | not listed | `kafka:DeleteConfiguration` |
| `DeleteReplicator` | not listed | `kafka:DeleteReplicator` |
| `DeleteTopic` | not listed | `kafka-cluster:Connect`, `kafka-cluster:DeleteTopic`, `kafka-cluster:DescribeTopic` |
| `DeleteVpcConnection` | not listed | `kafka:DeleteVpcConnection` |
| `DescribeAssessment` | not listed | `kafka:DescribeAssessment` |
| `DescribeChannel` | not listed | `kafka:DescribeChannel` |
| `DescribeCluster` | not listed | `kafka:DescribeCluster` |
| `DescribeClusterOperation` | not listed | `kafka:DescribeClusterOperation` |
| `DescribeClusterOperationV2` | not listed | `kafka:DescribeClusterOperationV2` |
| `DescribeClusterV2` | not listed | `kafka:DescribeClusterV2` |
| `DescribeConfiguration` | not listed | `kafka:DescribeConfiguration` |
| `DescribeConfigurationRevision` | not listed | `kafka:DescribeConfigurationRevision` |
| `DescribeReplicator` | not listed | `kafka:DescribeReplicator`, `kafka:ListTagsForResource` |
| `DescribeTopic` | not listed | `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`, `kafka-cluster:DescribeTopicDynamicConfiguration` |
| `DescribeTopicPartitions` | not listed | `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic`, `kafka-cluster:DescribeTopicDynamicConfiguration` |
| `DescribeTopicReassignment` | not listed | `kafka:DescribeTopicReassignment` |
| `DescribeVpcConnection` | not listed | `kafka:DescribeVpcConnection` |
| `GetBootstrapBrokers` | not listed | `kafka:GetBootstrapBrokers` |
| `GetClusterPolicy` | not listed | `kafka:GetClusterPolicy` |
| `GetCompatibleKafkaVersions` | not listed | `kafka:GetCompatibleKafkaVersions` |
| `ListAssessmentFindings` | not listed | `kafka:ListAssessmentFindings` |
| `ListAssessments` | not listed | `kafka:ListAssessments` |
| `ListChannels` | not listed | `kafka:ListChannels` |
| `ListClientVpcConnections` | not listed | `kafka:ListClientVpcConnections` |
| `ListClusterOperations` | not listed | `kafka:ListClusterOperations` |
| `ListClusterOperationsV2` | not listed | `kafka:ListClusterOperationsV2` |
| `ListClusters` | not listed | `kafka:ListClusters` |
| `ListClustersV2` | not listed | `kafka:ListClustersV2` |
| `ListConfigurationRevisions` | not listed | `kafka:ListConfigurationRevisions` |
| `ListConfigurations` | not listed | `kafka:ListConfigurations` |
| `ListKafkaVersions` | not listed | `kafka:ListKafkaVersions` |
| `ListNodes` | not listed | `kafka:ListNodes` |
| `ListReplicators` | not listed | `kafka:ListReplicators` |
| `ListScramSecrets` | not listed | `kafka:ListScramSecrets` |
| `ListTagsForResource` | not listed | `kafka:ListTagsForResource` |
| `ListTopicReassignments` | not listed | `kafka:ListTopicReassignments` |
| `ListTopics` | not listed | `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic` |
| `ListVpcConnections` | not listed | `kafka:ListVpcConnections` |
| `PutClusterPolicy` | not listed | `kafka:PutClusterPolicy` |
| `RebootBroker` | not listed | `kafka:RebootBroker` |
| `RejectClientVpcConnection` | not listed | `kafka:RejectClientVpcConnection` |
| `StartTopicReassignment` | not listed | `kafka:StartTopicReassignment` |
| `StopTopicReassignment` | not listed | `kafka:StopTopicReassignment` |
| `TagResource` | not listed | `kafka:TagResource` |
| `UntagResource` | not listed | `kafka:UntagResource` |
| `UpdateBrokerCount` | not listed | `kafka:UpdateBrokerCount` |
| `UpdateBrokerStorage` | not listed | `kafka:UpdateBrokerStorage` |
| `UpdateBrokerType` | not listed | `kafka:UpdateBrokerType` |
| `UpdateChannel` | not listed | `kafka:UpdateChannel` |
| `UpdateClusterConfiguration` | not listed | `kafka:UpdateClusterConfiguration` |
| `UpdateClusterKafkaVersion` | not listed | `kafka:UpdateClusterKafkaVersion` |
| `UpdateConfiguration` | not listed | `kafka:UpdateConfiguration` |
| `UpdateConnectivity` | not listed | `kafka:UpdateConnectivity` |
| `UpdateMonitoring` | not listed | `kafka:UpdateMonitoring` |
| `UpdateRebalancing` | not listed | `kafka:UpdateRebalancing` |
| `UpdateReplicationInfo` | not listed | `kafka:UpdateReplicationInfo` |
| `UpdateSecurity` | not listed | `kafka:UpdateSecurity` |
| `UpdateStorage` | not listed | `kafka:UpdateStorage` |
| `UpdateTopic` | not listed | `kafka-cluster:AlterTopic`, `kafka-cluster:AlterTopicDynamicConfiguration`, `kafka-cluster:Connect`, `kafka-cluster:DescribeTopic` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/msk/latest/developerguide/security_iam_id-based-policy-examples-access-one-cluster.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/msk/latest/developerguide/security_iam_id-based-policy-examples-access-one-cluster.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
