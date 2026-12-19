---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka-cluster.html
---

# Apache Kafka APIs for Amazon MSK clusters IAM actions, resources and condition keys (`kafka-cluster`)

## Signature / Usage

Use `kafka-cluster:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kafka-cluster` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kafka-cluster:AlterCluster` | Grants permission to alter various aspects of the cluster, equivalent to Apache Kafka's ALTER CLUSTER ACL | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka-cluster:AlterClusterDynamicConfiguration` | Grants permission to alter the dynamic configuration of a cluster, equivalent to Apache Kafka's ALTER\_CONFIGS CLUSTER ACL | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka-cluster:AlterGroup` | Grants permission to join groups on a cluster, equivalent to Apache Kafka's READ GROUP ACL | Write | group\* | not listed |
| `kafka-cluster:AlterTopic` | Grants permission to alter topics on a cluster, equivalent to Apache Kafka's ALTER TOPIC ACL | Write | topic\* | not listed |
| `kafka-cluster:AlterTopicDynamicConfiguration` | Grants permission to alter the dynamic configuration of topics on a cluster, equivalent to Apache Kafka's ALTER\_CONFIGS TOPIC ACL | Write | topic\* | not listed |
| `kafka-cluster:AlterTransactionalId` | Grants permission to alter transactional IDs on a cluster, equivalent to Apache Kafka's WRITE TRANSACTIONAL\_ID ACL | Write | transactional-id\* | not listed |
| `kafka-cluster:Connect` | Grants permission to connect and authenticate to the cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka-cluster:CreateTopic` | Grants permission to create topics on a cluster, equivalent to Apache Kafka's CREATE CLUSTER/TOPIC ACL | Write | topic\* | not listed |
| `kafka-cluster:DeleteGroup` | Grants permission to delete groups on a cluster, equivalent to Apache Kafka's DELETE GROUP ACL | Write | group\* | not listed |
| `kafka-cluster:DeleteTopic` | Grants permission to delete topics on a cluster, equivalent to Apache Kafka's DELETE TOPIC ACL | Write | topic\* | not listed |
| `kafka-cluster:DescribeCluster` | Grants permission to describe various aspects of the cluster, equivalent to Apache Kafka's DESCRIBE CLUSTER ACL | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka-cluster:DescribeClusterDynamicConfiguration` | Grants permission to describe the dynamic configuration of a cluster, equivalent to Apache Kafka's DESCRIBE\_CONFIGS CLUSTER ACL | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `kafka-cluster:DescribeGroup` | Grants permission to describe groups on a cluster, equivalent to Apache Kafka's DESCRIBE GROUP ACL | List | group\* | not listed |
| `kafka-cluster:DescribeTopic` | Grants permission to describe topics on a cluster, equivalent to Apache Kafka's DESCRIBE TOPIC ACL | List | topic\* | not listed |
| `kafka-cluster:DescribeTopicDynamicConfiguration` | Grants permission to describe the dynamic configuration of topics on a cluster, equivalent to Apache Kafka's DESCRIBE\_CONFIGS TOPIC ACL | List | topic\* | not listed |
| `kafka-cluster:DescribeTransactionalId` | Grants permission to describe transactional IDs on a cluster, equivalent to Apache Kafka's DESCRIBE TRANSACTIONAL\_ID ACL | List | transactional-id\* | not listed |
| `kafka-cluster:ReadData` | Grants permission to read data from topics on a cluster, equivalent to Apache Kafka's READ TOPIC ACL | Read | topic\* | not listed |
| `kafka-cluster:WriteData` | Grants permission to write data to topics on a cluster, equivalent to Apache Kafka's WRITE TOPIC ACL | Write | topic\* | not listed |
| `kafka-cluster:WriteDataIdempotently` | Grants permission to write data idempotently on a cluster, equivalent to Apache Kafka's IDEMPOTENT\_WRITE CLUSTER ACL | Write | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:kafka:${Region}:${Account}:cluster/${ClusterName}/${ClusterUuid}` | `aws:ResourceTag/${TagKey}` |
| `group` | `arn:${Partition}:kafka:${Region}:${Account}:group/${ClusterName}/${ClusterUuid}/${GroupName}` | not listed |
| `topic` | `arn:${Partition}:kafka:${Region}:${Account}:topic/${ClusterName}/${ClusterUuid}/${TopicName}` | not listed |
| `transactional-id` | `arn:${Partition}:kafka:${Region}:${Account}:transactional-id/${ClusterName}/${ClusterUuid}/${TransactionalId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource. The resource tag context key will only apply to the cluster resource, not topics, groups and transactional IDs | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka-cluster.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `kafka-cluster:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
