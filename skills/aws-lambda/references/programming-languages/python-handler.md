---
source: https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html
---

# Define Lambda Event Function handler in Python

## Signature / Usage

The Lambda Event Function *handler* is the method in your function code that processes events. When your function is invoked, Lambda runs the handler method. Your function runs until the handler returns a response, exits, or times out.

This page describes how to work with Lambda function handlers in Python, including naming conventions, valid handler signatures, and code best practices. This page also includes an example of a Python Lambda Event Function that takes in information about an order, produces a text file receipt, and puts this file in an Amazon Simple Storage Service (Amazon S3) bucket.

### Example Python Lambda Event Function code

The following example Python Lambda function code takes in information about an order, produces a text file receipt, and puts this file in an Amazon S3 bucket:

**Example Python Lambda Event Function**  

```python
import json
import os
import logging
import boto3

# Initialize the S3 client outside of the handler
s3_client = boto3.client('s3')

# Initialize the logger
logger = logging.getLogger()
logger.setLevel("INFO")

def upload_receipt_to_s3(bucket_name, key, receipt_content):
    """Helper function to upload receipt to S3"""
    
    try:
        s3_client.put_object(
            Bucket=bucket_name,
            Key=key,
            Body=receipt_content
        )
    except Exception as e:
        logger.error(f"Failed to upload receipt to S3: {str(e)}")
        raise

def lambda_handler(event, context):
    """
    Main Lambda handler function
    Parameters:
        event: Dict containing the Lambda function event data
        context: Lambda runtime context
    Returns:
        Dict containing status message
    """
    try:
        # Parse the input event
        order_id = event['Order_id']
        amount = event['Amount']
        item = event['Item']
        
        # Access environment variables
        bucket_name = os.environ.get('RECEIPT_BUCKET')
        if not bucket_name:
            raise ValueError("Missing required environment variable RECEIPT_BUCKET")

        # Create the receipt content and key destination
        receipt_content = (
            f"OrderID: {order_id}\n"
            f"Amount: ${amount}\n"
            f"Item: {item}"
        )
        key = f"receipts/{order_id}.txt"

        # Upload the receipt to S3
        upload_receipt_to_s3(bucket_name, key, receipt_content)

        logger.info(f"Successfully processed order {order_id} and stored receipt in S3 bucket {bucket_name}")
        
        return {
            "statusCode": 200,
            "message": "Receipt processed successfully"
        }

    except Exception as e:
        logger.error(f"Error processing order: {str(e)}")
        raise
```

This file contains the following sections of code:
- `import` block: Use this block to include libraries that your function requires.
- Global initialization of SDK client and logger: Including initialization code outside of the handler takes advantage of [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) re-use to improve the performance of your function. See [Code best practices for Python Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-best-practices) to learn more.
- `def upload_receipt_to_s3(bucket_name, key, receipt_content):` This is a helper function that's called by the main `lambda_handler` function.
- `def lambda_handler(event, context):` This is the **main handler function** for your code, which contains your main application logic. When Lambda invokes your function handler, the [Lambda runtime](https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html#gettingstarted-concepts-runtime) passes two arguments to the function, the [event object](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-event) that contains data for your function to process and the [context object](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-context) that contains information about the function invocation.

### Handler naming conventions

The function handler name defined at the time that you create a function is derived from:
- The name of the file in which the Lambda handler function is located.
- The name of the Python handler function.

In the example above, if the file is named `lambda_function.py`, the handler would be specified as `lambda_function.lambda_handler`. This is the default handler name given to functions you create using the Lambda console.

If you create a function in the console using a different file name or function handler name, you must edit the default handler name.

**To change the function handler name (console)**

1. Open the [Event Functions](https://console.aws.amazon.com/lambda/home#/functions) page of the Lambda console and choose your function.

1. Choose the **Code** tab.

1. Scroll down to the **Runtime settings** pane and choose **Edit**.

1. In **Handler**, enter the new name for your function handler.

1. Choose **Save**.

### Using the Lambda event object

When Lambda invokes your function, it passes an [event object](https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html#gettingstarted-concepts-event) argument to the function handler. JSON objects are the most common event format for Lambda Event Functions. In the code example in the previous section, the function expects an input in the following format:

```json
{
    "Order_id": "12345",
    "Amount": 199.99,
    "Item": "Wireless Headphones"
}
```

If your function is invoked by another AWS service, the input event is also a JSON object. The exact format of the event object depends on the service that's invoking your function. To see the event format for a particular service, refer to the appropriate page in the [Invoking Lambda with events from other AWS services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html) chapter.

If the input event is in the form of a JSON object, the Lambda runtime converts the object to a Python dictionary. To assign values in the input JSON to variables in your code, use the standard Python dictionary methods as illustrated in the example code.

You can also pass data into your function as a JSON array, or as any of the other valid JSON data types. The following table defines how the Python runtime converts these JSON types.

| JSON data type | Python data type | 
| --- | --- | 
| object | dictionary (dict) | 
| array | list (list) | 
| number | integer (int) or floating point number (float) | 
| string | string (str) | 
| Boolean | Boolean (bool) | 
| null | NoneType (NoneType) | 

### Accessing and using the Lambda context object

The Lambda context object contains information about the function invocation and execution environment. Lambda passes the context object to your function automatically when it's invoked. You can use the context object to output information about your function's invocation for monitoring purposes.

The context object is a Python class that's defined in the [Lambda runtime interface client](https://github.com/aws/aws-lambda-python-runtime-interface-client/blob/main/awslambdaric/lambda_context.py). To return the value of any of the context object properties, use the corresponding method on the context object. For example, the following code snippet assigns the value of the `aws_request_id` property (the identifier for the invocation request) to a variable named `request`. 

```python
request = context.aws_request_id
```

To learn more about using the Lambda context object, and to see a complete list of the available methods and properties, see [Using the Lambda context object to retrieve Python Event Function information](https://docs.aws.amazon.com/lambda/latest/dg/python-context.html).

### Valid handler signatures for Python handlers

When defining your handler function in Python, the function must take two arguments. The first of these arguments is the Lambda [event object](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-event) and the second one is the Lambda [context object](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-context). By convention, these input arguments are usually named `event` and `context`, but you can give them any names you wish. If you declare your handler function with a single input argument, Lambda raises an error when it attempts to run your function. The most common way to declare a handler function in Python is as follows:

```python
def lambda_handler(event, context):
```

You can also use Python type hints in your function declaration, as shown in the following example:

```python
from typing import Dict, Any
      
def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
```

To use specific AWS typing for events generated by other AWS services and for the context object, add the `aws-lambda-typing` package to your function's deployment package. You can install this library in your development environment by running `pip install aws-lambda-typing`. The following code snippet shows how to use AWS-specific type hints. In this example, the expected event is an Amazon S3 event.

```python
from aws_lambda_typing.events import S3Event
from aws_lambda_typing.context import Context
from typing import Dict, Any

def lambda_handler(event: S3Event, context: Context) -> Dict[str, Any]:
```

You can't use the Python `async` function type for your handler function.

### Returning a value

Optionally, a handler can return a value, which must be JSON serializable. Common return types include `dict`, `list`, `str`, `int`, `float`, and `bool`.

What happens to the returned value depends on the [invocation type](https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.html) and the [service](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html) that invoked the function. For example:
- If you use the `RequestResponse` invocation type to [invoke a function synchronously](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html), Lambda returns the result of the Python function call to the client invoking the function (in the HTTP response to the invocation request, serialized into JSON). For example, AWS Lambda console uses the `RequestResponse` invocation type, so when you invoke the function on the console, the console displays the returned value.
- If the handler returns objects that can't be serialized by `json.dumps`, the runtime returns an error. An exception to this is if the handler returns a `bytes` object.
- If the handler returns a `bytes` object, the runtime passes it through as-is as raw binary data without JSON serialization, using a content type of `application/unknown`.
- If the handler returns `None`, as Python functions without a `return` statement implicitly do, the runtime returns `null`.
- If you use the `Event` invocation type (an [asynchronous invocation](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html)), the value is discarded.

In the example code, the handler returns the following Python dictionary:

```python
{
  "statusCode": 200,
  "message": "Receipt processed successfully"
}
```

The Lambda runtime serializes this dictionary and returns it to the client that invoked the function as a JSON string.

> [!NOTE]
> In Python 3.9 and later releases, Lambda includes the requestId of the invocation in the error response.

### Using the AWS SDK for Python (Boto3) in your handler

Often, you'll use your functions to interact with other AWS services and resources. The simplest way to interface with these resources is to use the AWS SDK for Python (Boto3). All [supported Lambda Python runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported) include a version of the SDK for Python (Boto3).

However, we strongly recommend that you include the SDK in your function's deployment package if your code needs to use it. Including the SDK in your deployment package gives you full control over your dependencies and reduces the risk of version misalignment issues with other libraries. See [Runtime dependencies in Python](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html#python-package-dependencies) and [Backward compatibility](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-update-compatibility) to learn more.

To use the SDK for Python (Boto3) in your function, add the following statement to the import block at the beginning of your function code:

```python
import boto3
```

Use the `pip install` command to add the `boto3` library to your function's deployment package. For detailed instructions on how to add dependencies to a .zip deployment package, see [Creating a .zip deployment package with dependencies](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html#python-package-create-dependencies). To learn more about adding dependencies to functions deployed as container images, see [Creating an image from a base image](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html#python-image-create) or [Creating an image from an alternative base image](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html#python-alt-create).

When using `boto3` in your code, you don't need to provide any credentials to initialize a client. For example, in the example code, we use the following line of code to initialize an Amazon S3 client:

```python
# Initialize the S3 client outside of the handler
s3_client = boto3.client('s3')
```

With Python, Lambda automatically creates environment variables with credentials. The `boto3` SDK checks your function's environment variables for these credentials during initialization.

### Accessing environment variables

In your handler code, you can reference [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) by using the `os.environ.get` method. In the example code, we reference the defined `RECEIPT_BUCKET` environment variable using the following line of code:

```python
# Access environment variables
bucket_name = os.environ.get('RECEIPT_BUCKET')
```

Don't forget to include an `import os` statement in the import block at the beginning of your code.

### Code best practices for Python Lambda Event Functions

Adhere to the guidelines in the following list to use best coding practices when building your functions:
- **Separate the Lambda handler from your core logic.** This makes it easier to create a more unit-testable function. For example, in Python, this might look like: 

  Adapted (not in the official docs): the `//` comment in `my_lambda_function` is written as `# ...` followed by `pass` (`//` is a syntax error in Python).

  ```
  def lambda_handler(event, context):
      foo = event['foo']
      bar = event['bar']      
      result = my_lambda_function(foo, bar)
  
  def my_lambda_function(foo, bar):
      # MyLambdaFunction logic here
      pass
  ```
- **Control the dependencies in your function's deployment package.** The AWS Lambda execution environment contains a number of libraries. For the Node.js and Python runtimes, these include the AWS SDKs.

  To enable the latest set of features and security updates, Lambda periodically updates these libraries. These updates might introduce subtle changes to the behavior of your function. To have full control of the dependencies your function uses, package all of your dependencies with your deployment package.
- **Minimize the complexity of your dependencies.** Prefer simpler frameworks that load quickly on [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) startup.
- **Minimize your deployment package size to its runtime necessities.** This reduces the amount of time that it takes for your deployment package to be downloaded and unpacked ahead of invocation.

**Take advantage of execution environment reuse to improve the performance of your function.** Initialize SDK clients and database connections outside of the function handler, and cache static assets locally in the `/tmp` directory. Subsequent invocations processed by the same instance of your function can reuse these resources. This saves cost by reducing function run time.

To avoid potential data leaks across invocations, don’t use the execution environment to store user data, events, or other information with security implications. If your function relies on a mutable state that can’t be stored in memory within the handler, consider creating a separate function or separate versions of a function for each user.

**Use a keep-alive directive to maintain persistent connections.** Lambda purges idle connections over time. Attempting to reuse an idle connection when invoking a function will result in a connection error. To maintain your persistent connection, use the keep-alive directive associated with your runtime. For an example, see [Reusing Connections with Keep-Alive in Node.js](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/node-reusing-connections.html).

**Use [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html) to pass operational parameters to your function.** For example, if you are writing to an Amazon S3 bucket, instead of hard-coding the bucket name you are writing to, configure the bucket name as an environment variable.

**Avoid using recursive invocations** in your Lambda function, where the function invokes itself or initiates a process that may invoke the function again. This could lead to unintended volume of function invocations and escalated costs. If you see an unintended volume of invocations, set the function reserved concurrency to `0` immediately to throttle all invocations to the function, while you update the code.

**Do not use non-documented, non-public APIs** in your Lambda function code. For AWS Lambda managed runtimes, Lambda periodically applies security and functional updates to Lambda's internal APIs. These internal API updates may be backwards-incompatible, leading to unintended consequences such as invocation failures if your function has a dependency on these non-public APIs. See [the API reference](https://docs.aws.amazon.com/lambda/latest/api/welcome.html) for a list of publicly available APIs.

**Write idempotent code.** Writing idempotent code for your functions ensures that duplicate events are handled the same way. Your code should properly validate events and gracefully handle duplicate events. For more information, see [How do I make my Lambda function idempotent?](https://aws.amazon.com/premiumsupport/knowledge-center/lambda-function-idempotent/).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/python-handler.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "necessities. **"; a space before the closing emphasis marker was moved after it (`. **` to `.**`), because the source markup does not render as emphasis and violates the repository's markdownlint rule MD037.
- Corrected from the official docs: the source Python example uses `//` as a comment marker in `my_lambda_function`, which is a SyntaxError in Python; it is written as `# ...` followed by `pass` so the function body is valid.
- Distinct from: the AWS SDK for Python (Boto3) itself is covered by the `aws-sdk-python` skill; this page covers only how a Lambda handler uses it.

## Related

- [programming-languages](./README.md)
- [lambda-python](./lambda-python.md)
- [python-package](./python-package.md)
- [python-image](./python-image.md)
- [python-layers](./python-layers.md)
- [python-context](./python-context.md)
- [python-logging](./python-logging.md)
- [python-testing](./python-testing.md)
- [python-tracing](./python-tracing.md)
