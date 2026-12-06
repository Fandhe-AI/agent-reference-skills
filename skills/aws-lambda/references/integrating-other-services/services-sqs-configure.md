---
source: https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html
---

# Creating and configuring an Amazon SQS event source mapping

## Signature / Usage

To process Amazon SQS messages with Lambda, configure your queue with the appropriate settings, then create a Lambda event source mapping.

### Configuring a queue to use with Lambda

If you don't already have an existing Amazon SQS queue, [create one](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-create-queue.html) to serve as an event source for your Lambda Event Function. The Lambda Event Function and the Amazon SQS queue must be in the same AWS Region, although they can be in [different AWS accounts](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-cross-account-example.html).

To allow your function time to process each batch of records, set the source queue's [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) to at least six times the [configuration timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) on your function. The extra time allows Lambda to retry if your function is throttled while processing a previous batch.

> [!NOTE]
> Your function's timeout must be less than or equal to the queue's visibility timeout. Lambda validates this requirement when you create or update an event source mapping and returns an error if the function timeout exceeds the queue's visibility timeout. Lambda doesn't check this requirement when you change the function timeout. If you increase the function timeout above the queue's visibility timeout, messages can become visible again while your function is still processing them, and your function might process them more than once. Increase the queue's visibility timeout before you increase the function timeout.

By default, if Lambda encounters an error at any point while processing a batch, all messages in that batch return to the queue. After the [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html), the messages become visible to Lambda again. You can configure your event source mapping to use [partial batch responses](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html#services-sqs-batchfailurereporting) to return only the failed messages back to the queue.

In addition, if your function fails to process a message multiple times, Amazon SQS can send it to a [dead-letter queue](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html). We recommend setting the `maxReceiveCount` on your source queue's [redrive policy](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html#policies-for-dead-letter-queues) to at least 5. This gives Lambda a few chances to retry before sending failed messages directly to the dead-letter queue.

### Setting up Lambda execution role permissions

The [AWSLambdaSQSQueueExecutionRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaSQSQueueExecutionRole.html) AWS managed policy includes the permissions that Lambda needs to read from your Amazon SQS queue. You can add this managed policy to your function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

Optionally, if you're using an encrypted queue, you also need to add the following permission to your execution role:
- [kms:Decrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html)

### Creating an SQS event source mapping

Create an event source mapping to tell Lambda to send items from your queue to a Lambda Event Function. You can create multiple event source mappings to process items from multiple queues with a single function. When Lambda invokes the target function, the event can contain multiple items, up to a configurable maximum *batch size*.

To configure your function to read from Amazon SQS, attach the [AWSLambdaSQSQueueExecutionRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaSQSQueueExecutionRole.html) AWS managed policy to your execution role. Then, create an **SQS** event source mapping from the console using the following steps.

**To add permissions and create a trigger**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose the **Configuration** tab, and then choose **Permissions**.

1. Under **Role name**, choose the link to your execution role. This link opens the role in the IAM console.  

1. Choose **Add permissions**, and then choose **Attach policies**.  

1. In the search field, enter `AWSLambdaSQSQueueExecutionRole`. Add this policy to your execution role. This is an AWS managed policy that contains the permissions your function needs to read from an Amazon SQS queue. For more information about this policy, see [AWSLambdaSQSQueueExecutionRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaSQSQueueExecutionRole.html) in the *AWS Managed Policy Reference*.

1. Go back to your function in the Lambda console. Under **Function overview**, choose **Add trigger**.  

1. Choose a trigger type.

1. Configure the required options, and then choose **Add**.

Lambda supports the following configuration options for Amazon SQS event sources:

**SQS queue**  
The Amazon SQS queue to read records from. The Lambda Event Function and the Amazon SQS queue must be in the same AWS Region, although they can be in [different AWS accounts](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-cross-account-example.html).

**Enable trigger**  
The status of the event source mapping. **Enable trigger** is selected by default.

**Batch size**  
The maximum number of records to send to the function in each batch. For a standard queue, this can be up to 10,000 records. For a FIFO queue, the maximum is 10, or 10,000 if the event source mapping uses [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#sqs-provisioned-mode). For a batch size over 10, you must also set the batch window (`MaximumBatchingWindowInSeconds`) to at least 1 second.  
Configure your [function timeout](https://serverlessland.com/content/service/lambda/guides/aws-lambda-operator-guide/configurations#timeouts) to allow enough time to process an entire batch of items. If items take a long time to process, choose a smaller batch size. A large batch size can improve efficiency for workloads that are very fast or have a lot of overhead. If you configure [reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) on your function, set a minimum of five concurrent executions to reduce the chance of throttling errors when Lambda invokes your function.  
Lambda passes all of the records in the batch to the function in a single call, as long as the total size of the events doesn't exceed the [invocation payload size quota](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) for synchronous invocation (6 MB). Both Lambda and Amazon SQS generate metadata for each record. This additional metadata is counted towards the total payload size and can cause the total number of records sent in a batch to be lower than your configured batch size. The metadata fields that Amazon SQS sends can be variable in length. For more information about the Amazon SQS metadata fields, see the [ReceiveMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html) API operation documentation in the *Amazon Simple Queue Service API Reference*.

**Batch window**  
The maximum amount of time to gather records before invoking the function, in seconds. You can set a batch window from 0 to 300 seconds. For a FIFO queue, you can set a batch window only if the event source mapping uses provisioned mode.  
If you're using a batch window greater than 0 seconds, you must account for the increased processing time in your queue's [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html). We recommend setting your queue's visibility timeout to six times your [Event Function timeout](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html), plus the value of `MaximumBatchingWindowInSeconds`. This allows time for your Lambda Event Function to process each batch of events and to retry in the event of a throttling error.  
When messages become available, Lambda starts processing messages in batches. Lambda starts processing five batches at a time with five concurrent invocations of your function. If messages are still available, Lambda adds up to 300 concurrent invokes of your function a minute, up to a maximum of 1,250 concurrent invokes.  
When using provisioned mode, each event poller can handle up to 1 MB/s of throughput, up to 10 concurrent invokes, or up to 10 Amazon SQS polling API calls per second. Lambda scales the number of event pollers between your configured minimum and maximum, quickly adding up to 1,000 concurrent invokes per minute to provide low-latency processing of your Amazon SQS events. You control scaling and concurrency through these minimum and maximum event poller settings. To learn more about Event Function scaling and concurrency, see [Understanding Lambda Event Function scaling](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html).  
To process more messages, you can optimize your Lambda Event Function for higher throughput. For more information, see [Understanding how AWS Lambda scales with Amazon SQS standard queues](https://aws.amazon.com/blogs/compute/understanding-how-aws-lambda-scales-when-subscribed-to-amazon-sqs-queues/#:~:text=If there are more messages,messages from the SQS queue.).

**Filter criteria**  
Add filter criteria to control which events Lambda sends to your function for processing. For more information, see [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).

**Maximum concurrency**  
The maximum number of concurrent functions that the event source can invoke. Cannot be used with Provisioned Mode enabled. For more information, see [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html#events-sqs-max-concurrency).

**Provisioned Mode**  
When enabled, allocates dedicated polling resources for your event source mapping. You can configure the minimum (2-200) and maximum (2-10,000) number of event pollers. Each event poller can handle up to 1 MB/sec of throughput, up to 10 concurrent invokes, or up to 10 Amazon SQS polling API calls per second.  
Note: You cannot use Provisioned Mode and Maximum concurrency together. When Provisioned Mode is enabled, use the maximum pollers setting to control concurrency.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-example.html

```
aws lambda create-event-source-mapping --function-name ProcessSQSRecord  --batch-size 10 \
--event-source-arn arn:aws:sqs:{{us-east-1:111122223333:my-queue}}
```

## Options / Props

### Lambda parameters for Amazon SQS event source mappings

All Lambda event source types share the same [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) and [UpdateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateEventSourceMapping.html) API operations. However, only some of the parameters apply to Amazon SQS.

| Parameter | Required | Default | Notes |
| --- | --- | --- | --- |
| BatchSize | N | 10 | For standard queues, the maximum is 10,000. For FIFO queues, the maximum is 10, or 10,000 if the event source mapping uses [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#sqs-provisioned-mode). For a batch size over 10, you must also set `MaximumBatchingWindowInSeconds` to at least 1 second. |
| Enabled | N | true | none |
| EventSourceArn | Y | N/A | The ARN of the queue |
| FunctionName | Y | N/A | none |
| FilterCriteria | N | N/A | [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) |
| FunctionResponseTypes | N | N/A | To let your Event Function report specific failures in a batch, include the value `ReportBatchItemFailures` in `FunctionResponseTypes`. For more information, see [Implementing partial batch responses](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html#services-sqs-batchfailurereporting). |
| MaximumBatchingWindowInSeconds | N | 0 | 0 to 300 seconds. For FIFO queues, you can set a batching window only on event source mappings that use provisioned mode. |
| ProvisionedPollerConfig | N | N/A | Configures the minimum (2-200) and maximum (2-10,000) number of dedicated event pollers for the SQS event source mapping. Each poller can handle up to 1 MB/sec of throughput and 10 concurrent invokes. |
| ScalingConfig | N | N/A | [Configuring maximum concurrency for Amazon SQS event sources](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html#events-sqs-max-concurrency) |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-parameters.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-parameters.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Lambda parameters for Amazon SQS event source mappings" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-example.html (retrieved 2026-12-02): the source page has no code; the borrowed command creates an Amazon SQS event source mapping, which this page describes.
- Corrected from the official docs: the source says "2-2000"; the Lambda API model (https://github.com/aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, 2026-11-30, `models/lambda/service/2015-03-31/lambda-2015-03-31.json`, shape `ProvisionedPollerConfig`, member `MaximumPollers`) shows "For Amazon SQS event source mappings, the accepted range is between 2 and 10,000, with a default of 200.", and https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html (retrieved 2026-12-02) states that "MaximumPollers" is "between 2 and 10,000, with default of 200". The value is the maximum number of event pollers in the **Provisioned Mode** option and in the `ProvisionedPollerConfig` row.
- Corrected from the official docs: the source says "The ARN of the data stream or a stream consumer"; the Lambda API model (https://github.com/aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, 2026-11-30, `models/lambda/service/2015-03-31/lambda-2015-03-31.json`, shape `CreateEventSourceMappingRequest`, member `EventSourceArn`) shows "Amazon Simple Queue Service – The ARN of the queue." (the source text is the Amazon Kinesis entry of the same list).

## Related

- [integrating-other-services](./README.md)
- [with-sqs](./with-sqs.md)
- [services-sqs-scaling](./services-sqs-scaling.md)
- [services-sqs-errorhandling](./services-sqs-errorhandling.md)
- [with-sqs-filtering](./with-sqs-filtering.md)
