---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html
---

# Building Lambda Event Functions with Python

## Signature / Usage

You can run Python code in AWS Lambda Event Functions. Lambda provides [runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) for Python that run your code to process events. Your code runs in an environment that includes the SDK for Python (Boto3), with credentials from an AWS Identity and Access Management (IAM) role that you manage. To learn more about the SDK versions included with the Python runtimes, see [Runtime-included SDK versions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html#python-sdk-included).

Lambda supports the following Python runtimes.

| Name | Identifier | Operating system | Deprecation date | Block function create | Block function update | 
| --- | --- | --- | --- | --- | --- | 
| Python 3.15 | `python3.15` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.14 | `python3.14` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.13 | `python3.13` | Amazon Linux 2023 |  Jun 30, 2029  |  Jul 31, 2029  |  Aug 31, 2029  | 
| Python 3.12 | `python3.12` | Amazon Linux 2023 |  Oct 31, 2028  |  Nov 30, 2028  |  Jan 10, 2029  | 
| Python 3.11 | `python3.11` | Amazon Linux 2 |  Jun 30, 2027  |  Jul 29, 2027  |  Aug 31, 2027  | 

**To create a Python Event Function**

1. Open the [Lambda console](https://console.aws.amazon.com/lambda).

1. Choose **Create Event Function**.

1. Configure the following settings:
   - **Function name**: Enter a name for the function.
   - **Runtime**: Choose **Python 3.14**.

1. Choose **Create Event Function**.

The console creates a Lambda Event Function with a single source file named `lambda_function`. You can edit this file and add more files in the built-in code editor. In the **DEPLOY** section, choose **Deploy** to update your function's code. Then, to run your code, choose **Create test event** in the **TEST EVENTS** section.

Your Lambda function comes with a CloudWatch Logs log group. The function runtime sends details about each invocation to CloudWatch Logs. It relays any [logs that your function outputs](https://docs.aws.amazon.com/lambda/latest/dg/python-logging.html) during invocation. If your function returns an error, Lambda formats the error and returns it to the invoker.

For guidance on testing your Python functions, see [AWS Lambda Event Function testing in Python](https://docs.aws.amazon.com/lambda/latest/dg/python-testing.html).

### Runtime-included SDK versions

The version of the AWS SDK included in the Python runtime depends on the runtime version and your AWS Region. To find the version of the SDK included in the runtime you're using, create a function with the following code.

```Python
import boto3
import botocore

def lambda_handler(event, context):
   print(f'boto3 version: {boto3.__version__}')
   print(f'botocore version: {botocore.__version__}')
```

### Disabled Python features

The following table lists Python features which are disabled in the Lambda managed runtimes and container base images for Python. These features must be enabled when the Python runtime executable is compiled and cannot be enabled by using an execution-time flag. To use these features in Lambda, you can deploy your own Python runtime build with these features enabled, using a [container image](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html#python-image-clients) or [custom runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html).

| Python feature | Affected Python versions | Status | 
| --- | --- | --- | 
| Just-in-Time (JIT) compiler | Python 3.13 and later | The JIT compiler is experimental and is not recommended for production workloads. It is therefore disabled in the Lambda Python runtimes. | 
| Free-threading | Python 3.13 and later | Free threading (option to disable the global interpreter lock) is disabled in Lambda Python builds due to the performance impact on single-threaded code. | 

### Response format

In Python 3.12 and later Python runtimes, functions return Unicode characters as part of their JSON response. Earlier Python runtimes return escaped sequences for Unicode characters in responses. For example, in Python 3.11, if you return a Unicode string such as the five-character hiragana greeting "konnichiwa" (written in hiragana), it escapes the Unicode characters and returns "\\u3053\\u3093\\u306b\\u3061\\u306f". The Python 3.12 runtime returns the original five hiragana characters. In this example, the input string, the escaped output, and the size comparison below all refer to that same five-character string.

Using Unicode responses reduces the size of Lambda responses, making it easier to fit larger responses into the 6 MB maximum payload size for synchronous functions. In the previous example, the escaped version is 32 bytes (five 6-byte `\uXXXX` sequences plus 2 quotation marks), compared to 17 bytes with the Unicode string (five 3-byte UTF-8 characters plus 2 quotation marks).

When you upgrade to Python 3.12 or later Python runtimes, you might need to adjust your code to account for the new response format. If the caller expects escaped Unicode, you must either add code to the returning function to escape the Unicode manually, or adjust the caller to handle the Unicode return.

### Graceful shutdown for extensions

Python 3.12 and later Python runtimes offer improved graceful shutdown capabilities for functions with [external extensions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-extensions.html). When Lambda shuts down an execution environment, it sends a `SIGTERM` signal to the runtime and then a `SHUTDOWN` event to each registered external extension. You can catch the `SIGTERM` signal in your function and clean up resources such as database connections that were created by the function.

To learn more about the execution environment lifecycle, see [Understanding the Lambda execution environment lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). For examples of how to use graceful shutdown with extensions, see the [AWS Samples GitHub repository](https://github.com/aws-samples/graceful-shutdown-with-aws-lambda).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the Japanese example string (the greeting "konnichiwa" in hiragana) is replaced by the placeholder `(hiragana greeting)`, because this repository's English reference pages carry no Japanese characters; the escape sequences `\\u3053\\u3093\\u306b\\u3061\\u306f` are kept as in the source.

## Related

- [programming-languages](./README.md)
- [lambda-nodejs](./lambda-nodejs.md)
- [lambda-typescript](./lambda-typescript.md)
