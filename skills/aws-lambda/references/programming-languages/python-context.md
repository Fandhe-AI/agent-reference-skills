---
source: https://docs.aws.amazon.com/lambda/latest/dg/python-context.html
---

# Using the Lambda context object to retrieve Python Event Function information

## Signature / Usage

When Lambda runs your Event Function, it passes a context object to the [handler](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html). This object provides methods and properties that provide information about the invocation, function, and execution environment. For more information on how the context object is passed to the function handler, see [Define Lambda Event Function handler in Python](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html).

**Context methods**
- `get_remaining_time_in_millis` – Returns the number of milliseconds left before the execution times out.

**Context properties**
- `function_name` – The name of the Lambda function.
- `function_version` – The [version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) of the function.
- `invoked_function_arn` – The Amazon Resource Name (ARN) that's used to invoke the function. Indicates if the invoker specified a version number or alias.
- `memory_limit_in_mb` – The amount of memory that's allocated for the function.
- `aws_request_id` – The identifier of the invocation request.
- `log_group_name` – The log group for the function.
- `log_stream_name` – The log stream for the function instance.
- `identity` – (mobile apps) Information about the Amazon Cognito identity that authorized the request.
  - `cognito_identity_id` – The authenticated Amazon Cognito identity.
  - `cognito_identity_pool_id` – The Amazon Cognito identity pool that authorized the invocation.
- `client_context` – (mobile apps) Client context that's provided to Lambda by the client application.
  - `client.installation_id`
  - `client.app_title`
  - `client.app_version_name`
  - `client.app_version_code`
  - `client.app_package_name`
  - `custom` – A `dict` of custom values set by the mobile client application.
  - `env` – A `dict` of environment information provided by the AWS SDK.

Powertools for Lambda (Python) provides an interface definition for the Lambda context object. You can use the interface definition for type hints, or to further inspect the structure of the Lambda context object. For the interface definition, see [lambda\_context.py](https://github.com/aws-powertools/powertools-lambda-python/blob/develop/aws_lambda_powertools/utilities/typing/lambda_context.py) in the *powertools-lambda-python* repository on GitHub.

The following example shows a handler function that logs context information.

**Example handler.py**  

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

In addition to the options listed above, you can also use the AWS X-Ray SDK for [Instrumenting Python code in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/python-tracing.html) to identify critical code paths, trace their performance and capture the data for analysis. 

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/python-context.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/python-context.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [programming-languages](./README.md)
- [lambda-python](./lambda-python.md)
- [python-handler](./python-handler.md)
- [python-package](./python-package.md)
- [python-image](./python-image.md)
- [python-layers](./python-layers.md)
- [python-logging](./python-logging.md)
- [python-testing](./python-testing.md)
- [python-tracing](./python-tracing.md)
