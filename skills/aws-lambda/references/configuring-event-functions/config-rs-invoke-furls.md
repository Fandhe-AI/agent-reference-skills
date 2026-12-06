---
source: https://docs.aws.amazon.com/lambda/latest/dg/config-rs-invoke-furls.html
---

# Invoking a response streaming enabled function using Lambda function URLs

## Signature / Usage

> [!NOTE]
> Your Lambda function can now stream response payloads through the [Amazon API Gateway proxy integration](https://docs.aws.amazon.com/apigateway/latest/developerguide/response-transfer-mode-lambda.html).

You can invoke response streaming enabled functions by changing the invoke mode of your function's URL. The invoke mode determines which API operation Lambda uses to invoke your function. The available invoke modes are:
- `BUFFERED` – This is the default option. Lambda invokes your function using the `Invoke` API operation. Invocation results are available when the payload is complete. The maximum payload size is 6 MB.
- `RESPONSE_STREAM` – Enables your function to stream payload results as they become available. Lambda invokes your function using the `InvokeWithResponseStream` API operation. The maximum response payload size is 200 MB.

You can still invoke your function without response streaming by directly calling the `Invoke` API operation. However, Lambda streams all response payloads for invocations that come through the function's URL until you change the invoke mode to `BUFFERED`.

### Console

**To set the invoke mode of a function URL (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the function that you want to set the invoke mode for.

1. Choose the **Configuration** tab, and then choose **Function URL**.

1. Choose **Edit**, then choose **Additional settings**.

1. Under **Invoke mode**, choose your desired invoke mode.

1. Choose **Save**.

### AWS CLI

**To set the invoke mode of a function's URL (AWS CLI)**

```
aws lambda update-function-url-config \
  --function-name my-function \
  --invoke-mode RESPONSE_STREAM
```

### CloudFormation

**To set the invoke mode of a function's URL (CloudFormation)**

Adapted (not in the official docs): added the required `TargetFunctionArn` property (here referencing a function resource `MyFunction` in the same template via `!GetAtt`).

```
MyFunctionUrl:
  Type: AWS::Lambda::Url
  Properties:
    TargetFunctionArn: !GetAtt MyFunction.Arn
    AuthType: AWS_IAM
    InvokeMode: RESPONSE_STREAM
```

For more information about configuring function URLs, see [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/config-rs-invoke-furls.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/config-rs-invoke-furls.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the `AWS::Lambda::Url` example lacked the required `TargetFunctionArn`; it was added (`MyFunction` is a placeholder for the function resource in your template).

## Related

- [configuring-event-functions](./README.md)
- [configuration-response-streaming](./configuration-response-streaming.md)
- [config-rs-write-functions](./config-rs-write-functions.md)
