---
source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html
---

# Using AWS CloudFormation with layers

## Signature / Usage

Your Event Function doesn't need any special permissions to use layers.

You can also use AWS Serverless Application Model to manage layers. For more information, see [Using AWS SAM with layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html).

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

- Source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html (retrieved 2026-12-02): the source page has no code after the omission below, so a snippet from a related page of this skill is borrowed because both pages create a layer and attach it to a function in a template.
- Omitted: the two paragraphs that introduce the example template and the CloudFormation template itself. The template's `AWS::Lambda::Function` has no `Code` property, which the AWS::Lambda::Function reference (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-function.html, retrieved 2026-12-07) lists as required, so the template does not create the function as written.
- Distance: the borrowed snippet is an AWS SAM template (`Transform: AWS::Serverless-2016-10-31`); CloudFormation itself is covered by the aws-cloudformation skill, and infrastructure as code on Google Cloud by gcp-iac.

## Related

- [extensions](./README.md)
- [adding-layers](./adding-layers.md)
- [layers-sam](./layers-sam.md)
