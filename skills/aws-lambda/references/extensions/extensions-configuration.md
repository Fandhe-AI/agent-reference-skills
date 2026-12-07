---
source: https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html
---

# Configuring Lambda extensions

## Signature / Usage

### Configuring extensions (.zip file archive)

You can add an extension to your Lambda Event Function as a [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html). Using layers, you can share extensions across your organization or to the entire community of Lambda developers. You can add one or more extensions to a layer. You can register up to 10 extensions for an Event Function.

You add the extension to your Event Function using the same method as you would for any layer. For more information, see [Managing Lambda Event Function dependencies with layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html).

**Add an extension to your Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose an Event Function.

1. Choose the **Code** tab if it is not already selected.

1. Under **Layers**, choose **Edit**.

1. For **Choose a layer**, choose **Specify an ARN**.

1. For **Specify an ARN**, enter the Amazon Resource Name (ARN) of an extension layer.

1. Choose **Add**.

### Using extensions in container images

You can add extensions to your [container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html). The ENTRYPOINT container image setting specifies the main process for the Event Function. Configure the ENTRYPOINT setting in the Dockerfile, or as an override in the Event Function configuration.

You can run multiple processes within a container. Lambda manages the lifecycle of the main process and any additional processes. Lambda uses the [Extensions API](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html) to manage the extension lifecycle.

### Next steps

To learn more about extensions, we recommend the following resources:
- For a basic working example, see [Building Extensions for AWS Lambda](https://aws.amazon.com/blogs/compute/building-extensions-for-aws-lambda-in-preview/) on the AWS Compute Blog.
- For information about extensions that AWS Lambda Partners provides, see [Introducing AWS Lambda Extensions](https://aws.amazon.com/blogs/compute/introducing-aws-lambda-extensions-in-preview/) on the AWS Compute Blog.
- To view available example extensions and wrapper scripts, see [AWS Lambda Extensions](https://github.com/aws-samples/aws-lambda-extensions) on the AWS Samples GitHub repository.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: 'AWS::Serverless-2016-10-31'
Description: AWS SAM Template for Lambda Event Function with Lambda Layer

Resources:
  MyLambdaLayer:
    Type: AWS::Serverless::LayerVersion
    Properties:
      LayerName: my-lambda-layer
      Description: My Lambda Layer
      ContentUri: s3://amzn-s3-demo-bucket/my-layer.zip
      CompatibleRuntimes:
        - python3.9
        - python3.10
        - python3.11

  MyLambdaFunction:
    Type: AWS::Serverless::Function
    Properties:
      FunctionName: MyLambdaFunction
      Runtime: python3.9
      Handler: app.handler
      CodeUri: s3://amzn-s3-demo-bucket/my-function
      Layers:
        - !Ref MyLambdaLayer
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html (retrieved 2026-12-02): the source page has no code after the omission below, so a snippet from a related page of this skill is borrowed because the page configures extensions that are added to a function as layers, and the borrowed AWS SAM template attaches a layer to a function.
- Omitted: the subsection "Example: Adding an external extension" (its paragraph and the Dockerfile example). The paragraph says that Lambda sends `Shutdown` after the Event Function has run to completion, while the Extensions API (https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html, retrieved 2026-12-02) sends `Shutdown` when Lambda is about to shut down the runtime; the Dockerfile adds a `.zip` file with `ADD`, which Docker does not extract, and uses a shell-form `CMD` instead of a handler, and could not be fixed without steps that are not in the source.
- Distance: the borrowed snippet is an AWS SAM template (`Transform: AWS::Serverless-2016-10-31`); CloudFormation itself is covered by the aws-cloudformation skill.

## Related

- [extensions](./README.md)
- [lambda-extensions](./lambda-extensions.md)
- [extensions-api-partners](./extensions-api-partners.md)
