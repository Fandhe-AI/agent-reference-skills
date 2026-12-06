---
source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html
---

# Invoking a Lambda Event Function asynchronously

## Signature / Usage

Several AWS services, such as Amazon Simple Storage Service (Amazon S3) and Amazon Simple Notification Service (Amazon SNS), invoke Event Functions asynchronously to process events. You can also invoke a Lambda Event Function asynchronously using the AWS Command Line Interface (AWS CLI) or one of the AWS SDKs. When you invoke an Event Function asynchronously, you don't wait for a response from the function code. You hand off the event to Lambda and Lambda handles the rest. You can configure how Lambda handles errors, and can send invocation records to a downstream resource such as Amazon Simple Queue Service (Amazon SQS) or Amazon EventBridge (EventBridge) to chain together components of your application.

The following diagram shows clients invoking a Lambda function asynchronously. Lambda queues the events before sending them to the function.

![Clients invoke a function asynchronously. Lambda queues events before sending them to the function.](https://docs.aws.amazon.com/lambda/latest/dg/images/features-async.png)

For asynchronous invocation, Lambda places the event in a queue and returns a success response without additional information. A separate process reads events from the queue and sends them to your function. Each invocation can run up to the function timeout. This can be up to 30 minutes for event functions. For event functions running on Lambda Managed Instances with asynchronous and event source mapping invocations, this can be extended up to 90 minutes.

 To invoke a Lambda Event Function asynchronously using the AWS Command Line Interface (AWS CLI) or one of the AWS SDKs, set the [InvocationType](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html#lambda-Invoke-request-InvocationType) parameter to `Event`. The following example shows an AWS CLI command to invoke a function.

```
aws lambda invoke \
  --function-name my-function  \
  --invocation-type {{Event}} \
  --cli-binary-format raw-in-base64-out \
  --payload '{ "key": "value" }' response.json
```

You should see the following output:

```
{
    "StatusCode": 202
}
```

The **cli-binary-format** option is required if you're using AWS CLI version 2. To make this the default setting, run `aws configure set cli-binary-format raw-in-base64-out`. For more information, see [AWS CLI supported global command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html#cli-configure-options-list) in the *AWS Command Line Interface User Guide for Version 2*.

The output file (`response.json`) doesn't contain any information, but is still created when you run this command. If Lambda isn't able to add the event to the queue, the error message appears in the command output.

### How Lambda handles errors and retries with asynchronous invocation

Lambda manages your function's asynchronous event queue and attempts to retry on errors. If the function returns an error, by default Lambda attempts to run it two more times, with a one-minute wait between the first two attempts, and two minutes between the second and third attempts. Event Function errors include errors returned by the function's code and errors returned by the function's runtime, such as timeouts.

If the Event Function doesn't have enough concurrency available to process all events, additional requests are throttled. For throttling errors (429) and system errors (500-series), Lambda returns the event to the queue and attempts to run the function again for up to 6 hours by default. The retry interval increases exponentially from 1 second after the first attempt to a maximum of 5 minutes. If the queue contains many entries, Lambda increases the retry interval and reduces the rate at which it reads events from the queue.

Even if your Event Function doesn't return an error, it's possible for it to receive the same event from Lambda multiple times because the queue itself is eventually consistent. If the function can't keep up with incoming events, events might also be deleted from the queue without being sent to the function. Ensure that your function code gracefully handles duplicate events, and that you have enough concurrency available to handle all invocations.

When the queue is very long, new events might age out before Lambda has a chance to send them to your Event Function. When an event expires or fails all processing attempts, Lambda discards it. You can [configure error handling](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html) for an Event Function to reduce the number of retries that Lambda performs, or to discard unprocessed events more quickly. To capture discarded events, [configure a dead-letter queue](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-dlq) for the function. To capture records of failed invocations (such as timeouts or runtime errors), [create an on-failure destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "How Lambda handles errors and retries with asynchronous invocation" (decision 2026-12-02).
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [invoking-event-functions](./README.md)
- [invocation-sync](./invocation-sync.md)
- [invocation-async-configuring](./invocation-async-configuring.md)
