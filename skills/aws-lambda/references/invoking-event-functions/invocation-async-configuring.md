---
source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html
---

# Configuring error handling settings for Lambda asynchronous invocations

## Signature / Usage

Use the following settings to configure how Lambda handles errors and retries for asynchronous function invocations:
- [MaximumEventAgeInSeconds](https://docs.aws.amazon.com/lambda/latest/api/API_PutFunctionEventInvokeConfig.html#lambda-PutFunctionEventInvokeConfig-request-MaximumEventAgeInSeconds): The maximum amount of time, in seconds, that Lambda keeps an event in the asynchronous event queue before discarding it.
- [MaximumRetryAttempts](https://docs.aws.amazon.com/lambda/latest/api/API_PutFunctionEventInvokeConfig.html#lambda-PutFunctionEventInvokeConfig-request-MaximumRetryAttempts): The maximum number of times that Lambda retries events when the function returns an error.

Use the Lambda console or AWS CLI to configure error handling settings on an Event Function, a version, or an alias.

### Console

**To configure error handling**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose an Event Function.

1. Choose **Configuration** and then choose **Asynchronous invocation**.

1. Under **Asynchronous invocation**, choose **Edit**.

1. Configure the following settings.
   - **Maximum age of event** – The maximum amount of time Lambda retains an event in the asynchronous event queue, up to 6 hours.
   - **Retry attempts** – The number of times Lambda retries when the function returns an error, between 0 and 2.

1. Choose **Save**.

### AWS CLI

To configure asynchronous invocation with the AWS CLI, use the [put-function-event-invoke-config](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/put-function-event-invoke-config.html) command. The following example configures an Event Function with a maximum event age of 1 hour and no retries.

Adapted (not in the official docs): the space after the first-line backslash was removed so that the line continuation works.

```
aws lambda put-function-event-invoke-config \
  --function-name error \
  --maximum-event-age-in-seconds {{3600}} \
  --maximum-retry-attempts {{0}}
```

The `put-function-event-invoke-config` command overwrites any existing configuration on the function, version, or alias. To configure an option without resetting others, use [update-function-event-invoke-config](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-event-invoke-config.html). The following example configures Lambda to send a record to a standard SQS queue named `destination` when an event can't be processed.

```
aws lambda update-function-event-invoke-config \
  --function-name my-function \
  --destination-config '{"OnFailure":{"Destination": "arn:aws:sqs:us-east-1:123456789012:{{destination}}"}}'
```

You should see the following output:

```
{
    "LastModified": 1573686021.479,
    "FunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:my-function:$LATEST",
    "MaximumRetryAttempts": 0,
    "MaximumEventAgeInSeconds": 3600,
    "DestinationConfig": {
        "OnSuccess": {},
        "OnFailure": {
            "Destination": "arn:aws:sqs:us-east-1:123456789012:{{destination}}"
        }
    }
}
```

When an invocation event exceeds the maximum age or fails all retry attempts, Lambda discards it. To retain a copy of discarded events, configure a failed-event [destination](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html#invocation-async-destinations).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-configuring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Corrected from the official docs: the source writes `put-function-event-invoke-config \ ` with a space after the backslash in the first line of the AWS CLI example; a backslash followed by a space does not continue the line in a shell, so the backslash was placed at the end of the line (https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/put-function-event-invoke-config.html, retrieved 2026-12-06).
- Adapted (not in the official docs): the space after the line-continuation backslash was removed in the `put-function-event-invoke-config` example.

- Corrected from the official docs: the source output shows an empty `OnFailure` object although the command sets an SQS destination; the `Destination` ARN was added to the output to match the UpdateFunctionEventInvokeConfig API example.

## Related

- [invoking-event-functions](./README.md)
- [invocation-async](./invocation-async.md)
- [invocation-async-retain-records](./invocation-async-retain-records.md)
