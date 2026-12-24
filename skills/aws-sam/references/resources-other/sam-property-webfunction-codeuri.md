---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-codeuri.html
---

# CodeUri

## Signature / Usage

Specifies the Amazon S3 location of a Web Function's deployment package. You can specify the location as an object, or as a string of the form `s3://bucket/key` with an optional `?versionId=version` query parameter.

The bucket must have versioning enabled and a bucket policy that grants `lambda.amazonaws.com` the `s3:GetObject` and `s3:GetObjectVersion` permissions. We recommend that you scope the policy with an `aws:SourceArn` condition that matches the function's revisions. If the object is encrypted with SSE-KMS, use a customer managed key whose key policy allows `lambda.amazonaws.com` to call `kms:Decrypt`. The AWS managed key for Amazon S3 (`aws/s3`) isn't supported. For details, see [Deploying Web Function code from Amazon S3](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-code-s3.html) in the *AWS Lambda Developer Guide*.

To have the AWS SAM CLI build and upload your code, set `CodeUri` on the `AWS::Serverless::WebFunction` to a local path instead. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 3 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Bucket: String
Key: String
Version: String
```

### Examples

#### Object form

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
CodeUri:
  Bucket: amzn-s3-demo-bucket
  Key: webfn.zip
  Version: object-version-id
```

#### URI form

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
CodeUri: s3://amzn-s3-demo-bucket/webfn.zip?versionId=object-version-id
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Bucket` | String | Yes | — | The name of the Amazon S3 bucket that contains the deployment package.<br>*CloudFormation compatibility*: This property is passed directly to the `Bucket` property of [`BuildConfig.CodeConfig.S3Object`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-s3object.html#cfn-lambda-webfunctionrevision-s3object-bucket) of an `AWS::Lambda::WebFunctionRevision` resource. |
| `Key` | String | Yes | — | The Amazon S3 key of the deployment package.<br>*CloudFormation compatibility*: This property is passed directly to the `Key` property of [`BuildConfig.CodeConfig.S3Object`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-s3object.html#cfn-lambda-webfunctionrevision-s3object-key) of an `AWS::Lambda::WebFunctionRevision` resource. |
| `Version` | String | No | — | The version ID of the deployment package object. Specify a version to pin the revision to a specific upload.<br>*CloudFormation compatibility*: This property is similar to the `VersionId` property of [`BuildConfig.CodeConfig.S3Object`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-s3object.html#cfn-lambda-webfunctionrevision-s3object-versionid) of an `AWS::Lambda::WebFunctionRevision` resource. AWS SAM passes the value as `VersionId`. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-codeuri.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-codeuri.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 5 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Double curly braces around 3 placeholder values in the description text (added by the Markdown twin) were removed to match the rendered page.

## Related

- [resources-other](./README.md)
