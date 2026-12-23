---
source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure-destination.html
---

# Using a Kafka topic as an on-failure destination

## Signature / Usage

You can configure a Kafka topic as an on-failure destination for your Kafka event source mappings. When Lambda can't process records after exhausting retry attempts or when records exceed the maximum age, Lambda sends the failed records to the specified Kafka topic for later processing. When you configure both [infinite retries](https://docs.aws.amazon.com/lambda/latest/dg/kafka-retry-configurations.html) and an on-failure destination, Lambda automatically applies a maximum of 10 retry attempts.

### How a Kafka on-failure destination works

When you configure a Kafka topic as an on-failure destination, Lambda acts as a Kafka producer and writes failed records to the destination topic. This creates a dead letter topic (DLT) pattern within your Kafka infrastructure.
- **Same cluster requirement** – The destination topic must exist in the same Kafka cluster as your source topics.
- **Actual record content** – Kafka destinations receive the actual failed records along with failure metadata.
- **Recursion prevention** – Lambda prevents infinite loops by blocking configurations where the source and destination topics are the same.

### Authentication for a Kafka destination

A Kafka on-failure destination has no authentication settings of its own. The destination topic is in the same cluster as your source topics, so Lambda writes failed records with the authentication that you already configured in the `SourceAccessConfigurations` parameter of the event source mapping.

This applies to every authentication method that Lambda supports for Kafka, including OAuth 2.0 (`OAUTHBEARER_AUTH`), IAM (`IAM_AUTH`), and IAM with SASL/OAUTHBEARER (`IAM_OAUTHBEARER_AUTH`). If you authenticate with OAuth 2.0, Lambda uses the same identity provider and the same secret to get a token for producing to the destination topic. Configure the authentication once, in the source access configuration. For more information, see [Configuring cluster authentication methods in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/kafka-cluster-auth.html) for self-managed Kafka and [Configuring Amazon MSK cluster authentication methods in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/msk-cluster-auth.html) for Amazon MSK.

Make sure that the identity you authenticate with can write to the destination topic, not only read from your source topics. For IAM authentication, that means `kafka-cluster:WriteData` on the destination topic. For other methods, that means the equivalent write permission in your cluster's authorization rules.

### Configuring a Kafka on-failure destination

You can configure a Kafka topic as an on-failure destination when creating or updating a Kafka event source mapping.

#### Configuring a Kafka destination (console)

**To configure a Kafka topic as an on-failure destination (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose your function name.

1. Do one of the following:
   - To add a new Kafka trigger, under **Function overview**, choose **Add trigger**.
   - To modify an existing Kafka trigger, choose the trigger and then choose **Edit**.

1. Under **Additional settings**, for **On-failure destination**, choose **Kafka topic**.

1. For **Topic name**, enter the name of the Kafka topic where you want to send failed records.

1. Choose **Add** or **Save**.

#### Configuring a Kafka destination (AWS CLI)

Use the `kafka://` prefix to specify a Kafka topic as an on-failure destination.

##### Creating an event source mapping with Kafka destination

The following example creates a Amazon MSK event source mapping with a Kafka topic as the on-failure destination:

```
aws lambda create-event-source-mapping \
  --function-name my-kafka-function \
  --topics AWSKafkaTopic \
  --event-source-arn arn:aws:kafka:us-east-1:123456789012:cluster/my-cluster/abc123 \
  --starting-position LATEST \
  --provisioned-poller-config MinimumPollers=1,MaximumPollers=3 \
  --destination-config '{"OnFailure":{"Destination":"kafka://failed-records-topic"}}'
```

For self-managed Kafka, use the same syntax:

```
aws lambda create-event-source-mapping \
  --function-name my-kafka-function \
  --topics AWSKafkaTopic \
  --self-managed-event-source '{"Endpoints":{"KAFKA_BOOTSTRAP_SERVERS":["abc.xyz.com:9092"]}}' \
  --starting-position LATEST \
  --provisioned-poller-config MinimumPollers=1,MaximumPollers=3 \
  --destination-config '{"OnFailure":{"Destination":"kafka://failed-records-topic"}}'
```

##### Updating a Kafka destination

Use the `update-event-source-mapping` command to add or modify a Kafka destination:

```
aws lambda update-event-source-mapping \
  --uuid 12345678-1234-1234-1234-123456789012 \
  --destination-config '{"OnFailure":{"Destination":"kafka://failed-records-topic"}}'
```

### Record format for a Kafka destination

When Lambda sends failed records to a Kafka topic, each message contains both metadata about the failure and the actual record content.

#### Failure metadata

The metadata includes information about why the record failed and details about the original batch:

```json
{
  "requestContext": {
    "requestId": "e4b46cbf-b738-xmpl-8880-a18cdf61200e",
    "functionArn": "arn:aws:lambda:us-east-1:123456789012:function:my-function:$LATEST",
    "condition": "RetriesExhausted",
    "approximateInvokeCount": 3
  },
  "responseContext": {
    "statusCode": 200,
    "executedVersion": "$LATEST",
    "functionError": "Unhandled"
  },
  "version": "1.0",
  "timestamp": "2019-11-14T18:16:05.568Z",
  "KafkaBatchInfo": {
    "batchSize": 1,
    "eventSourceArn": "arn:aws:kafka:us-east-1:123456789012:cluster/my-cluster/abc123",
    "bootstrapServers": "b-1.mycluster.abc123.kafka.us-east-1.amazonaws.com:9098",
    "payloadSize": 1162,
    "recordInfo": {
      "offset": "49601189658422359378836298521827638475320189012309704722",
      "timestamp": "2019-11-14T18:16:04.835Z"
    }
  },
  "payload": {
    "bootstrapServers": "b-1.mycluster.abc123.kafka.us-east-1.amazonaws.com:9098",
    "eventSource": "aws:kafka",
    "eventSourceArn": "arn:aws:kafka:us-east-1:123456789012:cluster/my-cluster/abc123",
    "records": {
      "my-topic-0": [
        {
          "headers": [],
          "key": "dGVzdC1rZXk=",
          "offset": 100,
          "partition": 0,
          "timestamp": 1749116692330,
          "timestampType": "CREATE_TIME",
          "topic": "my-topic",
          "value": "dGVzdC12YWx1ZQ=="
        }
      ]
    }
  }
}
```

#### Partition key behavior

Lambda uses the same partition key from the original record when producing to the destination topic. If the original record had no key, Lambda uses Kafka's default round-robin partitioning across all available partitions in the destination topic.

### Requirements and limitations
- **Provisioned mode required** – A Kafka on-failure destination is only available for event source mappings with provisioned mode enabled.
- **Same cluster only** – The destination topic must exist in the same Kafka cluster as your source topics.
- **Topic permissions** – Your event source mapping must have write permissions to the destination topic. Example:

  Corrected (not in the official docs): `kafka:GetBootstrapBrokers` is in its own statement with `"Resource": "*"` (see Notes).

  ```json
  {
      "Version": "2012-10-17",
      "Statement": [
          {
              "Sid": "ClusterPermissions",
              "Effect": "Allow",
              "Action": [
                  "kafka-cluster:Connect",
                  "kafka-cluster:DescribeCluster",
                  "kafka-cluster:DescribeTopic",
                  "kafka-cluster:WriteData",
                  "kafka-cluster:ReadData"
              ],
              "Resource": [
                  "arn:aws:kafka:*:*:cluster/*"
              ]
          },
          {
              "Sid": "TopicPermissions",
              "Effect": "Allow",
              "Action": [
                  "kafka-cluster:DescribeTopic",
                  "kafka-cluster:WriteData",
                  "kafka-cluster:ReadData"
              ],
              "Resource": [
                  "arn:aws:kafka:*:*:topic/*/*"
              ]
          },
          {
              "Effect": "Allow",
              "Action": [
                  "kafka:DescribeCluster"
              ],
              "Resource": "arn:aws:kafka:*:*:cluster/*"
          },
          {
              "Effect": "Allow",
              "Action": [
                  "kafka:GetBootstrapBrokers"
              ],
              "Resource": "*"
          },
          {
              "Effect": "Allow",
              "Action": [
                  "ec2:CreateNetworkInterface",
                  "ec2:DescribeNetworkInterfaces",
                  "ec2:DeleteNetworkInterface",
                  "ec2:DescribeSubnets",
                  "ec2:DescribeSecurityGroups"
              ],
              "Resource": "*"
          }
      ]
  }
  ```
- **No recursion** – The destination topic name cannot be the same as any of your source topic names.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure-destination.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure-destination.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the example policy listed `kafka:Produce`, which is not an IAM action of Amazon MSK; it was removed. Write access to the destination topic is granted by `kafka-cluster:WriteData` on the topic ARN (`TopicPermissions` statement), as documented in the Amazon MSK IAM access control actions.
- Intentionally broad: the example policies use wildcard Kafka ARNs (`arn:aws:kafka:*:*:cluster/*`, `arn:aws:kafka:*:*:topic/*/*`) and `"Resource": "*"` for the Amazon EC2 network-interface actions, as in the source; replace the wildcards with the ARNs of your own cluster and topic wherever the action supports resource-level permissions.
- Corrected from the official docs: in the example policy, `kafka:GetBootstrapBrokers` is moved into its own statement with `"Resource": "*"`. The Service Authorization Reference lists no resource type for it (https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafka.html, retrieved 2026-12-23), and an action with an empty resource types column must be given all resources (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-23).

## Related

- [integrating-other-services](./README.md)
- [kafka-on-failure](./kafka-on-failure.md)
- [kafka-retry-configurations](./kafka-retry-configurations.md)
- [with-kafka-esm](./with-kafka-esm.md)
