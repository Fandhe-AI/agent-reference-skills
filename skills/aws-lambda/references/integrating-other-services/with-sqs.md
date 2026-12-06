---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html
---

# Using Lambda with Amazon SQS

## Signature / Usage

> [!NOTE]
> If you want to send data to a target other than a Lambda Event Function or enrich the data before sending it, see [Amazon EventBridge Pipes](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html).

You can use a Lambda Event Function to process messages in an Amazon Simple Queue Service (Amazon SQS) queue. Lambda supports both [standard queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html) and [first-in, first-out (FIFO) queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html) for [event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). You can also use provisioned mode to allocate dedicated polling resources for your Amazon SQS event source mappings. The Lambda Event Function and the Amazon SQS queue must be in the same AWS Region, although they can be in [different AWS accounts](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-cross-account-example.html).

For an example function that processes Amazon SQS messages, see [Tutorial: Using Lambda with Amazon SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-example.html). For cross-account processing, see [Tutorial: Using a cross-account Amazon SQS queue as an event source](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs-cross-account-example.html). For a complete list of configuration options, see [Lambda parameters for Amazon SQS event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-parameters.html).

When processing Amazon SQS messages, you need to implement partial batch response logic to prevent successfully processed messages from being retried when some messages in a batch fail. The [Batch Processor utility](https://docs.aws.amazon.com/powertools/python/latest/utilities/batch/) from Powertools for AWS Lambda simplifies this implementation by automatically handling partial batch response logic, reducing development time and improving reliability.

### Understanding polling and batching behavior for Amazon SQS event source mappings

With Amazon SQS event source mappings, Lambda polls the queue and invokes your function [synchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html) with an event. Each event can contain a batch of multiple messages from the queue. Lambda receives these events one batch at a time, and invokes your function once for each batch. When your function successfully processes a batch, Lambda deletes its messages from the queue.

When Lambda receives a batch, the messages stay in the queue but are hidden for the length of the queue's [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html). If your function successfully processes all messages in the batch, Lambda deletes the messages from the queue. By default, if your function encounters an error while processing a batch, all messages in that batch become visible in the queue again after the visibility timeout expires. For this reason, your function code must be able to process the same message multiple times without unintended side effects.

> [!WARNING]
> Lambda event source mappings process each event at least once, and duplicate processing of records can occur. To avoid potential issues related to duplicate events, we strongly recommend that you make your function code idempotent. To learn more, see [How do I make my Lambda function idempotent](https://repost.aws/knowledge-center/lambda-function-idempotent) in the AWS Knowledge Center.

To prevent Lambda from processing a message multiple times, you can either configure your event source mapping to include [batch item failures](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html#services-sqs-batchfailurereporting) in your function response, or you can use the [DeleteMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_DeleteMessage.html) API to remove messages from the queue as your Lambda Event Function successfully processes them.

For more information about configuration parameters that Lambda supports for SQS event source mappings, see [Creating an SQS event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html#events-sqs-eventsource).

### Using provisioned mode with Amazon SQS event source mappings

For workloads where you need to fine-tune the throughput of your event source mapping, you can use provisioned mode. In provisioned mode, you define minimum and maximum limits for the amount of provisioned event pollers. These provisioned event pollers are dedicated to your event source mapping, and can handle unexpected message spikes through responsive autoscaling. Amazon SQS event source mapping configured with Provisioned Mode scales 3x faster (up to 1,000 concurrent invokes per minute) and supports 80x higher concurrency (up to 100,000 concurrent invokes) than default Amazon SQS event source mapping capability.

We recommend that you use provisioned mode for Amazon SQS event- driven workloads that have strict performance requirements, such as financial services firms processing market data feeds, e-commerce platforms providing real-time personalized recommendations, and gaming companies managing live player interactions. Using provisioned mode incurs additional costs. For detailed pricing, see [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/).

Each event poller in provisioned mode can handle up to 1 MB/s of throughput, up to 10 concurrent invokes, or up to 10 Amazon SQS polling API calls per second. The range of accepted values for the minimum number of event pollers (MinimumPollers) is between 2 and 200, with default of 2. The range of accepted values for the maximum number of event pollers (MaximumPollers) is between 2 and 10,000, with default of 200. MaximumPollers must be greater than or equal to MinimumPollers.

With provisioned mode, you can use a batch window (`MaximumBatchingWindowInSeconds`) of up to 300 seconds and a batch size of up to 10,000 messages for a FIFO queue. A batch size greater than 10 requires a batch window of at least 1 second. Message ordering works as described in [Configuring scaling behavior for SQS event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html). Amazon SQS does not return more messages from a message group while earlier messages from that group are in flight. As a result, each batch contains at most 10 messages from each message group. To get larger batches, send messages to more message groups.

To remove `ProvisionedPollerConfig` from a FIFO queue event source mapping, set `MaximumBatchingWindowInSeconds` to 0 and `BatchSize` to 10 or less. Do this before you remove provisioned mode, or in the same `UpdateEventSourceMapping` request.

#### Determining required event pollers

To estimate the number of event pollers required to ensure optimal message processing performance when using provisioned mode for SQS ESM, gather the following metrics for your application: peak SQS events per second requiring low-latency processing, average SQS event payload size, average Lambda Event Function duration, and configured batch size.

First you can estimate the number of SQS events per second (EPS) supported by an event poller for your workload using the following formula:

```
EPS per event poller =
        minimum(
            ceiling(1024 / average event size in KB),
            ceiling(10 / average function duration in seconds) * batch size,
            min(100, 10 * batch size)
                )
```

Then, you can calculate the number of minimum pollers required using below formula. This calculation ensures you provision sufficient capacity to handle your peak traffic requirements.

```
Required event pollers = (Peak number of events per second in Queue) / EPS per event poller
```

Consider a workload with a default batch size of 10, average event size of 3 KB, average function duration of 100 ms, and a requirement to handle 1,000 events per second. In this scenario, each event poller supports approximately 100 events per second (EPS). Therefore, we recommend that you set minimum pollers to 10 to adequately handle your peak traffic requirements. If your workload has the same characteristics but with average function duration of 1 second, each poller supports only 10 EPS, requiring you to configure 100 minimum pollers to support 1,000 events per second at low latency.

We recommend using default batch size of 10 or higher to maximize the efficiency of provisioned mode event pollers. Higher batch sizes allow each poller to process more events per invocation, for improved throughput and cost efficiency. When planning your event poller capacity, account for potential traffic spikes and consider setting your minimumPollers value slightly higher than the calculated minimum to provide a buffer. Additionally, monitor your workload characteristics over time, as changes in message size, function duration, or traffic patterns may necessitate adjustments to your event poller configuration to maintain optimal performance and cost efficiency. For precise capacity planning, we recommend testing your specific workload to determine the actual EPS each event poller can drive.

### Configuring provisioned mode for Amazon SQS event source mapping

You can configure provisioned mode for your Amazon SQS event source mapping using the console or the Lambda API.

**To configure provisioned mode for an existing Amazon SQS event source mapping (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the function with the Amazon SQS event source mapping that you want to configure provisioned mode for.

1. Choose **Configuration**, then choose **Triggers**.

1. Choose the Amazon SQS event source mapping that you want to configure provisioned mode for, then choose **Edit**.

1. Under **Event source mapping configuration**, choose **Configure provisioned mode**.
   - For **Minimum event pollers**, enter a value between 2 and 200. If you don't specify a value, Lambda chooses a default value of 2.
   - For **Maximum event pollers**, enter a value between 2 and 10,000. This value must be greater than or equal to your value for **Minimum event pollers**. If you don't specify a value, Lambda chooses a default value of 200.

1. Choose **Save**.

You can configure provisioned mode programmatically using the `ProvisionedPollerConfig` object in your `EventSourceMappingConfiguration`. For example, the following `UpdateEventSourceMapping` CLI command configures a `MinimumPollers` value of 5, and a `MaximumPollers` value of 100.

```bash
aws lambda update-event-source-mapping \
    --uuid a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --provisioned-poller-config '{"MinimumPollers": 5, "MaximumPollers": 100}'
```

After configuring provisioned mode, you can observe the usage of event pollers for your workload by monitoring the `ProvisionedPollers` metric. For more information, see Event source mapping metrics.

To disable provisioned mode and return to default (on-demand) mode, you can use the following `UpdateEventSourceMapping` CLI command:

```bash
aws lambda update-event-source-mapping \
    --uuid a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --provisioned-poller-config '{}'
```

If a FIFO queue event source mapping uses a batch window, run the following AWS CLI command instead. It also sets the batch window to 0 and the batch size to 10 in the same request. Replace `{{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}` with the UUID of your event source mapping.

```bash
aws lambda update-event-source-mapping \
    --uuid a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --provisioned-poller-config '{}' \
    --maximum-batching-window-in-seconds 0 \
    --batch-size 10
```

> [!NOTE]
> Provisioned mode cannot be used in conjunction with the maximum concurrency setting. When using provisioned mode, you control maximum concurrency through the maximum number of event pollers.

For more information on configuring provisioned mode, see [Creating and configuring an Amazon SQS event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html).

### Example standard queue message event

**Example Amazon SQS message event (standard queue)**  

```
{
    "Records": [
        {
            "messageId": "059f36b4-87a3-44ab-83d2-661975830a7d",
            "receiptHandle": "AQEBwJnKyrHigUMZj6rYigCgxlaS3SLy0a...",
            "body": "Test message.",
            "attributes": {
                "ApproximateReceiveCount": "1",
                "SentTimestamp": "1545082649183",
                "SenderId": "AIDAIENQZJOLO23YVJ4VO",
                "ApproximateFirstReceiveTimestamp": "1545082649185"
            },
            "messageAttributes": {
                "myAttribute": {
                    "stringValue": "myValue",
                    "stringListValues": [],
                    "binaryListValues": [],
                    "dataType": "String"
                }
            },
            "md5OfBody": "e4e68fb7bd0e697a0ae8f1bb342846b3",
            "eventSource": "aws:sqs",
            "eventSourceARN": "arn:aws:sqs:us-east-2:123456789012:my-queue",
            "awsRegion": "us-east-2"
        },
        {
            "messageId": "2e1424d4-f796-459a-8184-9c92662be6da",
            "receiptHandle": "AQEBzWwaftRI0KuVm4tP+/7q1rGgNqicHq...",
            "body": "Test message.",
            "attributes": {
                "ApproximateReceiveCount": "1",
                "SentTimestamp": "1545082650636",
                "SenderId": "AIDAIENQZJOLO23YVJ4VO",
                "ApproximateFirstReceiveTimestamp": "1545082650649"
            },
            "messageAttributes": {},
            "md5OfBody": "e4e68fb7bd0e697a0ae8f1bb342846b3",
            "eventSource": "aws:sqs",
            "eventSourceARN": "arn:aws:sqs:us-east-2:123456789012:my-queue",
            "awsRegion": "us-east-2"
        }
    ]
}
```

By default, Lambda polls up to 10 messages in your queue at once and sends that batch to your function. To avoid invoking the function with a small number of records, you can configure the event source to buffer records for up to 5 minutes by configuring a batch window. Before invoking the function, Lambda continues to poll messages from the queue until the batch window expires, the [invocation payload size quota](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) is reached, or the configured maximum batch size is reached. For FIFO queues, a batch window requires [provisioned mode](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#sqs-provisioned-mode).

If you're using a batch window and your SQS queue contains very low traffic, Lambda might wait for up to 20 seconds before invoking your function. This is true even if you set a batch window lower than 20 seconds.

> [!NOTE]
> In Java, you might experience null pointer errors when deserializing JSON. This could be due to how case of "Records" and "eventSourceARN" is converted by the JSON object mapper.

### Example FIFO queue message event

For FIFO queues, records contain additional attributes that are related to deduplication and sequencing.

**Example Amazon SQS message event (FIFO queue)**  

```
{
    "Records": [
        {
            "messageId": "11d6ee51-4cc7-4302-9e22-7cd8afdaadf5",
            "receiptHandle": "AQEBBX8nesZEXmkhsmZeyIE8iQAMig7qw...",
            "body": "Test message.",
            "attributes": {
                "ApproximateReceiveCount": "1",
                "SentTimestamp": "1573251510774",
                "SequenceNumber": "18849496460467696128",
                "MessageGroupId": "1",
                "SenderId": "AIDAIO23YVJENQZJOL4VO",
                "MessageDeduplicationId": "1",
                "ApproximateFirstReceiveTimestamp": "1573251510774"
            },
            "messageAttributes": {},
            "md5OfBody": "e4e68fb7bd0e697a0ae8f1bb342846b3",
            "eventSource": "aws:sqs",
            "eventSourceARN": "arn:aws:sqs:us-east-2:123456789012:fifo.fifo",
            "awsRegion": "us-east-2"
        }
    ]
}
```

### Orchestrating Lambda Event Functions with Step Functions

AWS Step Functions provides visual workflow orchestration for coordinating Lambda Event Functions with other AWS services. With native integrations to 220\+ AWS services and fully managed, zero-maintenance infrastructure, Step Functions is ideal when you need visual workflow design and fully-managed service integrations.

For orchestration using standard programming languages within Lambda where workflow logic lives alongside business logic, consider [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html). For help choosing between these options, see [Durable functions or Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-step-functions.html).

For example, processing an order might require validating the order details, checking inventory levels, processing payment, and generating an invoice. Write separate Lambda Event Functions for each task and use Step Functions to manage the workflow. Step Functions coordinates the flow of data between your functions and handles errors at each step. This separation makes your workflows easier to visualize, modify, and maintain as they grow more complex.

#### When to use Step Functions with Lambda

The following scenarios are good examples of when Step Functions is a particularly good fit for orchestrating Lambda-based applications.

##### Sequential processing

Sequential processing is when one task must complete before the next task can begin. For example, in an order processing system, payment processing can't begin until order validation is complete, and invoice generation must wait for payment confirmation. Write separate Lambda Event Functions for each task and use Step Functions to manage the sequence and handle data flow between functions.

###### Anti-pattern example

A single Lambda Event Function manages the entire order processing workflow by:
- Invoking other Lambda Event Functions in sequence
- Parsing and validating responses from each function
- Implementing error handling and recovery logic
- Managing the flow of data between functions

###### Recommended approach

Use two Lambda Event Functions: one to validate the order and one to process the payment. Step Functions coordinates these functions by:
- Running tasks in the correct sequence
- Passing data between functions
- Implementing error handling at each step
- Using [Choice](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) states to ensure only valid orders proceed to payment

> [!NOTE]
> **Code-first alternative:** For sequential processing with code-based checkpointing and retry, see [Lambda durable functions steps](https://docs.aws.amazon.com/lambda/latest/dg/durable-basic-concepts.html).

##### Complex error handling

While Lambda provides [retry capabilities for asynchronous invocations and event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html), Step Functions offers more sophisticated error handling for complex workflows. You can [configure automatic retries](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html#error-handling-retrying-after-an-error) with exponential backoff and set different retry policies for different types of errors. When retries are exhausted, use `Catch` to route errors to a [fallback state](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html#error-handling-fallback-states). This is particularly useful when you need workflow-level error handling that coordinates multiple functions and services.

To learn more about handling Lambda Event Function errors in a state machine, see [Handling errors](https://catalog.workshops.aws/stepfunctions/handling-errors) in *The AWS Step Functions Workshop*.

###### Anti-pattern example

A single Lambda Event Function handles all of the following:
- Attempts to call a payment processing service
- If the payment service is unavailable, the function waits and tries again later.
- Implements a custom exponential backoff for the wait time
- After all attempts fail, catch the error and choose another flow

###### Recommended approach

Use a single Lambda Event Function focused solely on payment processing. Step Functions manages error handling by:
- Automatically [retrying failed tasks with configurable backoff periods](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html#error-handling-retrying-after-an-error)
- Applying different retry policies based on error types
- Routing different types of errors to appropriate fallback states
- Maintaining error handling state and history

> [!NOTE]
> **Code-first alternative:** Durable functions provide try-catch error handling with configurable retry strategies. See [Error handling in durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-sdk-retries.html).

##### Conditional workflows and human approvals

Use the Step Functions [Choice state](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) to route workflows based on function output and the [waitForTaskToken suffix](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token) to pause workflows for human decisions. For example, to process a credit limit increase request, use a Lambda Event Function to evaluate risk factors. Then, use Step Functions to route high-risk requests to manual approval and low-risk requests to automatic approval.

To deploy an example workflow that uses a callback task token integration pattern, see [Callback with Task Token](https://catalog.workshops.aws/stepfunctions/integrating-services/3-callback-token) in *The AWS Step Functions Workshop*.

###### Anti-pattern example

A single Lambda Event Function manages a complex approval workflow by:
- Implementing nested conditional logic to evaluate credit requests
- Invoking different approval functions based on request amounts
- Managing multiple approval paths and decision points
- Tracking the state of pending approvals
- Implementing timeout and notification logic for approvals

###### Recommended approach

Use three Lambda Event Functions: one to evaluate the risk of each request, one to approve low-risk requests, and one to route high-risk requests to a manager for review. Step Functions manages the workflow by:
- Using [Choice](https://docs.aws.amazon.com/step-functions/latest/dg/state-choice.html) states to route requests based on amount and risk level
- Pausing execution while waiting for human approval
- Managing timeouts for pending approvals
- Providing visibility into the current state of each request

> [!NOTE]
> **Code-first alternative:** Durable functions support callbacks for human-in-the-loop workflows. See [Callbacks in durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-sdk.html).

##### Parallel processing

Step Functions provides three ways to handle parallel processing:
- The [Parallel state](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html) executes multiple branches of your workflow simultaneously. Use this when you need to run different functions in parallel, such as generating thumbnails while extracting image metadata.
- The [Inline Map state](https://docs.aws.amazon.com/step-functions/latest/dg/state-map-inline.html) processes arrays of data with up to 40 concurrent iterations. Use this for small to medium datasets where you need to perform the same operation on each item.
- The [Distributed Map state](https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html) handles large-scale parallel processing with up to 10,000 concurrent executions, supporting both JSON arrays and Amazon Simple Storage Service (Amazon S3) data sources. Use this when processing large datasets or when you need higher concurrency.

###### Anti-pattern example

A single Lambda Event Function attempts to manage parallel processing by:
- Simultaneously invoking multiple image processing functions
- Implementing custom parallel execution logic
- Managing timeouts and error handling for each parallel task
- Collecting and aggregating results from all functions

###### Recommended approach

Use three Lambda Event Functions: one to create a thumbnail image, one to add a watermark, and one to extract the metadata. Step Functions manages these functions by:
- Running all functions simultaneously using the [Parallel](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html) state
- Collecting results from each function into an ordered array
- Managing timeouts and error handling across all parallel executions
- Proceeding only when all parallel branches complete

> [!NOTE]
> **Code-first alternative:** Durable functions provide `parallel()` and `map()` operations. See [Parallel execution](https://docs.aws.amazon.com/lambda/latest/dg/durable-execution-sdk.html).

#### When not to use Step Functions with Lambda

Not all Lambda-based applications benefit from using Step Functions. Consider these scenarios when choosing your application architecture.

##### Simple applications

> [!NOTE]
> For workflows that don't require visual design or extensive service integrations, [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) might be a simpler alternative that keeps workflow logic in code within Lambda.

For applications that don't require complex orchestration, using Step Functions might add unnecessary complexity. For example, if you're simply processing messages from an Amazon SQS queue or responding to Amazon EventBridge events, you can configure these services to invoke your Lambda Event Functions directly. Similarly, if your application consists of only one or two Lambda Event Functions with straightforward error handling, direct Lambda invocation or event-driven architectures might be simpler to deploy and maintain.

##### Complex data processing

You can use the Step Functions [Distributed Map](https://docs.aws.amazon.com/step-functions/latest/dg/state-map-distributed.html) state to concurrently process large Amazon S3 datasets with Lambda Event Functions. This is effective for many large-scale parallel workloads, including processing semi-structured data like JSON or CSV files. However, for more complex data transformations or advanced analytics, consider these alternatives:
- **Data transformation pipelines**: Use AWS Glue for ETL jobs that process structured or semi-structured data from multiple sources. AWS Glue is particularly useful when you need built-in data catalog and schema management capabilities.
- **Data analytics:** Use Amazon EMR for petabyte-scale data analytics, especially when you need Apache Hadoop ecosystem tools or for machine learning workloads that exceed Lambda's [memory](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) limits.

##### CPU-intensive workloads

While Step Functions can orchestrate CPU-intensive tasks, Lambda Event Functions might not be suitable for these workloads due to their limited CPU resources. For computationally intensive operations within your workflows, consider these alternatives:
- **Container orchestration:** Use Step Functions to manage Amazon Elastic Container Service (Amazon ECS) tasks for more consistent and scalable compute resources.
- **Batch processing:** Integrate AWS Batch with Step Functions for managing compute-intensive batch jobs that require sustained CPU usage.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-step-functions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-step-functions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Orchestrating Lambda Event Functions with Step Functions" (decision 2026-12-02).
- Merge rationale: `with-step-functions` has no code and no related code in this skill; it is merged here because `concepts-event-driven-architectures` presents an Amazon SQS queue between functions and AWS Step Functions as the two common approaches to avoid one function calling another synchronously.
- Figures not reproduced: the workflow graphs of the merged Step Functions section are images and are omitted.
- Mechanical change (MD051): the in-page fragment links (`#sqs-provisioned-mode`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html#<fragment>); the wording is unchanged.
- Source inconsistency: the worked example states that a 1-second function duration gives "10 EPS" per poller, but the formula above gives min(ceiling(1024/3)=342, ceiling(10/1)*10=100, min(100,10*10)=100) = 100 EPS; the 100-minimum-pollers figure follows the 10 EPS statement. Verify with your own workload.

## Related

- [integrating-other-services](./README.md)
- [services-sqs-configure](./services-sqs-configure.md)
- [services-sqs-scaling](./services-sqs-scaling.md)
- [services-sqs-errorhandling](./services-sqs-errorhandling.md)
- [with-sqs-filtering](./with-sqs-filtering.md)
- [with-sqs-example](./with-sqs-example.md)
- [with-sqs-cross-account-example](./with-sqs-cross-account-example.md)
