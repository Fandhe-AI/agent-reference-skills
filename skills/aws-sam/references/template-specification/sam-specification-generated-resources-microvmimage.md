---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-microvmimage.html
---

# CloudFormation resources generated when AWS::Serverless::MicrovmImage is specified

## Signature / Usage

When you specify an `AWS::Serverless::MicrovmImage`, AWS Serverless Application Model (AWS SAM) generates an `AWS::Lambda::MicrovmImage` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::MicrovmImage` | `{{<microvmimage‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to this CloudFormation resource, when `AWS::Serverless::MicrovmImage` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### BuildRoleArn property is not specified

When you don't specify the `BuildRoleArn` property of an `AWS::Serverless::MicrovmImage`, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource with an inline policy granting the following permissions:
- `s3:GetObject` — scoped to the Amazon S3 bucket from `CodeUri`
- `logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutLogEvents` — for build logs

The role trust policy allows the `lambda.amazonaws.com` service principal to assume the role.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::Role` | `{{<microvmimage‑LogicalId>}}BuildRole` | — |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.html

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyMicroVM:
    Type: AWS::Serverless::MicrovmImage
    Properties:
      Name: my-app
      CodeUri: s3://my-bucket/app.zip
      BaseImageArn: arn:aws:lambda:us-east-2:aws:microvm-image:al2023-1
      BaseImageVersion: "0"
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-microvmimage.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-microvmimage.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.html (retrieved 2026-12-24): it declares a MicroVM image without `BuildRoleArn`, the scenario on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
