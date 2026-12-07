---
source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html
---

# Using AWS CloudFormation with layers

## Signature / Usage

You can use CloudFormation to create a layer and associate the layer with your Lambda Event Function. The following example template creates a layer named `my-lambda-layer` and attaches the layer to the Event Function using the **Layers** property.

In this example, the template specifies the Amazon Resource Name (ARN) of an existing IAM [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). You can also create a new execution role in the template using the CloudFormation [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-role.html) resource.

Your Event Function doesn't need any special permissions to use layers.

Adapted (not in the official docs): `Code` (required by `AWS::Lambda::Function`) is added to the function.

```yaml
---
Description: CloudFormation Template for Lambda Event Function with Lambda Layer
Resources:
  MyLambdaLayer:
    Type: AWS::Lambda::LayerVersion
    Properties:
      LayerName: my-lambda-layer
      Description: My Lambda Layer
      Content:
        S3Bucket: amzn-s3-demo-bucket
        S3Key: my-layer.zip
      CompatibleRuntimes:
        - python3.9
        - python3.10
        - python3.11

  MyLambdaFunction:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: my-lambda-function
      Runtime: python3.9
      Handler: index.handler
      Code:
        S3Bucket: amzn-s3-demo-bucket
        S3Key: my-function.zip
      Timeout: 10
      Role: arn:aws:iam::{{111122223333}}:role/{{my_lambda_role}}
      Layers:
        - !Ref MyLambdaLayer
```

You can also use AWS Serverless Application Model to manage layers. For more information, see [Using AWS SAM with layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Distance: the template example is a plain AWS CloudFormation template (`Description` and `Resources`, no `Transform` header); CloudFormation itself is covered by the aws-cloudformation skill, and infrastructure as code on Google Cloud by gcp-iac.
- Corrected from the official docs: the source `AWS::Lambda::Function` omits the required `Code` property; `Code` with `S3Bucket` / `S3Key` is added (placeholder object names).

## Related

- [extensions](./README.md)
- [adding-layers](./adding-layers.md)
- [layers-sam](./layers-sam.md)
