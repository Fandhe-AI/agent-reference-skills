---
source: https://docs.aws.amazon.com/lambda/latest/dg/services-dynamodb-eventsourcemapping.html
---

# Process DynamoDB records with Lambda

## Signature / Usage

Create an event source mapping to tell Lambda to send records from your stream to a Lambda Event Function. You can create multiple event source mappings to process the same data with multiple Lambda Event Functions, or to process items from multiple streams with a single function.

You can configure event source mappings to process records from a stream in a different AWS account. To learn more, see [Creating a cross-account event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/services-dynamodb-eventsourcemapping.html#services-dynamodb-eventsourcemapping-cross-account).

To configure your function to read from DynamoDB Streams, attach the [AWSLambdaDynamoDBExecutionRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaDynamoDBExecutionRole.html) AWS managed policy to your execution role and then create a **DynamoDB** trigger.

**To add permissions and create a trigger**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose the **Configuration** tab, and then choose **Permissions**.

1. Under **Role name**, choose the link to your execution role. This link opens the role in the IAM console.
![Link to execution role](https://docs.aws.amazon.com/lambda/latest/dg/images/execution-role.png)

1. Choose **Add permissions**, and then choose **Attach policies**.
![Attach policies in IAM console](https://docs.aws.amazon.com/lambda/latest/dg/images/attach-policies.png)

1. In the search field, enter `AWSLambdaDynamoDBExecutionRole`. Add this policy to your execution role. This is an AWS managed policy that contains the permissions your function needs to read from the DynamoDB stream. For more information about this policy, see [AWSLambdaDynamoDBExecutionRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSLambdaDynamoDBExecutionRole.html) in the *AWS Managed Policy Reference*.

1. Go back to your function in the Lambda console. Under **Function overview**, choose **Add trigger**.
![Function overview section of the Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/images/add-trigger.png)

1. Choose a trigger type.

1. Configure the required options, and then choose **Add**.

Lambda supports the following options for DynamoDB event sources:

**Event source options**
- **DynamoDB table** – The DynamoDB table to read records from.
- **Batch size** – The number of records to send to the function in each batch, up to 10,000. Lambda passes all of the records in the batch to the function in a single call, as long as the total size of the events doesn't exceed the [payload limit](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html) for synchronous invocation (6 MB).
- **Batch window** – Specify the maximum amount of time to gather records before invoking the function, in seconds.
- **Starting position** – Process only new records, or all existing records.
  - **Latest** – Process new records that are added to the stream.
  - **Trim horizon** – Process all records in the stream.

  After processing any existing records, the function is caught up and continues to process new records.
- **On-failure destination** – A standard SQS queue or standard SNS topic for records that can't be processed. When Lambda discards a batch of records that's too old or has exhausted all retries, Lambda sends details about the batch to the queue or topic.
- **Retry attempts** – The maximum number of times that Lambda retries when the function returns an error. This doesn't apply to service errors or throttles where the batch didn't reach the function.
- **Maximum age of record** – The maximum age of a record that Lambda sends to your function.
- **Split batch on error** – When the function returns an error, split the batch into two before retrying. Your original batch size setting remains unchanged.
- **Concurrent batches per shard** – Concurrently process multiple batches from the same shard.
- **Enabled** – Set to true to enable the event source mapping. Set to false to stop processing records. Lambda keeps track of the last record processed and resumes processing from that point when the mapping is reenabled.

> [!NOTE]
> You are not charged for GetRecords API calls invoked by Lambda as part of DynamoDB triggers.

To manage the event source configuration later, choose the trigger in the designer.

### Creating a cross-account event source mapping

Amazon DynamoDB now supports [resource-based policies](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/access-control-resource-based.html). With this capability, you can process data from a DynamoDB stream in one AWS account with a Lambda Event Function in another account.

To create an event source mapping for your Lambda Event Function using a DynamoDB stream in a different AWS account, you must configure the stream using a resource-based policy to give your Lambda Event Function permission to read records. To learn how to configure your stream for cross-account access, see [Share access with cross-account Lambda functions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-cross-account-access.html#rbac-analyze-cross-account-lambda-access) in the *Amazon DynamoDB Developer Guide*.

Once you have configured your stream with a resource-based policy that gives your Lambda Event Function the required permissions, create the event source mapping with your cross-account stream ARN. You can find the stream ARN under the table's **Exports and streams** tab in the cross-account DynamoDB console.

When using the Lambda console, paste the stream ARN directly into the DynamoDB table input field in the event source mapping creation page.

 **Note:** Cross-region triggers are not supported.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-ddb-windows.html

```
aws lambda create-event-source-mapping \
--event-source-arn arn:aws:dynamodb:us-east-2:123456789012:table/my-table/stream/2024-06-10T19:26:16.525 \
--function-name tumbling-window-example-function \
--starting-position TRIM_HORIZON \
--tumbling-window-in-seconds {{120}}
```

## Options / Props

### Lambda parameters for Amazon DynamoDB event source mappings

All Lambda event source types share the same [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) and [UpdateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateEventSourceMapping.html) API operations. However, only some of the parameters apply to DynamoDB Streams.

| Parameter | Required | Default | Notes |
| --- | --- | --- | --- |
| BatchSize | N | 100 | Maximum: 10,000 |
| BisectBatchOnFunctionError | N | false | none |
| DestinationConfig | N | N/A | Standard Amazon SQS queue or standard Amazon SNS topic destination for discarded records |
| Enabled | N | true | none |
| EventSourceArn | Y | N/A | ARN of the data stream or a stream consumer |
| FilterCriteria | N | N/A | [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) |
| FunctionName | Y | N/A | none |
| FunctionResponseTypes | N | N/A | To let your function report specific failures in a batch, include the value `ReportBatchItemFailures` in `FunctionResponseTypes`. For more information, see [Configuring partial batch response with DynamoDB and Lambda](https://docs.aws.amazon.com/lambda/latest/dg/services-ddb-batchfailurereporting.html). |
| MaximumBatchingWindowInSeconds | N | 0 | none |
| MaximumRecordAgeInSeconds | N | -1 | -1 means infinite: failed records are retried until the record expires. The [data retention limit for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html#Streams.DataRetention) is 24 hours.<br />Minimum: -1<br />Maximum: 604,800 |
| MaximumRetryAttempts | N | -1 | -1 means infinite: failed records are retried until the record expires<br />Minimum: 0<br />Maximum: 10,000 |
| ParallelizationFactor | N | 1 | Maximum: 10 |
| StartingPosition | Y | N/A | TRIM\_HORIZON or LATEST |
| TumblingWindowInSeconds | N | N/A | Minimum: 0<br />Maximum: 900 |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-dynamodb-eventsourcemapping.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-dynamodb-eventsourcemapping.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-ddb-params.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-ddb-params.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Lambda parameters for Amazon DynamoDB event source mappings" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/services-ddb-windows.html (retrieved 2026-12-02): the source page has no code; the page explains how to create an event source mapping for a DynamoDB stream, and the borrowed `create-event-source-mapping` command creates one for a DynamoDB stream ARN.
- Source inconsistency: the source table gives `MaximumRetryAttempts` the default -1 together with "Minimum: 0"; the `CreateEventSourceMapping` API model of this skill (references/api/lambda, shape `CreateEventSourceMappingRequest`) gives the range -1..10000, so -1 (infinite) is valid.
- Mechanical change (MD051): the in-page fragment links (`#services-dynamodb-eventsourcemapping-cross-account`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/services-dynamodb-eventsourcemapping.html#<fragment>); the wording is unchanged.

## Related

- [integrating-other-services](./README.md)
- [with-ddb](./with-ddb.md)
- [services-ddb-batchfailurereporting](./services-ddb-batchfailurereporting.md)
- [services-dynamodb-errors](./services-dynamodb-errors.md)
