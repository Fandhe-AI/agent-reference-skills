---
source: https://docs.aws.amazon.com/lambda/latest/dg/csharp-context.html
---

# Using the Lambda context object to retrieve C\# Event Function information

## Signature / Usage

When Lambda runs your function, it passes a context object to the [handler](https://docs.aws.amazon.com/lambda/latest/dg/csharp-handler.html). This object provides properties with information about the invocation, function, and execution environment.

**Context properties**
- `FunctionName` – The name of the Lambda function.
- `FunctionVersion` – The [version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) of the function.
- `InvokedFunctionArn` – The Amazon Resource Name (ARN) that's used to invoke the function. Indicates if the invoker specified a version number or alias.
- `MemoryLimitInMB` – The amount of memory that's allocated for the function.
- `AwsRequestId` – The identifier of the invocation request.
- `LogGroupName` – The log group for the function.
- `LogStreamName` – The log stream for the function instance.
- `RemainingTime` (`TimeSpan`) – The number of milliseconds left before the execution times out.
- `Identity` – (mobile apps) Information about the Amazon Cognito identity that authorized the request.
- `ClientContext` – (mobile apps) Client context that's provided to Lambda by the client application.
- `Logger` The [logger object](https://docs.aws.amazon.com/lambda/latest/dg/csharp-logging.html) for the function.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-context.html

```py
import time

def lambda_handler(event, context):   
    print("Lambda function ARN:", context.invoked_function_arn)
    print("CloudWatch log stream name:", context.log_stream_name)
    print("CloudWatch log group name:",  context.log_group_name)
    print("Lambda Request ID:", context.aws_request_id)
    print("Lambda function memory limits in MB:", context.memory_limit_in_mb)
    # We have added a 1 second delay so you can see the time remaining in get_remaining_time_in_millis.
    time.sleep(1) 
    print("Lambda time remaining in MS:", context.get_remaining_time_in_millis())
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/csharp-context.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/csharp-context.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: csharp (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-context.html (retrieved 2026-12-02): the only code example of the source page is C# and is dropped, so the Python context example of the same chapter is shown here, because it demonstrates the same context object properties.
- Omitted: the source paragraph that introduces the dropped C# example (logging `AwsRequestId` and using `RemainingTime` to cancel an in-flight task).

## Related

- [programming-languages](./README.md)
- [csharp-package-cli](./csharp-package-cli.md)
- [csharp-package-sam](./csharp-package-sam.md)
- [csharp-package-cdk](./csharp-package-cdk.md)
- [csharp-image](./csharp-image.md)
- [dotnet-native-aot](./dotnet-native-aot.md)
