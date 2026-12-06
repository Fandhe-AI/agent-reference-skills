---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.html
---

# Understanding Lambda Event Function invocation methods

## Signature / Usage

After you deploy your Lambda Event Function, you can invoke it in several ways:
- The [Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html) – Use the Lambda console to quickly create a test event to invoke your function.
- The [AWS SDK](https://aws.amazon.com/developer/tools/) – Use the AWS SDK to programmatically invoke your function.
- The [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) API – Use the Lambda Invoke API to directly invoke your function.
- The [AWS Command Line Interface (AWS CLI)](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/invoke.html) – Use the `aws lambda invoke` AWS CLI command to directly invoke your function from the command line.
- A [function URL HTTP(S) endpoint](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) – Use function URLs to create a dedicated HTTP(S) endpoint that you can use to invoke your function.

All of these methods are *direct* ways to invoke your Event Function. In Lambda, a common use case is to invoke your function based on an event that occurs elsewhere in your application. Some services can invoke a Lambda Event Function with each new event.

This is called a [trigger](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html). For stream and queue-based services, Lambda invokes the function with batches of records. This is called an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html).

When you invoke an Event Function, you can choose to invoke it synchronously or asynchronously. With [synchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html), you wait for the function to process the event and return a response. With [asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html), Lambda queues the event for processing and returns a response immediately. The [`InvocationType` request parameter in the Invoke API](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html#API_Invoke_RequestParameters) determines how Lambda invokes your function. A value of `RequestResponse` indicates synchronous invocation, and a value of `Event` indicates asynchronous invocation.

To invoke your Event Function over IPv6, use Lambda's public [dual-stack endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#dual-stack-endpoints). Dual-stack endpoints support both IPv4 and IPv6. Lambda dual-stack endpoints use the following syntax:

```
{{protocol}}://lambda.{{us-east-1}}.api.aws
```

You can also use [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) to invoke functions over IPv6. Function URL endpoints have the following format:

```
https://{{url-id}}.lambda-url.{{us-east-1}}.on.aws
```

If the Event Function invocation results in an error, for synchronous invocations, view the error message in the response and retry the invocation manually. For asynchronous invocations, Lambda handles retries automatically and can send invocation records to a [destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).

### Understanding retry behavior in Lambda Event Functions

When you invoke an Event Function directly, you determine the strategy for handling errors related to your function code. Lambda does not automatically retry these types of errors on your behalf. To retry, you can manually re-invoke your function, send the failed event to a queue for debugging, or ignore the error. Your function's code might have run completely, partially, or not at all. If you retry, ensure that your function's code can handle the same event multiple times without causing duplicate transactions or other unwanted side effects.

When you invoke a function indirectly, you need to be aware of the retry behavior of the invoker and any service that the request encounters along the way. This includes the following scenarios.
- **Asynchronous invocation** – Lambda retries function errors twice. If the function doesn't have enough capacity to handle all incoming requests, events might wait in the queue for hours to be sent to the function. You can configure a dead-letter queue on the function to capture events that weren't successfully processed. For more information, see [Adding a dead-letter queue](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-dlq).
- **Event source mappings** – Event source mappings that read from streams retry the entire batch of items. Repeated errors block processing of the affected shard until the error is resolved or the items expire. To detect stalled shards, you can monitor the [Iterator Age](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.html) metric.

  For event source mappings that read from a queue, you determine the length of time between retries and destination for failed events by configuring the visibility timeout and redrive policy on the source queue. For more information, see [How Lambda processes records from stream and queue-based event sources](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) and the service-specific topics under [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html).
- **AWS services** – AWS services can invoke your function [synchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html) or asynchronously. For synchronous invocation, the service decides whether to retry. For example, Amazon S3 batch operations retries the operation if the Lambda Event Function returns a `TemporaryFailure` response code. Services that proxy requests from an upstream user or client might have a retry strategy or might relay the error response back to the requester. For example, API Gateway always relays the error response back to the requester.

  For asynchronous invocation, the retry logic is the same regardless of the invocation source. By default, Lambda retries a failed asynchronous invocation up to two times. For more information, see [How Lambda handles errors and retries with asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html).
- **Other accounts and clients** – When you grant access to other accounts, you can use [resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) to restrict the services or resources they can configure to invoke your function. To protect your function from being overloaded, consider putting an API layer in front of your function with [Amazon API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html). For information about handling API Gateway errors, see [Handling Lambda errors with an API Gateway API](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway-errors.html).

To help you deal with errors in Lambda applications, Lambda integrates with services like Amazon CloudWatch and AWS X-Ray. You can use a combination of logs, metrics, alarms, and tracing to quickly detect and identify issues in your function code, API, or other resources that support your application. For more information, see [Monitoring, debugging, and troubleshooting Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-monitoring.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Understanding retry behavior in Lambda Event Functions" (decision 2026-12-02).
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Distance: this page describes AWS Lambda only; for other serverless platforms see `cloudflare-workers`, `vercel` (Functions) and `gcp-run` (Cloud Run functions).

## Related

- [invoking-event-functions](./README.md)
- [invocation-sync](./invocation-sync.md)
