---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-serverless.html
---

# `AWS::Serverless` transform

This topic describes how to use the `AWS::Serverless` transform to process a template written in the AWS Serverless Application Model (AWS SAM) syntax and transform it into a compliant CloudFormation template.

For more information about using the `AWS::Serverless` transform, see [AWS SAM transform](https://github.com/aws/serverless-application-model) on GitHub.

## Signature / Usage

### Usage

To use the `AWS::Serverless` transform, you must declare it at the top level of your CloudFormation template. You can't use `AWS::Serverless` as a transform embedded in any other template section.

The declaration must use the literal string `AWS::Serverless-2016-10-31` as its value. You can't use a parameter or function to specify a transform value.

#### Syntax

To declare this transform in your CloudFormation template, use the following syntax:

##### JSON

```json
{
  "Transform":"AWS::Serverless-2016-10-31",
  "Resources":{
    {{...}}
  }
}
```

##### YAML

```yaml
Transform: AWS::Serverless-2016-10-31
Resources:
  {{...}}
```

The `AWS::Serverless` transform is a standalone declaration with no additional parameters.

### Examples

The following examples show how to use the `AWS::Serverless` transform and AWS SAM syntax to simplify the declaration of a Lambda function and its execution role.

#### JSON

```json
{
  "Transform":"AWS::Serverless-2016-10-31",
  "Resources":{
    "MyFunction":{
      "Type":"AWS::Serverless::Function",
      "Properties":{
        "Handler":"{{index.handler}}",
        "Runtime":"{{nodejs20.x}}",
        "CodeUri":"{{s3://amzn-s3-demo-bucket/MySourceCode.zip}}"
      }
    }
  }
}
```

#### YAML

```yaml
Transform: AWS::Serverless-2016-10-31
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: {{index.handler}}
      Runtime: {{nodejs20.x}}
      CodeUri: '{{s3://amzn-s3-demo-bucket/MySourceCode.zip}}'
```

When creating a change set from the template, CloudFormation expands the AWS SAM syntax, as defined by the transform. The processed template expands the `AWS::Serverless::Function` resource, declaring a Lambda function and an execution role.

```json
{
  "Resources": {
    "MyFunction": {
      "Type": "AWS::Lambda::Function",
      "Properties": {
        "Handler": "{{index.handler}}",
        "Code": {
          "S3Bucket": "{{amzn-s3-demo-bucket}}",
          "S3Key": "{{MySourceCode.zip}}"
        },
        "Role": {
          "Fn::GetAtt": ["MyFunctionRole", "Arn"]
        },
        "Runtime": "{{nodejs20.x}}"
      }
    },
    "MyFunctionRole": {
      "Type": "AWS::IAM::Role",
      "Properties": {
        "ManagedPolicyArns": ["arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"],
        "AssumeRolePolicyDocument": {
          "Version": "2012-10-17",
          "Statement": [{
            "Action": ["sts:AssumeRole"],
            "Effect": "Allow",
            "Principal": {
              "Service": ["lambda.amazonaws.com"]
            }
          }]
        }
      }
    }
  }
}
```

### Using `AWS::Serverless` with `AWS::LanguageExtensions`

When using both `AWS::Serverless` and `AWS::LanguageExtensions` transforms, referencing resources like `AWS::ApiGateway::Stage` requires special syntax when the stage name is passed as a non-`NoEcho` parameter value.

Instead of using the AWS SAM syntax for the reference (`{{MyApi}}.Stage`), use `Fn::Sub` to generate the logical ID reference. For example, `"Ref": {"Fn::Sub": "${{{MyApi}}}${{{StageName}}}Stage"}`. This builds the correct logical ID at runtime.

The reason for this special format is because these two transforms handle values differently:
- `AWS::LanguageExtensions` resolves intrinsic functions to their actual values.
- `AWS::Serverless` creates different logical IDs depending on whether it receives a static value or an intrinsic function.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-serverless.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-serverless.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Omitted: the closing list of related topics under "Related resources" (link list).
- Scope: the Lambda function itself (code, runtimes, deployment) is not covered here; for serverless runtimes on other platforms see the `cloudflare-workers`, `vercel` and `gcp-run` skills.

## Related

- [template-reference](./README.md)
- [Fn::Transform](./intrinsic-function-reference-transform.md)
