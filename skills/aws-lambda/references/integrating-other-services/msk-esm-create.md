---
source: https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html
---

# Creating a Lambda event source mapping for an Amazon MSK event source

## Signature / Usage

To create an event source mapping, you can use the Lambda console, the [AWS Command Line Interface (CLI)](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), or an [AWS SDK](https://aws.amazon.com/getting-started/tools-sdks/).

> [!NOTE]
> When you create the event source mapping, Lambda creates a [hyperplane ENI](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html#configuration-vpc-enis) in the private subnet that contains your MSK cluster, allowing Lambda to establish a secure connection. This hyperplane ENI allows uses the subnet and security group configuration of your MSK cluster, not your Lambda Event Function.

The following console steps add an Amazon MSK cluster as a trigger for your Lambda Event Function. Under the hood, this creates an event source mapping resource.

**To add an Amazon MSK trigger to your Lambda Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Lambda Event Function you want to add an Amazon MSK trigger to.

1. Under **Function overview**, choose **Add trigger**.

1. Under **Trigger configuration**, choose **MSK**.

1. To specify your Kafka cluster details, do the following:

   1. For **MSK cluster**, select your cluster.

   1. For **Topic name**, enter the name of the Kafka topic to consume messages from.

   1. For **Consumer group ID**, enter the ID of a Kafka consumer group to join, if applicable. For more information, see [Customizable consumer group ID in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/kafka-consumer-group-id.html).

1. For **Cluster authentication**, make the necessary configurations. For more information about cluster authentication, see [Configuring Amazon MSK cluster authentication methods in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/msk-cluster-auth.html).
   - Toggle on **Use authentication** if you want Lambda to perform authentication with your MSK cluster when establishing a connection. Authentication is recommended.
   - If you use authentication, for **Authentication method**, choose the authentication method to use.
   - If you use authentication, for **Secrets Manager key**, choose the Secrets Manager key that contains the authentication credentials needed to access your cluster.

1. Under **Event poller configuration**, make the necessary configurations.
   - Choose **Activate trigger** to enable the trigger immediately after creation.
   - Choose whether you want to **Configure provisioned mode** for your event source mapping. For more information, see [Apache Kafka event poller scaling modes in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/kafka-scaling-modes.html).
     - If you configure provisioned mode, enter a value for **Minimum event pollers**, a value for **Maximum event pollers**, and an optional value for PollerGroupName to specify grouping of multiple ESMs within the same event source VPC.
   - For **Starting position**, choose how you want Lambda to start reading from your stream. For more information, see [Apache Kafka polling and stream starting positions in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/kafka-starting-positions.html).

1. Under **Batching**, make the necessary configurations. For more information about batching, see [Batching behavior](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-batching).

   1. For **Batch size**, enter the maximum number of messages to receive in a single batch.

   1. For **Batch window**, enter the maximum number of seconds that Lambda spends gathering records before invoking the function.

1. Under **Filtering**, make the necessary configurations. For more information about filtering, see [Filtering events from Amazon MSK and self-managed Apache Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-filtering.html).
   - For **Filter criteria**, add filter criteria definitions to determine whether or not to process an event.

1. Under **Failure handling**, make the necessary configurations. For more information about failure handling, see [Capturing discarded batches for Amazon MSK and self-managed Apache Kafka event sources](https://docs.aws.amazon.com/lambda/latest/dg/kafka-on-failure.html).
   - For **On-failure destination**, specify the ARN of your on-failure destination.

1. For **Tags**, enter the tags to associate with this event source mapping.

1. To create the trigger, choose **Add**.

You can also create the event source mapping using the AWS CLI with the [create-event-source-mapping](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/create-event-source-mapping.html) command. The following example creates an event source mapping to map the Lambda Event Function `my-msk-function` to the `AWSKafkaTopic` topic, starting from the `LATEST` message. This command also uses the [SourceAccessConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_SourceAccessConfiguration.html) object to instruct Lambda to use [SASL/SCRAM](https://docs.aws.amazon.com/lambda/latest/dg/msk-cluster-auth.html#msk-sasl-scram) authentication when connecting to the cluster.

Adapted (not in the official docs): added the missing line-continuation backslash after `--function-name my-kafka-function`, so that `--source-access-configurations` stays part of the same command.

```bash
aws lambda create-event-source-mapping \
  --event-source-arn arn:aws:kafka:us-east-1:111122223333:cluster/my-cluster/fc2f5bdf-fd1b-45ad-85dd-15b4a5a6247e-2 \
  --topics AWSKafkaTopic \
  --starting-position LATEST \
  --function-name my-kafka-function \
  --source-access-configurations '[{"Type": "SASL_SCRAM_512_AUTH","URI": "arn:aws:secretsmanager:us-east-1:111122223333:secret:my-secret"}]'
```

If the cluster uses [mTLS authentication](https://docs.aws.amazon.com/lambda/latest/dg/msk-cluster-auth.html#msk-mtls), include a [SourceAccessConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_SourceAccessConfiguration.html) object that specifies `CLIENT_CERTIFICATE_TLS_AUTH` and a Secrets Manager key ARN. This is shown in the following command:

Adapted (not in the official docs): added the missing line-continuation backslash after `--function-name my-kafka-function`, so that `--source-access-configurations` stays part of the same command.

```bash
aws lambda create-event-source-mapping \
  --event-source-arn arn:aws:kafka:us-east-1:111122223333:cluster/my-cluster/fc2f5bdf-fd1b-45ad-85dd-15b4a5a6247e-2 \
  --topics AWSKafkaTopic \
  --starting-position LATEST \
  --function-name my-kafka-function \
  --source-access-configurations '[{"Type": "CLIENT_CERTIFICATE_TLS_AUTH","URI": "arn:aws:secretsmanager:us-east-1:111122223333:secret:my-secret"}]'
```

When the cluster uses [IAM authentication](https://docs.aws.amazon.com/lambda/latest/dg/msk-cluster-auth.html#msk-iam-auth), you don't need a [SourceAccessConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_SourceAccessConfiguration.html) object. This is shown in the following command:

```bash
aws lambda create-event-source-mapping \
  --event-source-arn arn:aws:kafka:us-east-1:111122223333:cluster/my-cluster/fc2f5bdf-fd1b-45ad-85dd-15b4a5a6247e-2 \
  --topics AWSKafkaTopic \
  --starting-position LATEST \
  --function-name my-kafka-function
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/msk-esm-create.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source inconsistency: the source sentence that introduces the first AWS CLI example says the function is `my-msk-function`, while the commands on the same page use `--function-name my-kafka-function`; both are kept verbatim.
- Adapted from the official docs: in the SASL/SCRAM and mTLS AWS CLI examples, `--function-name my-kafka-function` has no trailing backslash in the source, so the following `--source-access-configurations` line would run as a separate command; a backslash was added.

## Related

- [integrating-other-services](./README.md)
