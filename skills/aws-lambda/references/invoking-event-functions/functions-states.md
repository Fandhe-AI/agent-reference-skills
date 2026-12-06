---
source: https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html
---

# Lambda Event Function states

## Signature / Usage

Lambda includes a [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) field in the function configuration for all Event Functions to indicate when your function is ready to invoke. `State` provides information about the current status of the function, including whether you can successfully invoke the function. Event Function states do not change the behavior of function invocations or how your function runs the code.

> [!NOTE]
> Event Function state definitions differ slightly for [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html) functions. For more information, see [Lambda SnapStart and Event Function states](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-activate.html#snapstart-function-states).

In many cases, a DynamoDB table is an ideal way to retain state between invocations since it provides low-latency data access and can scale with the Lambda service. You can also store data in [Amazon EFS for Lambda](https://aws.amazon.com/blogs/compute/using-amazon-efs-for-aws-lambda-in-your-serverless-applications/) if you are using this service, and this provides low-latency access to file system storage.

Event Function states include:
- `Pending` – After Lambda creates the function, it sets the state to pending. While in pending state, Lambda attempts to create or configure resources for the function, such as VPC or EFS resources. Lambda does not invoke a function during pending state. Any invocations or other API actions that operate on the function fail.
- `Active` – Your function transitions to active state after Lambda completes resource configuration and provisioning. Event Functions can only be successfully invoked while active.
- `Failed` – Indicates that resource configuration or provisioning encountered an error. When function creation fails, Lambda sets the function state to failed, and you must delete and recreate the function.
- `Inactive` – A function becomes inactive when it has been idle long enough for Lambda to reclaim the external resources that were configured for it. When you try to invoke a function that is inactive, the invocation fails and Lambda sets the function to pending state until the function resources are recreated. If Lambda fails to recreate the resources, the function returns to the inactive state. You might need to resolve any errors and redeploy your function to restore it to the active state.

  A function also transitions to the `Inactive` state if Lambda loses access to the function's source artifact. This applies to [container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) functions where the image is deleted from Amazon ECR or permissions are revoked, and to .zip functions that use [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html) where the source object is deleted or bucket policy permissions are revoked. To restore the function, restore access to the source artifact and update the function.

If you are using SDK-based automation workflows or calling Lambda's service APIs directly, ensure that you check a function's state before invocation to verify that it is active. You can do this with the Lambda API action [GetFunction](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html), or by configuring a waiter using the [AWS SDK for Java 2.0](https://github.com/aws/aws-sdk-java-v2).

```
aws lambda get-function --function-name my-function --query 'Configuration.[State, LastUpdateStatus]'
```

You should see the following output:

```
[
 "Active",
 "Successful" 
]
```

The following operations fail while function creation is pending:
- [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html)
- [UpdateFunctionCode](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionCode.html)
- [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html)
- [PublishVersion](https://docs.aws.amazon.com/lambda/latest/api/API_PublishVersion.html)

Instead of polling [GetFunction](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html), you can receive an Amazon EventBridge event each time an Event Function version's `State` or `LastUpdateStatus` changes as a result of a customer action. That covers activation, updates, deactivation and deletion. Lambda sends these events to your AWS account's default event bus at no additional cost, so your pipelines and tools can react when a function version becomes `Active`, an update finishes, or an update fails. For the event types, an example event and delivery behavior, see [Lambda Function state events in Amazon EventBridge](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-eventbridge-function-state.html).

### Event Function states during updates

Lambda has two operations for updating Event Functions:
- [UpdateFunctionCode](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionCode.html): Updates the function's deployment package
- [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html): Updates the function's configuration

Lambda uses the [LastUpdateStatus](https://docs.aws.amazon.com/lambda/latest/api/API_FunctionConfiguration.html#lambda-Type-FunctionConfiguration-LastUpdateStatus) attribute to track the progress of these update operations. While an update is in progress (when `"LastUpdateStatus": "InProgress"`):
- The function's [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) remains `Active`.
- Invocations continue to use the function's previous code and configuration until the update completes.
- The following operations fail:
  - [UpdateFunctionCode](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionCode.html)
  - [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html)
  - [PublishVersion](https://docs.aws.amazon.com/lambda/latest/api/API_PublishVersion.html)
  - [TagResource](https://docs.aws.amazon.com/lambda/latest/api/API_TagResource.html)

When an update fails (when `"LastUpdateStatus": "Failed"`):
- The function's [State](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html#lambda-GetFunctionConfiguration-response-State) remains `Active`.
- Invocations continue to use the function's previous code and configuration.

**Example GetFunctionConfiguration response**
The following example is the result of [GetFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html) request on a function undergoing an update.

```
{
    "FunctionName": "my-function",
    "FunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:my-function",
    "Runtime": "nodejs24.x",
    "VpcConfig": {
        "SubnetIds": [
            "subnet-071f712345678e7c8",
            "subnet-07fd123456788a036",
            "subnet-0804f77612345cacf"
        ],
        "SecurityGroupIds": [
            "sg-085912345678492fb"
        ],
        "VpcId": "vpc-08e1234569e011e83"
    },
    "State": "Active",
    "LastUpdateStatus": "InProgress",
    ...
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/functions-states.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/functions-states.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [invoking-event-functions](./README.md)
- [testing-functions](./testing-functions.md)
- [invocation-recursion](./invocation-recursion.md)
