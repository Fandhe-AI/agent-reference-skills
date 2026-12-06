---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html
---

# Configure Lambda Event Function timeout

## Signature / Usage

Lambda runs your code for a set amount of time before timing out. *Timeout* is the maximum amount of time in seconds that a Lambda function can run. The default value for this setting is 3 seconds, but you can adjust this in increments of 1 second up to a maximum value of 1,800 seconds (30 minutes).

For functions using AWS Lambda Managed Instances, asynchronous invocations and event source mapping invocations (except Amazon MQ and Amazon DocumentDB) support a maximum allowed value of 5,400 seconds (90 minutes).

When another service invokes your function synchronously, that service might stop waiting for a response before your function times out. For more information, see [Response timeouts for synchronous callers](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html#lambda-services-caller-limits). If your function processes messages from an Amazon SQS queue, increase the queue's visibility timeout before you increase the function timeout. For more information, see [Creating and configuring an Amazon SQS event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html).

This page describes how and when to update the timeout setting for a Lambda function.

### Determining the appropriate timeout value for a Lambda function

If the timeout value is close to the average duration of a function, there is a higher risk that the function times out unexpectedly. The duration of a function can vary based on the amount of data transfer and processing, and the latency of any services the function interacts with. Some common causes of timeout include:
- Downloads from Amazon Simple Storage Service (Amazon S3) are larger or take longer than average.
- A function makes a request to another service, which takes longer to respond.
- The parameters provided to a function require more computational complexity in the function, which causes the invocation to take longer.

When testing your application, ensure that your tests accurately reflect the size and quantity of data and realistic parameter values. Tests often use small samples for convenience, but you should use datasets at the upper bounds of what is reasonably expected for your workload.

### Configuring timeout (console)

You can configure function timeout in the Lambda console.

**To modify the timeout for a function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose a function.

1. Choose the **Configuration** tab and then choose **General configuration**.

1. Under **General configuration**, choose **Edit**.

1. For **Timeout**, set a value between 1 and 1,800 seconds (30 minutes).

1. Choose **Save**.

### Configuring timeout (AWS CLI)

You can use the [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command to configure the timeout value, in seconds. The following example command increases the function timeout to 120 seconds (2 minutes).

**Example**

```
aws lambda update-function-configuration \
  --function-name {{my-function}} \
  --timeout {{120}}
```

### Configuring timeout (AWS SAM)

You can use the [AWS Serverless Application Model](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started.html) to configure the timeout value for your function. Update the [Timeout](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-function-timeout) property in your `template.yaml` file and then run [sam deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html).

**Example template.yaml**

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: An AWS Serverless Application Model template describing your function.
Resources:
  {{my-function}}:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: .
      Description: ''
      MemorySize: 128
      Timeout: {{120}}
      # Other function properties...
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Distance: the template example uses the `Transform: AWS::Serverless-2016-10-31` header of AWS CloudFormation templates; CloudFormation itself is covered by the aws-cloudformation skill, and infrastructure as code on Google Cloud by gcp-iac.

## Related

- [configuring-event-functions](./README.md)
- [configuration-memory](./configuration-memory.md)
- [configuration-ephemeral-storage](./configuration-ephemeral-storage.md)
